import json

from firmscope.findings import Finding, Severity, sort_findings
from firmscope.report import build_report, render_markdown, write_json, write_markdown

INGEST = {"path": "/tmp/fw.img", "kind": "image", "file_type": "zip", "size": 10, "md5": "a", "sha256": "b"}


def _findings():
    return [
        Finding("M3-B", "M3", Severity.LOW, "Bajo", "/etc/b", "ev-b"),
        Finding("M3-A", "M3", "critical", "Crítico", "/etc/shadow", "root::0:0"),
        Finding("M3-C", "M3", Severity.MEDIUM, "Medio | pipe", "/etc/c", "con ``` dentro"),
    ]


def test_sort_findings_by_severity():
    assert [f.severity for f in sort_findings(_findings())] == [
        Severity.CRITICAL, Severity.MEDIUM, Severity.LOW,
    ]


def test_json_report(tmp_path):
    report = build_report(INGEST, _findings(), rootfs=["/x/rootfs"])
    path = write_json(report, tmp_path / "report.json")
    data = json.loads(path.read_text(encoding="utf-8"))

    assert [f["rule_id"] for f in data["findings"]] == ["M3-A", "M3-C", "M3-B"]
    assert data["summary"]["critical"] == 1 and data["summary"]["total"] == 3
    first = data["findings"][0]
    assert {"rule_id", "module", "severity", "path", "evidence"} <= first.keys()
    assert first["severity"] == "critical"


def test_markdown_report(tmp_path):
    report = build_report(INGEST, _findings(), rootfs=["/x/rootfs"])
    md = write_markdown(report, tmp_path / "report.md").read_text(encoding="utf-8")

    assert md.index("[CRITICAL]") < md.index("[MEDIUM]") < md.index("[LOW]")
    assert "Medio \\| pipe" in md            # tuberías escapadas en la tabla
    assert "````text\ncon ``` dentro" in md   # la valla no rompe la evidencia


def test_markdown_without_findings():
    md = render_markdown(build_report(INGEST, []))
    assert "_Sin hallazgos._" in md
    assert "_No se localizó ningún rootfs._" in md
