import json
from pathlib import Path

import pytest

from src.predict import charger_modele, predict

ROOT = Path(__file__).resolve().parents[1]


def test_metrics():
    mesures = json.loads((ROOT / "models" / "metrics.json").read_text(encoding="utf-8"))
    assert mesures["f1_macro"] >= 0.75
    assert mesures["n_test"] == 58


@pytest.mark.parametrize(("texte", "label"), [
    ("Livraison rapide, produit conforme, très satisfait", "positive"),
    ("Produit cassé et service injoignable, à fuir", "negative"),
])
def test_predict(texte, label):
    resultat = predict(texte)
    assert resultat["label"] == label
    assert 0.5 <= resultat["score"] <= 1
    assert charger_modele() is charger_modele()


def test_texte_vide():
    with pytest.raises(ValueError, match="texte vide"):
        predict(" ")
