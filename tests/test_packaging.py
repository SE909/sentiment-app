import json
import os
import subprocess
import sys
import tomllib
from pathlib import Path

from sentiment_app import __version__, predict

ROOT = Path(__file__).resolve().parents[1]


def cli(*arguments, env=None, cwd=ROOT):
    return subprocess.run(
        [sys.executable, "-X", "utf8", "-m", "sentiment_app.cli", *arguments],
        capture_output=True, text=True, encoding="utf-8", cwd=cwd, env=env, check=False,
    )


def test_version():
    assert cli("--version").stdout.strip() == f"sentiment-app {__version__}"


def test_metadata():
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert config["project"]["scripts"]["sentiment"] == "sentiment_app.cli:main"
    assert set(config["tool"]["setuptools"]["packages"]) == {"sentiment_app", "api", "ui"}


def test_predire():
    resultat = cli("predict", "Livraison rapide, produit conforme, très satisfait")
    assert resultat.returncode == 0, resultat.stderr
    assert json.loads(resultat.stdout)["label"] == "POSITIVE"


def test_abstention():
    resultat = cli("predict", "xqzvb wlkptr grombu")
    assert resultat.returncode == 0, resultat.stderr
    assert json.loads(resultat.stdout)["label"] == "INDETERMINE"


def test_modele_configurable(monkeypatch, tmp_path):
    chemin = tmp_path / "modele.joblib"
    monkeypatch.setenv("SENTIMENT_MODELE", str(chemin))
    assert predict.chemin_modele() == chemin
    resultat = cli("predict", "Avis", env=os.environ.copy())
    assert resultat.returncode == 1
    assert "SENTIMENT_MODELE" in resultat.stderr


def test_api_imports():
    assert all("sys.path" not in path.read_text(encoding="utf-8") for path in (ROOT / "api").glob("*.py"))
