# TP4 — Tests et seuil d’abstention

Le validateur Pydantic rejette les textes composés uniquement d'espaces, y compris
les espaces Unicode, avec un 422 structuré. Les exceptions internes du modèle, y
compris ValueError, reçoivent un 500 sans exposer le message technique. Les tests
d'intégration contrôlent aussi le refus de démarrer sans le modèle et le cas 503.

Sur les 58 exemples synthétiques de test, les 58 sont classés correctement à 0,50
et à 0,60. À 0,65, le modèle classe 53 avis et s'abstient sur 5. À 0,75, il
classe 30 avis. Le seuil de 0,60 conserve la couverture sur cette partition et
renvoie les termes inventés à une vérification humaine. Aucune erreur synthétique
n'a permis de comparer les seuils entre eux sur l'exactitude.

Le jeu d'or fait apparaître 6 verdicts justes, 12 abstentions et 2 erreurs.
La négation de « regrette » et l'ironie de « bravo » sont déclarées dans le CSV
et restent des échecs attendus stricts. La couverture API minimale est de 95 %.
