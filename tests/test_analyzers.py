"""Tests de las reglas de M3 sobre rootfs sintéticos."""

from __future__ import annotations

from pathlib import Path

import pytest

from firmscope.analyzers import REGISTRY, RootfsContext, credentials, keys, ota, permissions, services
from firmscope.findings import Severity
from firmscope.metadata import SOURCE_DEBUGFS, SOURCE_LSTAT, FileMeta, RootfsMetadata, lstat_metadata

# Clave de prueba generada solo para este test (no pertenece a ningún sistema).
FAKE_BODY = "b3BlbnNzaC1rZXktdjEAAAAABG5vbmUAAAAEbm9uZQAAAAAAAAABAAAAMwAAAAtzc2gtZW\n" * 3
FAKE_KEY = "-----BEGIN OPENSSH PRIVATE KEY-----\n" + FAKE_BODY + "-----END OPENSSH PRIVATE KEY-----\n"


def ctx_for(root: Path) -> RootfsContext:
    return RootfsContext(root, lstat_metadata(root))


def write(root: Path, path: str, content: str) -> None:
    target = root / path.lstrip("/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def rules(findings, rule_id):
    return [f for f in findings if f.rule_id == rule_id]


def test_reglas_registradas():
    assert set(REGISTRY) == {
        "M3-CRED-001", "M3-CRED-002", "M3-SVC-001", "M3-SVC-002",
        "M3-PERM-001", "M3-PERM-002", "M3-KEY-001", "M3-OTA-001",
    }


# ---------------------------------------------------------------- CRED-001

def test_root_sin_contrasena_es_critico(rootfs):
    # El rootfs del conftest trae "root::" en /etc/shadow.
    findings = credentials.cuentas_debiles(ctx_for(rootfs))
    assert len(findings) == 1
    assert findings[0].severity is Severity.CRITICAL
    assert findings[0].path == "/etc/shadow"


def test_hash_md5_y_des_son_debiles(rootfs):
    write(rootfs, "/etc/passwd", "root:x:0:0::/root:/bin/sh\nuser:x:1000:1000::/home/user:/bin/sh\n")
    write(rootfs, "/etc/shadow", "root:$1$abcd$0123456789abcdefghijkl:1::::::\nuser:abJnggxhB/yWI:1::::::\n")
    findings = credentials.cuentas_debiles(ctx_for(rootfs))
    titles = sorted(f.title for f in findings)
    assert titles == ["Hash de contraseña débil (DES-crypt): user", "Hash de contraseña débil (MD5-crypt): root"]
    # El hash no aparece completo en el informe.
    assert all("0123456789abcdef" not in f.evidence for f in findings)


def test_hash_robusto_y_cuentas_bloqueadas_no_generan_hallazgos(rootfs):
    write(rootfs, "/etc/shadow", "root:$6$salt$hash:1::::::\ndaemon:*:1::::::\nftp:!:1::::::\n")
    assert credentials.cuentas_debiles(ctx_for(rootfs)) == []


def test_hash_en_passwd_y_uid0_extra(rootfs):
    write(rootfs, "/etc/passwd", "root:$1$x$yyyyyyyy:0:0::/root:/bin/sh\ntoor:x:0:0::/root:/bin/sh\n")
    write(rootfs, "/etc/shadow", "toor:$6$s$h:1::::::\n")
    titles = {f.title for f in credentials.cuentas_debiles(ctx_for(rootfs))}
    assert "Hash de contraseña en /etc/passwd (legible por todos): root" in titles
    assert "Cuenta adicional con UID 0: toor" in titles


# ---------------------------------------------------------------- CRED-002

def test_secretos_en_claro(rootfs):
    write(rootfs, "/etc/wpa_supplicant.conf", 'network={\n  ssid="casa"\n  psk="SuperSecreta123"\n}\n')
    write(rootfs, "/etc/init.d/S99setpw", "#!/bin/sh\necho 'root:anbernic' | chpasswd\n")
    write(rootfs, "/opt/app/config.json", '{"api_key": "AKIA1234567890"}\n')
    findings = credentials.secretos_en_claro(ctx_for(rootfs))
    paths = sorted(f.path for f in findings)
    assert paths == ["/etc/init.d/S99setpw", "/etc/wpa_supplicant.conf", "/opt/app/config.json"]
    # El valor nunca aparece completo.
    for secret in ("SuperSecreta123", "anbernic", "AKIA1234567890"):
        assert all(secret not in f.evidence for f in findings)


def test_secretos_ignora_variables_comentarios_y_nsswitch(rootfs):
    write(rootfs, "/etc/nsswitch.conf", "passwd: files\nshadow: files\n")
    write(rootfs, "/etc/app.conf", "# password=ejemplo123\npassword=$APP_PASSWORD\ntoken=${TOKEN}\npassword=\n")
    write(rootfs, "/usr/share/doc/README", "password=nomeinteresa\n")  # fuera de las rutas de config
    assert credentials.secretos_en_claro(ctx_for(rootfs)) == []


# ---------------------------------------------------------------- SVC-001

def test_servicios_remotos_en_arranque(rootfs):
    write(rootfs, "/etc/init.d/S50telnet", "#!/bin/sh\ntelnetd -l /bin/sh\n")
    write(rootfs, "/etc/init.d/S60dropbear", "#!/bin/sh\n/usr/sbin/dropbear -R\n")
    write(rootfs, "/etc/init.d/S70adb", "#!/bin/sh\nsetprop service.adb.tcp.port 5555\nadbd &\n")
    findings = services.servicios_remotos(ctx_for(rootfs))
    by_title = {f.title: f.severity for f in findings}
    assert by_title["Telnet sin autenticación en el arranque: telnetd -l sh"] is Severity.CRITICAL
    assert by_title["Servicio remoto en el arranque: dropbear"] is Severity.MEDIUM
    assert by_title["Servicio remoto en el arranque: adbd"] is Severity.HIGH
    assert by_title["adb accesible por red (TCP)"] is Severity.HIGH


def test_telnet_con_login_es_alta_y_sin_login_critica(rootfs):
    # Líneas reales del firmware de Miyoo Mini Plus: rcS con "-l sh" y /etc/profile sin -l
    write(rootfs, "/etc/init.d/rcS", "#!/bin/sh\ntelnetd -l sh\n")
    write(rootfs, "/etc/profile", "busybox telnetd&\n")
    write(rootfs, "/etc/init.d/S50tel", "#!/bin/sh\ntelnetd -l /bin/login\n")
    found = {(f.path, f.severity) for f in services.servicios_remotos(ctx_for(rootfs))}
    assert ("/etc/init.d/rcS", Severity.CRITICAL) in found
    assert ("/etc/profile", Severity.HIGH) in found
    assert ("/etc/init.d/S50tel", Severity.HIGH) in found
    critical = next(f for f in services.servicios_remotos(ctx_for(rootfs)) if f.severity is Severity.CRITICAL)
    assert critical.cwe == "CWE-306, CWE-319"


def test_servicios_no_confunde_nombres_ni_comentarios(rootfs):
    write(rootfs, "/etc/init.d/S50web", "#!/bin/sh\n# telnetd desactivado\nlighttpd -f /etc/lighttpd.conf\n"
                                       "cp /etc/ssh/sshd_config /tmp/\n")
    titles = [f.title for f in services.servicios_remotos(ctx_for(rootfs))]
    assert titles == ["Servicio remoto en el arranque: lighttpd"]


# ---------------------------------------------------------------- SVC-002

@pytest.mark.parametrize("line", [
    "ttyS0::respawn:/bin/sh",
    "::askfirst:-/bin/sh",
    "ttyS0::respawn:/sbin/getty -n -l /bin/sh -L 115200 ttyS0",
    "console::respawn:/bin/login -f root",
])
def test_consola_con_shell_sin_login(rootfs, line):
    write(rootfs, "/etc/inittab", f"::sysinit:/etc/init.d/rcS\n{line}\n")
    findings = services.consola_sin_login(ctx_for(rootfs))
    assert len(findings) == 1 and findings[0].severity is Severity.MEDIUM


@pytest.mark.parametrize("line", [
    "ttyS0::respawn:/sbin/getty -L 115200 ttyS0 vt100",
    "::sysinit:/bin/sh /etc/init.d/rcS",
    "::respawn:/bin/sh /usr/bin/launcher.sh",
])
def test_consola_con_login_normal_no_es_hallazgo(rootfs, line):
    write(rootfs, "/etc/inittab", f"{line}\n")
    assert services.consola_sin_login(ctx_for(rootfs)) == []


def test_autologin_systemd(rootfs):
    write(rootfs, "/etc/systemd/system/serial-getty@ttyS0.service.d/override.conf",
          "[Service]\nExecStart=\nExecStart=-/sbin/agetty --autologin root -L 115200 %I\n")
    assert len(services.consola_sin_login(ctx_for(rootfs))) == 1


# ---------------------------------------------------------------- PERM-001 / PERM-002
# Se construyen los metadatos a mano: así el test no depende de chmod
# (en Windows no existen setuid ni permisos de "otros").

def meta_ctx(tmp_path: Path, entries: list[FileMeta], owners_known: bool = True) -> RootfsContext:
    meta = RootfsMetadata(source=SOURCE_DEBUGFS if owners_known else SOURCE_LSTAT)
    meta.entries = {e.path: e for e in entries}
    return RootfsContext(tmp_path, meta)


def test_setuid_clasifica_por_binario(tmp_path):
    ctx = meta_ctx(tmp_path, [
        FileMeta("/bin/busybox", "file", 0o4755, 0, 0),
        FileMeta("/bin/su", "file", 0o4755, 0, 0),
        FileMeta("/usr/bin/vendor_tool", "file", 0o4755, 0, 0),
        FileMeta("/usr/bin/juego", "file", 0o4755, 1000, 1000),
        FileMeta("/usr/bin/normal", "file", 0o0755, 0, 0),
    ])
    sev = {f.path: f.severity for f in permissions.binarios_setuid(ctx)}
    assert sev == {
        "/bin/busybox": Severity.HIGH,
        "/bin/su": Severity.LOW,
        "/usr/bin/vendor_tool": Severity.MEDIUM,
        "/usr/bin/juego": Severity.LOW,  # setuid de un usuario sin privilegios
    }


def test_setuid_sin_propietarios_lo_indica(tmp_path):
    ctx = meta_ctx(tmp_path, [FileMeta("/bin/busybox", "file", 0o4755)], owners_known=False)
    (finding,) = permissions.binarios_setuid(ctx)
    assert "propietario desconocido" in finding.evidence
    assert finding.evidence.startswith("-rwsr-xr-x")


def test_escribibles_por_todos(tmp_path):
    ctx = meta_ctx(tmp_path, [
        FileMeta("/etc/init.d/rcS", "file", 0o0777, 0, 0),
        FileMeta("/mnt/sdcard/roms", "dir", 0o0777, 0, 0),
        FileMeta("/tmp", "dir", 0o1777, 0, 0),
        FileMeta("/var/tmp/x", "file", 0o0666, 0, 0),
        FileMeta("/data/compartido", "dir", 0o1777, 0, 0),
        FileMeta("/bin/sh", "symlink", 0o0777, 0, 0, "busybox"),
    ])
    sev = {f.path: f.severity for f in permissions.escribibles_por_todos(ctx)}
    assert sev == {"/etc/init.d/rcS": Severity.HIGH, "/mnt/sdcard/roms": Severity.MEDIUM}


def test_escribibles_limita_hallazgos(tmp_path):
    entries = [FileMeta(f"/data/f{i}", "file", 0o0666) for i in range(150)]
    findings = permissions.escribibles_por_todos(meta_ctx(tmp_path, entries))
    assert len(findings) == 101
    assert findings[-1].severity is Severity.INFO and "50 rutas más" in findings[-1].evidence


# ---------------------------------------------------------------- KEY-001

def test_clave_privada_embebida(rootfs):
    write(rootfs, "/etc/ssh/ssh_host_ed25519_key", FAKE_KEY)
    write(rootfs, "/usr/lib/python3/test/keycert.pem", FAKE_KEY.replace("OPENSSH ", ""))
    (rootfs / "etc/dropbear").mkdir()
    (rootfs / "etc/dropbear/dropbear_rsa_host_key").write_bytes(b"\x00\x00\x00\x07ssh-rsa")
    findings = keys.claves_privadas(ctx_for(rootfs))
    sev = {f.path: f.severity for f in findings}
    assert sev == {
        "/etc/ssh/ssh_host_ed25519_key": Severity.HIGH,
        "/usr/lib/python3/test/keycert.pem": Severity.LOW,
        "/etc/dropbear/dropbear_rsa_host_key": Severity.HIGH,
    }
    # El cuerpo de la clave no llega al informe.
    assert all("b3BlbnNzaC1rZXkt" not in f.evidence for f in findings)


def test_clave_cifrada_es_media(rootfs):
    pem = "-----BEGIN ENCRYPTED PRIVATE KEY-----\n" + FAKE_BODY + "-----END ENCRYPTED PRIVATE KEY-----\n"
    write(rootfs, "/opt/app/key.pem", pem)
    (finding,) = keys.claves_privadas(ctx_for(rootfs))
    assert finding.severity is Severity.MEDIUM


def test_certificado_publico_no_es_hallazgo(rootfs):
    write(rootfs, "/etc/ssl/certs/ca.pem", "-----BEGIN CERTIFICATE-----\nAAAA\n-----END CERTIFICATE-----\n")
    assert keys.claves_privadas(ctx_for(rootfs)) == []


# ---------------------------------------------------------------- OTA-001

def test_actualizacion_http_sin_firma(rootfs):
    write(rootfs, "/usr/bin/update.sh",
          "#!/bin/sh\nwget http://update.example.com/fw.img -O /tmp/fw.img\n"
          "dd if=/tmp/fw.img of=/dev/mmcblk0p2 bs=1M\n")
    titles = sorted(f.title for f in ota.mecanismo_actualizacion(ctx_for(rootfs)))
    assert titles == ["Actualización instalada sin verificar la firma", "Descarga por HTTP sin cifrar"]


def test_actualizacion_con_solo_hash_es_media(rootfs):
    write(rootfs, "/usr/bin/ota_install",
          "#!/bin/sh\nsha256sum -c /tmp/fw.sha256 || exit 1\nflashcp /tmp/fw.bin /dev/mtd3\n")
    (finding,) = ota.mecanismo_actualizacion(ctx_for(rootfs))
    assert finding.severity is Severity.MEDIUM and "hash" in finding.description


def test_actualizacion_firmada_no_es_hallazgo(rootfs):
    write(rootfs, "/usr/bin/update.sh",
          "#!/bin/sh\ncurl -fsSL https://update.example.com/fw.swu -o /tmp/fw.swu\n"
          "swupdate -k /etc/swupdate/public.pem -i /tmp/fw.swu\n")
    assert ota.mecanismo_actualizacion(ctx_for(rootfs)) == []


def test_tls_sin_verificar(rootfs):
    write(rootfs, "/etc/init.d/S90check", "#!/bin/sh\ncurl -k https://api.example.com/version\n")
    (finding,) = ota.mecanismo_actualizacion(ctx_for(rootfs))
    assert finding.title == "Descarga HTTPS sin verificar el certificado"


def test_todas_las_reglas_tienen_cwe_y_llega_al_hallazgo(rootfs):
    from firmscope.analyzers import run_analyzers

    assert all(a.cwe.startswith("CWE-") for a in REGISTRY.values())
    findings, errors = run_analyzers([ctx_for(rootfs)])
    assert not errors
    (finding,) = rules(findings, "M3-CRED-001")
    assert finding.cwe == "CWE-258, CWE-916"


# ---------------------------------------------------- falsos positivos vistos en la RG35XX Plus

def test_binario_que_solo_contiene_la_cabecera_no_es_una_clave(rootfs):
    # ssh, libgnutls o magic.mgc contienen el texto de la cabecera porque saben leer claves.
    (rootfs / "usr/bin/ssh").write_bytes(b"\x7fELF\x00-----BEGIN OPENSSH PRIVATE KEY-----\x00%s\x00"
                                        b"-----END OPENSSH PRIVATE KEY-----\x00")
    assert keys.claves_privadas(ctx_for(rootfs)) == []


def test_claves_de_tests_de_bibliotecas_son_bajas_y_se_ignora_pycache(rootfs):
    base = "/usr/lib/python3/dist-packages/Cryptodome/SelfTest/Signature"
    write(rootfs, f"{base}/test_pss.py", 'KEY = """' + FAKE_KEY + '"""\n')
    write(rootfs, f"{base}/__pycache__/test_pss.cpython-310.pyc", FAKE_KEY)
    (finding,) = keys.claves_privadas(ctx_for(rootfs))
    assert finding.path.endswith("test_pss.py") and finding.severity is Severity.LOW


def test_secretos_ignora_codigo_de_bibliotecas_y_variables_en_codigo(rootfs):
    write(rootfs, "/usr/lib/python3/dist-packages/requests/auth.py", 'password = "literal123"\n')
    write(rootfs, "/var/lib/dpkg/info/x.postinst", "passwd = 'abc123456'\n")
    write(rootfs, "/opt/app/login.py", "self.password = password\ntoken = get_token()\n")
    assert credentials.secretos_en_claro(ctx_for(rootfs)) == []
    write(rootfs, "/opt/app/login.py", 'API_KEY = "sk_live_123456789"\n')
    (finding,) = credentials.secretos_en_claro(ctx_for(rootfs))
    assert finding.path == "/opt/app/login.py"


def test_scripts_escribibles_por_todos_son_altos_y_el_limite_no_oculta_los_graves(tmp_path):
    entries = [FileMeta(f"/data/a{i:03}", "file", 0o0666) for i in range(150)]
    entries.append(FileMeta("/mnt/mod/ctrl/autocore.sh", "file", 0o0777, 0, 0))
    findings = permissions.escribibles_por_todos(meta_ctx(tmp_path, entries))
    assert findings[0].path == "/mnt/mod/ctrl/autocore.sh" and findings[0].severity is Severity.HIGH
    assert findings[0].title == "Script o biblioteca escribible por todos"


def test_ssh_habilitado_en_systemd(rootfs):
    wants = rootfs / "etc/systemd/system/multi-user.target.wants"
    wants.mkdir(parents=True)
    (wants / "ssh.service").write_text("[Unit]\n")
    (finding,) = services.servicios_remotos(ctx_for(rootfs))
    assert finding.title == "Servicio remoto habilitado en systemd: ssh.service"


def test_actualizador_python_como_el_de_la_rg35xx(rootfs):
    # Patrón del actualizador de fábrica de la RG35XX Plus (/mnt/mod/update/mod/update.py)
    write(rootfs, "/mnt/mod/update/mod/update.py",
          "import zipfile, subprocess, os\n"
          "dep_files = [\n    (\"mnt.dep\", \"/\"),\n    (\"usr.dep\", \"/\")\n]\n"
          "os.chmod(bin_file, 0o777)\n"
          "subprocess.run([\"apt\", \"-y\", \"remove\", \"unattended-upgrades\"])\n")
    titles = sorted(f.title for f in ota.mecanismo_actualizacion(ctx_for(rootfs)))
    assert titles == [
        "Actualización instalada sin verificar la firma",
        "El actualizador deja ficheros escribibles por todos (777)",
        "El actualizador desactiva las actualizaciones de seguridad",
    ]


def test_tuplas_a_la_raiz_fuera_de_un_actualizador_no_son_hallazgo(rootfs):
    write(rootfs, "/usr/bin/tool.py", 'MOUNTS = [("rootfs", "/")]\n')
    assert ota.mecanismo_actualizacion(ctx_for(rootfs)) == []


def test_actualizador_python_con_firma_no_es_hallazgo(rootfs):
    write(rootfs, "/opt/ota/update.py",
          'from nacl.signing import VerifyKey\nVerifyKey(k).verify(data)\nz.extractall("/")\n')
    assert ota.mecanismo_actualizacion(ctx_for(rootfs)) == []


def test_secretos_ignora_ficheros_de_traduccion(rootfs):
    # Visto en la RG35XX Plus: los idiomas de PPSSPP (/mnt/vendor/deep/ppsspp/assets/lang/*.ini)
    base = "/mnt/vendor/deep/ppsspp/assets/lang"
    write(rootfs, f"{base}/es_ES.ini", "[Dialog]\nPassword = Contraseña\npassword. = Falsch\n")
    write(rootfs, "/opt/app/locale/es/messages.po", 'msgid "password"\nmsgstr "contraseña"\npassword = secreta123\n')
    write(rootfs, "/opt/app/lang/fr.ini", "Password=MotDePasse\n")
    assert credentials.secretos_en_claro(ctx_for(rootfs)) == []
    # Un fichero de configuración normal sigue detectándose
    write(rootfs, "/opt/app/config.ini", "password = Secreta123\n")
    (finding,) = credentials.secretos_en_claro(ctx_for(rootfs))
    assert finding.path == "/opt/app/config.ini"
