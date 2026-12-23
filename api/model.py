"""Raccord entre l'API et le modèle entraîné au TP2."""
import os

from api.schemas import PredictResponse, Verdict
from sentiment_app.predict import charger_modele
from sentiment_app.predict import predict as _predict

SEUIL_ABSTENTION = float(os.getenv("SEUIL_ABSTENTION", "0.60"))


class SentimentClassifier:
    """Enveloppe du modèle TP2 pour l'API et la ligne de commande."""

    model_name = "tfidf-logreg (TP2, models/sentiment.joblib)"

    def __init__(self) -> None:
        charger_modele()

    def predict(self, text: str) -> PredictResponse:
        resultat = _predict(text)
        score = resultat["score"]
        label: Verdict = "POSITIVE" if resultat["label"] == "positive" else "NEGATIVE"
        if score < SEUIL_ABSTENTION:
            label = "INDETERMINE"
        return PredictResponse(label=label, score=score, text=text[:100])


def load_model() -> SentimentClassifier:
    return SentimentClassifier()
