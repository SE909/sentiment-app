import pytest
from fastapi.testclient import TestClient

from api.main import app


@pytest.fixture
def client():
    with TestClient(app) as session:
        yield session


def test_health(client):
    assert client.get("/health").json() == {"status": "OK", "model": "tfidf-logreg"}


@pytest.mark.parametrize(("texte", "label"), [
    ("Livraison rapide, produit conforme, très satisfait", "POSITIVE"),
    ("Produit cassé et service injoignable, à fuir", "NEGATIVE"),
])
def test_prediction(client, texte, label):
    reponse = client.post("/predict", json={"text": texte})
    assert reponse.status_code == 200
    assert reponse.json()["label"] == label
    assert reponse.json()["text"] == texte
    assert 0.6 <= reponse.json()["score"] <= 1


@pytest.mark.parametrize("corps", [{"text": ""}, {}, {"text": 42}])
def test_avis_refuse(client, corps):
    assert client.post("/predict", json=corps).status_code == 422
