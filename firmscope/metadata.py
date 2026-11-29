"""Metadatos del rootfs: tipo, permisos, propietario y destino de los enlaces.

Lo que hay en disco después de extraer no siempre refleja el firmware. Para
ext2/3/4 binwalk usa tsk_recover, que convierte los enlaces simbólicos en
ficheros normales, pierde permisos y propietario y no crea los directorios
vacíos. En ese caso leemos los metadatos directamente de la imagen ext con
debugfs (e2fsprogs), que no necesita root ni monta nada.

debugfs se ejecuta en modo solo lectura (-c), con timeout y con límites de
entradas y profundidad, porque la imagen es una entrada no confiable. Todos
los comandos se dan por número de inodo (`ls -p <12>`), así que ningún nombre
que venga del firmware llega a la línea de comandos de debugfs.

Con squashfs pasa algo parecido: el extractor, sin root, aplica la máscara del
usuario y deja los ficheros a su nombre, así que un 0666 del firmware aparece
como 0644 en disco. Para squashfs los metadatos se leen de la imagen con
`unsquashfs -lln` (solo lista, no extrae nada).

Cuando no se conoce la imagen de origen (directorio del usuario...) o faltan
debugfs/unsquashfs, los metadatos salen de lstat sobre lo extraído: los enlaces
son fiables, pero los permisos y propietarios pueden no serlo.
"""

from __future__ import annotations

import os
import re
import shutil
import stat
import subprocess
import tempfile
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path, PurePosixPath
from typing import Iterable

SOURCE_DEBUGFS = "debugfs"
SOURCE_LSTAT = "lstat"
SOURCE_SQUASHFS = "unsquashfs"
_IMAGE_SOURCES = (SOURCE_DEBUGFS, SOURCE_SQUASHFS)

DEBUGFS_TIMEOUT = 300
MAX_ENTRIES = 1_000_000
MAX_DEPTH = 64
MAX_SLOW_LINKS = 10_000
MAX_LINK_TARGET = 4096
_BATCH = 500
_EXT_ROOT_INODE = 2
_EXT_MAGIC_OFFSET = 1080
_EXT_MAGIC = b"\x53\xef"
_SQUASHFS_MAGIC = b"hsqs"
UNSQUASHFS_TIMEOUT = 300

_KIND_BY_FMT = {
    stat.S_IFREG: "file",
    stat.S_IFDIR: "dir",
    stat.S_IFLNK: "symlink",
    stat.S_IFCHR: "char",
    stat.S_IFBLK: "block",
    stat.S_IFIFO: "fifo",
    stat.S_IFSOCK: "socket",
}
_FMT_BY_KIND = {v: k for k, v in _KIND_BY_FMT.items()}


def kind_of(mode: int) -> str:
    return _KIND_BY_FMT.get(stat.S_IFMT(mode), "unknown")


def _norm(path: str) -> str:
    """Ruta POSIX absoluta y sin barra final, sin resolver nada."""
    return PurePosixPath("/", str(path).replace("\\", "/")).as_posix()


@dataclass(frozen=True)
class FileMeta:
    """Metadatos de una entrada del rootfs.

    `mode` son solo los bits de permiso (incluidos setuid, setgid y sticky);
    el tipo va en `kind`. `uid` y `gid` son None cuando no se conocen.
    """

    path: str
    kind: str
    mode: int
    uid: int | None = None
    gid: int | None = None
    link_target: str | None = None

    @property
    def setuid(self) -> bool:
        return self.kind == "file" and bool(self.mode & stat.S_ISUID)

    @property
    def setgid(self) -> bool:
        return self.kind == "file" and bool(self.mode & stat.S_ISGID)

    @property
    def world_writable(self) -> bool:
        # Los permisos de un enlace simbólico no se usan nunca.
        return self.kind != "symlink" and bool(self.mode & stat.S_IWOTH)

    @property
    def perms(self) -> str:
        """Permisos al estilo de ls -l, p. ej. "-rwsr-xr-x"."""
        return stat.filemode(_FMT_BY_KIND.get(self.kind, 0) | self.mode)

    def to_dict(self) -> dict:
        data = asdict(self)
        data["mode"] = f"{self.mode:04o}"
        data["perms"] = self.perms
        return data


