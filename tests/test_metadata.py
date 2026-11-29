import os
import shutil
import stat
import subprocess
import sys

import pytest

from firmscope import metadata as md
from firmscope.extract import read_file_safe, resolve_in_rootfs
from conftest import make_rootfs, try_symlink

# Salida real de `debugfs -c -f` (e2fsprogs 1.47.0) sobre un ext4 de prueba.
LS_BIN = """\
/12/040755/1000/1000/.//
/2/040755/0/0/..//
/13/104755/0/0/busybox/1/
/14/120777/0/0/longlink/108/
/15/120777/0/0/sh/7/
"""


# --- FileMeta ------------------------------------------------------------------

def test_filemeta_flags():
    suid = md.FileMeta("/bin/busybox", "file", 0o4755, 0, 0)
    assert suid.setuid and not suid.setgid
    assert suid.perms == "-rwsr-xr-x"
    assert md.FileMeta("/tmp", "dir", 0o1777).world_writable
    assert not md.FileMeta("/bin/sh", "symlink", 0o777, link_target="busybox").world_writable
    assert md.FileMeta("/x", "file", 0o644).to_dict()["mode"] == "0644"


# --- Parseo de la salida de debugfs -------------------------------------------

def test_parse_ls():
    entries, unparsed = md.parse_ls(LS_BIN.splitlines())
    assert unparsed == 0
    assert entries == [
        (13, 0o104755, 0, 0, "busybox"),
        (14, 0o120777, 0, 0, "longlink"),
        (15, 0o120777, 0, 0, "sh"),
    ]
    assert md.kind_of(entries[0][1]) == "file" and md.kind_of(entries[1][1]) == "symlink"


def test_parse_sections_ignores_forged_headers():
    commands = ["ls -p <2>", "ls -p <12>"]
    output = (
        "debugfs: ls -p <2>\n/12/040755/0/0/bin//\n"
        "debugfs: ls -p <99>\n"            # comando que no hemos pedido
        "debugfs: ls -p <12>\n" + LS_BIN
    )
    sections = md.parse_sections(output, commands)
    assert sections["ls -p <2>"][0] == "/12/040755/0/0/bin//"
    assert "debugfs: ls -p <99>" in sections["ls -p <2>"]
    assert md.parse_ls(sections["ls -p <12>"])[0][0][4] == "busybox"


# --- Recorrido con debugfs simulado -------------------------------------------

# Sistema de ficheros falso: inodo de directorio -> líneas de `ls -p`
FAKE_FS = {
    2: ["/2/040755/0/0/.//", "/2/040755/0/0/..//", "/12/040755/0/0/bin//",
        "/18/040755/0/0/etc//", "/30/040755/0/0/data//"],
    12: ["/13/104755/0/0/busybox/1/", "/14/120777/0/0/longlink/108/", "/15/120777/0/0/sh/7/",
         "/2/040755/0/0/loop//"],                      # entrada hostil que apunta a la raíz
    18: ["/20/100640/0/42/shadow/5/"],
    30: ["/31/100644/1000/1000/save.dat/3/"],
}
FAKE_STAT = {15: 'Fast link dest: "busybox"', 14: "EXTENTS:\n(0):1164"}


@pytest.fixture
def fake_debugfs(monkeypatch):
    calls = []

    def run(exe, spec, commands, timeout):
        calls.append(commands)
        out = []
        for cmd in commands:
            out.append(f"debugfs: {cmd}")
            verb, ino = cmd.rsplit(" ", 1)
            ino = int(ino.strip("<>"))
            out.extend(FAKE_FS.get(ino, []) if verb == "ls -p" else FAKE_STAT.get(ino, "").splitlines())
        return "\n".join(out) + "\n", ""

    monkeypatch.setattr(md, "_run_debugfs", run)
    monkeypatch.setattr(md, "_cat_inode", lambda exe, spec, ino, t: b"/" + b"a" * 100 + b"/target")
    return calls


def test_debugfs_metadata(fake_debugfs, tmp_path):
    source = md.ExtSource(image=tmp_path / "part.img", offset=0, subpath="/")
    meta = md.debugfs_metadata(source, exe="debugfs")

    assert meta.source == md.SOURCE_DEBUGFS and meta.owners_known
    busybox = meta.get("/bin/busybox")
    assert busybox.setuid and busybox.uid == 0
    assert meta.get("/etc/shadow").gid == 42
    assert meta.get("/bin/sh").link_target == "busybox"
    assert meta.get("/bin/longlink").link_target.endswith("/target")
    # El directorio hostil "loop" (inodo 2) no se vuelve a recorrer.
    assert all("loop/" not in p for p in meta.entries)
    # Cada comando va por número de inodo: ningún nombre llega a debugfs.
    assert all(c.split(" ")[-1].startswith("<") for batch in fake_debugfs for c in batch)


