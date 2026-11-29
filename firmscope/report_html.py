# ruff: noqa: E501  (líneas largas dentro del CSS y el JavaScript incrustados)
"""M6 · Informe HTML con dashboard de resultados.

Genera un único fichero `report.html` que se abre con doble clic, sin servidor
ni dependencias externas: resumen por severidad, gráfica de hallazgos por
regla, datos de la entrada y la extracción, y una tabla de hallazgos con
filtros y detalle.

El contenido del informe sale del firmware, que es entrada NO confiable: un
nombre de fichero o una línea de un script pueden contener HTML o JavaScript.
Por eso:

- Los datos van en un bloque `<script type="application/json">` con `<`, `>`
  y `&` escapados como `\\u003c`... de modo que nada puede cerrar la etiqueta.
- El JavaScript construye la página solo con `textContent` y `createElement`;
  nunca con `innerHTML` sobre datos.
- Una Content-Security-Policy solo permite el estilo y el script propios
  (por su hash SHA-256): aunque se colara un `<script>`, no se ejecutaría.
  Tampoco se permite cargar nada externo (imágenes, fuentes, conexiones).
"""

from __future__ import annotations

import base64
import hashlib
import html
import json
from pathlib import Path

_STYLE = r"""
:root {
  color-scheme: light dark;
  --bg: #f6f6f4; --surface: #ffffff; --text: #0b0b0b; --text-2: #5c5c5c;
  --line: #e7e7e7; --axis: #c2c2c2; --ring: rgba(11,11,11,.10); --hover: rgba(11,11,11,.04);
  --critical: #dc3c3d; --high: #f18a59; --medium: #fbb315; --low: #8f9aa6; --info: #c9ced4;
  --on-critical: #ffffff; --on-high: #0b0b0b; --on-medium: #0b0b0b; --on-low: #0b0b0b; --on-info: #0b0b0b;
  --accent: #2a6fdb;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #111111; --surface: #191919; --text: #f2f2f2; --text-2: #a3a3a3;
    --line: #303030; --axis: #474747; --ring: rgba(255,255,255,.10); --hover: rgba(255,255,255,.05);
    --low: #7d8896; --info: #4a5058; --on-low: #ffffff; --on-info: #ffffff; --accent: #6ea2ff;
  }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--text);
  font: 14px/1.45 system-ui, -apple-system, "Segoe UI", sans-serif; }
main { max-width: 1240px; margin: 0 auto; padding: 24px 20px 48px; }
h1 { font-size: 22px; margin: 0; letter-spacing: -.01em; }
h2 { font-size: 15px; margin: 0 0 12px; }
.sub { color: var(--text-2); margin-top: 4px; word-break: break-all; }
.card { background: var(--surface); border: 1px solid var(--ring); border-radius: 10px; padding: 16px; }
header { display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; margin-bottom: 20px; flex-wrap: wrap; }
.brand { color: var(--text-2); font-size: 12px; text-transform: uppercase; letter-spacing: .08em; }
.kpis { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 10px; margin-bottom: 16px; }
.kpi { text-align: left; font: inherit; color: inherit; cursor: pointer; background: var(--surface);
  border: 1px solid var(--ring); border-radius: 10px; padding: 12px 14px; }
.kpi:hover { background: var(--hover); }
.kpi[aria-pressed="true"] { outline: 2px solid var(--accent); outline-offset: -2px; }
.kpi.total { cursor: default; }
.kpi .label { display: flex; align-items: center; gap: 6px; color: var(--text-2); font-size: 12px; }
.kpi .value { font-size: 28px; font-weight: 650; margin-top: 2px; }
.grid { display: grid; grid-template-columns: 3fr 2fr; gap: 16px; margin-bottom: 16px; }
@media (max-width: 900px) { .grid { grid-template-columns: 1fr; } .kpis { grid-template-columns: repeat(3, 1fr); } }
.legend { display: flex; flex-wrap: wrap; gap: 12px; margin: -4px 0 12px; color: var(--text-2); font-size: 12px; }
.legend span { display: inline-flex; align-items: center; gap: 6px; }
.dot { width: 10px; height: 10px; border-radius: 3px; display: inline-block; flex: none; }
.bars { display: grid; grid-template-columns: max-content 1fr max-content; gap: 8px 12px; align-items: center; }
.bars .name { font: 12px ui-monospace, SFMono-Regular, Consolas, monospace; color: var(--text); }
.bars .count { font-variant-numeric: tabular-nums; color: var(--text-2); font-size: 12px; text-align: right; }
.track { display: flex; height: 16px; border-left: 1px solid var(--axis); }
.seg { height: 100%; margin-right: 2px; cursor: pointer; min-width: 3px; }
.seg:last-child { border-radius: 0 4px 4px 0; margin-right: 0; }
.seg:hover { filter: brightness(1.08); outline: 2px solid var(--surface); }
.empty { color: var(--text-2); }
dl { display: grid; grid-template-columns: max-content 1fr; gap: 6px 12px; margin: 0 0 12px; }
dt { color: var(--text-2); }
dd { margin: 0; word-break: break-all; }
.mono { font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: 12px; }
.nowrap { white-space: nowrap; }
.matrix { margin-top: 16px; }
.matrix td.num, .matrix th.num { text-align: right; }
.matrix td.zero { color: var(--axis); }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; font-weight: 600; color: var(--text-2); font-size: 12px; padding: 8px 10px; border-bottom: 1px solid var(--axis); }
td { padding: 8px 10px; border-bottom: 1px solid var(--line); vertical-align: top; }
td.num { font-variant-numeric: tabular-nums; }
.small td, .small th { padding: 5px 8px; font-size: 12px; }
tr.row { cursor: pointer; }
tr.row:hover td { background: var(--hover); }
tr.row:focus-visible { outline: 2px solid var(--accent); outline-offset: -2px; }
tr.detail td { background: var(--hover); }
.detail-body { display: grid; grid-template-columns: max-content 1fr; gap: 6px 14px; padding: 4px 0 8px; }
.detail-body pre { margin: 0; white-space: pre-wrap; word-break: break-all; }
.badge { display: inline-flex; align-items: center; gap: 5px; padding: 1px 8px 1px 6px; border-radius: 999px;
  font-size: 12px; font-weight: 600; white-space: nowrap; }
.filters { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-bottom: 12px; }
.filters input, .filters select, .filters button { font: inherit; color: var(--text); background: var(--surface);
  border: 1px solid var(--axis); border-radius: 8px; padding: 6px 10px; }
.filters input { flex: 1 1 240px; }
.filters button { cursor: pointer; }
.shown { color: var(--text-2); margin-left: auto; font-size: 12px; }
.warn { color: var(--text); border-left: 3px solid var(--medium); padding: 4px 10px; margin: 4px 0; background: var(--hover); }
.path { word-break: break-all; }
#tooltip { position: fixed; pointer-events: none; background: var(--text); color: var(--surface); padding: 6px 9px;
  border-radius: 6px; font-size: 12px; display: none; z-index: 10; max-width: 320px; }
footer { color: var(--text-2); font-size: 12px; margin-top: 24px; }
#ai { margin-top: 16px; } #ai h2 + p, #ai table + h2 { margin-top: 16px; } #ai pre { white-space: pre-wrap; margin: 6px 0 0; }
@media print { .filters, #tooltip { display: none !important; } body { background: #fff; } .card, .kpi { break-inside: avoid; } }
@media (forced-colors: active) { .seg, .dot, .badge { forced-color-adjust: none; border: 1px solid CanvasText; } }
"""

