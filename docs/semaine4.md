# TP4 — Tests, seuil et qualité

## 1. Couverture

La suite couvre le démarrage, la validation, les verdicts, les réponses 503
et les pannes du classifieur. La mesure locale donne 100 % sur les modules API.

## 2. Défauts trouvés

Un corps JSON invalide, un champ absent, un nombre et les textes trop longs ou
blancs reçoivent un 422 structuré. Les tests de propriété contrôlent des textes
Unicode valides et exclusivement blancs. Les pannes internes `RuntimeError` et
`ValueError` reçoivent un 500 générique testé sur l'API en mémoire.

## 3. Seuil d'abstention

| Seuil | Avis classés | Exactitude sur les classés | Erreurs | Abstentions |
| ---: | ---: | ---: | ---: | ---: |
| 0,50 | 58 | 87,9 % | 7 | 0 |
| 0,60 | 42 | 95,2 % | 2 | 16 |
| 0,70 | 37 | 100 % | 0 | 21 |

Le seuil 0,60 du TP retire cinq erreurs par rapport au verdict systématique,
avec seize avis orientés vers une relecture. Les mots inventés obtiennent
une confiance de 0,5162 et se classent `INDETERMINE`.

## 4. Jeu d'or

Les vingt avis d'évaluation donnent six verdicts justes, onze abstentions et trois
erreurs franches. Les trois erreurs restent dans le CSV et sont documentées.
Les échecs attendus sont stricts et signaleront le jour où le verdict s'améliore.

## 5. Outils statiques

Ruff et mypy passent sur le code livré. Le crochet local du kit appelle Ruff
et mypy depuis l'environnement virtuel. GitHub Actions vérifie ces commandes.
