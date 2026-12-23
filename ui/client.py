import os
from collections import Counter
from dataclasses import dataclass

import httpx

VERDICTS = {"POSITIVE": "Avis positif", "NEGATIVE": "Avis négatif", "INDETERMINE": "Je ne sais pas"}
INJOIGNABLE = "API injoignable. Vérifiez que le service est démarré."
REFUS = "Texte refusé. Saisissez entre 1 et 2 000 caractères, avec au moins un caractère visible."
SANS_MODELE = "Modèle indisponible. Réessayez lorsque l’API a rechargé le modèle."


@dataclass(frozen=True)
class Reponse:
    ok: bool
    label: str | None = None
    score: float | None = None
    message: str = ""


def creer_session() -> httpx.Client:
    return httpx.Client(base_url=os.getenv("API_URL") or "http://127.0.0.1:8000", timeout=5)


def erreur_http(code: int) -> Reponse:
    messages = {422: REFUS, 503: SANS_MODELE}
    return Reponse(False, message=messages.get(code, f"Erreur interne de l’API ({code})."))


def sante(session: httpx.Client) -> Reponse:
    try:
        response = session.get("/health")
    except httpx.TransportError:
        return Reponse(False, message=INJOIGNABLE)
    if response.status_code != 200:
        return erreur_http(response.status_code)
    return Reponse(True, message=response.json()["model"])


def predire(session: httpx.Client, texte: str) -> Reponse:
    try:
        response = session.post("/predict", json={"text": texte})
    except httpx.TransportError:
        return Reponse(False, message=INJOIGNABLE)
    if response.status_code != 200:
        return erreur_http(response.status_code)
    data = response.json()
    return Reponse(True, label=data["label"], score=data["score"])


def predire_lot(session: httpx.Client, avis: list[str]) -> list[dict]:
    lignes = []
    for texte in avis:
        reponse = predire(session, texte)
        lignes.append({
            "text": texte, "label": reponse.label, "score": reponse.score, "erreur": reponse.message,
        })
    return lignes


def resumer(lignes: list[dict]) -> dict[str, int]:
    counts = Counter(ligne["label"] or "ERREUR" for ligne in lignes)
    return {label: counts[label] for label in (*VERDICTS, "ERREUR")}
