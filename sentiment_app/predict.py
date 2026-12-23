"""Charger le pipeline entraîné et prédire le sentiment d'un avis."""
import argparse
import os
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal, TypedDict

import joblib

RACINE = Path(__file__).resolve().parents[1]


def chemin_modele() -> Path:
    return Path(os.environ.get("SENTIMENT_MODELE") or RACINE / "models" / "sentiment.joblib")


MODELE = chemin_modele()
Etiquette = Literal["positive", "negative"]


class Prediction(TypedDict):
    label: Etiquette
    score: float


@lru_cache(maxsize=1)
def charger_modele() -> Any:
    if not MODELE.is_file():
        raise FileNotFoundError(
            f"Modèle introuvable : {MODELE}. Lancez python src/train.py "
            "ou indiquez son chemin dans la variable SENTIMENT_MODELE."
        )
    return joblib.load(MODELE)


def predict(texte: str) -> Prediction:
    texte = texte.strip()
    if not texte:
        raise ValueError("texte vide")
    model = charger_modele()
    scores = model.predict_proba([texte])[0]
    index = int(scores.argmax())
    return {"label": model.classes_[index], "score": float(scores[index])}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("texte")
    try:
        resultat = predict(parser.parse_args().texte)
    except (FileNotFoundError, ValueError) as erreur:
        parser.exit(1, f"{erreur}\n")
    print(f"{resultat['label']} (confiance {resultat['score']:.0%})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
