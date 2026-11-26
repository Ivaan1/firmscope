#!/usr/bin/env python3
"""Compara un informe de FirmScope con los hallazgos esperados y calcula métricas.

- Tasa de detección (recall): hallazgos esperados que la herramienta encontró.
- Hallazgos no esperados: los que no estaban sembrados. En el firmware de
  referencia son falsos positivos (salvo que se revisen y resulten legítimos).
- Precisión: hallazgos esperados encontrados / hallazgos totales del informe.
- Severidad: si el hallazgo encontrado tiene la severidad esperada.

Un hallazgo esperado se empareja con uno del informe por (regla, ruta). Si hay
varios esperados con la misma regla y ruta, se cuentan tantos como haya.

Uso:
    python3 scripts/medir_deteccion.py report.json esperado.json [--markdown metricas.md]
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

ORDEN = ["critical", "high", "medium", "low", "info"]


def medir(report: dict, esperado: list[dict]) -> dict:
    encontrados = defaultdict(list)
    for f in report["findings"]:
        encontrados[(f["rule_id"], f["path"])].append(f)

    filas, emparejados = [], Counter()
    for e in esperado:
        clave = (e["rule_id"], e["path"])
        disponibles = encontrados.get(clave, [])
        i = emparejados[clave]
        hallado = disponibles[i] if i < len(disponibles) else None
        if hallado:
            emparejados[clave] += 1
        filas.append({**e, "detectado": hallado is not None,
                      "severidad_obtenida": hallado["severity"] if hallado else None,
                      "severidad_ok": bool(hallado) and hallado["severity"] == e["severity"]})

    no_esperados = []
    for clave, lista in encontrados.items():
        no_esperados += lista[emparejados[clave]:]

    total = len(report["findings"])
    detectados = sum(r["detectado"] for r in filas)
    por_regla = defaultdict(lambda: {"esperados": 0, "detectados": 0, "no_esperados": 0})
    for r in filas:
        por_regla[r["rule_id"]]["esperados"] += 1
        por_regla[r["rule_id"]]["detectados"] += r["detectado"]
    for f in no_esperados:
        por_regla[f["rule_id"]]["no_esperados"] += 1
    return {
        "esperados": len(filas),
        "detectados": detectados,
        "tasa_deteccion": detectados / len(filas) if filas else 0.0,
        "hallazgos_totales": total,
        "precision": detectados / total if total else 0.0,
        "severidad_correcta": sum(r["severidad_ok"] for r in filas),
        "criticos": sum(1 for f in report["findings"] if f["severity"] == "critical"),
        "por_regla": dict(sorted(por_regla.items())),
        "filas": filas,
        "no_esperados": [{k: f[k] for k in ("rule_id", "severity", "title", "path")} for f in no_esperados],
    }


def markdown(m: dict) -> str:
    pct = lambda x: f"{100 * x:.0f} %"  # noqa: E731
    lines = [
        "# Métricas sobre el firmware de referencia", "",
        f"- **Tasa de detección:** {m['detectados']} de {m['esperados']} ({pct(m['tasa_deteccion'])})",
        f"- **Precisión:** {m['detectados']} de {m['hallazgos_totales']} hallazgos eran fallos sembrados "
        f"({pct(m['precision'])})",
        f"- **Severidad correcta:** {m['severidad_correcta']} de {m['detectados']} detectados",
        f"- **Hallazgos críticos:** {m['criticos']}", "",
        "| Regla | Esperados | Detectados | No esperados |", "|---|---|---|---|",
    ]
    for regla, c in m["por_regla"].items():
        lines.append(f"| {regla} | {c['esperados']} | {c['detectados']} | {c['no_esperados']} |")
    lines += ["", "## Fallos sembrados", "", "| Regla | Ruta | Fallo | Detectado | Severidad esperada / obtenida |",
              "|---|---|---|---|---|"]
    for r in m["filas"]:
        lines.append(f"| {r['rule_id']} | `{r['path']}` | {r['fallo']} | {'sí' if r['detectado'] else '**no**'} "
                     f"| {r['severity']} / {r['severidad_obtenida'] or '—'} |")
    if m["no_esperados"]:
        lines += ["", "## Hallazgos no esperados", "", "| Regla | Severidad | Hallazgo | Ruta |", "|---|---|---|---|"]
        for f in m["no_esperados"]:
            lines.append(f"| {f['rule_id']} | {f['severity']} | {f['title']} | `{f['path']}` |")
    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report", type=Path)
    ap.add_argument("esperado", type=Path)
    ap.add_argument("--markdown", type=Path, help="Escribe también las métricas en Markdown")
    args = ap.parse_args()
    m = medir(json.loads(args.report.read_text(encoding="utf-8")),
              json.loads(args.esperado.read_text(encoding="utf-8")))
    texto = markdown(m)
    print(texto)
    if args.markdown:
        args.markdown.write_text(texto, encoding="utf-8")


if __name__ == "__main__":
    main()
