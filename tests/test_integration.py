import pytest
from fastapi.testclient import TestClient

from api import main
from sentiment_app import predict


def test_abstention():
    with TestClient(main.app) as client:
        response = client.post("/predict", json={"text": "xqzvb wlkptr grombu"})
    assert response.status_code == 200
    assert response.json()["label"] == "INDETERMINE"
    assert response.json()["score"] < 0.6


def test_modele_absent(monkeypatch, tmp_path):
    monkeypatch.setattr(predict, "MODELE", tmp_path / "absent.joblib")
    predict.charger_modele.cache_clear()
    with pytest.raises(FileNotFoundError, match="SENTIMENT_MODELE"), TestClient(main.app):
        pass


def test_modele_indisponible(monkeypatch):
    with TestClient(main.app) as client:
        monkeypatch.setattr(main.app.state, "classifier", None)
        assert client.get("/health").status_code == 503
        assert client.post("/predict", json={"text": "Avis"}).status_code == 503


@pytest.mark.parametrize("type_erreur", [ValueError, RuntimeError])
def test_panne_interne(monkeypatch, type_erreur):
    def panne(self, texte):
        raise type_erreur("détail interne")

    monkeypatch.setattr(main.SentimentClassifier, "predict", panne)
    with TestClient(main.app) as client:
        response = client.post("/predict", json={"text": "Avis"})
    assert response.status_code == 500
    assert response.json() == {"detail": "Erreur interne du serveur"}

def test_demarrage_reel_charge_le_modele():
    with TestClient(main.app) as client:
        reponse = client.get("/health")
    assert reponse.status_code == 200
    assert "TP2" in reponse.json()["model"]
