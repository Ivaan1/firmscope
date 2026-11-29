"""M6 · Informe.

Exporta los resultados a JSON y Markdown, con los hallazgos ordenados por
severidad (más grave primero). El informe HTML con dashboard está en
`report_html.py`.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from firmscope import __version__
from firmscope.findings import Finding, Severity, sort_findings
from firmscope.metadata import RootfsMetadata


def build_report(
    ingest: dict,
    findings: Iterable[Finding],
    rootfs: Iterable[dict | str] = (),
    extraction: dict | None = None,
    analyzers: Iterable[str] = (),
    errors: Iterable[str] = (),
    ai: dict | None = None,
) -> dict:
    ordered = sort_findings(findings)
    counts = Counter(f.severity for f in ordered)
    return {
        "tool": {"name": "FirmScope", "version": __version__},
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "input": ingest,
        "extraction": extraction,
        "rootfs": [r if isinstance(r, dict) else {"path": str(r)} for r in rootfs],
        "analyzers": list(analyzers),
        "errors": list(errors),
        "summary": {s.value: counts.get(s, 0) for s in Severity} | {"total": len(ordered)},
        "findings": [f.to_dict() for f in ordered],
        "ai": ai,
    }


def write_json(report: dict, path: str | Path) -> Path:
    path = Path(path)
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def _cell(text: object) -> str:
    """Texto seguro para una celda de tabla Markdown."""
    # En tablas GFM "\|" se respeta incluso dentro de `código`; las barras
    # invertidas no se duplican porque dentro de `código` se verían literales.
    return str(text).replace("|", "\\|").replace("\n", " ")


def _fence(text: str) -> str:
    """Bloque de código con una valla más larga que cualquier racha de ` del texto."""
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}text\n{text}\n{fence}"


def render_markdown(report: dict) -> str:
    inp = report["input"]
    lines = [
        "# Informe FirmScope",
        "",
        f"Generado: {report['generated_at']} · FirmScope {report['tool']['version']}",
        "",
        "## Entrada",
        "",
        "| Campo | Valor |",
        "|---|---|",
    ]
    for key in ("path", "kind", "file_type", "size", "md5", "sha256"):
        if inp.get(key) is not None:
            lines.append(f"| {key} | `{_cell(inp[key])}` |")

    extraction = report.get("extraction")
    if extraction:
        lines += ["", "## Extracción", ""]
        if extraction.get("method") == "particiones":
            lines += [
                "Imagen de disco: se leyó la tabla de particiones y se extrajeron solo las "
                "particiones Linux, sin binwalk.",
                "",
                "| Partición | Nombre | Inicio (bytes) | Tamaño | Sistema de ficheros | Acción |",
                "|---|---|---|---|---|---|",
            ]
            for p in extraction.get("partitions", []):
                lines.append(
                    f"| p{p['index']} | {_cell(p.get('name') or '-')} | {p['start']} | "
                    f"{p['size'] / 2**20:,.0f} MiB | {_cell(p['fs'])} | {_cell(p.get('action', ''))} |"
                )
            lines.append("")
            for cmd in extraction.get("command", []):
                lines.append(f"- Comando: `{_cell(cmd)}`")
        else:
            lines += [
                f"- binwalk {extraction.get('binwalk_version', '?')}, código de salida {extraction.get('returncode')}",
                f"- Comando: `{_cell(' '.join(extraction.get('command', [])))}`",
            ]
        for warning in extraction.get("warnings", []):
            lines.append(f"- ⚠️ {_cell(warning)}")

    lines += ["", "## Rootfs analizados", ""]
    if not report["rootfs"]:
        lines.append("_No se localizó ningún rootfs._")
    for r in report["rootfs"]:
        lines.append(f"- `{r['path']}`")
        if r.get("mount") and r["mount"] != "/":
            lines.append(f"  - Partición auxiliar, analizada como montada en `{r['mount']}`")
        if r.get("metadata_source") in ("debugfs", "unsquashfs"):
            lines.append(f"  - Metadatos leídos con {r['metadata_source']} de `{r.get('metadata_image')}`")
        elif r.get("metadata_source"):
            lines.append("  - Metadatos leídos del disco; propietarios desconocidos")
        if "entries" in r:
            lines.append(f"  - {r['entries']} entradas, {r.get('symlinks', 0)} enlaces simbólicos")
        lines += [f"  - Aviso: {_cell(w)}" for w in r.get("warnings", [])]

    summary = report["summary"]
    lines += ["", "## Resumen", "", "| Severidad | Hallazgos |", "|---|---|"]
    lines += [f"| {s.value} | {summary[s.value]} |" for s in Severity]
    lines.append(f"| **total** | **{summary['total']}** |")

    if report.get("errors"):
        lines += ["", "## Errores de análisis", ""]
        lines += [f"- {_cell(e)}" for e in report["errors"]]

    lines += ["", "## Hallazgos", ""]
    findings = report["findings"]
    if not findings:
        lines.append("_Sin hallazgos._")
    else:
        lines += ["| # | Severidad | Regla | Módulo | Ruta | Título |", "|---|---|---|---|---|---|"]
        for i, f in enumerate(findings, 1):
            lines.append(
                f"| {i} | {f['severity']} | {_cell(f['rule_id'])} | {_cell(f['module'])} "
                f"| `{_cell(f['path'])}` | {_cell(f['title'])} |"
            )
        for i, f in enumerate(findings, 1):
            lines += [
                "",
                f"### {i}. [{f['severity'].upper()}] {f['title']}",
                "",
                f"- **Regla:** {f['rule_id']} · **Módulo:** {f['module']}"
                + (f" · **CWE:** {f['cwe']}" if f.get("cwe") else ""),
                f"- **Ruta:** `{f['path']}`",
            ]
            if f.get("rootfs"):
                lines.append(f"- **Rootfs:** `{f['rootfs']}`")
            if f.get("description"):
                lines += ["", f["description"]]
            lines += ["", "**Evidencia:**", "", _fence(f["evidence"])]
            if f.get("recommendation"):
                lines += ["", f"**Recomendación:** {f['recommendation']}"]
    lines += _ai_markdown(report.get("ai"), findings)
    return "\n".join(lines) + "\n"


def _ai_markdown(ai: dict | None, findings: list[dict]) -> list[str]:
    if not ai:
        return []
    lines = ["", "## M5 · Triaje con IA (sin verificar)", ""]
    if ai.get("status") != "ok":
        return lines + [f"_No se pudo ejecutar: {_cell(ai.get('error', ''))}_"]
    sent = ai["sent"]
    lines += [
        f"Modelo: {_cell(ai['provider'])} ({_cell(ai['model'])}). Se enviaron {sent['findings']} hallazgos y "
        f"{sent['files']} de {sent['candidate_files']} ficheros candidatos, con los secretos enmascarados. "
        "La IA no cambia severidades ni hallazgos: esto es una ayuda para el analista, no una evidencia.",
        "", "### Sugerencias de la revisión semántica", "",
    ]
    if ai["suggestions"]:
        lines += ["| Severidad sugerida | Ruta | Tipo | CWE | Explicación | Evidencia |", "|---|---|---|---|---|---|"]
        for s in ai["suggestions"]:
            lines.append(f"| {s['severity']} | `{_cell(s['path'])}` | {_cell(s['type'])} | {_cell(s['cwe'])} "
                         f"| {_cell(s['explanation'])} | {_cell(s['evidence'])} |")
    else:
        lines.append("_Sin sugerencias._")
    lines += ["", "### Prioridad de los hallazgos", "", "| Prioridad | # | Hallazgo | ¿Falso positivo? | Explicación |",
              "|---|---|---|---|---|"]
    for t in ai["triage"]:
        f = findings[t["finding"]] if t["finding"] < len(findings) else {"title": "?"}
        fp = f"sí: {_cell(t['reason'])}" if t["possible_false_positive"] else "no"
        lines.append(f"| {t['priority']} | {t['finding'] + 1} | {_cell(f['title'])} | {fp} | {_cell(t['explanation'])} |")
    return lines


def write_metadata(meta: RootfsMetadata, path: str | Path) -> Path:
    """Inventario completo del rootfs (permisos, propietarios, enlaces), como evidencia."""
    data = meta.summary() | {"files": [meta.entries[p].to_dict() for p in sorted(meta.entries)]}
    return write_json(data, path)


def write_markdown(report: dict, path: str | Path) -> Path:
    path = Path(path)
    path.write_text(render_markdown(report), encoding="utf-8")
    return path
