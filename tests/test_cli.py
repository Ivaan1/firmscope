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


def test_extract_dir_separa_la_extraccion_de_los_informes(tmp_path, monkeypatch):
    from firmscope import cli
    from firmscope.extract import ExtractionResult

    img = tmp_path / "fw.bin"
    img.write_bytes(b"\x00" * 1024)
    seen = {}

    def fake_extract(image, dest, timeout, progress=None, log_path=None):
        seen["dest"] = dest
        return ExtractionResult(image=str(image), dest=str(dest), command=[], returncode=0, binwalk_version="x")

    monkeypatch.setattr(cli, "extract", fake_extract)
    out, ext = tmp_path / "out", tmp_path / "volumen"
    result = CliRunner().invoke(cli.app, ["analyze", str(img), "--out", str(out), "--extract-dir", str(ext)])
    assert result.exit_code == 2, result.output  # sin rootfs, pero el informe se genera
    assert seen["dest"] == ext
    assert (out / "report.html").exists() and not (out / "extracted").exists()


def test_ai_sin_configurar_no_rompe_el_analisis(rootfs, tmp_path, monkeypatch):
    for var in ("FIRMSCOPE_AI_PROVIDER", "FIRMSCOPE_AI_MODEL", "FIRMSCOPE_AI_API_KEY"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.chdir(tmp_path)  # sin .env
    out = tmp_path / "out"
    result = runner.invoke(app, ["analyze", str(rootfs), "--out", str(out), "--ai"])
    assert result.exit_code == 0
    report = json.loads((out / "report.json").read_text(encoding="utf-8"))
    assert report["ai"]["status"] == "error"


def test_ai_con_proveedor_simulado(rootfs, tmp_path, monkeypatch):
    from firmscope import ai
    monkeypatch.setenv("FIRMSCOPE_AI_PROVIDER", "gemini")
    monkeypatch.setenv("FIRMSCOPE_AI_MODEL", "m")
    monkeypatch.setenv("FIRMSCOPE_AI_API_KEY", "k")
    reply = {"candidates": [{"content": {"parts": [{"text": '{"triaje": [], "sugerencias": []}'}]}}]}
    monkeypatch.setattr(ai, "http_post", lambda *a: reply)
    monkeypatch.setattr(ai.run_ai, "__defaults__", (lambda *a: reply,))
    out = tmp_path / "out"
    result = runner.invoke(app, ["analyze", str(rootfs), "--out", str(out), "--ai"])
    assert result.exit_code == 0, result.output
    assert "[M5]" in result.output
    assert json.loads((out / "report.json").read_text(encoding="utf-8"))["ai"]["status"] == "ok"
