#!/usr/bin/env python3
"""Genera un firmware vulnerable de referencia para medir FirmScope.

Crea un volcado de disco GPT, como el de la microSD de una consola, con:

- una partición FAT de arranque (se omite),
- una partición ext4 "rootfs" con un fallo sembrado por cada regla, incluidos
  hallazgos críticos, y señuelos que NO deben dar hallazgo (ficheros de
  traducción, certificados públicos, un getty normal...),
- una partición ext4 "appfs" que el rootfs monta en /mnt/vendor desde un
  script de arranque, como en la Anbernic RG35XX Plus.

Junto a la imagen escribe `esperado.json`: la lista de hallazgos (regla y ruta)
que la herramienta debe encontrar. `scripts/medir_deteccion.py` compara el
informe con esa lista y calcula la tasa de detección y los falsos positivos.

Uso (Linux o WSL; necesita mke2fs y debugfs del paquete e2fsprogs):
    python3 scripts/firmware_referencia.py salida/referencia
    firmscope analyze salida/referencia/referencia.img --out salida/analisis
    python3 scripts/medir_deteccion.py salida/analisis/report.json salida/referencia/esperado.json
"""

from __future__ import annotations

import json
import shutil
import struct
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

MiB = 1024 * 1024
MS_BASIC_DATA = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B72699C7")

# Clave de prueba con formato OpenSSH (no pertenece a ningún sistema).
_KEY_BODY = "b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAAAMwAAAAtzc2gtZW\n" * 4
FAKE_KEY = "-----BEGIN OPENSSH PRIVATE KEY-----\n" + _KEY_BODY + "-----END OPENSSH PRIVATE KEY-----\n"

# (ruta, contenido, modo). Cada fallo sembrado lleva su regla esperada en ESPERADO.
ROOTFS: list[tuple[str, str, int]] = [
    ("/etc/passwd", "root:x:0:0:root:/root:/bin/sh\nftp:x:21:21::/srv/ftp:/bin/false\n"
                    "admin:x:0:0::/root:/bin/sh\nnobody:x:65534:65534::/:/bin/false\n", 0o644),
    # root sin contraseña (crítica) + hash MD5 débil + nobody bloqueado (correcto)
    ("/etc/shadow", "root::19000:0:99999:7:::\nftp:$1$sal$0123456789abcdefghijkl:19000::::::\n"
                    "admin:$6$sal$hashrobusto:19000::::::\nnobody:*:19000::::::\n", 0o600),
    ("/etc/group", "root:x:0:\n", 0o644),
    ("/etc/hostname", "consola-referencia\n", 0o644),
    ("/etc/wpa_supplicant.conf", 'network={\n  ssid="consola"\n  psk="ClaveWifiDeFabrica"\n}\n', 0o600),
    ("/etc/inittab", "::sysinit:/etc/init.d/rcS\nttyS0::respawn:/bin/sh\n"
                     "tty1::respawn:/sbin/getty -L 115200 tty1 vt100\n", 0o644),
    ("/etc/init.d/rcS", "#!/bin/sh\nfor s in /etc/init.d/S??*; do $s start; done\n", 0o777),
    ("/etc/init.d/S10montar", '#!/bin/sh\nVENDOR_DEV="/dev/mmcblk0p3"\n'
                              "mount -t ext4 -o ro $VENDOR_DEV /mnt/vendor\n", 0o755),
    ("/etc/init.d/S50telnet", "#!/bin/sh\ntelnetd -l /bin/sh\n", 0o755),
    ("/etc/init.d/S60adb", "#!/bin/sh\nsetprop service.adb.tcp.port 5555\nadbd &\n", 0o755),
    ("/etc/init.d/S90clave", "#!/bin/sh\necho 'root:anbernic' | chpasswd\n", 0o755),
    ("/etc/ssh/ssh_host_ed25519_key", FAKE_KEY, 0o600),
    ("/etc/ssl/certs/ca.pem", "-----BEGIN CERTIFICATE-----\nMIIBszCCAVmgAwIBAgIUJ\n-----END CERTIFICATE-----\n",
     0o644),
    ("/bin/busybox", "binario de prueba\n", 0o4755),
    ("/usr/bin/passwd", "binario de prueba\n", 0o4755),
    ("/usr/bin/update.sh", "#!/bin/sh\nwget http://ota.ejemplo.invalid/fw.img -O /tmp/fw.img\n"
                           "dd if=/tmp/fw.img of=/dev/mmcblk0p5 bs=1M\n", 0o755),
    ("/usr/share/juego/lang/es_ES.ini", "[Dialog]\nPassword = Contraseña\n", 0o644),
    ("/root/.profile", "export PS1='# '\n", 0o644),
    ("/tmp/.keep", "", 0o644),
]
DIRS = [("/tmp", 0o1777), ("/mnt/vendor", 0o755), ("/root", 0o700)]

APPFS: list[tuple[str, str, int]] = [
    ("/ctrl/lanzador.sh", "#!/bin/sh\nexec /mnt/vendor/bin/menu\n", 0o777),
    ("/bin/menu", "binario de prueba\n", 0o755),
    ("/lang/fr_FR.ini", "Password=MotDePasse\n", 0o644),
]