@dataclass
class RootfsMetadata:
    source: str
    entries: dict[str, FileMeta] = field(default_factory=dict)
    image: str | None = None
    warnings: list[str] = field(default_factory=list)

    @property
    def owners_known(self) -> bool:
        return self.source in _IMAGE_SOURCES

    @property
    def from_image(self) -> bool:
        """True si permisos y propietarios se leyeron de la imagen y no del disco."""
        return self.source in _IMAGE_SOURCES

    def get(self, path: str) -> FileMeta | None:
        return self.entries.get(_norm(path))

    def links(self) -> dict[str, str]:
        """Ruta del rootfs -> destino, para cada enlace simbólico."""
        return {
            p: m.link_target
            for p, m in self.entries.items()
            if m.kind == "symlink" and m.link_target is not None
        }

    def summary(self) -> dict:
        return {
            "metadata_source": self.source,
            "metadata_image": self.image,
            "owners_known": self.owners_known,
            "entries": len(self.entries),
            "symlinks": sum(m.kind == "symlink" for m in self.entries.values()),
            "warnings": list(self.warnings),
        }


# --------------------------------------------------------------------------
# lstat sobre lo extraído
# --------------------------------------------------------------------------

def lstat_metadata(rootfs: str | Path) -> RootfsMetadata:
    """Metadatos leídos del disco, sin seguir enlaces. Propietarios desconocidos."""
    root = Path(rootfs)
    meta = RootfsMetadata(source=SOURCE_LSTAT)
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        current = Path(dirpath)
        for name in dirnames + filenames:
            local = current / name
            try:
                st = local.lstat()
                target = os.readlink(local) if stat.S_ISLNK(st.st_mode) else None
            except OSError:
                continue
            rel = "/" + local.relative_to(root).as_posix()
            meta.entries[rel] = FileMeta(rel, kind_of(st.st_mode), stat.S_IMODE(st.st_mode), link_target=target)
    return meta


# --------------------------------------------------------------------------
# Localizar la imagen ext de la que salió un rootfs
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class ExtSource:
    image: Path
    offset: int
    subpath: str  # ruta del rootfs dentro del sistema de ficheros ext ("/" si es la raíz)


def _has_ext_magic(image: Path, offset: int) -> bool:
    try:
        with image.open("rb") as fh:
            fh.seek(offset + _EXT_MAGIC_OFFSET)
            return fh.read(2) == _EXT_MAGIC
    except OSError:
        return False


def _image_allowed(image: Path, trusted: set[Path]) -> bool:
    """La imagen debe ser un fichero regular extraído o, si es un enlace
    (binwalk enlaza la imagen de entrada en el directorio de salida), apuntar
    a una imagen de confianza. Así un enlace plantado por el firmware no nos
    hace leer ficheros del sistema del analista."""
    try:
        st = image.lstat()
    except OSError:
        return False
    if stat.S_ISREG(st.st_mode):
        return True
    if stat.S_ISLNK(st.st_mode):
        try:
            return image.resolve(strict=True) in trusted
        except OSError:
            return False
    return False


def find_ext_source(
    rootfs: str | Path, extraction_root: str | Path, trusted_images: Iterable[str | Path] = ()
) -> ExtSource | None:
    """Busca la imagen ext de la que tsk_recover sacó este rootfs.

    binwalk deja la salida de tsk_recover en `<imagen>.extracted/<offset hex>/rootfs/`,
    con la imagen `<imagen>` al lado del directorio `.extracted`.
    """
    rootfs = Path(rootfs)
    extraction_root = Path(extraction_root)
    trusted = {Path(p).resolve() for p in trusted_images}
    for anchor in (rootfs, *rootfs.parents):
        if anchor == extraction_root or not anchor.is_relative_to(extraction_root):
            break
        offset_dir = anchor.parent
        ext_dir = offset_dir.parent
        if (
            anchor.name != "rootfs"
            or not ext_dir.name.endswith(".extracted")
            or not re.fullmatch(r"[0-9A-Fa-f]+", offset_dir.name)
        ):
            continue
        image = ext_dir.with_name(ext_dir.name[: -len(".extracted")])
        offset = int(offset_dir.name, 16)
        if _image_allowed(image, trusted) and _has_ext_magic(image, offset):
            return ExtSource(image=image, offset=offset, subpath=_norm(rootfs.relative_to(anchor).as_posix()))
    return None


