# TP6 — Paquet installable

## 1. Pourquoi le modèle est-il fourni séparément ?

La roue distribue le code de `sentiment_app`, `api` et `ui`.
Le pipeline se reconstruit avec les scripts du TP2. Pour installer la roue
ailleurs, `SENTIMENT_MODELE` indique le chemin absolu du fichier entraîné.

## 2. Qu'est-ce qui a changé dans l'import de l'API ?

`api/model.py` importe directement `sentiment_app.predict`. Le module de
compatibilité du kit conserve les usages de `src/predict.py` dans les premiers TP.

## 3. Que requiert l'installation hors du dépôt ?

Sans modèle, la commande indique un fichier manquant, explique l'utilisation
de `SENTIMENT_MODELE` et retourne le code 1. Une fois le chemin fourni, elle
rend le même verdict que l'API. La roue demande scikit-learn 1.5.2, la version
qui a entraîné le modèle sérialisé.
