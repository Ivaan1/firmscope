"""M3 · Servicios: accesos remotos que arrancan solos y consolas sin contraseña."""

from __future__ import annotations

import re

from firmscope.analyzers import RootfsContext, register
from firmscope.analyzers._util import basename, clip, code_lines, files, read_text
from firmscope.findings import Finding, Severity

# Ficheros y directorios desde los que se arrancan servicios.
_BOOT_DIRS = ("/etc/init.d", "/etc/rc.d", "/etc/systemd/system", "/etc/xinetd.d", "/etc/runit",
              "/etc/sv", "/etc/s6", "/etc/supervisor") + tuple(f"/etc/rc{n}.d" for n in "0123456S")
_BOOT_FILES = ("/etc/inittab", "/etc/rc.local", "/etc/inetd.conf", "/etc/profile")

# servicio -> (severidad, por qué es un riesgo)
_SERVICES: dict[str, tuple[Severity, str]] = {
    "telnetd": (Severity.HIGH, "Telnet transmite la sesión y las credenciales sin cifrar."),
    "utelnetd": (Severity.HIGH, "Telnet transmite la sesión y las credenciales sin cifrar."),
    "adbd": (Severity.HIGH, "adb da una shell (a menudo como root) a quien esté en la red o conecte un cable USB."),
    "vsftpd": (Severity.HIGH, "FTP transmite credenciales y ficheros sin cifrar."),
    "ftpd": (Severity.HIGH, "FTP transmite credenciales y ficheros sin cifrar."),
    "dropbear": (Severity.MEDIUM, "Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host."),
    "sshd": (Severity.MEDIUM, "Servidor SSH expuesto: el riesgo depende de las credenciales y claves de host."),
    "smbd": (Severity.MEDIUM, "Compartición SMB expuesta en la red."),
    "httpd": (Severity.MEDIUM, "Servidor web expuesto en la red."),
    "lighttpd": (Severity.MEDIUM, "Servidor web expuesto en la red."),
    "nginx": (Severity.MEDIUM, "Servidor web expuesto en la red."),
    "rsyncd": (Severity.MEDIUM, "Servicio rsync expuesto en la red."),
    "tcpsvd": (Severity.MEDIUM, "Superservidor de BusyBox que publica un servicio TCP."),
}
# Unidades de systemd cuyo nombre no coincide con el del demonio (Debian/Ubuntu: ssh.service).
_UNIT_ALIASES = {"ssh": "sshd", "telnet": "telnetd", "adb": "adbd", "android-tools-adbd": "adbd"}
_SERVICE_RE = re.compile(r"(?<![\w.-])(" + "|".join(sorted(_SERVICES, key=len, reverse=True)) + r")(?![\w-])")
# telnetd -l <shell>: el demonio lanza directamente una shell, sin pedir usuario ni contraseña.
_TELNET_SHELL_RE = re.compile(r"(?:^|\s)-l\s*(?:/usr)?(?:/bin/)?(?:ba|a|z|da)?sh(?![\w-])")
_ADB_TCP_RE = re.compile(r"service\.adb\.tcp\.port|adb\s+tcpip|adbd.*-\s*tcp", re.IGNORECASE)


def _boot_files(ctx: RootfsContext):
    for entry in files(ctx, _BOOT_DIRS):
        yield entry.path
    for path in _BOOT_FILES:
        meta = ctx.meta.get(path)
        if meta is not None and meta.kind == "file":
            yield path


