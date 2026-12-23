import os

from api.schemas import Resultat, Verdict
from sentiment_app.predict import charger_modele as charger_modele
from sentiment_app.predict import predict

SEUIL_ABSTENTION = float(os.getenv("SEUIL_ABSTENTION", "0.60"))


def predire(texte: str) -> Resultat:
    resultat = predict(texte)
    score = resultat["score"]
    label: Verdict = "POSITIVE" if resultat["label"] == "positive" else "NEGATIVE"
    if score < SEUIL_ABSTENTION:
        label = "INDETERMINE"
    return Resultat(label=label, score=round(score, 4), text=texte)