def test_debugfs_metadata_subpath(fake_debugfs, tmp_path):
    source = md.ExtSource(image=tmp_path / "part.img", offset=0, subpath="/data")
    meta = md.debugfs_metadata(source, exe="debugfs")
    assert set(meta.entries) == {"/save.dat"}
    # Para llegar a /data no hace falta listar /bin ni /etc.
    listed = [c for batch in fake_debugfs for c in batch]
    assert "ls -p <12>" not in listed and "ls -p <18>" not in listed


def test_debugfs_metadata_unreadable(monkeypatch, tmp_path):
    monkeypatch.setattr(md, "_run_debugfs", lambda *a: ("", "Bad magic number in super-block"))
    with pytest.raises(md.DebugfsError, match="Bad magic"):
        md.debugfs_metadata(md.ExtSource(tmp_path / "x", 0, "/"), exe="debugfs")


def test_spec_with_offset(tmp_path):
    assert md._spec(md.ExtSource(tmp_path / "blob.bin", 0x30000, "/")).endswith("blob.bin?offset=196608")
    with pytest.raises(md.DebugfsError):
        md._spec(md.ExtSource(tmp_path / "raro?.img", 0, "/"))


# --- Localizar la imagen ext ---------------------------------------------------

def _ext_image(path, offset=0):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = bytearray(offset + 2048)
    data[offset + 1080 : offset + 1082] = b"\x53\xef"
    path.write_bytes(bytes(data))
    return path


def test_find_ext_source_partition(tmp_path):
    ext_root = tmp_path / "extracted"
    part = _ext_image(ext_root / "sd.img.extracted" / "0" / "Linux_partition.0")
    rootfs = make_rootfs(ext_root / "sd.img.extracted" / "0" / "Linux_partition.0.extracted" / "0" / "rootfs")

    src = md.find_ext_source(rootfs, ext_root)
    assert src == md.ExtSource(image=part, offset=0, subpath="/")


def test_find_ext_source_offset_and_subpath(tmp_path):
    ext_root = tmp_path / "extracted"
    _ext_image(ext_root / "blob.bin", offset=0x30000)
    rootfs = make_rootfs(ext_root / "blob.bin.extracted" / "30000" / "rootfs" / "sub")

    src = md.find_ext_source(rootfs, ext_root)
    assert src.offset == 0x30000 and src.subpath == "/sub"


def test_find_ext_source_requires_ext_magic(tmp_path):
    ext_root = tmp_path / "extracted"
    (ext_root / "fw.img").parent.mkdir(parents=True)
    (ext_root / "fw.img").write_bytes(b"\x00" * 4096)
    rootfs = make_rootfs(ext_root / "fw.img.extracted" / "0" / "rootfs")
    assert md.find_ext_source(rootfs, ext_root) is None


def test_find_ext_source_rejects_untrusted_symlink(tmp_path):
    host_image = _ext_image(tmp_path / "host" / "disk.img")
    ext_root = tmp_path / "extracted"
    ext_root.mkdir()
    try_symlink(str(host_image), ext_root / "fw.img")
    rootfs = make_rootfs(ext_root / "fw.img.extracted" / "0" / "rootfs")

    assert md.find_ext_source(rootfs, ext_root) is None
    # Si es la imagen que nos pasó el usuario (binwalk la enlaza), sí vale.
    assert md.find_ext_source(rootfs, ext_root, trusted_images=[host_image]) is not None


# --- Lectura con enlaces recuperados (árbol tal como lo deja tsk_recover) ----

def test_links_from_metadata_on_tsk_tree(rootfs, tmp_path):
    (rootfs / "bin" / "sh").write_text("busybox")              # tsk_recover: enlace -> fichero
    (rootfs / "etc" / "evil").write_text("../../../../secret")
    (tmp_path / "secret").write_text("host secret")
    links = {"/bin/sh": "busybox", "/etc/evil": "../../../../secret"}

    assert read_file_safe(rootfs, "/bin/sh", links=links) == (rootfs / "bin/busybox").read_bytes()
    assert read_file_safe(rootfs, "/etc/evil", links=links) is None
    assert resolve_in_rootfs(rootfs, "/bin/sh", links) == rootfs / "bin" / "busybox"