_SCRIPT = r"""
"use strict";
const R = JSON.parse(document.getElementById("firmscope-data").textContent);
const SEV = [
  ["critical", "Crítica", "▲"], ["high", "Alta", "◆"], ["medium", "Media", "●"],
  ["low", "Baja", "▼"], ["info", "Info", "i"],
];
const SEV_LABEL = Object.fromEntries(SEV.map(([k, l]) => [k, l]));
const SEV_ICON = Object.fromEntries(SEV.map(([k, , i]) => [k, i]));
const findings = R.findings || [];
const state = { sev: new Set(), rule: "", q: "", open: new Set() };

function el(tag, attrs, ...children) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (k === "class") n.className = v;
    else if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
    else n.setAttribute(k, v);
  }
  for (const c of children) {
    if (c === null || c === undefined || c === false) continue;
    n.append(c instanceof Node ? c : document.createTextNode(String(c)));
  }
  return n;
}
function badge(sev) {
  const b = el("span", { class: "badge" }, SEV_ICON[sev] + " " + (SEV_LABEL[sev] || sev));
  b.style.background = `var(--${sev})`;
  b.style.color = `var(--on-${sev})`;
  return b;
}
function dot(sev) { const d = el("span", { class: "dot" }); d.style.background = `var(--${sev})`; return d; }
function fmtBytes(n) {
  if (n === null || n === undefined) return "—";
  const u = ["B", "KiB", "MiB", "GiB", "TiB"]; let i = 0; let v = n;
  while (v >= 1024 && i < u.length - 1) { v /= 1024; i++; }
  return `${v.toLocaleString("es-ES", { maximumFractionDigits: 1 })} ${u[i]}`;
}
function fmtDate(iso) {
  const d = new Date(iso);
  return isNaN(d) ? String(iso || "—") : d.toLocaleString("es-ES", { dateStyle: "medium", timeStyle: "short" });
}

// ---------------------------------------------------------------- cabecera
const input = R.input || {};
const name = (input.path || "").split(/[\\/]/).pop() || "entrada";
document.title = `FirmScope · ${name}`;
document.getElementById("title").textContent = name;
document.getElementById("subtitle").textContent =
  `${input.file_type || ""} · ${fmtBytes(input.size)} · generado ${fmtDate(R.generated_at)}`;
document.getElementById("version").textContent = `${R.tool?.name || "FirmScope"} ${R.tool?.version || ""}`;

// ---------------------------------------------------------------- KPIs
const kpis = document.getElementById("kpis");
kpis.append(el("div", { class: "kpi total" },
  el("div", { class: "label" }, "Total"), el("div", { class: "value" }, R.summary?.total ?? findings.length)));
for (const [sev, label, icon] of SEV) {
  const btn = el("button", { class: "kpi", type: "button", "aria-pressed": "false",
      title: `Filtrar por severidad ${label.toLowerCase()}`,
      onclick: () => { toggleSev(sev); } },
    el("div", { class: "label" }, dot(sev), `${icon} ${label}`),
    el("div", { class: "value" }, R.summary?.[sev] ?? 0));
  btn.dataset.sev = sev;
  kpis.append(btn);
}
function toggleSev(sev) {
  state.sev.has(sev) ? state.sev.delete(sev) : state.sev.add(sev);
  render();
}

// ---------------------------------------------------------------- gráfica por regla
const tip = document.getElementById("tooltip");
function showTip(ev, text) {
  tip.textContent = text; tip.style.display = "block";
  const x = Math.min(ev.clientX + 12, window.innerWidth - tip.offsetWidth - 8);
  tip.style.left = `${x}px`; tip.style.top = `${ev.clientY + 14}px`;
}
function hideTip() { tip.style.display = "none"; }

const byRule = new Map();
for (const f of findings) {
  if (!byRule.has(f.rule_id)) byRule.set(f.rule_id, { cwe: f.cwe, n: 0, sev: {} });
  const r = byRule.get(f.rule_id); r.n++; r.sev[f.severity] = (r.sev[f.severity] || 0) + 1;
}
const chart = document.getElementById("chart");
const legend = el("div", { class: "legend" });
for (const [sev, label, icon] of SEV) legend.append(el("span", {}, dot(sev), `${icon} ${label}`));
chart.append(legend);
if (!byRule.size) {
  chart.append(el("p", { class: "empty" }, "Sin hallazgos."));
} else {
  const max = Math.max(...[...byRule.values()].map(r => r.n));
  const bars = el("div", { class: "bars" });
  const rules = [...byRule.entries()].sort((a, b) => b[1].n - a[1].n);
  for (const [rule, r] of rules) {
    const track = el("div", { class: "track", role: "img",
      "aria-label": `${rule}: ${r.n} hallazgos` });
    for (const [sev, label] of SEV) {
      const n = r.sev[sev]; if (!n) continue;
      const seg = el("div", { class: "seg" });
      seg.style.width = `calc(${(n / max) * 100}% - 2px)`;
      seg.style.background = `var(--${sev})`;
      seg.addEventListener("mousemove", ev => showTip(ev, `${rule} · ${label}: ${n}${r.cwe ? " · " + r.cwe : ""}`));
      seg.addEventListener("mouseleave", hideTip);
      seg.addEventListener("click", () => { state.rule = rule; state.sev = new Set([sev]); render(); scrollToTable(); });
      track.append(seg);
    }
    const name = el("span", { class: "name", title: r.cwe || "" }, rule);
    bars.append(name, track, el("span", { class: "count" }, r.n));
  }
  chart.append(bars);
  chart.append(el("p", { class: "sub" }, "Pulsa una barra para filtrar la tabla por esa regla y severidad."));

  // Los mismos datos en tabla: lectura exacta y accesible sin depender del color.
  const m = el("table", { class: "small matrix" });
  const head = el("tr", {}, el("th", {}, "Regla"), el("th", {}, "CWE"));
  for (const [, label] of SEV) head.append(el("th", { class: "num" }, label));
  head.append(el("th", { class: "num" }, "Total"));
  m.append(el("thead", {}, head));
  const mb = el("tbody");
  for (const [rule, r] of rules) {
    const tr = el("tr", {}, el("td", { class: "mono nowrap" }, rule), el("td", { class: "mono" }, r.cwe || "—"));
    for (const [sev] of SEV) {
      const n = r.sev[sev] || 0;
      tr.append(el("td", { class: n ? "num" : "num zero" }, n));
    }
    tr.append(el("td", { class: "num" }, el("strong", {}, r.n)));
    mb.append(tr);
  }
  m.append(mb);
  chart.append(m);
}

// ---------------------------------------------------------------- entrada y extracción
const info = document.getElementById("info");
const ex = R.extraction || {};
const dl = el("dl");
const add = (k, v, mono) => { dl.append(el("dt", {}, k), el("dd", mono ? { class: "mono" } : {}, v ?? "—")); };
add("Entrada", input.path, true);
add("SHA-256", input.sha256, true);
add("Tamaño", fmtBytes(input.size));
add("Extracción", ex.method === "particiones" ? "Tabla de particiones (sin binwalk)"
  : ex.method ? `binwalk ${ex.binwalk_version || ""}` : "Rootfs ya extraído");
for (const r of R.rootfs || []) {
  const aux = r.mount && r.mount !== "/";
  add(aux ? `Partición en ${r.mount}` : "Rootfs", r.path, true);
  add("Ficheros", `${(r.entries ?? 0).toLocaleString("es-ES")} · metadatos con ${r.metadata_source || "?"}` +
    (r.owners_known === false ? " (propietarios desconocidos)" : ""));
}
info.append(dl);
if ((ex.partitions || []).length) {
  const t = el("table", { class: "small" });
  t.append(el("thead", {}, el("tr", {}, el("th", {}, "#"), el("th", {}, "Nombre"),
    el("th", {}, "Sistema"), el("th", {}, "Tamaño"), el("th", {}, "Acción"))));
  const tb = el("tbody");
  for (const p of ex.partitions) {
    tb.append(el("tr", {}, el("td", { class: "num" }, `p${p.index}`), el("td", {}, p.name || "—"),
      el("td", {}, p.fs), el("td", { class: "num" }, fmtBytes(p.size)), el("td", {}, p.action || "")));
  }
  t.append(tb);
  info.append(el("h2", {}, "Particiones"), t);
}
const warnings = [...(ex.warnings || []), ...(R.errors || []),
  ...(R.rootfs || []).flatMap(r => r.warnings || [])];
for (const w of warnings) info.append(el("div", { class: "warn" }, w));

// ---------------------------------------------------------------- tabla de hallazgos
const ruleSel = document.getElementById("rule");
for (const rule of [...byRule.keys()].sort()) ruleSel.append(el("option", { value: rule }, rule));
ruleSel.addEventListener("change", () => { state.rule = ruleSel.value; render(); });
const q = document.getElementById("q");
q.addEventListener("input", () => { state.q = q.value.trim().toLowerCase(); render(); });
document.getElementById("reset").addEventListener("click", () => {
  state.sev.clear(); state.rule = ""; state.q = ""; q.value = ""; render();
});
function scrollToTable() { document.getElementById("findings").scrollIntoView({ behavior: "smooth", block: "start" }); }

function matches(f) {
  if (state.sev.size && !state.sev.has(f.severity)) return false;
  if (state.rule && f.rule_id !== state.rule) return false;
  if (state.q) {
    const hay = [f.title, f.path, f.evidence, f.rule_id, f.cwe, f.description].join(" ").toLowerCase();
    if (!hay.includes(state.q)) return false;
  }
  return true;
}

const tbody = document.getElementById("rows");
const LIMIT = 500;
function render() {
  for (const b of kpis.querySelectorAll("button.kpi")) b.setAttribute("aria-pressed", String(state.sev.has(b.dataset.sev)));
  ruleSel.value = state.rule;
  const shown = findings.map((f, i) => [f, i]).filter(([f]) => matches(f));
  document.getElementById("shown").textContent = `Mostrando ${Math.min(shown.length, LIMIT)} de ${findings.length}` +
    (shown.length > LIMIT ? ` (refina los filtros para ver el resto)` : "");
  tbody.replaceChildren();
  if (!shown.length) {
    tbody.append(el("tr", {}, el("td", { colspan: "5", class: "empty" }, "Ningún hallazgo con estos filtros.")));
    return;
  }
  for (const [f, i] of shown.slice(0, LIMIT)) {
    const open = state.open.has(i);
    const row = el("tr", { class: "row", tabindex: "0", "aria-expanded": String(open) },
      el("td", {}, badge(f.severity)), el("td", { class: "mono nowrap" }, f.rule_id),
      el("td", { class: "mono nowrap" }, f.cwe || "—"), el("td", {}, f.title), el("td", { class: "mono path" }, f.path));
    const toggle = () => { open ? state.open.delete(i) : state.open.add(i); render(); };
    row.addEventListener("click", toggle);
    row.addEventListener("keydown", ev => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); toggle(); } });
    tbody.append(row);
    if (open) {
      const body = el("div", { class: "detail-body" });
      const pair = (k, v, pre) => { if (!v) return; body.append(el("strong", {}, k), pre ? el("pre", { class: "mono" }, v) : el("div", {}, v)); };
      pair("Evidencia", f.evidence, true);
      pair("Descripción", f.description);
      pair("Recomendación", f.recommendation);
      pair("Módulo", f.module);
      pair("Rootfs", f.rootfs, true);
      tbody.append(el("tr", { class: "detail" }, el("td", { colspan: "5" }, body)));
    }
  }
}
render();

// ---------------------------------------------------------------- M5 · IA (opcional)
const AI = R.ai;
if (AI) {
  const sec = document.getElementById("ai");
  sec.hidden = false;
  if (AI.status !== "ok") {
    sec.append(el("div", { class: "warn" }, `No se pudo ejecutar el triaje con IA: ${AI.error || "error desconocido"}`));
  } else {
    const s = AI.sent || {};
    sec.append(el("p", { class: "sub" }, `Modelo ${AI.provider} (${AI.model}). Se enviaron ${s.findings} hallazgos y ` +
      `${s.files} de ${s.candidate_files} ficheros candidatos, con los secretos enmascarados. La IA no cambia ` +
      `severidades ni hallazgos: son sugerencias sin verificar para el analista.`));
    sec.append(el("h2", {}, `Sugerencias de la revisión semántica (${AI.suggestions.length})`));
    if (!AI.suggestions.length) sec.append(el("p", { class: "empty" }, "Sin sugerencias."));
    else {
      const t = el("table", { class: "small" });
      t.append(el("thead", {}, el("tr", {}, el("th", {}, "Severidad sugerida"), el("th", {}, "Ruta"),
        el("th", {}, "Tipo"), el("th", {}, "CWE"), el("th", {}, "Explicación y evidencia"))));
      const tb = el("tbody");
      for (const g of AI.suggestions) {
        tb.append(el("tr", {}, el("td", {}, badge(g.severity)), el("td", { class: "mono path" }, g.path),
          el("td", {}, g.type), el("td", { class: "mono nowrap" }, g.cwe || "—"),
          el("td", {}, el("div", {}, g.explanation), el("pre", { class: "mono" }, g.evidence || ""))));
      }
      t.append(tb); sec.append(t);
    }
    sec.append(el("h2", {}, "Prioridad de los hallazgos según la IA"));
    const t2 = el("table", { class: "small" });
    t2.append(el("thead", {}, el("tr", {}, el("th", { class: "num" }, "Prioridad"), el("th", {}, "Hallazgo"),
      el("th", {}, "¿Falso positivo?"), el("th", {}, "Explicación"))));
    const tb2 = el("tbody");
    for (const tr of AI.triage) {
      const f = findings[tr.finding] || { title: "?", severity: "info" };
      tb2.append(el("tr", {}, el("td", { class: "num" }, tr.priority),
        el("td", {}, badge(f.severity), " ", f.title),
        el("td", {}, tr.possible_false_positive ? `Sí: ${tr.reason}` : "No"), el("td", {}, tr.explanation)));
    }
    t2.append(tb2); sec.append(t2);
  }
}
"""

