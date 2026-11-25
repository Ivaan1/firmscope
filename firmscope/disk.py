"""M2 · Imágenes de disco completas (volcados de microSD o eMMC).

binwalk v3 carga el fichero de entrada entero en memoria, así que con el
volcado de una microSD (16 GB o más) se queda sin RAM y, aun así, termina con
código 0. Para estas imágenes FirmScope no usa binwalk:

1. Lee la tabla de particiones (GPT o MBR) sin montar nada.
2. Identifica el sistema de ficheros de cada partición por su firma, porque
   los fabricantes suelen marcarlas todas como "Microsoft basic data".
3. Extrae solo las que pueden contener un Linux (ext2/3/4 y squashfs)
   leyendo directamente de la imagen con un desplazamiento: ext con
   `debugfs rdump` y squashfs con `unsquashfs -o`. Ninguna copia la
   partición ni la carga en memoria.

Las particiones FAT/exFAT (arranque, juegos) se omiten y quedan anotadas
en el informe.
"""

from __future__ import annotations

import os
import posixpath
import re
import shutil
import struct
import subprocess
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable

from firmscope.metadata import find_debugfs

SECTOR = 512
_GPT_SIGNATURE = b"EFI PART"
_MAX_GPT_ENTRIES = 1024
_SNIFF_BYTES = 64 * 1024

FS_EXT = "ext2/3/4"
FS_SQUASHFS = "squashfs"
LINUX_FS = (FS_EXT, FS_SQUASHFS)


class DiskError(RuntimeError):
    pass


@dataclass
class Partition:
    index: int
    start: int  # en bytes desde el inicio de la imagen
    size: int  # en bytes
    table: str  # "gpt" o "mbr"
    type_id: str  # GUID (GPT) o byte de tipo en hex (MBR)
    name: str = ""
    fs: str = "desconocido"
    action: str = ""  # qué se hizo con ella, para el informe
    extracted_to: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class DiskExtraction:
    partitions: list[Partition]
    commands: list[list[str]] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


# --------------------------------------------------------------------------
# Tabla de particiones
# --------------------------------------------------------------------------

def _read_at(fh, offset: int, size: int) -> bytes:
    fh.seek(offset)
    return fh.read(size)