# --- lstat y punto de entrada --------------------------------------------------

def test_lstat_metadata(rootfs):
    meta = md.lstat_metadata(rootfs)
    assert meta.source == md.SOURCE_LSTAT and not meta.owners_known
    assert meta.get("/etc/passwd").kind == "file" and meta.get("/etc/passwd").uid is None
    assert meta.get("/etc").kind == "dir"


def test_collect_metadata_falls_back_without_debugfs(monkeypatch, tmp_path):
    ext_root = tmp_path / "extracted"
    _ext_image(ext_root / "p.img")
    rootfs = make_rootfs(ext_root / "p.img.extracted" / "0" / "rootfs")
    monkeypatch.delenv("FIRMSCOPE_DEBUGFS", raising=False)
    monkeypatch.setattr(md, "find_debugfs", lambda: None)

    meta = md.collect_metadata(rootfs, extraction_root=ext_root)
    assert meta.source == md.SOURCE_LSTAT
    assert "debugfs" in meta.warnings[0]


def test_collect_metadata_without_extraction_root(rootfs):
    assert md.collect_metadata(rootfs).source == md.SOURCE_LSTAT


# --- debugfs real (solo si e2fsprogs está instalado: Linux/WSL) ---------------

def _which(tool):
    return shutil.which(tool) or next(
        (p for p in (f"/usr/sbin/{tool}", f"/sbin/{tool}") if os.access(p, os.X_OK)), None
    )


@pytest.mark.skipif(
    sys.platform == "win32" or not (_which("mke2fs") and _which("debugfs")),
    reason="Necesita mke2fs y debugfs (e2fsprogs) en Linux",
)
def test_debugfs_real_ext4(tmp_path):
    src = tmp_path / "src"
    for d in ("bin", "etc", "tmp"):
        (src / d).mkdir(parents=True)
    (src / "bin" / "busybox").write_bytes(b"\x7fELF")
    os.chmod(src / "bin" / "busybox", 0o4755)
    os.chmod(src / "tmp", 0o1777)
    os.chmod(src / "etc", 0o755)  # independiente de la umask de quien ejecuta los tests
    os.symlink("busybox", src / "bin" / "sh")
    long_target = "/" + "a" * 100 + "/target"
    os.symlink(long_target, src / "bin" / "longlink")
    (src / "etc" / "con espacio").write_text("x")

    image = tmp_path / "part.img"
    with image.open("wb") as fh:
        fh.truncate(8 * 1024 * 1024)
    subprocess.run(
        [_which("mke2fs"), "-q", "-t", "ext4", "-d", str(src), "-E", "root_owner=0:0", str(image)],
        check=True,
    )

    meta = md.debugfs_metadata(md.ExtSource(image, 0, "/"), exe=_which("debugfs"))
    uid = os.getuid()
    assert meta.get("/bin/busybox").setuid and meta.get("/bin/busybox").uid == uid
    assert meta.get("/tmp").mode == 0o1777
    assert meta.get("/bin/sh").link_target == "busybox"
    assert meta.get("/bin/longlink").link_target == long_target
    assert meta.get("/etc/con espacio").kind == "file"
    assert stat.S_IMODE(meta.get("/etc").mode) == 0o755


# --- squashfs: unsquashfs -lln ---------------------------------------------------

# Salida real de `unsquashfs -lln` (squashfs-tools 4.6.1), más un dispositivo y una línea rota.
LLN = """\
drwxr-xr-x 0/0                      48 2026-11-28 20:01 squashfs-root
drwxr-xr-x 0/0                      40 2026-11-28 20:01 squashfs-root/bin
-rwsr-xr-x 0/0                       2 2026-11-28 20:01 squashfs-root/bin/busybox
lrwxrwxrwx 0/0                       7 2026-11-28 20:01 squashfs-root/bin/sh -> busybox
-rw-rw-rw- 0/0                       2 2026-11-28 20:01 squashfs-root/etc/a.ini
-rw-r--r-- 0/0                       0 2026-11-28 20:01 squashfs-root/etc/con espacio -> raro
crw-r--r-- 0/0                   4, 64 2026-11-28 20:01 squashfs-root/dev/ttyS0
drwxrwxrwt 0/0                       3 2026-11-28 20:01 squashfs-root/tmp
basura
"""


