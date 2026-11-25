"""Tests del informe HTML (dashboard)."""

from __future__ import annotations

import base64
import hashlib
import json
import re

from firmscope.findings import Finding, Severity
from firmscope.report import build_report
from firmscope.report_html import render_html, safe_json, write_html

XSS = '</script><script>alert(1)</script><img src=x onerror=alert(2)>'


def report_with(findings):
    ingest = {"path": "/fw/rg35xx_sd.img", "kind": "image", "file_type": "imagen de disco (GPT)",
              "size": 1024, "md5": "a" * 32, "sha256": "b" * 64}
    return build_report(ingest, findings, analyzers=["M3-CRED-001"])


def data_block(page: str) -> str:
    return re.search(r'<script type="application/json" id="firmscope-data">(.*?)</script>', page, re.S).group(1)


def test_los_datos_del_informe_van_intactos_en_el_html(tmp_path):
    f = Finding("M3-KEY-001", "M3", Severity.HIGH, "Clave privada embebida", "/etc/ssh/ssh_host_rsa_key",
                "-----BEGIN OPENSSH PRIVATE KEY-----", cwe="CWE-321")
    report = report_with([f])
    path = write_html(report, tmp_path / "report.html")
    page = path.read_text(encoding="utf-8")
    assert page.startswith("<!DOCTYPE html>")
    assert json.loads(data_block(page)) == report


def test_contenido_malicioso_del_firmware_no_rompe_el_html():
    # Un nombre de fichero o una línea de script del firmware con HTML/JS
    f = Finding("M3-CRED-002", "M3", Severity.HIGH, XSS, "/etc/" + XSS, XSS, description=XSS)
    report = report_with([f])
    report["input"]["path"] = "/fw/" + XSS
    page = render_html(report)

    # Solo hay un cierre de </script> por bloque y ningún <img del firmware.
    assert page.count("</script>") == 2
    assert "<img" not in page
    assert re.search(r"<[^>]*onerror", page) is None  # ninguna etiqueta real con manejadores
    assert "&lt;img src=x onerror=alert(2)&gt;" in page  # en <title>/<h1> sale escapado
    data = data_block(page)
    assert "<" not in data and ">" not in data
    assert json.loads(data)["findings"][0]["title"] == XSS  # el texto llega intacto, como dato


def test_csp_solo_permite_el_estilo_y_el_script_propios():
    page = render_html(report_with([]))
    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', page).group(1)
    assert "default-src 'none'" in csp
    style = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
    script = re.search(r"<script>(.*?)</script>", page, re.S).group(1)
    for block in (style, script):
        digest = base64.b64encode(hashlib.sha256(block.encode()).digest()).decode()
        assert f"'sha256-{digest}'" in csp
    assert "unsafe-inline" not in csp and "http" not in csp


def test_el_javascript_no_usa_innerhtml():
    from firmscope import report_html

    assert "innerHTML" not in report_html._SCRIPT and "outerHTML" not in report_html._SCRIPT
    assert "eval(" not in report_html._SCRIPT and "document.write" not in report_html._SCRIPT


def test_safe_json_escapa_separadores_de_linea():
    assert safe_json({"a": "x y</b>&"}) == '{"a": "x\\u2028y\\u003c/b\\u003e\\u0026"}'
