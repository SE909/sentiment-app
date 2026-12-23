from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from streamlit.testing.v1 import AppTest

from api.main import app
from ui import client

UI = Path(__file__).resolve().parents[1] / "ui" / "app.py"


@pytest.mark.parametrize(("texte", "label"), [
    ("Livraison rapide, produit conforme, très satisfait", "Avis positif"),
    ("Produit cassé et service injoignable, à fuir", "Avis négatif"),
    ("xqzvb wlkptr grombu", "Je ne sais pas"),
])
def test_affichage(monkeypatch, texte, label):
    monkeypatch.setattr(client, "creer_session", lambda: TestClient(app))
    page = AppTest.from_file(str(UI)).run()
    assert "API prête" in page.caption[0].value
    page.text_area[0].set_value(texte)
    page.button[0].click().run()
    assert not page.exception
    assert page.metric[0].label == label


def test_texte_refuse(monkeypatch):
    monkeypatch.setattr(client, "creer_session", lambda: TestClient(app))
    page = AppTest.from_file(str(UI)).run()
    page.text_area[0].set_value("   ")
    page.button[0].click().run()
    assert "Texte refusé" in page.warning[0].value
