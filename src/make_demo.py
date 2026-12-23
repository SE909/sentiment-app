"""Écrire 290 avis synthétiques équilibrés, dont 100 mitigés."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "demo_reviews.csv"
THEMES = (
    ("la livraison", "le produit", "Livraison rapide et soignée", "Livraison tardive et colis cassé"),
    ("le remboursement", "la commande", "Remboursement obtenu sans attendre", "Remboursement refusé après plusieurs relances"),
    ("l'installation", "la notice", "Installation facile et notice claire", "Installation impossible et notice confuse"),
    ("le service", "le vendeur", "Service disponible et réponse utile", "Service injoignable et réponses incompréhensibles"),
    ("le matériel", "la garantie", "Matériel solide et finitions propres", "Matériel fragile et défaut dès le premier jour"),
)
POS = (
    "produit conforme, très satisfait", "je recommande sans hésiter", "excellente qualité",
    "c'est un achat réussi", "je rachèterai volontiers", "tout fonctionne parfaitement",
    "très bonne surprise", "rien à redire", "bonne expérience dans l'ensemble",
    "résultat impeccable", "réponse claire et rapide", "très bon rapport qualité prix",
    "je suis ravi", "mes attentes sont dépassées", "livraison rapide, produit conforme",
    "emballage soigné", "super suivi", "vraiment pratique", "le résultat me plaît",
)
NEG = (
    "produit cassé, à fuir", "je déconseille cet achat", "qualité médiocre",
    "c'est un achat raté", "je regrette la commande", "rien ne fonctionne",
    "très mauvaise surprise", "un vrai désastre", "expérience décevante",
    "produit inutilisable", "service injoignable", "prix trop élevé pour cette qualité",
    "je suis très déçu", "mes attentes sont loin d'être satisfaites", "produit cassé et service injoignable",
    "emballage abîmé", "aucun suivi", "vraiment compliqué", "le résultat est catastrophique",
)
CONTEXTES = (
    "Au départ", "Pour cet achat", "À la réception", "Dans mon cas", "Après une semaine",
    "La première fois", "Pendant les vacances", "D'après mon essai", "Pour un cadeau", "Ce mois-ci",
)


def avis_demo():
    for sujet, objet, bien, mal in THEMES:
        for conclusion in POS:
            yield f"{bien} pour {objet} : {conclusion}.", "positive", "simple"
        for conclusion in NEG:
            yield f"{mal} pour {objet} : {conclusion}.", "negative", "simple"
        for indice, contexte in enumerate(CONTEXTES):
            if indice >= 6:
                yield f"{contexte}, {bien.lower()}. Malgré cela, {mal.lower()} reste secondaire.", "positive", "mitigé"
                yield f"{contexte}, {mal.lower()}. Malgré cela, {bien.lower()} ne compense rien.", "negative", "mitigé"
                continue
            yield f"{contexte}, {sujet} pose problème : {mal.lower()}, mais {bien.lower()}.", "positive", "mitigé"
            yield f"{contexte}, {sujet} semble réussi : {bien.lower()}, mais {mal.lower()}.", "negative", "mitigé"


def main() -> None:
    rows = list(avis_demo())
    with DATA.open("w", encoding="utf-8", newline="") as fichier:
        writer = csv.writer(fichier)
        writer.writerow(("review", "label", "type"))
        writer.writerows(rows)
    print(f"{len(rows)} avis écrits dans {DATA.name}, dont 100 mitigés.")


if __name__ == "__main__":
    main()
