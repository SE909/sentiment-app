# TP2 — Entraînement et évaluation

## Mesures

| Jeu | Total | Test | F1 macro | Matrice, ordre négatif puis positif |
| --- | ---: | ---: | ---: | --- |
| Démonstration officielle | 290 | 58 | 0,879 | `[[27, 2], [5, 24]]` |
| Allociné | 20 000 | 4 000 | 0,920 | `[[1860, 181], [137, 1822]]` |

Le découpage stratifié avec graine 42 intervient avant la vectorisation.
Le vocabulaire compte 316 termes pour la démonstration et 149 529 pour Allociné.
Les mesures sont dans `models/metrics.json` et `models/metrics_allocine.json`.

## Analyse des erreurs

Les sept erreurs du jeu de démonstration portent sur des avis mitigés.
Dans l'avis qui commence par « Taille trop petite et retour payant », le modèle
retient ces expressions négatives malgré l'appréciation favorable qui suit.
Les n-grammes courts captent les expressions locales et perdent une partie
du retournement exprimé à l'échelle de la phrase.
