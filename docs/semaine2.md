# TP2 — Entraînement et évaluation

Le générateur produit 290 avis équilibrés, dont 100 mitigés. Le découpage stratifié
réserve 58 avis au test, avant l'entraînement du TF-IDF et de la régression logistique.
Le jeu a été reconstruit à partir du sujet, car le kit TP2 n'était pas disponible.

Sur le jeu de démonstration reconstruit, le F1 macro vaut 1,000 et la matrice est
`[[29, 0], [0, 29]]` dans l'ordre négatif, positif. Les patrons se ressemblent entre
apprentissage et test, ce qui rend cette mesure optimiste. Le jeu d'or indépendant
montre notamment des erreurs sur la négation et l'ironie.

Sur les 20 000 avis Allociné, le F1 macro vaut 0,920 et la matrice sur les 4 000
avis de test est `[[1860, 181], [137, 1822]]`. Les deux fichiers de mesures
sont versionnés. L'entraînement Allociné écrit un modèle séparé.
