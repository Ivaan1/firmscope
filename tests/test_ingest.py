import hashlib

import pytest

from firmscope.ingest import KIND_IMAGE, KIND_ROOTFS_DIR, IngestError, detect_type, ingest


def test_ingest_image_hashes_and_type(tmp_path):
    data = b"hsqs" + b"\x00" * 1000
    img = tmp_path / "fw.img"
    img.write_bytes(data)

    info = ingest(img)

    assert info.kind == KIND_IMAGE
    assert info.size == len(data)
    assert info.md5 == hashlib.md5(data).hexdigest()
    assert info.sha256 == hashlib.sha256(data).hexdigest()
    assert info.file_type.startswith("squashfs")


def test_ingest_directory(rootfs):
    info = ingest(rootfs)
    assert info.kind == KIND_ROOTFS_DIR
    assert info.md5 is None and info.sha256 is None


def test_ingest_rejects_missing_and_empty(tmp_path):
    with pytest.raises(IngestError):
        ingest(tmp_path / "no-existe.img")
    empty = tmp_path / "empty.img"
    empty.write_bytes(b"")
    with pytest.raises(IngestError):
        ingest(empty)


@pytest.mark.parametrize(
    "header, expected",
    [
        (b"PK\x03\x04" + b"\x00" * 600, "zip"),
        (b"\x27\x05\x19\x56" + b"\x00" * 600, "U-Boot uImage"),
        (b"\x00" * 510 + b"\x55\xaa", "imagen de disco (MBR)"),
        (b"\x00" * 1080 + b"\x53\xef", "ext2/3/4"),
        (b"\x00" * 2048, "desconocido"),
    ],
)
def test_detect_type(header, expected):
    assert detect_type(header) == expected
