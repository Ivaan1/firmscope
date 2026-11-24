"""Utilidades comunes a los analizadores de M3.

Todo el acceso al rootfs pasa por `RootfsContext`, así que estas funciones
heredan sus garantías: no se sale del rootfs y solo se leen ficheros regulares.
"""

from __future__ import annotations

import posixpath
from typing import TYPE_CHECKING, Iterable, Iterator

if TYPE_CHECKING:
    from firmscope.analyzers import RootfsContext
    from firmscope.metadata import FileMeta

# Tamaño máximo de un fichero que tratamos como texto (scripts y configs).
MAX_TEXT_BYTES = 512 * 1024
# Bytes que se miran para decidir si un fichero es binario.
_BINARY_SNIFF = 8 * 1024
# Longitud máxima de la evidencia que se guarda en un hallazgo.
MAX_EVIDENCE = 200


def files(ctx: RootfsContext, under: Iterable[str] = ()) -> Iterator[FileMeta]:
    """Ficheros regulares del rootfs, opcionalmente solo bajo ciertos directorios."""
    prefixes = tuple(p.rstrip("/") + "/" for p in under)
    for entry in ctx.entries():
        if entry.kind != "file":
            continue
        if prefixes and not entry.path.startswith(prefixes):
            continue
        yield entry


def read_text(ctx: RootfsContext, path: str, max_bytes: int = MAX_TEXT_BYTES) -> str | None:
    """Contenido de un fichero de texto, o None si es binario, enorme o ilegible."""
    data = ctx.read(path, max_bytes=max_bytes + 1)
    if data is None or len(data) > max_bytes:
        return None
    if b"\x00" in data[:_BINARY_SNIFF]:
        return None
    return data.decode("utf-8", errors="replace")


def code_lines(text: str) -> Iterator[tuple[int, str]]:
    """(número de línea, línea) sin comentarios de shell ni líneas vacías."""
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if line and not line.startswith("#"):
            yield number, line


def clip(text: str, limit: int = MAX_EVIDENCE) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def mask(secret: str) -> str:
    """Oculta un secreto para el informe: deja ver los 2 primeros caracteres y la longitud."""
    if len(secret) <= 2:
        return "*" * len(secret)
    return f"{secret[:2]}{'*' * min(len(secret) - 2, 8)} ({len(secret)} caracteres)"


def basename(path: str) -> str:
    return posixpath.basename(path)
