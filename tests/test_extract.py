import subprocess
from pathlib import Path

import pytest

from firmscope import extract as ex
from conftest import make_rootfs, try_symlink


# --- Localización de rootfs -------------------------------------------------

def test_locate_rootfs_in_nested_extraction(tmp_path):
    # Estructura típica de binwalk -M: imagen -> partición -> sistema de ficheros
    root = make_rootfs(tmp_path / "_fw.img.extracted" / "100000" / "ext-root")
    (tmp_path / "_fw.img.extracted" / "0" / "boot").mkdir(parents=True)

    assert ex.locate_rootfs(tmp_path) == [root]


def test_locate_rootfs_finds_several_and_ignores_decoys(tmp_path):
    a = make_rootfs(tmp_path / "a")
    b = make_rootfs(tmp_path / "b")
    decoy = tmp_path / "decoy"           # tiene etc/ pero nada más
    (decoy / "etc").mkdir(parents=True)
    (decoy / "etc" / "passwd").write_text("x")

    assert sorted(ex.locate_rootfs(tmp_path)) == sorted([a, b])


def test_locate_rootfs_does_not_descend_into_rootfs(rootfs):
    # Un "rootfs" dentro del rootfs (p. ej. bajo /usr) no se reporta aparte.
    make_rootfs(rootfs / "usr" / "share" / "chroot")
    assert ex.locate_rootfs(rootfs) == [rootfs]


def test_locate_rootfs_does_not_follow_symlinks(tmp_path):
    outside = make_rootfs(tmp_path / "outside")
    scan = tmp_path / "scan"
    scan.mkdir()
    try_symlink(str(outside), scan / "link", target_is_directory=True)

    assert ex.locate_rootfs(scan) == []


# --- Resolución segura dentro del rootfs ------------------------------------

def test_resolve_regular_path(rootfs):
    assert ex.resolve_in_rootfs(rootfs, "/etc/passwd") == rootfs / "etc" / "passwd"
    assert ex.resolve_in_rootfs(rootfs, "/etc/no-existe") is None


def test_dotdot_cannot_escape(rootfs, tmp_path):
    (tmp_path / "secret").write_text("host")
    assert ex.resolve_in_rootfs(rootfs, "/../secret") is None
    assert ex.read_file_safe(rootfs, "/../../secret") is None


def test_absolute_symlink_is_chrooted(rootfs, tmp_path):
    # /etc/link -> /etc/passwd debe apuntar al passwd del firmware, no al del host
    try_symlink("/etc/passwd", rootfs / "etc" / "link")
    assert ex.read_file_safe(rootfs, "/etc/link") == (rootfs / "etc/passwd").read_bytes()


def test_relative_symlink_escape_is_clamped(rootfs, tmp_path):
    (tmp_path / "secret").write_text("host secret")
    try_symlink("../../../../secret", rootfs / "etc" / "evil")
    # Con semántica de chroot "../" se queda en la raíz: /secret no existe en el rootfs
    assert ex.resolve_in_rootfs(rootfs, "/etc/evil") is None
    assert ex.read_file_safe(rootfs, "/etc/evil") is None


def test_symlink_loop(rootfs):
    try_symlink("b", rootfs / "a")
    try_symlink("a", rootfs / "b")
    assert ex.resolve_in_rootfs(rootfs, "/a") is None


def test_walk_rootfs_lists_links_without_following(rootfs, tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "host-file").write_text("x")
    try_symlink(str(outside), rootfs / "mnt", target_is_directory=True)

    paths = {p for p, _ in ex.walk_rootfs(rootfs)}
    assert "/etc/passwd" in paths
    assert "/mnt" in paths                 # el enlace se lista...
    assert "/mnt/host-file" not in paths   # ...pero no se recorre


def test_read_file_safe_only_regular_files(rootfs):
    assert ex.read_file_safe(rootfs, "/etc") is None
    assert ex.read_file_safe(rootfs, "/etc/passwd").startswith(b"root:")


# --- Invocación de binwalk (simulada) ---------------------------------------

def test_missing_binwalk(monkeypatch):
    monkeypatch.delenv("FIRMSCOPE_BINWALK", raising=False)
    monkeypatch.setattr(ex.shutil, "which", lambda _: None)
    with pytest.raises(ex.BinwalkError, match="binwalk"):
        ex.find_binwalk()


def test_rejects_binwalk_v2(monkeypatch):
    monkeypatch.setattr(
        ex.subprocess, "run",
        lambda *a, **k: subprocess.CompletedProcess(a, 0, stdout="Binwalk v2.3.4\n", stderr=""),
    )
    with pytest.raises(ex.BinwalkError, match="v3"):
        ex.binwalk_version("binwalk")


