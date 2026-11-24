"""M3 · Permisos: binarios setuid/setgid y ficheros escribibles por todos.

Usan solo los metadatos (`ctx.entries()`), que en rootfs ext4 vienen de debugfs
porque tsk_recover pierde los permisos al extraer.
"""

from __future__ import annotations

from firmscope.analyzers import RootfsContext, register
from firmscope.analyzers._util import basename
from firmscope.findings import Finding, Severity
from firmscope.metadata import FileMeta

# Binarios que suelen ser setuid en cualquier distribución (riesgo bajo).
_EXPECTED_SUID = {"su", "passwd", "ping", "ping6", "mount", "umount", "sudo", "newgrp", "chsh", "chfn",
                  "gpasswd", "pkexec", "fusermount", "fusermount3", "traceroute", "traceroute6",
                  "dbus-daemon-launch-helper", "Xorg.wrap", "unix_chkpwd", "crontab", "at"}
# Binarios con los que un setuid da root directamente (lista basada en GTFOBins).
_DANGEROUS_SUID = {"busybox", "sh", "bash", "ash", "dash", "zsh", "find", "vi", "vim", "nano", "less",
                   "more", "awk", "gawk", "nawk", "python", "python2", "python3", "perl", "lua", "env",
                   "cp", "mv", "tar", "nmap", "dd", "tee", "chmod", "chown", "nc", "netcat", "socat",
                   "gdb", "strace", "ld.so", "cat", "sed", "head", "tail", "xxd", "base64", "systemctl"}

_MAX_FINDINGS = 100


def _owner(entry: FileMeta, ctx: RootfsContext) -> str:
    if not ctx.meta.owners_known or entry.uid is None:
        return "propietario desconocido"
    return f"uid={entry.uid} gid={entry.gid}"


def _suid_severity(entry: FileMeta) -> Severity:
    name = basename(entry.path)
    stem = name.split(".")[0] if not name.startswith("ld") else name
    if name in _DANGEROUS_SUID or stem in _DANGEROUS_SUID or stem.startswith(("python", "perl", "lua")):
        return Severity.HIGH
    if name in _EXPECTED_SUID:
        return Severity.LOW
    return Severity.MEDIUM


@register("M3-PERM-001", cwe="CWE-250")
def binarios_setuid(ctx: RootfsContext) -> list[Finding]:
    """Ficheros con el bit setuid o setgid."""
    findings: list[Finding] = []
    for entry in ctx.entries():
        if not (entry.setuid or entry.setgid):
            continue
        # Con propietario conocido, un setuid de un usuario sin privilegios es menos grave.
        if entry.setuid and ctx.meta.owners_known and entry.uid not in (0, None):
            severity = Severity.LOW
        elif entry.setuid:
            severity = _suid_severity(entry)
        else:
            severity = Severity.LOW
        bits = " y ".join(b for b, on in (("setuid", entry.setuid), ("setgid", entry.setgid)) if on)
        name = basename(entry.path)
        description = f"{name} se ejecuta con los privilegios de su propietario ({bits})."
        if severity is Severity.HIGH:
            description += (" Es un binario con el que un usuario sin privilegios puede abrir una "
                            "shell o leer y escribir cualquier fichero (ver GTFOBins).")
        findings.append(Finding(
            "M3-PERM-001", "M3", severity, f"Binario {bits}: {name}", entry.path,
            f"{entry.perms} {_owner(entry, ctx)}",
            description=description,
            recommendation="Quitar el bit (chmod u-s / g-s) salvo que sea imprescindible; "
                           "en BusyBox, usar FEATURE_SUID con busybox.conf o binarios separados.",
        ))
    return findings[:_MAX_FINDINGS]


# --------------------------------------------------------------------------
# M3-PERM-002 · Ficheros y directorios escribibles por cualquier usuario
# --------------------------------------------------------------------------

# Rutas del firmware que se excluyen del análisis (bandit B108 es un falso positivo aquí:
# no se crean ficheros temporales, solo se comparan rutas del rootfs).
_VOLATILE = ("/tmp", "/var/tmp", "/dev", "/proc", "/sys", "/run", "/var/run", "/var/lock", "/dev/shm")  # nosec B108
# Rutas donde escribir permite ejecutar código como root o persistir.
_SENSITIVE = ("/etc", "/bin", "/sbin", "/usr/bin", "/usr/sbin", "/lib", "/usr/lib", "/boot", "/root")
# Scripts y bibliotecas: si son escribibles por todos se puede inyectar código en lo que ejecuta otro.
_CODE_EXT = (".sh", ".py", ".lua", ".pl", ".so")
_SCRIPT_EXT = (".sh", ".py", ".lua", ".pl", ".so")


def _under(path: str, dirs: tuple[str, ...]) -> bool:
    return any(path == d or path.startswith(d + "/") for d in dirs)


@register("M3-PERM-002", cwe="CWE-732")
def escribibles_por_todos(ctx: RootfsContext) -> list[Finding]:
    """Ficheros y directorios con permiso de escritura para otros (o+w)."""
    findings: list[Finding] = []
    for entry in ctx.entries():
        if not entry.world_writable or entry.kind not in ("file", "dir"):
            continue
        if _under(entry.path, _VOLATILE):
            continue
        sticky = bool(entry.mode & 0o1000)
        if entry.kind == "dir" and sticky:
            continue  # como /tmp: cada usuario solo puede borrar lo suyo
        # Un script o biblioteca escribible por todos, esté donde esté, permite inyectar código
        # en algo que acabará ejecutando otro usuario (en estas consolas, a menudo root).
        code = entry.kind == "file" and entry.path.lower().endswith(_CODE_EXT)
        sensitive = _under(entry.path, _SENSITIVE) or code
        kind = "Directorio" if entry.kind == "dir" else ("Script o biblioteca" if code else "Fichero")
        findings.append(Finding(
            "M3-PERM-002", "M3", Severity.HIGH if sensitive else Severity.MEDIUM,
            f"{kind} escribible por todos", entry.path,
            f"{entry.perms} {_owner(entry, ctx)}",
            description=("Cualquier usuario o proceso puede modificarlo. Eso permite sustituir "
                         "binarios, scripts o configuración que ejecuta otro usuario, a menudo root."
                         if sensitive else
                         "Cualquier usuario o proceso puede modificarlo."),
            recommendation="Quitar el permiso de escritura para otros (chmod o-w).",
        ))
    # Se ordena antes de recortar para que el límite nunca oculte los más graves.
    findings.sort(key=lambda f: (f.severity.rank, f.path))
    if len(findings) > _MAX_FINDINGS:
        hidden = len(findings) - _MAX_FINDINGS
        findings = findings[:_MAX_FINDINGS]
        findings.append(Finding(
            "M3-PERM-002", "M3", Severity.INFO, "Más rutas escribibles por todos", "/",
            f"{hidden} rutas más no se muestran (límite {_MAX_FINDINGS}); ver metadata-N.json",
        ))
    return findings
