"""Évaluer le jeu d'or avec le même contrat que l'API."""
import csv
from collections import Counter

from api.model import predire
from src.train import ROOT


def main() -> None:
    bilan: Counter[str] = Counter()
    with (ROOT / "data" / "jeu_or.csv").open(encoding="utf-8", newline="") as fichier:
        for avis in csv.DictReader(fichier):
            resultat = predire(avis["text"])
            label = resultat.label
            if label == "INDETERMINE":
                bilan["abstentions"] += 1
            elif label == avis["attendu"]:
                bilan["justes"] += 1
            else:
                bilan["erreurs"] += 1
                print(f"{label} au lieu de {avis['attendu']} : {avis['text']}")
    print(dict(bilan))


if __name__ == "__main__":
    main()
