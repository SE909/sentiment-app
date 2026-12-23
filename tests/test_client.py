import httpx
import pytest
from fastapi.testclient import TestClient

from api.main import app
from ui import client


def test_sante():
    with TestClient(app) as session:
        assert client.sante(session).message == "tfidf-logreg"


@pytest.mark.parametrize(("code", "message"), [
    (422, client.REFUS), (503, client.SANS_MODELE), (500, "Erreur interne de l’API (500)."),
])
def test_traduction(code, message):
    with httpx.Client(
        base_url="http://tests",
        transport=httpx.MockTransport(lambda request: httpx.Response(code)),
    ) as session:
        assert client.predire(session, "avis").message == message


def test_transport():
    def indisponible(request):
        raise httpx.ConnectError("arrêt", request=request)

    with httpx.Client(base_url="http://tests", transport=httpx.MockTransport(indisponible)) as session:
        assert client.sante(session).message == client.INJOIGNABLE
        assert client.predire(session, "avis").message == client.INJOIGNABLE


def test_lot():
    avis = ["Livraison rapide, produit conforme, très satisfait", "xqzvb wlkptr grombu", " "]
    with TestClient(app) as session:
        bilan = client.resumer(client.predire_lot(session, avis))
    assert bilan == {"POSITIVE": 1, "NEGATIVE": 0, "INDETERMINE": 1, "ERREUR": 1}
