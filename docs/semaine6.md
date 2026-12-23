# TP6 — Paquet installable

La commande `sentiment --version` lit la version 0.6.0 depuis le paquet. Les
sous-commandes `predict`, `serve` et `ui` partagent la même logique
d'abstention. Le fichier `src/predict.py` reste compatible avec les premiers TP.

La roue inclut `sentiment_app`, `api`, `ui` et leurs métadonnées. L'installation
hors du dépôt requiert un chemin absolu vers le modèle via `SENTIMENT_MODELE`.
Sans modèle, la commande explique la configuration et retourne le code 1.

Le modèle a été produit avec scikit-learn 1.5.2. La roue déclare exactement cette
version pour éviter de relire un pipeline sérialisé avec une version différente.
GitHub Actions reconstruit le modèle et essaie la roue dans un environnement séparé.
