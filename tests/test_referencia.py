"""El firmware vulnerable de referencia se detecta entero y sin falsos positivos.

Protege frente a regresiones: si un cambio hace que una regla deje de detectar
un fallo sembrado, o que marque un señuelo (ficheros de traducción, un
certificado público...), este test falla.
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path

import pytest
from typer.testing import CliRunner

from firmscope.cli import app

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


@pytest.mark.skipif(not (shutil.which("mke2fs") or Path("/usr/sbin/mke2fs").exists())
                    or not (shutil.which("debugfs") or Path("/usr/sbin/debugfs").exists()),
                    reason="Hacen falta mke2fs y debugfs (e2fsprogs)")
def test_firmware_de_referencia(tmp_path):
    referencia, medir = _load("firmware_referencia"), _load("medir_deteccion")
    imagen, esperado = referencia.generar(tmp_path / "referencia")

    result = CliRunner().invoke(app, ["analyze", str(imagen), "--out", str(tmp_path / "analisis")])
    assert result.exit_code == 0, result.output

    report = json.loads((tmp_path / "analisis" / "report.json").read_text(encoding="utf-8"))
    m = medir.medir(report, json.loads(esperado.read_text(encoding="utf-8")))
    no_detectados = [(r["rule_id"], r["path"], r["fallo"]) for r in m["filas"] if not r["detectado"]]
    assert no_detectados == []
    assert m["no_esperados"] == []
    assert m["severidad_correcta"] == m["esperados"]
    assert m["criticos"] == 2