def test_mode_from_ls():
    assert md.mode_from_ls("rwsr-xr-x") == 0o4755
    assert md.mode_from_ls("rw-rw-rw-") == 0o666
    assert md.mode_from_ls("rwxrwxrwt") == 0o1777
    assert md.mode_from_ls("rwxr-Sr--") == 0o2744


def test_parse_lln():
    entries, unparsed = md.parse_lln(LLN)
    assert unparsed == 1
    assert "/" not in entries
    assert entries["/bin/busybox"].setuid and entries["/bin/busybox"].uid == 0
    assert entries["/bin/sh"].link_target == "busybox"
    assert entries["/etc/a.ini"].world_writable
    # Solo en los enlaces se separa " -> ": un fichero puede llamarse así
    assert entries["/etc/con espacio -> raro"].kind == "file"
    assert entries["/dev/ttyS0"].kind == "char"
    assert entries["/tmp"].mode == 0o1777


def test_parse_lln_subpath():
    entries, _ = md.parse_lln(LLN, subpath="/etc")
    assert set(entries) == {"/a.ini", "/con espacio -> raro"}


def _binwalk_layout(tmp_path, data: bytes, offset: int):
    ext_root = tmp_path / "extracted"
    image = ext_root / "fw.img"
    rootfs = ext_root / "fw.img.extracted" / f"{offset:X}" / "squashfs-root"
    rootfs.mkdir(parents=True)
    image.write_bytes(b"\0" * offset + data)
    return ext_root, image, rootfs


def test_find_squashfs_source(tmp_path):
    ext_root, image, rootfs = _binwalk_layout(tmp_path, b"hsqs" + b"\0" * 60, 0x23B000)
    assert md.find_squashfs_source(rootfs, ext_root) == md.SquashfsSource(image, 0x23B000, "/")
    # Sin la firma de squashfs en ese offset no se acepta
    ext2, _, rootfs2 = _binwalk_layout(tmp_path / "b", b"nada", 0x1000)
    assert md.find_squashfs_source(rootfs2, ext2) is None


@pytest.mark.skipif(not shutil.which("mksquashfs") or not shutil.which("unsquashfs"),
                    reason="necesita squashfs-tools")
def test_squashfs_metadata_recupera_permisos(tmp_path):
    src = tmp_path / "src"
    (src / "etc").mkdir(parents=True)
    (src / "bin").mkdir()
    (src / "etc" / "calibracion.ini").write_text("x")
    os.chmod(src / "etc" / "calibracion.ini", 0o666)
    (src / "bin" / "busybox").write_bytes(b"\x7fELF")
    os.chmod(src / "bin" / "busybox", 0o4755)
    os.symlink("busybox", src / "bin" / "sh")
    sqfs = tmp_path / "r.sqfs"
    subprocess.run(["mksquashfs", str(src), str(sqfs), "-all-root", "-noappend", "-quiet"],
                   check=True, stdout=subprocess.DEVNULL)
    ext_root, image, rootfs = _binwalk_layout(tmp_path, sqfs.read_bytes(), 0x2000)
    # Lo extraído en disco ha perdido el 0666 (como hace binwalk con la máscara del usuario)
    (rootfs / "etc").mkdir()
    (rootfs / "etc" / "calibracion.ini").write_text("x")
    os.chmod(rootfs / "etc" / "calibracion.ini", 0o644)

    meta = md.collect_metadata(rootfs, extraction_root=ext_root)
    assert meta.source == md.SOURCE_SQUASHFS and meta.owners_known and meta.from_image
    assert meta.get("/etc/calibracion.ini").world_writable
    assert meta.get("/bin/busybox").setuid and meta.get("/bin/busybox").uid == 0
    assert meta.get("/bin/sh").link_target == "busybox"


def test_squashfs_sin_unsquashfs_vuelve_a_lstat(monkeypatch, tmp_path):
    ext_root, _, rootfs = _binwalk_layout(tmp_path, b"hsqs" + b"\0" * 60, 0x1000)
    monkeypatch.setenv("FIRMSCOPE_UNSQUASHFS", str(tmp_path / "no-existe"))
    meta = md.collect_metadata(rootfs, extraction_root=ext_root)
    assert meta.source == md.SOURCE_LSTAT
    assert any("unsquashfs" in w for w in meta.warnings)
