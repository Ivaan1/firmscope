import json

from typer.testing import CliRunner

from firmscope import analyzers
from firmscope.cli import app
from firmscope.findings import Finding, Severity

runner = CliRunner()


def test_analyze_rootfs_directory(rootfs, tmp_path):
    out = tmp_path / "out"
    result = runner.invoke(app, ["analyze", str(rootfs), "--out", str(out)])

    assert result.exit_code == 0, result.output
    data = json.loads((out / "report.json").read_text(encoding="utf-8"))
    assert data["input"]["kind"] == "rootfs_dir"
    assert [r["path"] for r in data["rootfs"]] == [str(rootfs)]
    assert data["rootfs"][0]["metadata_source"] == "lstat"
    assert (out / "metadata-0.json").exists()
    assert (out / "report.md").exists()
    assert (out / "report.html").read_text(encoding="utf-8").startswith("<!DOCTYPE html>")


def test_analyze_runs_registered_analyzers(rootfs, tmp_path, monkeypatch):
    monkeypatch.setattr(analyzers, "REGISTRY", {})

    @analyzers.register("TEST-001")
    def _rule(ctx):
        assert ctx.read("/etc/passwd").startswith(b"root:")
        return [Finding("TEST-001", "M3", Severity.HIGH, "Prueba", "/etc/shadow", "root::")]

    out = tmp_path / "out"
    result = runner.invoke(app, ["analyze", str(rootfs), "--out", str(out)])

    assert result.exit_code == 0, result.output
    data = json.loads((out / "report.json").read_text(encoding="utf-8"))
    assert data["findings"][0]["rule_id"] == "TEST-001"
    assert data["findings"][0]["rootfs"] == str(rootfs)


def test_analyze_without_rootfs_exits_2(tmp_path):
    empty = tmp_path / "vacio"
    empty.mkdir()
    result = runner.invoke(app, ["analyze", str(empty), "--out", str(tmp_path / "out")])
    assert result.exit_code == 2
    assert (tmp_path / "out" / "report.json").exists()


def test_version():
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0 and "FirmScope" in result.output
