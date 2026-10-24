from __future__ import annotations

import os
from pathlib import Path

import pytest


def make_rootfs(base: Path) -> Path:
    """Crea un rootfs Linux mínimo (estilo Buildroot) en `base`."""
    for d in ("bin", "sbin", "etc/init.d", "lib", "usr/bin", "dev", "proc", "tmp", "var"):
        (base / d).mkdir(parents=True, exist_ok=True)
    (base / "etc/passwd").write_text("root:x:0:0:root:/root:/bin/sh\n")
    (base / "etc/shadow").write_text("root::0:0:99999:7:::\n")
    (base / "etc/inittab").write_text("::sysinit:/etc/init.d/rcS\n")
    (base / "etc/init.d/rcS").write_text("#!/bin/sh\n")
    (base / "bin/busybox").write_bytes(b"\x7fELF fake busybox")
    return base


def try_symlink(target: str, link: Path, target_is_directory: bool = False) -> None:
    """Crea un enlace simbólico o salta el test si el SO no lo permite
    (Windows sin modo desarrollador)."""
    try:
        os.symlink(target, link, target_is_directory=target_is_directory)
    except (OSError, NotImplementedError) as exc:
        pytest.skip(f"No se pueden crear enlaces simbólicos aquí: {exc}")


@pytest.fixture
def rootfs(tmp_path: Path) -> Path:
    return make_rootfs(tmp_path / "rootfs")
