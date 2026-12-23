import pytest
from fastapi.testclient import TestClient
from hypothesis import given
from hypothesis import strategies as st
from pydantic import ValidationError

from api.main import app
from api.schemas import Avis


@pytest.mark.parametrize(("kwargs", "statut"), [
    ({"json": {"text": ""}}, 422),
    ({"json": {"text": "  \t "}}, 422),
    ({"json": {"text": "a"}}, 200),
    ({"json": {"text": "a" * 2000}}, 200),
    ({"json": {"text": "a" * 2001}}, 422),
    ({"json": {}}, 422),
    ({"json": {"text": 42}}, 422),
    ({"content": "hors JSON", "headers": {"Content-Type": "application/json"}}, 422),
])
def test_limites(kwargs, statut):
    with TestClient(app) as client:
        response = client.post("/predict", **kwargs)
    assert response.status_code == statut
    if statut == 422:
        assert isinstance(response.json()["detail"], list)
        assert response.json()["detail"][0]["loc"][0] == "body"


@given(st.text(alphabet=" \x85\t\r\n\u2003", min_size=1, max_size=200))
def test_espaces(texte):
    with pytest.raises(ValidationError):
        Avis(text=texte)


@given(st.text(min_size=1, max_size=200).filter(lambda texte: bool(texte.strip())))
def test_conserve_texte_non_blanc(texte):
    assert Avis(text=texte).text == texte
