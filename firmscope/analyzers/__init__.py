"""M3 · Registro de analizadores estáticos.

Un analizador es una función que recibe la ruta local de un rootfs y
devuelve una lista de hallazgos. Se registra con el decorador `register`:

    from firmscope.analyzers import register
    from firmscope.findings import Finding, Severity

    @register("M3-XXX-001", module="M3")
    def mi_regla(rootfs: Path) -> list[Finding]:
        ...

Los analizadores deben acceder al rootfs solo a través de
`firmscope.extract.walk_rootfs`, `resolve_in_rootfs` y `read_file_safe`,
que no siguen enlaces fuera del rootfs ni abren ficheros no regulares.
Todavía no hay analizadores registrados.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Callable, Iterable

from firmscope.findings import Finding

log = logging.getLogger(__name__)

AnalyzerFunc = Callable[[Path], Iterable[Finding]]


@dataclass(frozen=True)
class Analyzer:
    name: str
    module: str
    func: AnalyzerFunc


REGISTRY: dict[str, Analyzer] = {}


def register(name: str, module: str = "M3") -> Callable[[AnalyzerFunc], AnalyzerFunc]:
    def decorator(func: AnalyzerFunc) -> AnalyzerFunc:
        if name in REGISTRY:
            raise ValueError(f"Analizador duplicado: {name}")
        REGISTRY[name] = Analyzer(name=name, module=module, func=func)
        return func

    return decorator


def run_analyzers(rootfs_list: Iterable[Path]) -> tuple[list[Finding], list[str]]:
    """Ejecuta todos los analizadores sobre cada rootfs.

    Devuelve (hallazgos, errores). Un analizador que falla no detiene al
    resto: el error queda registrado en el informe.
    """
    findings: list[Finding] = []
    errors: list[str] = []
    for rootfs in rootfs_list:
        for analyzer in REGISTRY.values():
            try:
                for finding in analyzer.func(Path(rootfs)):
                    findings.append(finding if finding.rootfs else replace(finding, rootfs=str(rootfs)))
            except Exception as exc:  # noqa: BLE001 - aislamos fallos por analizador
                log.exception("Fallo en el analizador %s", analyzer.name)
                errors.append(f"{analyzer.name} en {rootfs}: {exc}")
    return findings, errors
