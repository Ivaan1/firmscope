"""Tests de M2 con imágenes de disco (volcados de microSD con tabla de particiones)."""

from __future__ import annotations

import json
import shutil
import struct
import subprocess
import uuid
from pathlib import Path

import pytest
from typer.testing import CliRunner

from conftest import make_rootfs
from firmscope import disk
from firmscope import extract as ex
from firmscope.cli import app

MS_BASIC_DATA = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B72699C7")
MiB = 1024 * 1024


def make_gpt(path: Path, partitions: list[tuple[bytes, str]], sector: int = 512) -> list[int]:
    """Crea una imagen GPT con las particiones dadas (contenido, nombre).

    Todas con el tipo "Microsoft basic data", como en la RG35XX. Devuelve el
    desplazamiento en bytes de cada partición.
    """
    entries, offsets, data = b"", [], []
    lba = 2048 * 512 // sector  # primera partición a 1 MiB
    for content, name in partitions:
        sectors = max(1, -(-len(content) // sector))
        entry = MS_BASIC_DATA.bytes_le + uuid.uuid4().bytes_le
        entry += struct.pack("<QQQ", lba, lba + sectors - 1, 0)
        entry += name.encode("utf-16-le").ljust(72, b"\x00")
        entries += entry
        offsets.append(lba * sector)
        data.append((lba * sector, content))
        lba += sectors + (MiB // sector)  # hueco de 1 MiB entre particiones
    header = b"EFI PART" + struct.pack("<II", 0x10000, 92) + b"\x00" * 8
    header += struct.pack("<QQQQ", 1, lba + 33, 34, lba) + uuid.uuid4().bytes_le
    header += struct.pack("<QIII", 2, 128, 128, 0)
    mbr = bytearray(sector)
    mbr[446 + 4] = 0xEE
    mbr[446 + 8:446 + 16] = struct.pack("<II", 1, 0xFFFFFFFF)
    mbr[510:512] = b"\x55\xaa"
    with path.open("wb") as fh:
        fh.write(bytes(mbr))
        fh.write(header.ljust(sector, b"\x00"))
        fh.write(entries.ljust(128 * 128, b"\x00"))
        for offset, content in data:
            fh.seek(offset)
            fh.write(content)
        fh.truncate((lba + 34) * sector)
    return offsets


def fat32_boot() -> bytes:
    boot = bytearray(MiB)
    boot[3:11] = b"MSDOS5.0"
    boot[0x52:0x5A] = b"FAT32   "
    boot[510:512] = b"\x55\xaa"
    return bytes(boot)


def mkext4(src: Path, out: Path, size_mib: int = 16) -> bytes:
    mke2fs = shutil.which("mke2fs") or "/usr/sbin/mke2fs"
    if not Path(mke2fs).exists() or disk.find_debugfs() is None:
        pytest.skip("Hacen falta mke2fs y debugfs (e2fsprogs)")
    subprocess.run([mke2fs, "-q", "-F", "-t", "ext4", "-d", str(src), str(out), f"{size_mib}M"], check=True)
    return out.read_bytes()


# --- Tabla de particiones ---------------------------------------------------

def test_lee_gpt_y_detecta_sistemas_de_ficheros(tmp_path):
    ext = bytearray(2 * MiB)
    ext[1080:1082] = b"\x53\xef"
    img = tmp_path / "sd.img"
    offsets = make_gpt(img, [(fat32_boot(), "boot"), (bytes(ext), "rootfs"), (bytes(MiB), ""),
                             (b"hsqs" + bytes(MiB), "sys")])

    parts = disk.read_partitions(img)

    assert [(p.index, p.table, p.name, p.fs) for p in parts] == [
        (1, "gpt", "boot", "vfat"), (2, "gpt", "rootfs", disk.FS_EXT),
        (3, "gpt", "", "vacía"), (4, "gpt", "sys", disk.FS_SQUASHFS),
    ]
    assert [p.start for p in parts] == offsets
    assert parts[1].size == 2 * MiB
    assert parts[0].type_id == str(MS_BASIC_DATA)


def test_lee_mbr(tmp_path):
    img = tmp_path / "sd.img"
    mbr = bytearray(512)
    mbr[446 + 4] = 0x83
    mbr[446 + 8:446 + 16] = struct.pack("<II", 2048, 2048)
    mbr[510:512] = b"\x55\xaa"
    ext = bytearray(MiB)
    ext[1080:1082] = b"\x53\xef"
    img.write_bytes(bytes(mbr) + bytes(2048 * 512 - 512) + bytes(ext))

    (part,) = disk.read_partitions(img)
    assert (part.table, part.type_id, part.start, part.fs) == ("mbr", "0x83", MiB, disk.FS_EXT)


def test_imagen_sin_tabla_y_particiones_fuera_de_la_imagen(tmp_path):
    raw = tmp_path / "rootfs.squashfs"
    raw.write_bytes(b"hsqs" + bytes(4096))
    assert disk.read_partitions(raw) == []

    # Volcado truncado: la partición 2 acaba más allá del final del fichero.
    img = tmp_path / "sd.img"
    make_gpt(img, [(fat32_boot(), "boot"), (bytes(MiB), "datos")])
    with img.open("r+b") as fh:
        fh.truncate(3 * MiB)
    assert [p.name for p in disk.read_partitions(img)] == ["boot"]


def test_gpt_con_valores_absurdos_da_error(tmp_path):
    img = tmp_path / "sd.img"
    make_gpt(img, [(fat32_boot(), "boot")])
    with img.open("r+b") as fh:
        fh.seek(512 + 80)
        fh.write(struct.pack("<I", 10_000_000))  # número de entradas
    with pytest.raises(disk.DiskError):
        disk.read_partitions(img)


# --- Extracción --------------------------------------------------------------

def test_extract_usa_particiones_y_no_binwalk(tmp_path, monkeypatch):
    src = make_rootfs(tmp_path / "src")
    img = tmp_path / "sd.img"
    offsets = make_gpt(img, [(fat32_boot(), "boot"), (mkext4(src, tmp_path / "fs.ext4"), "rootfs")])
    monkeypatch.setattr(ex, "run_binwalk", lambda *a, **k: pytest.fail("no debe llamar a binwalk"))

    result = ex.extract(img, tmp_path / "out" / "extracted")

    assert result.method == "particiones"
    assert [p["action"] for p in result.partitions][0].startswith("omitida (vfat")
    assert result.partitions[1]["action"] == "extraída"
    (rootfs,) = result.rootfs
    assert Path(rootfs, "etc", "passwd").read_text().startswith("root:")
    assert result.ext_sources[rootfs] == {"image": str(img.resolve()), "offset": offsets[1], "subpath": "/",
                                          "fs": "ext"}
    assert all(isinstance(c, str) and "?offset=" in c for c in result.command)


def test_extract_falta_debugfs(tmp_path, monkeypatch):
    ext = bytearray(2 * MiB)
    ext[1080:1082] = b"\x53\xef"
    img = tmp_path / "sd.img"
    make_gpt(img, [(bytes(ext), "rootfs")])
    monkeypatch.setattr(disk, "find_debugfs", lambda: None)

    result = ex.extract(img, tmp_path / "extracted")
    assert result.rootfs == [] and "falta debugfs" in result.partitions[0]["action"]
    assert result.warnings


def test_cli_analiza_volcado_de_sd_con_metadatos_de_debugfs(tmp_path):
    src = make_rootfs(tmp_path / "src")
    (src / "bin" / "busybox").chmod(0o4755)
    img = tmp_path / "sd.img"
    make_gpt(img, [(fat32_boot(), "boot"), (mkext4(src, tmp_path / "fs.ext4"), "rootfs"),
                   (bytes(MiB), "roms")])
    out = tmp_path / "out"

    result = CliRunner().invoke(app, ["analyze", str(img), "--out", str(out)])

    assert result.exit_code == 0, result.output
    assert "Imagen de disco con 3 particiones" in result.output
    report = json.loads((out / "report.json").read_text(encoding="utf-8"))
    assert report["rootfs"][0]["metadata_source"] == "debugfs"
    rules = {f["rule_id"] for f in report["findings"]}
    # root sin contraseña en /etc/shadow y busybox setuid (el bit solo se ve con debugfs)
    assert {"M3-CRED-001", "M3-PERM-001"} <= rules
    assert "| p2 | rootfs |" in (out / "report.md").read_text(encoding="utf-8")


# --- binwalk sin memoria -----------------------------------------------------

def test_binwalk_sin_memoria_es_un_error(tmp_path, monkeypatch):
    img = tmp_path / "fw.bin"
    img.write_bytes(bytes(1024))
    stderr = "[2026-11-24T14:17:16Z ERROR binwalk::common] Failed to read file x into memory: out of memory\n"

    def fake_run(cmd, **kwargs):
        if "--version" in cmd:
            return subprocess.CompletedProcess(cmd, 0, stdout="binwalk 3.1.0\n", stderr="")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr=stderr)

    monkeypatch.setenv("FIRMSCOPE_BINWALK", "binwalk")
    monkeypatch.setattr(ex.subprocess, "run", fake_run)
    with pytest.raises(ex.BinwalkError, match="sin memoria"):
        ex.extract(img, tmp_path / "extracted")


def test_errores_de_binwalk_se_recogen():
    stderr = ("[2026-11-24T14:17:16Z INFO binwalk] ok\n"
              "[2026-11-24T14:17:16Z ERROR binwalk::extractors] fallo raro\n")
    assert ex.binwalk_errors(stderr) == ["fallo raro"]


# --- Particiones auxiliares ---------------------------------------------------

def test_puntos_de_montaje_desde_fstab():
    parts = [{"index": 5, "name": "rootfs"}, {"index": 6, "name": "appfs"}, {"index": 7, "name": "UDISK"}]
    fstab = ("# <file system> <mount point>\n"
             "/dev/mmcblk0p5 / ext4 defaults 0 1\n"
             "/dev/mmcblk0p6  /mnt/vendor/  ext4 ro 0 2\n"
             "PARTLABEL=UDISK /mnt/data ext4 defaults 0 2\n"
             "proc /proc proc defaults 0 0\n")
    assert disk.mount_points(fstab, parts) == {6: "/mnt/vendor", 7: "/mnt/data"}


def test_puntos_de_montaje_como_el_launcher_de_la_rg35xx():
    # Líneas reales de /etc/init.d/launcher.sh de la RG35XX Plus (fstab vacío)
    script = ('VENDOR_DEV="/dev/mmcblk0p6"\n'
              "if [ -b $VENDOR_DEV ]; then\n"
              "\t\t/usr/bin/mount -t ext4 -o rw,noatime,nodiratime $VENDOR_DEV /mnt/vendor\n"
              "fi\n"
              "umount ${OTRO} /mnt/x\n")
    parts = [{"index": 6, "name": "appfs"}]
    assert disk.mount_points("# UNCONFIGURED FSTAB FOR BASE SYSTEM\n", parts, [script]) == {6: "/mnt/vendor"}


def test_puntos_de_montaje_desde_scripts_de_arranque():
    parts = [{"index": 6, "name": "appfs"}, {"index": 7, "name": "UDISK"}, {"index": 1, "name": "Roms"}]
    script = ("#!/bin/sh\n"
              "# mount /dev/mmcblk0p1 /comentado\n"
              "mount -t ext4 -o ro /dev/mmcblk0p6 /mnt/vendor\n"
              "mkdir -p /mnt/data && mount /dev/disk/by-partlabel/UDISK /mnt/data || echo fallo\n"
              "mount -t vfat $SDCARD /mnt/sdcard\n"
              "umount /mnt/tmp\n")
    assert disk.mount_points("# UNCONFIGURED FSTAB FOR BASE SYSTEM\n", parts, [script]) == {
        6: "/mnt/vendor", 7: "/mnt/data"}


def test_cli_analiza_particion_auxiliar_montada_segun_fstab(tmp_path):
    src = make_rootfs(tmp_path / "src")
    (src / "etc" / "fstab").write_text("/dev/mmcblk0p3 /mnt/vendor ext4 defaults 0 2\n")
    app_dir = tmp_path / "appsrc"
    (app_dir / "bin").mkdir(parents=True)
    script = app_dir / "bin" / "lanzador.sh"
    script.write_text("#!/bin/sh\nexit 0\n")
    script.chmod(0o777)  # escribible por todos: lo detecta M3-PERM-002
    img = tmp_path / "sd.img"
    make_gpt(img, [(fat32_boot(), "boot"), (mkext4(src, tmp_path / "fs.ext4"), "rootfs"),
                   (mkext4(app_dir, tmp_path / "app.ext4", 8), "appfs")])
    out = tmp_path / "out"

    result = CliRunner().invoke(app, ["analyze", str(img), "--out", str(out)])

    assert result.exit_code == 0, result.output
    assert "partición auxiliar p3 'appfs' en /mnt/vendor (según /etc/fstab" in result.output
    report = json.loads((out / "report.json").read_text(encoding="utf-8"))
    mounts = [r["mount"] for r in report["rootfs"]]
    assert mounts == ["/", "/mnt/vendor"]
    assert report["rootfs"][1]["metadata_source"] == "debugfs"
    # El hallazgo sale con la ruta que tiene en la consola, no con la de la partición.
    perm = [f for f in report["findings"] if f["rule_id"] == "M3-PERM-002"]
    assert [(f["path"], f["severity"]) for f in perm] == [("/mnt/vendor/bin/lanzador.sh", "high")]


def test_una_particion_que_falla_no_impide_extraer_las_demas(tmp_path, monkeypatch):
    src = make_rootfs(tmp_path / "src")
    datos = tmp_path / "datos"
    datos.mkdir()
    (datos / "x").write_text("x")
    img = tmp_path / "sd.img"
    make_gpt(img, [(mkext4(datos, tmp_path / "d.ext4", 8), "UDISK"), (mkext4(src, tmp_path / "fs.ext4"), "rootfs")])
    real_run, calls = disk._run, []

    def flaky_run(command, cwd, timeout):
        calls.append(command)
        if len(calls) == 1:  # la primera partición (UDISK) se cuelga
            raise disk.DiskError("debugfs superó el tiempo límite de 900 s")
        return real_run(command, cwd, timeout)

    monkeypatch.setattr(disk, "_run", flaky_run)
    seen = []
    result = ex.extract(img, tmp_path / "out", progress=lambda p: seen.append(p.name))

    assert seen == ["UDISK", "rootfs"]
    assert result.partitions[0]["action"].startswith("error: debugfs superó el tiempo límite")
    assert result.partitions[1]["action"] == "extraída" and len(result.rootfs) == 1
    assert any("UDISK" not in w and "tiempo límite" in w for w in result.warnings)


def test_avisa_si_queda_poco_espacio(tmp_path, monkeypatch):
    src = make_rootfs(tmp_path / "src")
    img = tmp_path / "sd.img"
    make_gpt(img, [(mkext4(src, tmp_path / "fs.ext4"), "rootfs")])
    monkeypatch.setattr(disk.shutil, "disk_usage", lambda p: shutil._ntuple_diskusage(100, 99, 1))
    result = ex.extract(img, tmp_path / "out")
    assert any("poco espacio" in w for w in result.warnings)