@register("M3-SVC-001", cwe="CWE-1188, CWE-319")
def servicios_remotos(ctx: RootfsContext) -> list[Finding]:
    """Servicios de acceso remoto que se lanzan en el arranque."""
    findings: list[Finding] = []
    seen: set[tuple[str, str]] = set()

    for path in _boot_files(ctx):
        text = read_text(ctx, path)
        if not text:
            continue
        for number, line in code_lines(text):
            if _ADB_TCP_RE.search(line) and (path, "adb-tcp") not in seen:
                seen.add((path, "adb-tcp"))
                findings.append(Finding(
                    "M3-SVC-001", "M3", Severity.HIGH, "adb accesible por red (TCP)", path,
                    clip(f"línea {number}: {line}"),
                    description="adb en modo TCP da una shell a cualquiera en la misma red WiFi, sin cable.",
                    recommendation="Desactivar adb por red; si hace falta para depurar, solo por USB y bajo demanda.",
                ))
            for match in _SERVICE_RE.finditer(line):
                name = match.group(1)
                if (path, name) in seen:
                    continue
                seen.add((path, name))
                severity, why = _SERVICES[name]
                title = f"Servicio remoto en el arranque: {name}"
                cwe = ""  # vacío = los CWE de la regla
                if name in ("telnetd", "utelnetd") and _TELNET_SHELL_RE.search(line[match.end():]):
                    severity = Severity.CRITICAL
                    cwe = "CWE-306, CWE-319"
                    title = f"Telnet sin autenticación en el arranque: {name} -l sh"
                    why = ("telnetd lanza directamente una shell (normalmente de root) sin pedir usuario "
                           "ni contraseña: cualquiera en la misma red obtiene root (CWE-306).")
                findings.append(Finding(
                    "M3-SVC-001", "M3", severity, title, path,
                    clip(f"línea {number}: {line}"),
                    description=why,
                    recommendation="Desactivar el servicio por defecto o dejar que el usuario lo active, "
                                   "con credenciales propias de cada dispositivo.",
                    cwe=cwe,
                ))

    # systemd: un servicio está habilitado si hay un enlace en algún *.wants/
    for entry in ctx.entries():
        if ".wants/" not in entry.path or not entry.path.startswith("/etc/systemd/"):
            continue
        unit = basename(entry.path)
        match = _SERVICE_RE.search(unit)
        name = match.group(1) if match else _UNIT_ALIASES.get(unit.split("@")[0].rsplit(".", 1)[0])
        if not name or (entry.path, name) in seen:
            continue
        severity, why = _SERVICES[name]
        findings.append(Finding(
            "M3-SVC-001", "M3", severity, f"Servicio remoto habilitado en systemd: {unit}", entry.path,
            f"{entry.path} -> {entry.link_target or '?'}",
            description=why,
            recommendation="Deshabilitar la unidad (systemctl disable) en la imagen de fábrica.",
        ))
    return findings


# --------------------------------------------------------------------------
# M3-SVC-002 · Consola (serie o local) con shell de root sin contraseña
# --------------------------------------------------------------------------

# Una shell interactiva como proceso completo: "/bin/sh", "-/bin/sh", "/bin/bash -l"...
# ("/bin/sh /etc/init.d/rcS" ejecuta un script y no es una shell interactiva).
_SHELL_CMD_RE = re.compile(r"^-?(?:/usr)?(?:/bin/)?(?:ba|a|z|da)?sh(?:\s+-\w+)*$")
# getty -n -l /bin/sh (no pide usuario y lanza una shell), --autologin root, login -f root
_AUTOLOGIN_RE = re.compile(
    r"(?:--autologin|-a)\s+root|login\s+-f\s+root|"
    r"(?=.*(?:^|\s)-n(?:\s|$))(?=.*-l\s*\S*sh(?:\s|$))"
)


def _inittab_findings(text: str) -> list[Finding]:
    findings = []
    for number, line in code_lines(text):
        parts = line.split(":", 3)
        if len(parts) != 4:
            continue
        tty, _, action, process = parts
        if action not in ("respawn", "askfirst"):
            continue
        process = process.strip()
        if not (_SHELL_CMD_RE.match(process) or _AUTOLOGIN_RE.search(process)):
            continue
        where = tty or "consola por defecto"
        findings.append(Finding(
            "M3-SVC-002", "M3", Severity.MEDIUM, f"Shell sin contraseña en la consola ({where})", "/etc/inittab",
            clip(f"línea {number}: {line}"),
            description="El arranque abre una shell (normalmente de root) en la consola sin pedir "
                        "contraseña. Con acceso físico al puerto serie (UART) se obtiene root.",
            recommendation="Lanzar getty/login en la consola en lugar de una shell, "
                           "o desactivar la consola serie en producción.",
        ))
    return findings


@register("M3-SVC-002", cwe="CWE-306")
def consola_sin_login(ctx: RootfsContext) -> list[Finding]:
    """Shell de root sin contraseña en consola serie o local (inittab, getty, systemd)."""
    findings: list[Finding] = []
    inittab = read_text(ctx, "/etc/inittab")
    if inittab:
        findings.extend(_inittab_findings(inittab))

    for entry in files(ctx, ("/etc/systemd", "/lib/systemd/system", "/usr/lib/systemd/system")):
        if "getty" not in entry.path:
            continue
        text = read_text(ctx, entry.path)
        for number, line in code_lines(text or ""):
            if line.startswith("ExecStart") and re.search(r"--autologin\s+root|-a\s+root", line):
                findings.append(Finding(
                    "M3-SVC-002", "M3", Severity.MEDIUM, "Inicio de sesión automático como root", entry.path,
                    clip(f"línea {number}: {line}"),
                    description="getty inicia sesión como root sin pedir contraseña.",
                    recommendation="Quitar --autologin root de la unidad de getty.",
                ))
    return findings