_TEMPLATE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="no-referrer">
<title>{title}</title>
<style>{style}</style>
</head>
<body>
<main>
  <header>
    <div>
      <div class="brand" id="version">FirmScope</div>
      <h1 id="title">{title}</h1>
      <div class="sub" id="subtitle"></div>
    </div>
  </header>
  <section class="kpis" id="kpis" aria-label="Hallazgos por severidad"></section>
  <section class="grid">
    <div class="card" id="chart"><h2>Hallazgos por regla</h2></div>
    <div class="card" id="info"><h2>Entrada y extracción</h2></div>
  </section>
  <section class="card" id="findings">
    <h2>Hallazgos</h2>
    <div class="filters">
      <input id="q" type="search" placeholder="Buscar en título, ruta, evidencia, CWE…" aria-label="Buscar">
      <select id="rule" aria-label="Regla"><option value="">Todas las reglas</option></select>
      <button id="reset" type="button">Quitar filtros</button>
      <span class="shown" id="shown"></span>
    </div>
    <table>
      <thead><tr><th>Severidad</th><th>Regla</th><th>CWE</th><th>Hallazgo</th><th>Ruta</th></tr></thead>
      <tbody id="rows"></tbody>
    </table>
  </section>
  <section class="card" id="ai" hidden>
    <h2>M5 · Triaje con IA (sin verificar)</h2>
  </section>
  <footer>Análisis estático: los hallazgos son heurísticos y deben revisarse. Los secretos se muestran
  enmascarados. Pulsa una fila para ver la evidencia y la recomendación.</footer>
