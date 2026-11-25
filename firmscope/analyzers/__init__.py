"""M3 · Registro de analizadores estáticos.

Un analizador es una función que recibe un `RootfsContext` y devuelve una
lista de hallazgos. Se registra con el decorador `register`:

    from firmscope.analyzers import RootfsContext, register
    from firmscope.findings import Finding, Severity

    @register("M3-XXX-001", module="M3")
    def mi_regla(ctx: RootfsContext) -> list[Finding]:
        for entry in ctx.entries():
            if entry.setuid:
                ...

Los analizadores acceden al rootfs solo a través del contexto:
- `ctx.entries()` / `ctx.meta`: tipo, permisos, propietario y destino de los
  enlaces, leídos de la imagen ext con debugfs cuando se puede (ver
  firmscope.metadata). Si `ctx.meta.owners_known` es False, uid y gid son None.
- `ctx.read()` / `ctx.resolve()`: leen ficheros sin salir del rootfs, sin
  abrir ficheros no regulares y siguiendo también los enlaces recuperados.
Las reglas incluidas están en los módulos de este paquete (credentials,
services, permissions, keys y ota) y se registran al importar el paquete.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Callable, Iterable, Iterator

from firmscope.extract import read_file_safe, resolve_in_rootfs
from firmscope.findings import Finding
from firmscope.metadata import FileMeta, RootfsMetadata

log = logging.getLogger(__name__)


@dataclass
class RootfsContext:
    """Lo único que ve una regla: el rootfs (o una partición auxiliar) en solo lectura.

    `mount` es dónde está montado este árbol en el dispositivo. Para el rootfs es
    "/"; para una partición auxiliar (p. ej. appfs en /mnt/vendor) las rutas que
    ven las reglas llevan ese prefijo, igual que en la consola.
    """

    path: Path
    meta: RootfsMetadata
    mount: str = "/"
    _links: dict[str, str] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.path = Path(self.path)
        self.mount = "/" + self.mount.strip("/") if self.mount.strip("/") else "/"
        self._links = self.meta.links()

    def _local(self, path: str) -> str | None:
        """Ruta dentro de este árbol, o None si la ruta está fuera de su punto de montaje."""
        if self.mount == "/":
            return path
        if path == self.mount:
            return "/"
        if path.startswith(self.mount + "/"):
            return path[len(self.mount):]
        return None

    def entries(self) -> Iterator[FileMeta]:
        """Todas las entradas, ordenadas por ruta (con el prefijo del punto de montaje)."""
        for path in sorted(self.meta.entries):
            entry = self.meta.entries[path]
            yield entry if self.mount == "/" else replace(entry, path=self.mount + path.rstrip("/"))

    def resolve(self, path: str) -> Path | None:
        local = self._local(path)
        return None if local is None else resolve_in_rootfs(self.path, local, self._links)

    def read(self, path: str, max_bytes: int = 16 * 1024 * 1024) -> bytes | None:
        local = self._local(path)
        return None if local is None else read_file_safe(self.path, local, max_bytes, self._links)


AnalyzerFunc = Callable[[RootfsContext], Iterable[Finding]]


@dataclass(frozen=True)
class Analyzer:
    name: str
    module: str
    func: AnalyzerFunc
    cwe: str = ""


REGISTRY: dict[str, Analyzer] = {}


def register(name: str, module: str = "M3", cwe: str = "") -> Callable[[AnalyzerFunc], AnalyzerFunc]:
    """Registra una regla. `cwe` son las debilidades CWE que cubre (p. ej. "CWE-798")."""
    def decorator(func: AnalyzerFunc) -> AnalyzerFunc:
        if name in REGISTRY:
            raise ValueError(f"Analizador duplicado: {name}")
        REGISTRY[name] = Analyzer(name=name, module=module, func=func, cwe=cwe)
        return func

    return decorator


def run_analyzers(contexts: Iterable[RootfsContext]) -> tuple[list[Finding], list[str]]:
    """Ejecuta todos los analizadores sobre cada rootfs.

    Devuelve (hallazgos, errores). Un analizador que falla no detiene al
    resto: el error queda registrado en el informe.
    """
    findings: list[Finding] = []
    errors: list[str] = []
    for ctx in contexts:
        for analyzer in REGISTRY.values():
            try:
                for finding in analyzer.func(ctx):
                    if not finding.rootfs:
                        finding = replace(finding, rootfs=str(ctx.path))
                    if not finding.cwe and analyzer.cwe:
                        finding = replace(finding, cwe=analyzer.cwe)
                    findings.append(finding)
            except Exception as exc:  # noqa: BLE001 - aislamos fallos por analizador
                log.exception("Fallo en el analizador %s", analyzer.name)
                errors.append(f"{analyzer.name} en {ctx.path}: {exc}")
    return findings, errors


# Reglas incluidas. Se importan al final porque usan `register` y `RootfsContext`.
from firmscope.analyzers import credentials, keys, ota, permissions, services  # noqa: E402,F401
