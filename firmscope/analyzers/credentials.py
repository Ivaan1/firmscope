"""M3 · Credenciales: cuentas sin contraseña, hashes débiles y secretos en claro."""

from __future__ import annotations

import re

from firmscope.analyzers import RootfsContext, register
from firmscope.analyzers._util import clip, code_lines, files, mask, read_text
from firmscope.findings import Finding, Severity

# Campos de contraseña que significan "cuenta bloqueada" o "contraseña en shadow".
_LOCKED_PREFIXES = ("!", "*")
_SHADOW_MARKER = "x"

# Prefijos de crypt(3) que se consideran robustos hoy.
_STRONG_HASHES = {"$5$": "SHA-256", "$6$": "SHA-512", "$y$": "yescrypt", "$gy$": "gost-yescrypt",
                  "$7$": "scrypt", "$2a$": "bcrypt", "$2b$": "bcrypt", "$2y$": "bcrypt"}
_WEAK_HASHES = {"$1$": "MD5-crypt", "$apr1$": "MD5-crypt (Apache)"}

_SHADOW_REC = "Asignar una contraseña robusta con hash SHA-512 o yescrypt, o bloquear la cuenta (passwd -l)."


def _hash_kind(field: str) -> tuple[str, bool]:
    """(nombre del algoritmo, es_débil)."""
    for prefix, name in _STRONG_HASHES.items():
        if field.startswith(prefix):
            return name, False
    for prefix, name in _WEAK_HASHES.items():
        if field.startswith(prefix):
            return name, True
    if len(field) == 13 and not field.startswith("$"):
        return "DES-crypt", True
    return "desconocido", True


def _parse_colon_file(text: str) -> list[list[str]]:
    rows = []
    for _, line in code_lines(text):
        parts = line.split(":")
        if len(parts) >= 2 and parts[0]:
            rows.append(parts)
    return rows


@register("M3-CRED-001", cwe="CWE-258, CWE-916")
def cuentas_debiles(ctx: RootfsContext) -> list[Finding]:
    """Cuentas sin contraseña, con hash débil o con el hash en /etc/passwd."""
    findings: list[Finding] = []

    uids: dict[str, int | None] = {}
    passwd = read_text(ctx, "/etc/passwd")
    for row in _parse_colon_file(passwd or ""):
        user, pw = row[0], row[1]
        uid = int(row[2]) if len(row) > 2 and row[2].isdigit() else None
        uids[user] = uid
        if uid == 0 and user != "root":
            findings.append(Finding(
                "M3-CRED-001", "M3", Severity.MEDIUM,
                f"Cuenta adicional con UID 0: {user}", "/etc/passwd",
                f"{user}:{'x' if pw == _SHADOW_MARKER else '…'}:0:…",
                description="Una cuenta distinta de root con UID 0 tiene privilegios de superusuario.",
                recommendation="Eliminar la cuenta o asignarle un UID sin privilegios.",
            ))
        if pw == _SHADOW_MARKER or pw.startswith(_LOCKED_PREFIXES):
            continue
        if pw == "":
            findings.append(Finding(
                "M3-CRED-001", "M3", Severity.CRITICAL if uid == 0 else Severity.HIGH,
                f"Cuenta sin contraseña en /etc/passwd: {user}", "/etc/passwd",
                f"{user}::{row[2] if len(row) > 2 else ''}:…",
                description="El campo de contraseña está vacío: se puede iniciar sesión sin contraseña.",
                recommendation=_SHADOW_REC,
            ))
        else:
            algo, _ = _hash_kind(pw)
            findings.append(Finding(
                "M3-CRED-001", "M3", Severity.HIGH,
                f"Hash de contraseña en /etc/passwd (legible por todos): {user}", "/etc/passwd",
                f"{user}:{mask(pw)}:… (hash {algo})",
                description="/etc/passwd es legible por cualquier usuario, así que el hash se puede "
                            "atacar por fuerza bruta sin conexión.",
                recommendation="Mover los hashes a /etc/shadow (pwconv) con permisos 0600 o 0640.",
            ))

    shadow = read_text(ctx, "/etc/shadow")
    for row in _parse_colon_file(shadow or ""):
        user, pw = row[0], row[1]
        uid = uids.get(user, 0 if user == "root" else None)
        if pw.startswith(_LOCKED_PREFIXES):
            continue
        if pw == "":
            findings.append(Finding(
                "M3-CRED-001", "M3", Severity.CRITICAL if uid == 0 else Severity.HIGH,
                f"Cuenta sin contraseña: {user}", "/etc/shadow",
                f"{user}::{':'.join(row[2:4])}…",
                description="El campo de contraseña está vacío: cualquiera con acceso a un login "
                            "(consola serie, telnet, SSH, adb) entra sin contraseña.",
                recommendation=_SHADOW_REC,
            ))
            continue
        algo, weak = _hash_kind(pw)
        if weak:
            findings.append(Finding(
                "M3-CRED-001", "M3", Severity.HIGH,
                f"Hash de contraseña débil ({algo}): {user}", "/etc/shadow",
                f"{user}:{mask(pw)}:… (hash {algo})",
                description=f"{algo} se rompe rápido con hashcat o john. Como el firmware es el mismo "
                            "en todas las unidades, la contraseña también lo es.",
                recommendation=_SHADOW_REC,
            ))
    return findings