# Hallazgos que la herramienta debe encontrar: (regla, ruta, severidad mínima esperada)
ESPERADO = [
    ("M3-CRED-001", "/etc/shadow", "critical", "root sin contraseña"),
    ("M3-CRED-001", "/etc/shadow", "high", "hash MD5 débil de ftp"),
    ("M3-CRED-001", "/etc/passwd", "medium", "cuenta admin con UID 0"),
    ("M3-CRED-002", "/etc/wpa_supplicant.conf", "high", "clave WiFi en claro"),
    ("M3-CRED-002", "/etc/init.d/S90clave", "high", "contraseña de root con chpasswd"),
    ("M3-SVC-001", "/etc/init.d/S50telnet", "critical", "telnet sin autenticación (telnetd -l /bin/sh)"),
    ("M3-SVC-001", "/etc/init.d/S60adb", "high", "adb por TCP"),
    ("M3-SVC-001", "/etc/init.d/S60adb", "high", "adbd en el arranque"),
    ("M3-SVC-002", "/etc/inittab", "medium", "shell sin contraseña en la consola serie"),
    ("M3-PERM-001", "/bin/busybox", "high", "busybox setuid de root"),
    ("M3-PERM-001", "/usr/bin/passwd", "low", "passwd setuid (esperable)"),
    ("M3-PERM-002", "/etc/init.d/rcS", "high", "script de arranque escribible por todos"),
    ("M3-PERM-002", "/mnt/vendor/ctrl/lanzador.sh", "high", "script de appfs escribible por todos"),
    ("M3-KEY-001", "/etc/ssh/ssh_host_ed25519_key", "high", "clave de host SSH embebida"),
    ("M3-OTA-001", "/usr/bin/update.sh", "high", "descarga por HTTP"),
    ("M3-OTA-001", "/usr/bin/update.sh", "high", "instalación sin firma"),
]


def _populate(root: Path, files: list[tuple[str, str, int]], dirs: list[tuple[str, int]] = ()) -> None:
    for path, mode in dirs:
        d = root / path.lstrip("/")
        d.mkdir(parents=True, exist_ok=True)
        d.chmod(mode)
    for path, content, mode in files:
        f = root / path.lstrip("/")
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(content, encoding="utf-8")
        f.chmod(mode)


def _tool(name: str) -> str:
    found = shutil.which(name) or shutil.which(f"/usr/sbin/{name}") or shutil.which(f"/sbin/{name}")
    if not found:
        sys.exit(f"Falta {name} (paquete e2fsprogs)")
    return found


def _ext4(src: Path, out: Path, size_mib: int) -> bytes:
    subprocess.run([_tool("mke2fs"), "-q", "-F", "-t", "ext4", "-d", str(src), str(out), f"{size_mib}M"],
                   check=True)
    # Sin ser root, mke2fs guarda como propietario al usuario actual: todo pasa a root,
    # como en un firmware real (si no, el setuid de busybox no sería "de root").
    cmds = "\n".join(f"sif {p} uid 0\nsif {p} gid 0" for p in _all_paths(src))
    subprocess.run([_tool("debugfs"), "-w", "-f", "-", str(out)], input=cmds, text=True, check=True,
                   capture_output=True)
    return out.read_bytes()


def _all_paths(root: Path) -> list[str]:
    return ["/"] + ["/" + p.relative_to(root).as_posix() for p in sorted(root.rglob("*"))]


def _gpt(path: Path, parts: list[tuple[bytes, str]], sector: int = 512) -> None:
    """Imagen GPT con las particiones dadas, todas "Microsoft basic data" como en la RG35XX."""
    entries, data, lba = b"", [], 2048
    for content, name in parts:
        sectors = max(1, -(-len(content) // sector))
        entries += MS_BASIC_DATA.bytes_le + uuid.uuid4().bytes_le
        entries += struct.pack("<QQQ", lba, lba + sectors - 1, 0) + name.encode("utf-16-le").ljust(72, b"\0")
        data.append((lba * sector, content))
        lba += sectors + MiB // sector
    header = b"EFI PART" + struct.pack("<II", 0x10000, 92) + b"\0" * 8
    header += struct.pack("<QQQQ", 1, lba + 33, 34, lba) + uuid.uuid4().bytes_le
    header += struct.pack("<QIII", 2, 128, 128, 0)
    mbr = bytearray(sector)
    mbr[446 + 4] = 0xEE
    mbr[446 + 8:446 + 16] = struct.pack("<II", 1, 0xFFFFFFFF)
    mbr[510:512] = b"\x55\xaa"
    with path.open("wb") as fh:
        fh.write(bytes(mbr) + header.ljust(sector, b"\0") + entries.ljust(128 * 128, b"\0"))
        for offset, content in data:
            fh.seek(offset)
            fh.write(content)
        fh.truncate((lba + 34) * sector)


def _fat32_boot() -> bytes:
    boot = bytearray(MiB)
    boot[3:11] = b"MSDOS5.0"
    boot[0x52:0x5A] = b"FAT32   "
    boot[510:512] = b"\x55\xaa"
    return bytes(boot)


def generar(dest: Path) -> tuple[Path, Path]:
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        rootfs, appfs = tmp / "rootfs", tmp / "appfs"
        _populate(rootfs, ROOTFS, DIRS)
        _populate(appfs, APPFS)
        imagen = dest / "referencia.img"
        _gpt(imagen, [(_fat32_boot(), "boot"), (_ext4(rootfs, tmp / "rootfs.ext4", 16), "rootfs"),
                      (_ext4(appfs, tmp / "appfs.ext4", 8), "appfs")])
    esperado = dest / "esperado.json"
    esperado.write_text(json.dumps(
        [{"rule_id": r, "path": p, "severity": s, "fallo": d} for r, p, s, d in ESPERADO],
        ensure_ascii=False, indent=2), encoding="utf-8")
    return imagen, esperado


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    img, exp = generar(Path(sys.argv[1]))
    print(f"Imagen: {img}\nHallazgos esperados ({len(ESPERADO)}): {exp}")