def test_extract_calls_binwalk_without_shell(monkeypatch, tmp_path):
    img = tmp_path / "fw.img"
    img.write_bytes(b"\x00" * 1024)
    dest = tmp_path / "out" / "extracted"
    calls = []

    def fake_run(cmd, **kwargs):
        calls.append((cmd, kwargs))
        if "--version" in cmd:
            return subprocess.CompletedProcess(cmd, 0, stdout="binwalk 3.1.0\n", stderr="")
        # Simula lo que dejaría binwalk: un rootfs extraído
        make_rootfs(Path(cmd[cmd.index("-C") + 1]) / "fw.img.extracted" / "squashfs-root")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setenv("FIRMSCOPE_BINWALK", "binwalk")
    monkeypatch.setattr(ex.subprocess, "run", fake_run)

    result = ex.extract(img, dest)

    cmd, kwargs = calls[-1]
    assert isinstance(cmd, list) and not kwargs.get("shell")
    assert kwargs["timeout"] == ex.DEFAULT_TIMEOUT
    assert {"-M", "-e", "-C"} <= set(cmd) and cmd[-1] == str(img)
    assert result.binwalk_version == "3.1.0"
    assert result.rootfs == [str(dest / "fw.img.extracted" / "squashfs-root")]


def test_extract_refuses_non_empty_dest(monkeypatch, tmp_path):
    dest = tmp_path / "extracted"
    dest.mkdir()
    (dest / "old").write_text("x")
    monkeypatch.setenv("FIRMSCOPE_BINWALK", "binwalk")
    monkeypatch.setattr(ex, "binwalk_version", lambda exe: "3.1.0")
    with pytest.raises(ex.BinwalkError, match="no está vacío"):
        ex.run_binwalk(tmp_path / "fw.img", dest)


# --- Diagnóstico de extractores (salida real de binwalk 3.1.0) ---------------

BINWALK_STDERR = (
    "[2026-10-24T17:20:11Z ERROR binwalk::extractors::common] Failed to execute command "
    'sasquatch["/x/fw.img.extracted/0/squashfs_0.sqsh"]: No such file or directory (os error 2)\n'
    "[2026-10-24T17:20:11Z ERROR binwalk::extractors::common] Failed to spawn external "
    "extractor for 'squashfs' signature: No such file or directory (os error 2)\n"
)


def test_missing_tools_from_stderr():
    assert ex.missing_tools(BINWALK_STDERR) == ["sasquatch"]
    assert ex.missing_tools("") == []


def test_failed_extractions_from_log(tmp_path):
    log = tmp_path / "binwalk.json"
    log.write_text(
        '[{"Analysis": {"file_path": "/x/fw.img",'
        ' "file_map": [{"id": "a1", "name": "squashfs"}, {"id": "b2", "name": "gzip"}],'
        ' "extractions": {"a1": {"success": false}, "b2": {"success": true}}}}]'
    )
    assert ex.failed_extractions(log) == ["squashfs en /x/fw.img"]
    assert ex.failed_extractions(tmp_path / "no-existe.json") == []


def test_failed_extractions_with_concatenated_log(tmp_path):
    # Con -M binwalk escribe un documento JSON por fichero, seguidos.
    log = tmp_path / "binwalk.json"
    log.write_text(
        '[\n{"Analysis": {"file_path": "/x/sd.img", "file_map": [{"id": "a", "name": "mbr"}],'
        ' "extractions": {"a": {"success": true}}}}\n]\n'
        '[\n{"Analysis": {"file_path": "/x/part0", "file_map": [{"id": "b", "name": "ext"}],'
        ' "extractions": {"b": {"success": false}}}}\n]\n'
    )
    assert ex.failed_extractions(log) == ["ext en /x/part0"]


def test_locate_rootfs_without_empty_dirs(tmp_path):
    # Lo que deja tsk_recover al extraer un ext4: sin dev/, proc/, tmp/...
    root = tmp_path / "rootfs"
    (root / "etc").mkdir(parents=True)
    (root / "bin").mkdir()
    (root / "etc" / "passwd").write_text("root:x:0:0::/root:/bin/sh\n")
    (root / "etc" / "inittab").write_text("::sysinit:/etc/init.d/rcS\n")
    (root / "bin" / "busybox").write_bytes(b"\x7fELF")
    assert ex.locate_rootfs(tmp_path) == [root]