# --------------------------------------------------------------------------
# M3-CRED-002 · Secretos en claro en scripts y ficheros de configuración
# --------------------------------------------------------------------------

_CONFIG_DIRS = ("/etc", "/root", "/home", "/opt", "/usr/local", "/mnt", "/var", "/boot", "/userdata")
_CONFIG_EXT = (".sh", ".conf", ".cfg", ".ini", ".json", ".env", ".yaml", ".yml", ".py", ".lua", ".xml")
# En código fuente solo cuenta un literal entre comillas: `self.password = password` no es un secreto.
_CODE_EXT = (".py", ".lua", ".js", ".pl", ".rb", ".php")
# Código de terceros y metadatos de paquetes: bibliotecas, documentación y scripts de dpkg.
# Sus "password =" son nombres de variables o ejemplos, no credenciales del dispositivo.
_THIRD_PARTY = ("/usr/lib/python", "/usr/local/lib/python", "/usr/lib/perl", "/usr/share/perl",
                "/usr/share/doc", "/usr/share/man", "/usr/include", "/usr/lib/node_modules",
                "/usr/share/lua", "/usr/lib/lua", "/usr/lib/ruby", "/var/lib/dpkg", "/var/log")
# Ficheros de traducción de interfaces: `Password = Contraseña` es el texto de un botón en otro
# idioma, no una credencial (250 falsos positivos en los idiomas de PPSSPP de la RG35XX Plus).
_I18N_DIRS = ("/lang/", "/langs/", "/language/", "/languages/", "/locale/", "/locales/", "/i18n/",
              "/l10n/", "/translations/", "/translation/")
_I18N_EXT = (".po", ".pot", ".mo", ".lng", ".qm", ".ts")

_KEYWORDS = r"(?:password|passwd|passphrase|pwd|psk|secret|token|api[_-]?key|access[_-]?key|auth[_-]?key)"
# clave = valor  /  "clave": "valor"  /  clave valor (wpa_supplicant, configs tipo key value)
_ASSIGN_RE = re.compile(
    rf"""(?P<key>[\w.\-]*{_KEYWORDS}[\w.\-]*)["']?\s*(?:=|:)\s*(?P<quote>["']?)(?P<value>[^\s"',;#]+)""",
    re.IGNORECASE,
)
_CHPASSWD_RE = re.compile(r"""(?P<user>[\w.\-]+):(?P<value>[^\s|'"]+)['"]?\s*\|\s*chpasswd""")
# Valores que no son secretos: variables, referencias, booleanos y similares.
_NOT_SECRET_RE = re.compile(
    r"^(?:[$%@].*|<.*>|\{.*\}|\(.*|true|false|yes|no|none|null|nil|on|off|required|optional|"
    r"files|compat|nis|ldap|systemd|sss|x|\*+|\.+|/.*|-+|[a-z_]+\(.*)$",
    re.IGNORECASE,
)
_MAX_PER_FILE = 10


def _is_candidate(path: str) -> bool:
    if path.startswith(_THIRD_PARTY) or "/__pycache__/" in path:
        return False
    lower = path.lower()
    if any(d in lower for d in _I18N_DIRS) or lower.endswith(_I18N_EXT):
        return False
    return path.startswith(tuple(d + "/" for d in _CONFIG_DIRS)) or path.lower().endswith(_CONFIG_EXT)


@register("M3-CRED-002", cwe="CWE-798")
def secretos_en_claro(ctx: RootfsContext) -> list[Finding]:
    """Contraseñas, claves WiFi y tokens escritos en claro en scripts y configs."""
    findings: list[Finding] = []
    for entry in files(ctx):
        if entry.path in ("/etc/passwd", "/etc/shadow", "/etc/group", "/etc/gshadow"):
            continue  # ya los cubre M3-CRED-001
        if not _is_candidate(entry.path):
            continue
        text = read_text(ctx, entry.path)
        if not text:
            continue
        hits = 0
        is_code = entry.path.lower().endswith(_CODE_EXT)
        for number, line in code_lines(text):
            match = _CHPASSWD_RE.search(line)
            if match:
                key, value = f"{match['user']} (chpasswd)", match["value"]
            else:
                match = _ASSIGN_RE.search(line)
                if not match:
                    continue
                key, value = match["key"], match["value"]
                if is_code and not match["quote"]:
                    continue
            if len(value) < 4 or _NOT_SECRET_RE.match(value):
                continue
            findings.append(Finding(
                "M3-CRED-002", "M3", Severity.HIGH,
                f"Secreto en claro ({key})", entry.path,
                clip(f"línea {number}: {key} = {mask(value)}"),
                description="Hay una credencial escrita en claro en el firmware. Es la misma en todas "
                            "las unidades y cualquiera que descargue el firmware puede leerla.",
                recommendation="Eliminar la credencial del firmware. Si es necesaria, generarla en el "
                               "primer arranque y guardarla por dispositivo.",
            ))
            hits += 1
            if hits >= _MAX_PER_FILE:
                break
    return findings
