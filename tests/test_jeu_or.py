import csv
from pathlib import Path

import pytest

from api.model import predire

DATA = Path(__file__).resolve().parents[1] / "data" / "jeu_or.csv"
with DATA.open(encoding="utf-8", newline="") as fichier:
    AVIS = list(csv.DictReader(fichier))


def test_jeu_or_complet():
    assert len({avis["text"] for avis in AVIS}) == 20
    assert sum(bool(avis["difficulte"]) for avis in AVIS) >= 5


@pytest.mark.parametrize("avis", [
    pytest.param(avis, marks=pytest.mark.xfail(reason=avis["erreur_connue"], strict=True))
    if avis["erreur_connue"] else avis
    for avis in AVIS
])
def test_predictions_jeu_or(avis):
    assert predire(avis["text"]).label in {avis["attendu"], "INDETERMINE"}