@dataclass(frozen=True)
class SquashfsSource:
    image: Path
    offset: int
    subpath: str = "/"  # ruta del rootfs dentro del squashfs


def _has_magic(image: Path, offset: int, magic: bytes) -> bool:
    try:
        with image.open("rb") as fh:
            fh.seek(offset)
            return fh.read(len(magic)) == magic
    except OSError:
        return False


def find_squashfs_source(
    rootfs: str | Path, extraction_root: str | Path, trusted_images: Iterable[str | Path] = ()
) -> SquashfsSource | None:
    """Busca el squashfs del que binwalk sacó este rootfs.

    binwalk deja la salida en `<imagen>.extracted/<offset hex>/squashfs-root/`,
    con la imagen `<imagen>` al lado del directorio `.extracted`.
    """
    rootfs = Path(rootfs)
    extraction_root = Path(extraction_root)
    trusted = {Path(p).resolve() for p in trusted_images}
    for anchor in (rootfs, *rootfs.parents):
        if anchor == extraction_root or not anchor.is_relative_to(extraction_root):
            break
        offset_dir = anchor.parent
        ext_dir = offset_dir.parent
        if (
            anchor.name != "squashfs-root"
            or not ext_dir.name.endswith(".extracted")
            or not re.fullmatch(r"[0-9A-Fa-f]+", offset_dir.name)
        ):
            continue
        image = ext_dir.with_name(ext_dir.name[: -len(".extracted")])
        offset = int(offset_dir.name, 16)
        if _image_allowed(image, trusted) and _has_magic(image, offset, _SQUASHFS_MAGIC):
            return SquashfsSource(image=image, offset=offset, subpath=_norm(rootfs.relative_to(anchor).as_posix()))
    return None


# --------------------------------------------------------------------------
# unsquashfs -lln
# --------------------------------------------------------------------------

class UnsquashfsError(RuntimeError):
    pass


def find_unsquashfs() -> str | None:
    return os.environ.get("FIRMSCOPE_UNSQUASHFS") or shutil.which("unsquashfs")


_KIND_BY_LS = {"-": "file", "d": "dir", "l": "symlink", "c": "char", "b": "block", "p": "fifo", "s": "socket"}
# drwxr-xr-x 0/0     48 2026-11-28 20:01 squashfs-root/bin   (en dispositivos el tamaño es "4,  64")
_LLN_RE = re.compile(
    r"^([-dlcbps][-rwxsStT]{9}) (\d+)/(\d+) +[\d, ]+ \d{4}-\d\d-\d\d \d\d:\d\d (squashfs-root(?:/.*)?)$"
)


def mode_from_ls(perms: str) -> int:
    """Bits de permiso a partir de "rwsr-xr-x" (9 caracteres, como en ls -l)."""
    mode = 0
    for i, (r, w, x) in enumerate((perms[0:3], perms[3:6], perms[6:9])):
        shift = 6 - 3 * i
        mode |= (r == "r") << (shift + 2) | (w == "w") << (shift + 1) | (x in "xst") << shift
    mode |= (perms[2] in "sS") * stat.S_ISUID | (perms[5] in "sS") * stat.S_ISGID | (perms[8] in "tT") * stat.S_ISVTX
    return mode


def parse_lln(output: str, subpath: str = "/") -> tuple[dict[str, FileMeta], int]:
    """Entradas de `unsquashfs -lln` bajo `subpath`, con rutas relativas a él.

    Devuelve también cuántas líneas no se pudieron interpretar. Un nombre con
    saltos de línea rompe el formato: esas líneas se cuentan y se descartan.
    """
    entries: dict[str, FileMeta] = {}
    unparsed = 0
    for line in output.splitlines():
        if not line.strip():
            continue
        m = _LLN_RE.match(line)
        if not m:
            unparsed += 1
            continue
        perms, uid, gid, name = m.groups()
        kind = _KIND_BY_LS[perms[0]]
        target = None
        if kind == "symlink" and " -> " in name:
            name, target = name.split(" -> ", 1)
            target = target[:MAX_LINK_TARGET]
        full = _norm(name[len("squashfs-root"):] or "/")
        if full == "/" or not _under(full, subpath):
            continue
        rel = full if subpath == "/" else full[len(subpath):]
        entries[rel] = FileMeta(rel, kind, mode_from_ls(perms[1:]), int(uid), int(gid), target)
        if len(entries) > MAX_ENTRIES:
            raise UnsquashfsError(f"Más de {MAX_ENTRIES} entradas; se aborta por seguridad.")
    return entries, unparsed


