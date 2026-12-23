"""Contrat d'entrée de /predict, contrôlé avec le client FastAPI du kit."""
import json
from pathlib import Path

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

MODELE = Path(__file__).resolve().parents[1] / "models" / "sentiment.joblib"
pytestmark = pytest.mark.skipif(not MODELE.exists(), reason="modèle non produit : python src/train.py")


@pytest.fixture(scope="module")
def client():
    from fastapi.testclient import TestClient

    from api.main import app

    with TestClient(app) as c:
        yield c


def en_json(valeur: object) -> bytes:
    return json.dumps(valeur).encode("utf-8")


CAS = [
    pytest.param(en_json({"text": ""}), 422, id="texte-vide"),
    pytest.param(en_json({"text": " \t "}), 422, id="espaces"),
    pytest.param(en_json({"text": "a"}), 200, id="un-caractere"),
    pytest.param(en_json({"text": "a" * 2000}), 200, id="2000-caracteres"),
    pytest.param(en_json({"text": "a" * 2001}), 422, id="2001-caracteres"),
    pytest.param(en_json({}), 422, id="champ-manquant"),
    pytest.param(en_json({"text": 42}), 422, id="champ-numerique"),
    pytest.param(b"pas du json", 422, id="json-invalide"),
]


def verifier_forme_422(reponse) -> None:
    erreurs = reponse.json()["detail"]
    assert isinstance(erreurs, list) and erreurs
    assert all({"loc", "msg", "type"} <= erreur.keys() for erreur in erreurs)


@pytest.mark.parametrize("corps, code_attendu", CAS)
def test_frontieres_du_contrat(client, corps, code_attendu):
    reponse = client.post("/predict", content=corps, headers={"Content-Type": "application/json"})
    assert reponse.status_code == code_attendu
    if code_attendu == 422:
        verifier_forme_422(reponse)


@settings(deadline=None)
@given(st.text(min_size=1, max_size=2000).filter(lambda texte: bool(texte.strip())))
def test_propriete_texte_visible(client, texte):
    reponse = client.post("/predict", json={"text": texte})
    assert reponse.status_code == 200
    corps = reponse.json()
    assert corps["label"] in {"POSITIVE", "NEGATIVE", "INDETERMINE"}
    assert 0 <= corps["score"] <= 1
    assert corps["text"] == texte[:100]


@settings(deadline=None)
@given(st.text(alphabet=" \t\n\r\x85\u2003", min_size=1, max_size=2000))
def test_propriete_texte_blanc(client, texte):
    reponse = client.post("/predict", json={"text": texte})
    assert reponse.status_code == 422
    verifier_forme_422(reponse)
