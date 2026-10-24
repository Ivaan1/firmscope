"""M1 · Ingesta.

Acepta una imagen de firmware o un directorio con el rootfs ya extraído.
Para imágenes identifica el tipo por firmas (magic bytes) y calcula MD5 y
SHA-256. No ejecuta ni interpreta nada del contenido.
"""

from __future__ import annotations

import hashlib
import stat
from dataclasses import asdict, dataclass
from pathlib import Path

KIND_IMAGE = "image"
KIND_ROOTFS_DIR = "rootfs_dir"

_HEADER_SIZE = 64 * 1024
_CHUNK = 1024 * 1024

# (desplazamiento, firma, descripción). Se evalúan en orden: las firmas
# más específicas primero y las débiles (MBR, jffs2) al final.
_SIGNATURES: list[tuple[int, bytes, str]] = [
    (0, b"hsqs", "squashfs (little endian)"),
    (0, b"sqsh", "squashfs (big endian)"),
    (0, b"UBI#", "UBI"),
    (0, b"\x45\x3d\xcd\x28", "cramfs"),
    (0, b"\x27\x05\x19\x56", "U-Boot uImage"),
    (0, b"ANDROID!", "Android boot image"),
    (0, b"\xd0\x0d\xfe\xed", "Device Tree Blob"),
    (0, b"\x7fELF", "ELF"),
    (0, b"PK\x03\x04", "zip"),
    (0, b"7z\xbc\xaf\x27\x1c", "7z"),
    (0, b"\xfd7zXZ\x00", "xz"),
    (0, b"\x28\xb5\x2f\xfd", "zstd"),
    (0, b"\x1f\x8b", "gzip"),
    (0, b"BZh", "bzip2"),
    (257, b"ustar", "tar"),
    (1080, b"\x53\xef", "ext2/3/4"),
    (512, b"EFI PART", "imagen de disco (GPT)"),
    (54, b"FAT", "sistema de ficheros FAT"),
    (82, b"FAT32", "sistema de ficheros FAT32"),
    (510, b"\x55\xaa", "imagen de disco (MBR)"),
    (0, b"\x85\x19", "jffs2 (little endian)"),
    (0, b"\x19\x85", "jffs2 (big endian)"),
]


@dataclass(frozen=True)
class IngestResult:
    path: str
    kind: str
    file_type: str
    size: int | None = None
    md5: str | None = None
    sha256: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)


class IngestError(ValueError):
    pass


def detect_type(header: bytes) -> str:
    for offset, magic, name in _SIGNATURES:
        if header[offset : offset + len(magic)] == magic:
            return name
    return "desconocido"


def hash_file(path: Path) -> tuple[str, str]:
    md5 = hashlib.md5(usedforsecurity=False)
    sha256 = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(_CHUNK):
            md5.update(chunk)
            sha256.update(chunk)
    return md5.hexdigest(), sha256.hexdigest()


def ingest(path: str | Path) -> IngestResult:
    """Identifica la entrada y devuelve sus metadatos."""
    p = Path(path)
    try:
        st = p.stat()
    except FileNotFoundError:
        raise IngestError(f"No existe la entrada: {p}") from None

    if stat.S_ISDIR(st.st_mode):
        return IngestResult(path=str(p.resolve()), kind=KIND_ROOTFS_DIR, file_type="directorio")

    # Solo ficheros regulares: abrir un FIFO o un dispositivo podría bloquear.
    if not stat.S_ISREG(st.st_mode):
        raise IngestError(f"La entrada no es un fichero regular ni un directorio: {p}")
    if st.st_size == 0:
        raise IngestError(f"La imagen está vacía: {p}")

    with p.open("rb") as fh:
        header = fh.read(_HEADER_SIZE)
    md5, sha256 = hash_file(p)
    return IngestResult(
        path=str(p.resolve()),
        kind=KIND_IMAGE,
        file_type=detect_type(header),
        size=st.st_size,
        md5=md5,
        sha256=sha256,
    )
