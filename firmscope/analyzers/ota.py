"""M3 · Mecanismo de actualización (sustituye al módulo M4 del planteamiento inicial).

Análisis estático y heurístico de los scripts del rootfs que descargan o
instalan actualizaciones: transporte sin cifrar, TLS sin verificar e
instalación sin verificar la firma del paquete.
"""

from __future__ import annotations

import re

from firmscope.analyzers import RootfsContext, register
from firmscope.analyzers._util import clip, code_lines, files, read_text
from firmscope.findings import Finding, Severity

_SCRIPT_EXT = (".sh", ".py", ".lua", ".conf", ".cfg", ".ini", ".json")
_SCRIPT_DIRS = ("/etc", "/usr/bin", "/usr/sbin", "/usr/local", "/opt", "/bin", "/sbin", "/mnt", "/root",
                "/home", "/usr/share/update", "/userdata")

_DOWNLOAD_HTTP_RE = re.compile(r"\b(?:wget|curl)\b[^|;&]*\bhttp://\S+", re.IGNORECASE)
_TLS_OFF_RE = re.compile(r"\b(?:wget\b.*--no-check-certificate|curl\b.*(?:\s-k\b|--insecure))", re.IGNORECASE)
_UPDATE_NAME_RE = re.compile(r"(?:update|upgrade|ota|fwup|flash|swu)", re.IGNORECASE)
_UPDATE_URL_RE = re.compile(r"http://[^\s\"']*(?:update|upgrade|ota|firmware|fw)[^\s\"']*", re.IGNORECASE)
# Acciones que escriben el firmware o el sistema.
_INSTALL_RE = re.compile(
    r"\b(?:dd\s+[^|;]*of=/dev/|flashcp|flash_erase|nandwrite|mtd\s+write|ubiupdatevol|swupdate|"
    r"fw_setenv|tar\s+[^|;]*-?x[a-z]*f?\s+\S+\s+-C\s*/(?:\s|$)|unzip\s+[^|;]*-d\s*/(?:\s|$)|"
    r"rauc\s+install|mender\s+install)",
    re.IGNORECASE,
)
# Instalación desde Python, solo en ficheros de actualización (ruta con update/ota...):
# extractall("/") o tablas (paquete, "/") como las del actualizador de la RG35XX Plus.
_INSTALL_PY_RE = re.compile(
    r"""extractall\(\s*(?:path\s*=\s*)?["']/(?:usr|mnt)?/?["']|"""
    r"""\(\s*["'][^"'\s]+["']\s*,\s*["']/(?:usr|mnt)?/?["']\s*\)"""
)
_CHMOD_777_RE = re.compile(r"chmod\(?[^\n]*?\b0?o?777\b|chmod\s+(?:-R\s+)?777\b")
_DISABLE_UPDATES_RE = re.compile(r"(?:remove|purge|disable|mask)\W+(?:\S+\W+)?unattended-upgrades")
# Verificación de autenticidad (firma). Un hash solo comprueba integridad.
_SIGNATURE_RE = re.compile(
    r"openssl\s+(?:dgst|pkeyutl|rsautl|smime|cms)\b[^|;]*-verify|gpgv?\b[^|;]*--verify|\bgpgv\b|"
    r"\bsignify\b|\bminisign\b|\busign\b|swupdate\b[^|;]*-k\s|\brauc\b|\bmender\b|"
    r"nacl\.signing|\bgnupg\b|\.verify\(\s*(?:signature|sig)\b",
    re.IGNORECASE,
)
_HASH_RE = re.compile(r"\b(?:md5sum|sha1sum|sha256sum|sha512sum|crc32|hashlib)\b", re.IGNORECASE)

_REC_TLS = "Descargar solo por HTTPS con verificación del certificado."
_REC_SIGN = ("Firmar los paquetes de actualización y verificar la firma en el dispositivo antes de "
             "instalar (p. ej. swupdate con -k, RAUC o openssl dgst -verify).")


def _candidates(ctx: RootfsContext):
    for entry in files(ctx, _SCRIPT_DIRS):
        path = entry.path.lower()
        name = entry.path.rsplit("/", 1)[-1]
        if path.endswith(_SCRIPT_EXT) or "/init.d/" in path or _UPDATE_NAME_RE.search(name):
            yield entry.path