def squashfs_metadata(
    source: SquashfsSource, exe: str | None = None, timeout: int = UNSQUASHFS_TIMEOUT
) -> RootfsMetadata:
    """Lista el squashfs con unsquashfs (sin extraer nada) y lee permisos y propietarios."""
    exe = exe or find_unsquashfs()
    if not exe:
        raise UnsquashfsError("No se encuentra unsquashfs (paquete squashfs-tools).")
    try:
        proc = subprocess.run(
            [exe, "-lln", "-no-xattrs", "-o", str(source.offset), str(source.image)],
            capture_output=True, timeout=timeout, check=False, stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired as exc:
        raise UnsquashfsError(f"unsquashfs superó el tiempo límite de {timeout} s") from exc
    except OSError as exc:
        raise UnsquashfsError(f"No se pudo ejecutar unsquashfs: {exc}") from exc
    entries, unparsed = parse_lln(proc.stdout.decode("utf-8", "replace"), source.subpath)
    if proc.returncode != 0 or not entries:
        err = proc.stderr.decode("utf-8", "replace").strip()[-300:]
        raise UnsquashfsError(f"unsquashfs no pudo listar {source.image}: {err}")
    meta = RootfsMetadata(source=SOURCE_SQUASHFS, entries=entries,
                          image=f"{source.image} (offset {source.offset:#x})")
    if unparsed:
        meta.warnings.append(
            f"{unparsed} líneas de unsquashfs no se pudieron interpretar (¿nombres con saltos de línea?)."
        )
    return meta


# --------------------------------------------------------------------------
# debugfs
# --------------------------------------------------------------------------

class DebugfsError(RuntimeError):
    pass


def find_debugfs() -> str | None:
    exe = os.environ.get("FIRMSCOPE_DEBUGFS") or shutil.which("debugfs")
    if exe:
        return exe
    # En Ubuntu está en /usr/sbin, que no siempre está en el PATH de un usuario normal.
    return next((p for p in ("/usr/sbin/debugfs", "/sbin/debugfs") if os.access(p, os.X_OK)), None)


def _spec(source: ExtSource) -> str:
    image = str(source.image)
    # debugfs separa las opciones de E/S del nombre con "?".
    if "?" in image:
        raise DebugfsError(f"La ruta de la imagen contiene '?', debugfs no la admite: {image}")
    return f"{image}?offset={source.offset}" if source.offset else image


def _debugfs_env() -> dict:
    # Sin paginador: con -f debugfs podría intentar abrir less.
    return dict(os.environ, DEBUGFS_PAGER="__none__", PAGER="__none__")


def _run_debugfs(exe: str, spec: str, commands: list[str], timeout: int) -> tuple[str, str]:
    """Ejecuta una tanda de comandos de debugfs en modo solo lectura."""
    with tempfile.TemporaryDirectory(prefix="firmscope-debugfs-") as tmp:
        cmd_file = Path(tmp) / "cmds"
        cmd_file.write_text("\n".join(commands) + "\n", encoding="ascii")
        try:
            proc = subprocess.run(
                [exe, "-c", "-f", str(cmd_file), spec],
                capture_output=True,
                timeout=timeout,
                check=False,
                stdin=subprocess.DEVNULL,
                env=_debugfs_env(),
            )
        except subprocess.TimeoutExpired as exc:
            raise DebugfsError(f"debugfs superó el tiempo límite de {timeout} s") from exc
        except OSError as exc:
            raise DebugfsError(f"No se pudo ejecutar debugfs: {exc}") from exc
    return proc.stdout.decode("utf-8", "replace"), proc.stderr.decode("utf-8", "replace")


def _cat_inode(exe: str, spec: str, inode: int, timeout: int) -> bytes:
    try:
        proc = subprocess.run(
            [exe, "-c", "-R", f"cat <{inode}>", spec],
            capture_output=True,
            timeout=timeout,
            check=False,
            stdin=subprocess.DEVNULL,
            env=_debugfs_env(),
        )
    except (subprocess.TimeoutExpired, OSError) as exc:
        raise DebugfsError(f"debugfs cat <{inode}> falló: {exc}") from exc
    return proc.stdout[:MAX_LINK_TARGET]


# /inodo/modo octal/uid/gid/nombre/tamaño/  (el tamaño va vacío en directorios)
_LS_RE = re.compile(r"^/(\d+)/([0-7]+)/(\d+)/(\d+)/([^/]*)/(\d*)/$")
_FAST_LINK_RE = re.compile(r'^Fast link dest: "(.*)"$')


def parse_sections(output: str, commands: list[str]) -> dict[str, list[str]]:
    """Reparte la salida de `debugfs -f` por comando.

    debugfs escribe "debugfs: <comando>" antes de la salida de cada uno. Solo
    se acepta como cabecera el siguiente comando esperado, para que un nombre
    de fichero con saltos de línea no pueda abrir una sección falsa.
    """
    sections: dict[str, list[str]] = {}
    expected = iter(commands)
    next_cmd = next(expected, None)
    current: list[str] | None = None
    for line in output.splitlines():
        if next_cmd is not None and line == f"debugfs: {next_cmd}":
            current = sections.setdefault(next_cmd, [])
            next_cmd = next(expected, None)
            continue
        if current is not None:
            current.append(line)
    return sections


def parse_ls(lines: Iterable[str]) -> tuple[list[tuple[int, int, int, int, str]], int]:
    """Entradas de `ls -p` como (inodo, modo, uid, gid, nombre), sin "." ni "..".

    Devuelve también cuántas líneas no se pudieron interpretar.
    """
    entries = []
    unparsed = 0
    for line in lines:
        if not line.strip():
            continue
        m = _LS_RE.match(line)
        if not m:
            unparsed += 1
            continue
        ino, mode, uid, gid, name, _ = m.groups()
        if name not in (".", ".."):
            entries.append((int(ino), int(mode, 8), int(uid), int(gid), name))
    return entries, unparsed


def _under(path: str, prefix: str) -> bool:
    return prefix == "/" or path.startswith(prefix + "/")


def _relevant_dir(path: str, prefix: str) -> bool:
    """¿Hay que listar este directorio para llegar a `prefix` o recorrer lo de dentro?"""
    return path == prefix or _under(path, prefix) or prefix.startswith(path.rstrip("/") + "/")


def debugfs_metadata(source: ExtSource, exe: str | None = None, timeout: int = DEBUGFS_TIMEOUT) -> RootfsMetadata:
    """Recorre el sistema de ficheros ext con debugfs, nivel a nivel."""
    exe = exe or find_debugfs()
    if not exe:
        raise DebugfsError("No se encuentra debugfs (paquete e2fsprogs).")
    spec = _spec(source)
    prefix = source.subpath
    meta = RootfsMetadata(source=SOURCE_DEBUGFS, image=f"{source.image} (offset {source.offset:#x})")

    pending = [(_EXT_ROOT_INODE, "/")]
    visited = {_EXT_ROOT_INODE}
    symlinks: list[tuple[int, str]] = []
    unparsed = 0
    listed_any = False
    last_stderr = ""
    depth = 0
    while pending:
        if depth > MAX_DEPTH:
            meta.warnings.append(f"Se alcanzó la profundidad máxima ({MAX_DEPTH}); el recorrido está incompleto.")
            break
        next_pending: list[tuple[int, str]] = []
        for i in range(0, len(pending), _BATCH):
            batch = pending[i : i + _BATCH]
            commands = [f"ls -p <{ino}>" for ino, _ in batch]
            out, last_stderr = _run_debugfs(exe, spec, commands, timeout)
            sections = parse_sections(out, commands)
            for (ino, dir_path), cmd in zip(batch, commands):
                if cmd not in sections:
                    meta.warnings.append(f"debugfs no listó el directorio {dir_path}")
                    continue
                entries, bad = parse_ls(sections[cmd])
                unparsed += bad
                listed_any = listed_any or bool(entries)
                for child, mode, uid, gid, name in entries:
                    full = dir_path.rstrip("/") + "/" + name
                    kind = kind_of(mode)
                    if _under(full, prefix):
                        rel = full if prefix == "/" else full[len(prefix):]
                        meta.entries[rel] = FileMeta(rel, kind, stat.S_IMODE(mode), uid, gid)
                        if kind == "symlink":
                            symlinks.append((child, rel))
                        if len(meta.entries) > MAX_ENTRIES:
                            raise DebugfsError(f"Más de {MAX_ENTRIES} entradas; se aborta por seguridad.")
                    if kind == "dir" and child not in visited and _relevant_dir(full, prefix):
                        visited.add(child)
                        next_pending.append((child, full))
        pending = next_pending
        depth += 1

    if not listed_any:
        raise DebugfsError(f"debugfs no pudo leer {spec}: {last_stderr.strip()[-300:]}")
    if unparsed:
        meta.warnings.append(f"{unparsed} líneas de debugfs no se pudieron interpretar (¿nombres con saltos de línea?).")
    _fill_link_targets(meta, exe, spec, symlinks, timeout)
    return meta


def _fill_link_targets(meta: RootfsMetadata, exe: str, spec: str, symlinks: list[tuple[int, str]], timeout: int) -> None:
    """Destino de cada enlace: los cortos salen en `stat`, los largos con `cat`."""
    targets: dict[str, str] = {}
    for i in range(0, len(symlinks), _BATCH):
        batch = symlinks[i : i + _BATCH]
        commands = [f"stat <{ino}>" for ino, _ in batch]
        out, _ = _run_debugfs(exe, spec, commands, timeout)
        sections = parse_sections(out, commands)
        for (_, rel), cmd in zip(batch, commands):
            for line in sections.get(cmd, []):
                m = _FAST_LINK_RE.match(line)
                if m:
                    targets[rel] = m.group(1)
                    break

    slow = [(ino, rel) for ino, rel in symlinks if rel not in targets]
    if len(slow) > MAX_SLOW_LINKS:
        meta.warnings.append(f"Hay {len(slow)} enlaces largos; solo se leen los {MAX_SLOW_LINKS} primeros.")
    for ino, rel in slow[:MAX_SLOW_LINKS]:
        data = _cat_inode(exe, spec, ino, timeout).split(b"\0", 1)[0]
        if data:
            targets[rel] = data.decode("utf-8", "replace")

    for rel, target in targets.items():
        meta.entries[rel] = replace(meta.entries[rel], link_target=target)
    missing = len(symlinks) - len(targets)
    if missing:
        meta.warnings.append(f"No se pudo leer el destino de {missing} enlaces simbólicos.")


# --------------------------------------------------------------------------
# Punto de entrada
# --------------------------------------------------------------------------

def collect_metadata(
    rootfs: str | Path,
    extraction_root: str | Path | None = None,
    trusted_images: Iterable[str | Path] = (),
    timeout: int = DEBUGFS_TIMEOUT,
    source: ExtSource | SquashfsSource | None = None,
) -> RootfsMetadata:
    """Metadatos del rootfs: de la imagen (debugfs o unsquashfs) si se puede, si no de lstat.

    `source` indica directamente la imagen (p. ej. una partición de un volcado
    de disco); si no se da, se busca en la estructura de salida de binwalk.
    """
    if source is None and extraction_root:
        source = (find_ext_source(rootfs, extraction_root, trusted_images)
                  or find_squashfs_source(rootfs, extraction_root, trusted_images))
    if source is None:
        return lstat_metadata(rootfs)
    tool = "unsquashfs" if isinstance(source, SquashfsSource) else "debugfs"
    try:
        if isinstance(source, SquashfsSource):
            return squashfs_metadata(source, timeout=timeout)
        return debugfs_metadata(source, timeout=timeout)
    except (DebugfsError, UnsquashfsError) as exc:
        meta = lstat_metadata(rootfs)
        meta.warnings.append(
            f"Este rootfs viene de {source.image} pero no se pudieron leer sus metadatos con "
            f"{tool}: {exc}. Los permisos y propietarios del disco no son fiables."
        )
        return meta