</main>
<div id="tooltip" role="tooltip"></div>
<script type="application/json" id="firmscope-data">{data}</script>
<script>{script}</script>
</body>
</html>
"""


def _sha256(text: str) -> str:
    return "sha256-" + base64.b64encode(hashlib.sha256(text.encode("utf-8")).digest()).decode("ascii")


def safe_json(data: object) -> str:
    """JSON que se puede incrustar en HTML sin que nada cierre la etiqueta <script>."""
    text = json.dumps(data, ensure_ascii=False)
    return (text.replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e")
            .replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


def render_html(report: dict) -> str:
    csp = "; ".join([
        "default-src 'none'",
        f"style-src '{_sha256(_STYLE)}'",
        f"script-src '{_sha256(_SCRIPT)}'",
        "img-src 'none'",
        "base-uri 'none'",
        "form-action 'none'",
    ])
    name = Path(str((report.get("input") or {}).get("path") or "informe")).name
    return _TEMPLATE.format(
        csp=csp,
        title=html.escape(f"FirmScope · {name}"),
        style=_STYLE,
        script=_SCRIPT,
        data=safe_json(report),
    )


def write_html(report: dict, path: str | Path) -> Path:
    path = Path(path)
    path.write_text(render_html(report), encoding="utf-8")
    return path
