#!/usr/bin/env python3
"""Sustituye un squashfs dentro de una imagen de firmware por otro (evaluación ciega).

Copia la imagen original y cambia los bytes [offset, offset + tamaño_original) por el
squashfs nuevo. Si el nuevo es más grande, lo que va detrás se desplaza: la imagen ya no
arrancaría en la consola, pero binwalk localiza las particiones por su firma, así que
sirve para analizarla. La imagen original no se modifica.

Uso:
    python3 scripts/reempaquetar_squashfs.py original.img nuevo.sqfs OFFSET TAMAÑO salida.img
Miyoo Mini Plus 0628 (rootfs): OFFSET=2338816 (0x23B000), TAMAÑO=1782002
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path


def reempaquetar(original: bytes, nuevo: bytes, offset: int, tamano: int) -> bytes:
    if original[offset:offset + 4] != b"hsqs":
        raise SystemExit(f"No hay un squashfs (hsqs) en el offset {offset}")
    if nuevo[:4] != b"hsqs":
        raise SystemExit("El fichero nuevo no es un squashfs")
    return original[:offset] + nuevo + original[offset + tamano:]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original", type=Path)
    ap.add_argument("nuevo", type=Path)
    ap.add_argument("offset", type=int)
    ap.add_argument("tamano", type=int)
    ap.add_argument("salida", type=Path)
    a = ap.parse_args()
    if a.salida.resolve() == a.original.resolve():
        raise SystemExit("La salida no puede ser la imagen original")
    datos = reempaquetar(a.original.read_bytes(), a.nuevo.read_bytes(), a.offset, a.tamano)
    a.salida.write_bytes(datos)
    print(f"{a.salida}: {len(datos)} bytes, SHA-256 {hashlib.sha256(datos).hexdigest()}")


if __name__ == "__main__":
    main()