@register("M3-OTA-001", cwe="CWE-494, CWE-319, CWE-295")
def mecanismo_actualizacion(ctx: RootfsContext) -> list[Finding]:
    """Descargas por HTTP, TLS sin verificar e instalación de actualizaciones sin firma."""
    findings: list[Finding] = []
    for path in _candidates(ctx):
        text = read_text(ctx, path)
        if not text:
            continue
        lines = list(code_lines(text))
        reported_url = False
        for number, line in lines:
            if _DOWNLOAD_HTTP_RE.search(line):
                findings.append(Finding(
                    "M3-OTA-001", "M3", Severity.HIGH, "Descarga por HTTP sin cifrar", path,
                    clip(f"línea {number}: {line}"),
                    description="Un atacante en la misma red (WiFi pública, router comprometido) puede "
                                "sustituir lo que se descarga.",
                    recommendation=_REC_TLS,
                ))
            elif _TLS_OFF_RE.search(line):
                findings.append(Finding(
                    "M3-OTA-001", "M3", Severity.HIGH, "Descarga HTTPS sin verificar el certificado", path,
                    clip(f"línea {number}: {line}"),
                    description="Desactivar la verificación del certificado anula la protección de HTTPS "
                                "frente a un man-in-the-middle.",
                    recommendation=_REC_TLS,
                ))
            elif not reported_url and _UPDATE_URL_RE.search(line):
                reported_url = True
                findings.append(Finding(
                    "M3-OTA-001", "M3", Severity.MEDIUM, "URL de actualización por HTTP", path,
                    clip(f"línea {number}: {line}"),
                    description="La configuración apunta a un servidor de actualizaciones sin cifrar.",
                    recommendation=_REC_TLS,
                ))

        is_updater = bool(_UPDATE_NAME_RE.search(path))
        if is_updater:
            findings.extend(_updater_side_effects(path, lines))
        installs = [(n, text_) for n, text_ in lines
                    if _INSTALL_RE.search(text_) or (is_updater and _INSTALL_PY_RE.search(text_))]
        if not installs:
            continue
        if any(_SIGNATURE_RE.search(text_) for _, text_ in lines):
            continue
        number, line = installs[0]
        only_hash = any(_HASH_RE.search(text_) for _, text_ in lines)
        findings.append(Finding(
            "M3-OTA-001", "M3", Severity.HIGH if not only_hash else Severity.MEDIUM,
            "Actualización instalada sin verificar la firma", path,
            clip(f"línea {number}: {line}"),
            description=("El script escribe el firmware o el sistema "
                         "y no verifica ninguna firma. "
                         + ("Solo comprueba un hash, que detecta corrupción pero no un paquete "
                            "modificado por un atacante (puede recalcular el hash)."
                            if only_hash else
                            "Quien pueda colocar un paquete (tarjeta SD, descarga) "
                            "consigue ejecutar código como root.")),
            recommendation=_REC_SIGN,
        ))
    return findings


def _updater_side_effects(path: str, lines: list[tuple[int, str]]) -> list[Finding]:
    """Efectos de un actualizador que debilitan el sistema que deja instalado."""
    findings = []
    chmods = [(n, line) for n, line in lines if _CHMOD_777_RE.search(line)]
    if chmods:
        number, line = chmods[0]
        findings.append(Finding(
            "M3-OTA-001", "M3", Severity.MEDIUM, "El actualizador deja ficheros escribibles por todos (777)", path,
            clip(f"línea {number}: {line}" + (f" (y {len(chmods) - 1} más)" if len(chmods) > 1 else "")),
            description="El proceso de actualización aplica permisos 777: cualquier usuario puede modificar "
                        "después lo instalado, y si son scripts o binarios que ejecuta root, escalar privilegios.",
            recommendation="Instalar con permisos mínimos (0755 para ejecutables, 0644 para el resto).",
        ))
    for number, line in lines:
        if _DISABLE_UPDATES_RE.search(line):
            findings.append(Finding(
                "M3-OTA-001", "M3", Severity.MEDIUM, "El actualizador desactiva las actualizaciones de seguridad",
                path, clip(f"línea {number}: {line}"),
                description="Desinstala o desactiva unattended-upgrades: el sistema deja de recibir los "
                            "parches de seguridad de la distribución.",
                recommendation="No desactivar las actualizaciones de seguridad o proporcionarlas por otra vía.",
            ))
            break
    return findings
