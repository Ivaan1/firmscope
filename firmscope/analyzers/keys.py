"""M3 · Claves privadas y claves de host embebidas en el firmware."""

from __future__ import annotations

import re

from firmscope.analyzers import RootfsContext, register
from firmscope.analyzers._util import basename, files
from firmscope.findings import Finding, Severity

_MAX_BYTES = 4 * 1024 * 1024
# Una clave de verdad: cabecera, (cabeceras PEM opcionales), cuerpo en base64 y el END que cierra.
# Muchos binarios (ssh, libgnutls, magic.mgc...) contienen solo el texto de la cabecera porque
# saben leer claves; eso no es una clave embebida.
_PEM_RE = re.compile(
    rb"-----BEGIN ((?:[A-Z0-9]+ )*PRIVATE KEY)-----\r?\n"
    rb"(?:[A-Za-z-]+:[^\r\n]*\r?\n)*\r?\n?"
    rb"(?:[A-Za-z0-9+/=]{16,}\r?\n){1,}[A-Za-z0-9+/=]*\r?\n?"
    rb"-----END \1-----"
)
# Claves de host de dropbear: formato binario propio, se reconocen por el nombre.
_DROPBEAR_KEY_RE = re.compile(r"^/etc/dropbear/dropbear_\w+_host_key$")
# Rutas donde suelen estar claves de ejemplo o de tests de bibliotecas.
_LOW_RISK_PARTS = ("/test/", "/tests/", "/testdata/", "/doc/", "/docs/", "/example", "/share/doc/",
                   "/selftest/", "/test_", "/_test")

_DESCRIPTION = ("La clave privada va dentro del firmware, así que es la misma en todas las unidades "
                "y cualquiera que descargue el firmware la tiene.")
_HOST_KEY = ("Si es una clave de host SSH, todas las consolas comparten identidad y se puede suplantar "
             "a cualquiera de ellas (man-in-the-middle).")
_RECOMMENDATION = "Eliminar la clave del firmware y generar claves únicas en el primer arranque."


@register("M3-KEY-001", cwe="CWE-321")
def claves_privadas(ctx: RootfsContext) -> list[Finding]:
    """Claves privadas PEM/OpenSSH y claves de host de dropbear."""
    findings: list[Finding] = []
    for entry in files(ctx):
        if _DROPBEAR_KEY_RE.match(entry.path):
            findings.append(Finding(
                "M3-KEY-001", "M3", Severity.HIGH, f"Clave de host de dropbear: {basename(entry.path)}",
                entry.path, "clave de host dropbear (formato binario)",
                description=f"{_DESCRIPTION} {_HOST_KEY}", recommendation=_RECOMMENDATION,
            ))
            continue
        if "/__pycache__/" in entry.path:
            continue  # bytecode compilado de un .py que ya se analiza
        data = ctx.read(entry.path, max_bytes=_MAX_BYTES)
        if not data or b"PRIVATE KEY-----" not in data:
            continue
        kinds = sorted({m.group(1).decode() for m in _PEM_RE.finditer(data)})
        if not kinds:
            continue
        encrypted = all("ENCRYPTED" in k for k in kinds) or b"Proc-Type: 4,ENCRYPTED" in data
        low_risk = any(part in entry.path.lower() for part in _LOW_RISK_PARTS)
        if low_risk:
            severity = Severity.LOW
        elif encrypted:
            severity = Severity.MEDIUM
        else:
            severity = Severity.HIGH
        description = _DESCRIPTION
        if "ssh" in entry.path.lower():
            description += " " + _HOST_KEY
        if encrypted:
            description += " La clave está cifrada; el riesgo depende de la robustez de la contraseña."
        if low_risk:
            description += " La ruta sugiere que es una clave de ejemplo o de tests."
        findings.append(Finding(
            "M3-KEY-001", "M3", severity, f"Clave privada embebida ({', '.join(kinds)})", entry.path,
            # Solo la cabecera: el cuerpo de la clave nunca va al informe.
            " / ".join(f"-----BEGIN {k}-----" for k in kinds),
            description=description, recommendation=_RECOMMENDATION,
        ))
    return findings