def _gpt(fh, file_size: int) -> list[Partition] | None:
    # La cabecera GPT está en el LBA 1; se prueban sectores de 512 y de 4096 bytes.
    for sector in (512, 4096):
        header = _read_at(fh, sector, 92)
        if len(header) < 92 or header[:8] != _GPT_SIGNATURE:
            continue
        entries_lba, count, entry_size = struct.unpack_from("<QII", header, 72)
        if not (0 < count <= _MAX_GPT_ENTRIES and 128 <= entry_size <= 4096):
            raise DiskError(f"Cabecera GPT con valores fuera de rango ({count} entradas de {entry_size} bytes)")
        table = _read_at(fh, entries_lba * sector, count * entry_size)
        parts = []
        for i in range(len(table) // entry_size):
            raw = table[i * entry_size:(i + 1) * entry_size]
            type_guid = raw[:16]
            if type_guid == b"\x00" * 16:
                continue
            first, last = struct.unpack_from("<QQ", raw, 32)
            start, end = first * sector, (last + 1) * sector
            if not (0 < start < end <= file_size):
                continue  # entrada corrupta o partición truncada en el volcado
            name = raw[56:128].decode("utf-16-le", errors="replace").split("\x00", 1)[0]
            parts.append(Partition(i + 1, start, end - start, "gpt",
                                   str(uuid.UUID(bytes_le=bytes(type_guid))), name))
        return parts
    return None


def _mbr(fh, file_size: int) -> list[Partition] | None:
    sector0 = _read_at(fh, 0, SECTOR)
    if len(sector0) < SECTOR or sector0[510:512] != b"\x55\xaa":
        return None
    parts = []
    for i in range(4):
        entry = sector0[446 + 16 * i: 446 + 16 * (i + 1)]
        ptype = entry[4]
        lba, sectors = struct.unpack_from("<II", entry, 8)
        if ptype == 0 or sectors == 0:
            continue
        if ptype == 0xEE:
            return None  # MBR de protección: es una GPT que no se pudo leer
        start, size = lba * SECTOR, sectors * SECTOR
        if 0 < start and start + size <= file_size:
            parts.append(Partition(i + 1, start, size, "mbr", f"0x{ptype:02x}"))
    # Un sector de arranque de FAT también acaba en 55AA: sin particiones válidas no es un MBR.
    return parts or None


def sniff_fs(fh, start: int) -> str:
    """Sistema de ficheros de la partición que empieza en `start`, por su firma."""
    head = _read_at(fh, start, _SNIFF_BYTES)
    if head[1080:1082] == b"\x53\xef":
        return FS_EXT
    if head[:4] in (b"hsqs", b"sqsh"):
        return FS_SQUASHFS
    if head[3:11] == b"EXFAT   ":
        return "exfat"
    if head[3:11] == b"NTFS    ":
        return "ntfs"
    if head[0x36:0x39] == b"FAT" or head[0x52:0x57] == b"FAT32":
        return "vfat"
    if head[:8] == b"ANDROID!":
        return "android-boot"
    if head[:4] == b"UBI#":
        return "ubi"
    if not head.strip(b"\x00"):
        return "vacía"
    return "desconocido"


def read_partitions(image: str | Path) -> list[Partition]:
    """Particiones de una imagen de disco. Lista vacía si no tiene tabla de particiones."""
    image = Path(image)
    size = image.stat().st_size
    with image.open("rb") as fh:
        parts = _gpt(fh, size)
        if parts is None:
            parts = _mbr(fh, size) or []
        for part in parts:
            part.fs = sniff_fs(fh, part.start)
    return parts


# --------------------------------------------------------------------------
# Extracción
# --------------------------------------------------------------------------

def find_unsquashfs() -> str | None:
    return os.environ.get("FIRMSCOPE_UNSQUASHFS") or shutil.which("unsquashfs")


def _run(command: list[str], cwd: Path, timeout: int) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(
            command, cwd=cwd, capture_output=True, text=True, errors="replace",
            timeout=timeout, check=False, stdin=subprocess.DEVNULL,
            env=dict(os.environ, DEBUGFS_PAGER="__none__", PAGER="__none__"),
        )
    except subprocess.TimeoutExpired as exc:
        raise DiskError(f"{Path(command[0]).name} superó el tiempo límite de {timeout} s") from exc
    except OSError as exc:
        raise DiskError(f"No se pudo ejecutar {command[0]}: {exc}") from exc


def _dir_name(part: Partition) -> str:
    label = "".join(c if c.isalnum() or c in "-_" else "_" for c in part.name)[:32]
    return f"p{part.index}" + (f"-{label}" if label else "")


# Por debajo de este espacio libre se avisa: con el disco lleno debugfs se arrastra o falla.
MIN_FREE_BYTES = 2 * 1024**3


def extract_partitions(
    image: str | Path,
    dest: str | Path,
    timeout: int,
    progress: Callable[[Partition], None] | None = None,
) -> DiskExtraction:
    """Extrae las particiones Linux de una imagen de disco en `dest/<pN>/`.

    Si una partición falla (p. ej. supera el tiempo límite) se anota en el informe
    y se sigue con las demás: un fallo en una partición de datos no debe impedir
    analizar el rootfs. `progress` se llama antes de extraer cada partición.
    """
    image, dest = Path(image).resolve(), Path(dest)
    if "?" in str(image):
        raise DiskError(f"La ruta de la imagen contiene '?', debugfs no la admite: {image}")
    partitions = read_partitions(image)
    result = DiskExtraction(partitions=partitions)
    if not partitions:
        raise DiskError("La imagen no tiene una tabla de particiones legible")

    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        raise DiskError(f"El directorio de extracción no está vacío: {dest}")

    debugfs, unsquashfs = find_debugfs(), find_unsquashfs()
    for part in partitions:
        if part.fs not in LINUX_FS:
            part.action = f"omitida ({part.fs}: no es un sistema de ficheros Linux)"
            continue
        free = shutil.disk_usage(dest).free
        if free < MIN_FREE_BYTES:
            result.warnings.append(
                f"Queda poco espacio en disco ({free / 1024**3:.1f} GiB libres) al extraer la partición "
                f"{part.index}: la extracción puede fallar o ir muy lenta. Borra análisis antiguos."
            )
        out = dest / _dir_name(part)
        out.mkdir()
        if part.fs == FS_EXT:
            if not debugfs:
                part.action = "omitida: falta debugfs (paquete e2fsprogs)"
                result.warnings.append(f"Partición {part.index} (ext) sin extraer: falta debugfs")
                continue
            # Se ejecuta en el directorio de salida para que ninguna ruta entre en la orden.
            # -c: solo lectura de catástrofe (no lee los mapas de bits; más rápido y no escribe nada).
            command = [debugfs, "-c", "-R", "rdump / .", f"{image}?offset={part.start}"]
        else:
            if not unsquashfs:
                part.action = "omitida: falta unsquashfs (paquete squashfs-tools)"
                result.warnings.append(f"Partición {part.index} (squashfs) sin extraer: falta unsquashfs")
                continue
            out.rmdir()  # unsquashfs crea el directorio de destino
            command = [unsquashfs, "-no-progress", "-no-xattrs", "-o", str(part.start), "-d", str(out), str(image)]
        result.commands.append(command)
        if progress:
            progress(part)
        try:
            proc = _run(command, cwd=out if part.fs == FS_EXT else dest, timeout=timeout)
        except DiskError as exc:
            part.action = f"error: {exc}"
            result.warnings.append(f"Partición {part.index} ({part.fs}) sin extraer del todo: {exc}")
            continue
        if out.exists() and any(out.iterdir()):
            part.action = "extraída"
            part.extracted_to = str(out)
        else:
            part.action = f"error al extraer (código {proc.returncode})"
            result.warnings.append(
                f"Partición {part.index} ({part.fs}) no se pudo extraer: {proc.stderr.strip()[-300:]}"
            )
    return result


# --------------------------------------------------------------------------
# Puntos de montaje de las particiones auxiliares
# --------------------------------------------------------------------------

_SPEC_PART_RE = re.compile(r"^/dev/(?:mmcblk\d+p|sd[a-z]|nvme\d+n\d+p|vd[a-z])(\d+)$")
_SPEC_NAME_RE = re.compile(r"^/dev/(?:block/by-name|disk/by-partlabel|disk/by-label)/([\w.-]+)$")
_MOUNT_OPTS_WITH_ARG = {"-t", "-o", "-L", "-U", "--types", "--options"}


def _partition_index(spec: str, by_name: dict[str, int]) -> int | None:
    m = _SPEC_PART_RE.match(spec)
    if m:
        return int(m.group(1))
    m = _SPEC_NAME_RE.match(spec)
    if m:
        return by_name.get(m.group(1))
    key, sep, value = spec.partition("=")
    if sep and key in ("PARTLABEL", "LABEL"):
        return by_name.get(value.strip("\"'"))
    return None


_ASSIGN_RE = re.compile(r"^\s*(?:export\s+|local\s+|readonly\s+)?([A-Za-z_]\w*)=([\"']?)([^\"'\s;]*)\2\s*(?:[;#]|$)")
_VAR_RE = re.compile(r"\$\{?([A-Za-z_]\w*)\}?")


def _mount_commands(script: str):
    """(dispositivo, destino) de cada `mount DISPOSITIVO DESTINO` de un script de shell.

    Sustituye las variables asignadas con un valor fijo en el mismo script
    (VENDOR_DEV="/dev/mmcblk0p6" ... mount $VENDOR_DEV /mnt/vendor). No ejecuta nada.
    """
    variables = {}
    for raw in script.splitlines():
        m = _ASSIGN_RE.match(raw)
        if m and "$" not in m.group(3) and "`" not in m.group(3):
            variables.setdefault(m.group(1), m.group(3))
    for raw in script.splitlines():
        line = raw.split("#", 1)[0]
        line = _VAR_RE.sub(lambda m: variables.get(m.group(1), m.group(0)), line)
        for part in re.split(r"[;&|]+", line):
            words = part.split()
            command = next((i for i, w in enumerate(words) if posixpath.basename(w) == "mount"), None)
            if command is None:
                continue
            args, skip = [], False
            for w in words[command + 1:]:
                if skip:
                    skip = False
                elif w in _MOUNT_OPTS_WITH_ARG:
                    skip = True
                elif not w.startswith("-"):
                    args.append(w.strip("\"'"))
            if len(args) >= 2:
                yield args[0], args[1]


def mount_points(fstab: str, partitions: list[dict], scripts: list[str] = ()) -> dict[int, str]:
    """Punto de montaje de cada partición (índice -> ruta).

    Fuentes, por orden: /etc/fstab del rootfs y los `mount` de sus scripts de
    arranque (hay firmwares, como el de la RG35XX Plus, con el fstab vacío que
    montan desde un script). Reconoce /dev/mmcblk0pN y similares por número de
    partición, y PARTLABEL=, LABEL= y /dev/disk/by-partlabel/ por nombre.
    """
    by_name = {p["name"]: p["index"] for p in partitions if p.get("name")}
    pairs = []
    for raw in fstab.splitlines():
        line = raw.split("#", 1)[0].split()
        if len(line) >= 2:
            pairs.append((line[0], line[1]))
    for script in scripts:
        pairs.extend(_mount_commands(script))

    result: dict[int, str] = {}
    for spec, mount in pairs:
        if not mount.startswith("/") or mount == "/" or "$" in mount:
            continue
        index = _partition_index(spec, by_name)
        if index is not None and index not in result:
            result[index] = posixpath.normpath(mount)
    return result
