"""M2 · Extracción.

Llama a binwalk v3 por CLI para desempaquetar la imagen y localiza el/los
rootfs Linux resultantes.

El firmware es una entrada NO confiable:
- binwalk se invoca con una lista de argumentos (sin shell) y con timeout;
- nunca se ejecuta nada del firmware;
- los recorridos no siguen enlaces simbólicos, y la resolución de rutas
  dentro del rootfs interpreta los enlaces como lo haría un chroot, de modo
  que ninguna ruta puede salir de la raíz del rootfs;
- solo se leen ficheros regulares (un FIFO o un nodo de dispositivo
  extraído podría bloquear o tener efectos laterales).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import stat
import subprocess
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Iterator, Mapping

from firmscope.disk import FS_EXT, FS_SQUASHFS, DiskError, extract_partitions, read_partitions

DEFAULT_TIMEOUT = 900
MAX_SYMLINK_HOPS = 40

# Directorios típicos de la raíz de un sistema Linux.
_ROOTFS_MARKERS = ("bin", "sbin", "lib", "usr", "dev", "proc", "sys", "var", "tmp", "root", "mnt")
_ROOTFS_EVIDENCE = ("etc/passwd", "etc/inittab", "etc/init.d", "bin/busybox", "bin/sh", "sbin/init")
_MIN_MARKERS = 3


class BinwalkError(RuntimeError):
    pass


@dataclass
class ExtractionResult:
    image: str
    dest: str
    command: list[str]
    returncode: int
    binwalk_version: str
    log_path: str | None = None
    stderr_tail: str = ""
    # binwalk sale con 0 aunque falte un extractor externo; lo detectamos aparte.
    missing_tools: list[str] = field(default_factory=list)
    failed_extractions: list[str] = field(default_factory=list)
    rootfs: list[str] = field(default_factory=list)
    # "binwalk" o "particiones" (imagen de disco, ver firmscope.disk)
    method: str = "binwalk"
    partitions: list[dict] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    # rootfs -> imagen ext de la que sale (image, offset, subpath), para leer metadatos con debugfs
    ext_sources: dict[str, dict] = field(default_factory=dict)
    # Particiones Linux extraídas que no son un rootfs completo (p. ej. appfs, datos):
    # [{"path", "index", "name"}]; se analizan montadas donde diga el fstab del rootfs.
    auxiliary: list[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        return dict(self.__dict__)


# --------------------------------------------------------------------------
# binwalk
# --------------------------------------------------------------------------

def find_binwalk() -> str:
    """Ruta a binwalk: variable FIRMSCOPE_BINWALK o el PATH."""
    exe = os.environ.get("FIRMSCOPE_BINWALK") or shutil.which("binwalk")
    if not exe:
        raise BinwalkError(
            "No se encuentra binwalk. Instala binwalk v3 (ver README) "
            "o indica su ruta en FIRMSCOPE_BINWALK."
        )
    return exe


def binwalk_version(exe: str) -> str:
    """Devuelve la versión de binwalk y exige que sea la 3.x."""
    try:
        proc = subprocess.run(
            [exe, "--version"], capture_output=True, text=True, timeout=30, check=False
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise BinwalkError(f"No se pudo ejecutar binwalk ({exe}): {exc}") from exc
    match = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", proc.stdout + proc.stderr)
    if not match or int(match.group(1)) < 3:
        raise BinwalkError(
            "Se necesita binwalk v3 (la v2 en Python tiene otra CLI). "
            f"Salida de '--version': {(proc.stdout or proc.stderr).strip()[:200]!r}"
        )
    return match.group(0)


def run_binwalk(image: Path, dest: Path, timeout: int = DEFAULT_TIMEOUT,
                log_path: Path | None = None) -> ExtractionResult:
    """Extrae `image` de forma recursiva en `dest` con binwalk v3."""
    exe = find_binwalk()
    version = binwalk_version(exe)

    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        raise BinwalkError(f"El directorio de extracción no está vacío: {dest}")

    log_path = Path(log_path) if log_path else dest.parent / "binwalk.json"
    # -M: recursivo (imagen de disco -> particiones -> sistemas de ficheros)
    # -e: extraer, -C: directorio de salida, -l: log JSON para trazabilidad
    command = [exe, "-M", "-e", "-q", "-C", str(dest), "-l", str(log_path), str(image)]
    try:
        proc = subprocess.run(
            command,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=timeout,
            check=False,
            cwd=dest,
            stdin=subprocess.DEVNULL,
        )
    except subprocess.TimeoutExpired as exc:
        raise BinwalkError(f"binwalk superó el tiempo límite de {timeout} s") from exc
    except OSError as exc:
        raise BinwalkError(f"No se pudo ejecutar binwalk: {exc}") from exc

    errors = binwalk_errors(proc.stderr)
    if any("out of memory" in e.lower() for e in errors):
        raise BinwalkError(
            "binwalk se quedó sin memoria: carga la imagen entera en RAM. Si es el volcado de un "
            "disco, comprueba que tiene una tabla de particiones legible; si no, extrae antes la "
            f"partición del sistema. Error: {errors[0][:300]}"
        )

    if proc.returncode != 0 and not any(dest.iterdir()):
        raise BinwalkError(
            f"binwalk terminó con código {proc.returncode} sin extraer nada: "
            f"{proc.stderr.strip()[-500:]}"
        )

    return ExtractionResult(
        image=str(image),
        dest=str(dest),
        command=command,
        returncode=proc.returncode,
        binwalk_version=version,
        log_path=str(log_path) if log_path.exists() else None,
        stderr_tail=proc.stderr.strip()[-2000:],
        missing_tools=missing_tools(proc.stderr),
        failed_extractions=failed_extractions(log_path),
        warnings=errors,
    )


_ERROR_RE = re.compile(r"^\[[^\]]*\bERROR\b[^\]]*\]\s*(.+)$", re.MULTILINE)


def binwalk_errors(stderr: str) -> list[str]:
    """Errores que binwalk escribe en su log aunque termine con código 0."""
    return [m.strip() for m in _ERROR_RE.findall(stderr)]


_MISSING_TOOL_RE = re.compile(r"Failed to execute command (\S+?)\[.*?No such file or directory")


def missing_tools(stderr: str) -> list[str]:
    """Extractores externos que binwalk intentó lanzar y no encontró."""
    return sorted(set(_MISSING_TOOL_RE.findall(stderr)))


def failed_extractions(log_path: Path) -> list[str]:
    """Firmas que binwalk reconoció pero no pudo extraer, según su log JSON.

    Con -M binwalk escribe un documento JSON por cada fichero analizado, uno
    detrás de otro, así que el log no es un único JSON válido.
    """
    try:
        text = log_path.read_text(encoding="utf-8")
    except OSError:
        return []
    decoder = json.JSONDecoder()
    entries: list = []
    pos = 0
    while pos < len(text):
        while pos < len(text) and text[pos].isspace():
            pos += 1
        if pos >= len(text):
            break
        try:
            doc, pos = decoder.raw_decode(text, pos)
        except ValueError:
            break
        entries.extend(doc if isinstance(doc, list) else [doc])

    failed = []
    for entry in entries:
        analysis = entry.get("Analysis", {}) if isinstance(entry, dict) else {}
        names = {s.get("id"): s.get("name", "?") for s in analysis.get("file_map", [])}
        for sig_id, ext in analysis.get("extractions", {}).items():
            if not ext.get("success"):
                failed.append(f"{names.get(sig_id, '?')} en {analysis.get('file_path', '?')}")
    return failed


def extract_disk(image: Path, dest: Path, timeout: int = DEFAULT_TIMEOUT, progress=None) -> ExtractionResult:
    """Imagen de disco: extrae solo las particiones Linux, sin binwalk (ver firmscope.disk)."""
    try:
        disk = extract_partitions(image, dest, timeout=timeout, progress=progress)
    except DiskError as exc:
        raise BinwalkError(str(exc)) from exc
    result = ExtractionResult(
        image=str(image),
        dest=str(dest),
        command=[" ".join(c) for c in disk.commands],
        returncode=0,
        binwalk_version="no usado (imagen de disco)",
        method="particiones",
        partitions=[p.to_dict() for p in disk.partitions],
        warnings=disk.warnings,
    )
    found = locate_rootfs(dest)
    result.rootfs = [str(p) for p in found]
    for part in disk.partitions:
        if not part.extracted_to:
            continue
        base = Path(part.extracted_to)
        if any(r == base or base in r.parents or r in base.parents for r in found):
            continue
        result.auxiliary.append({"path": str(base), "index": part.index, "name": part.name})
        if part.fs in (FS_EXT, FS_SQUASHFS):
            result.ext_sources[str(base)] = {"image": str(Path(image).resolve()), "offset": part.start,
                                             "subpath": "/", "fs": "squashfs" if part.fs == FS_SQUASHFS else "ext"}
    for rootfs in found:
        for part in disk.partitions:
            if part.fs not in (FS_EXT, FS_SQUASHFS) or not part.extracted_to:
                continue
            base = Path(part.extracted_to)
            if rootfs == base or base in rootfs.parents:
                rel = rootfs.relative_to(base).as_posix()
                result.ext_sources[str(rootfs)] = {
                    "image": str(Path(image).resolve()),
                    "offset": part.start,
                    "subpath": "/" if rel == "." else "/" + rel,
                    "fs": "squashfs" if part.fs == FS_SQUASHFS else "ext",
                }
    return result


def extract(image: str | Path, dest: str | Path, timeout: int = DEFAULT_TIMEOUT, progress=None,
            log_path: str | Path | None = None) -> ExtractionResult:
    """Extrae la imagen y localiza los rootfs. Punto de entrada de M2.

    Si la imagen tiene tabla de particiones (volcado de una microSD) se extraen
    las particiones Linux directamente; si no, se usa binwalk.
    """
    image, dest = Path(image), Path(dest)
    try:
        has_partitions = bool(read_partitions(image))
    except (DiskError, OSError):
        has_partitions = False
    if has_partitions:
        return extract_disk(image, dest, timeout=timeout, progress=progress)
    result = run_binwalk(image, dest, timeout=timeout, log_path=log_path)
    result.rootfs = [str(p) for p in locate_rootfs(dest)]
    return result


# --------------------------------------------------------------------------
# Localización de rootfs
# --------------------------------------------------------------------------

def _lexists(path: Path) -> bool:
    try:
        path.lstat()
        return True
    except OSError:
        return False


def _is_real_dir(path: Path) -> bool:
    """Directorio de verdad, no un enlace simbólico a un directorio."""
    try:
        return stat.S_ISDIR(path.lstat().st_mode)
    except OSError:
        return False


def rootfs_score(path: Path) -> int:
    """Puntuación heurística de "parece la raíz de un Linux". 0 = no lo es.

    Requiere etc/ como directorio real y algún fichero característico, y
    además una de dos: al menos _MIN_MARKERS directorios típicos de la raíz
    (pueden ser enlaces, p. ej. bin -> usr/bin), o dos ficheros
    característicos junto a bin/, sbin/ o usr/. Lo segundo cubre extractores
    como tsk_recover (ext4), que no crean los directorios vacíos (dev, proc,
    tmp...). No sigue enlaces para decidir.
    """
    if not _is_real_dir(path / "etc"):
        return 0
    markers = sum(_lexists(path / m) for m in _ROOTFS_MARKERS)
    evidence = sum(_lexists(path / e) for e in _ROOTFS_EVIDENCE)
    has_bin = any(_lexists(path / d) for d in ("bin", "sbin", "usr"))
    if evidence == 0 or not (markers >= _MIN_MARKERS or (evidence >= 2 and has_bin)):
        return 0
    return markers + 2 * evidence


def locate_rootfs(root: str | Path) -> list[Path]:
    """Busca rootfs Linux bajo `root` sin seguir enlaces simbólicos.

    Cuando un directorio parece un rootfs no se desciende dentro de él, para
    no confundir subdirectorios (p. ej. /usr) con otro rootfs. Devuelve los
    candidatos ordenados de mayor a menor puntuación.
    """
    root = Path(root)
    found: list[tuple[int, Path]] = []
    for dirpath, dirnames, _ in os.walk(root, followlinks=False):
        current = Path(dirpath)
        score = rootfs_score(current)
        if score:
            found.append((score, current))
            dirnames.clear()
            continue
        # os.walk ya no sigue enlaces, pero lo dejamos explícito.
        dirnames[:] = sorted(d for d in dirnames if _is_real_dir(current / d))
    found.sort(key=lambda item: (-item[0], str(item[1])))
    return [p for _, p in found]


# --------------------------------------------------------------------------
# Acceso seguro al contenido del rootfs (para los analizadores)
# --------------------------------------------------------------------------

def resolve_in_rootfs(
    rootfs: str | Path, path: str | PurePosixPath, links: Mapping[str, str] | None = None
) -> Path | None:
    """Resuelve `path` dentro del rootfs con semántica de chroot.

    Los enlaces absolutos se interpretan relativos a la raíz del rootfs y
    los ".." no pueden subir por encima de ella. Devuelve la ruta real en el
    sistema del analista, o None si no existe o hay un bucle de enlaces.

    `links` (ruta del rootfs -> destino) añade enlaces que no están en disco,
    p. ej. los que tsk_recover convirtió en ficheros normales y que se
    recuperan con debugfs (ver firmscope.metadata).
    """
    root = Path(rootfs)
    pending = list(PurePosixPath("/", str(path).replace("\\", "/")).parts[1:])
    resolved: list[str] = []
    hops = 0
    while pending:
        part = pending.pop(0)
        if part in ("", "."):
            continue
        if part == "..":
            if resolved:
                resolved.pop()
            continue
        candidate = root.joinpath(*resolved, part)
        target = links.get("/" + "/".join([*resolved, part])) if links else None
        if target is None:
            try:
                st = candidate.lstat()
            except OSError:
                return None
            if stat.S_ISLNK(st.st_mode):
                target = os.readlink(candidate)
        if target is not None:
            hops += 1
            if hops > MAX_SYMLINK_HOPS:
                return None
            target_parts = list(PurePosixPath(target.replace("\\", "/")).parts)
            if target_parts and target_parts[0] == "/":
                resolved = []
                target_parts = target_parts[1:]
            pending = target_parts + pending
            continue
        resolved.append(part)

    final = root.joinpath(*resolved)
    # Defensa en profundidad: la ruta real debe seguir dentro del rootfs.
    try:
        real_root = root.resolve(strict=True)
        final.resolve(strict=True).relative_to(real_root)
    except (OSError, ValueError):
        return None
    return final


def walk_rootfs(rootfs: str | Path) -> Iterator[tuple[str, Path]]:
    """Recorre el rootfs sin seguir enlaces.

    Produce (ruta_en_rootfs, ruta_local) para cada entrada que no sea un
    directorio real: ficheros, enlaces simbólicos, dispositivos, etc. La
    ruta en rootfs es POSIX y absoluta (p. ej. "/etc/passwd").
    """
    root = Path(rootfs)
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        current = Path(dirpath)
        names = list(filenames)
        # Los enlaces a directorios aparecen en dirnames: se listan, no se recorren.
        real_dirs = []
        for d in dirnames:
            (real_dirs if _is_real_dir(current / d) else names).append(d)
        dirnames[:] = sorted(real_dirs)
        for name in sorted(names):
            local = current / name
            rel = local.relative_to(root).as_posix()
            yield "/" + rel, local


def read_file_safe(
    rootfs: str | Path,
    path: str,
    max_bytes: int = 16 * 1024 * 1024,
    links: Mapping[str, str] | None = None,
) -> bytes | None:
    """Lee un fichero regular del rootfs, resolviendo enlaces con semántica de chroot.

    Devuelve None si no existe, no es un fichero regular o sale del rootfs.
    """
    local = resolve_in_rootfs(rootfs, path, links)
    if local is None:
        return None
    try:
        if not stat.S_ISREG(local.lstat().st_mode):
            return None
        with local.open("rb") as fh:
            return fh.read(max_bytes)
    except OSError:
        return None
