"""Modelo de hallazgo y severidades.

Cada hallazgo queda trazado: qué regla lo generó, en qué módulo, con qué
severidad, en qué ruta del rootfs y con qué evidencia.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
from typing import Iterable


class Severity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"

    @property
    def rank(self) -> int:
        """0 = más grave. Sirve para ordenar informes."""
        return _RANK[self]


_RANK = {
    Severity.CRITICAL: 0,
    Severity.HIGH: 1,
    Severity.MEDIUM: 2,
    Severity.LOW: 3,
    Severity.INFO: 4,
}


@dataclass(frozen=True)
class Finding:
    """Un hallazgo de seguridad.

    `path` es la ruta dentro del rootfs, absoluta respecto a su raíz
    (p. ej. "/etc/shadow"), nunca la ruta del sistema del analista.
    `rootfs` identifica el rootfs cuando el firmware contiene varios.
    """

    rule_id: str
    module: str
    severity: Severity
    title: str
    path: str
    evidence: str
    description: str = ""
    recommendation: str = ""
    rootfs: str = ""
    # Debilidad CWE asociada a la regla (p. ej. "CWE-798"); la añade el registro de M3.
    cwe: str = ""

    def __post_init__(self) -> None:
        # Permite construir con la severidad como texto ("high").
        if not isinstance(self.severity, Severity):
            object.__setattr__(self, "severity", Severity(self.severity))

    def to_dict(self) -> dict:
        data = asdict(self)
        data["severity"] = self.severity.value
        return data


def sort_findings(findings: Iterable[Finding]) -> list[Finding]:
    """Ordena por severidad (más grave primero), luego regla y ruta."""
    return sorted(findings, key=lambda f: (f.severity.rank, f.rule_id, f.rootfs, f.path))
