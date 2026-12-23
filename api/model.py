from api.schemas import Resultat
from src.predict import charger_modele as charger_modele
from src.predict import predict


def predire(texte: str) -> Resultat:
    resultat = predict(texte)
    return Resultat(
        label="POSITIVE" if resultat["label"] == "positive" else "NEGATIVE",
        score=round(resultat["score"], 4),
        text=texte,
    )
