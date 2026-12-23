# Sentiment App

Application d’analyse d’avis en français. L’API renvoie un verdict, un score
et le texte analysé. En dessous de 60 % de confiance, elle renvoie `INDETERMINE`.
Streamlit permet d'analyser un avis ou un CSV et d'exporter les résultats.

## Démarrer sous Windows

Avec Python 3.11 et Git, depuis le dépôt dans PowerShell.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe src/make_demo.py
.\.venv\Scripts\python.exe src/train.py
.\.venv\Scripts\sentiment.exe predict "Livraison rapide, produit conforme, très satisfait"
.\.venv\Scripts\sentiment.exe serve
```

Dans un deuxième terminal, lancer `.\.venv\Scripts\sentiment.exe ui` puis ouvrir
[Streamlit](http://127.0.0.1:8501). L'exemple [avis_exemple.csv](data/avis_exemple.csv)
sert à essayer un lot. L'API expose [sa documentation](http://127.0.0.1:8000/docs).
Sous Linux, utiliser `.venv/bin/` à la place de `.venv\Scripts\`.

`API_URL` configure l’adresse utilisée par Streamlit.
`SENTIMENT_MODELE` indique le chemin du modèle à charger.
`SEUIL_ABSTENTION` remplace le seuil par défaut de 0,60 avec une valeur décimale.

## Vérifier et construire

```powershell
.\.venv\Scripts\python.exe scripts/check_setup.py
.\.venv\Scripts\python.exe -m pytest -q --cov=api --cov-fail-under=95
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m mypy api
.\.venv\Scripts\python.exe -m build --wheel
```

Pour installer la roue ailleurs, utiliser le fichier de `dist/` avec pip et
indiquer un chemin absolu vers le modèle via `SENTIMENT_MODELE`. La roue inclut
l'API et la commande. L'extra `ui` installe les dépendances de Streamlit.

L’entraînement optionnel `python src/train.py --allocine` produit un modèle et
des mesures séparés. Choisir `models/sentiment_allocine.joblib` avec
`SENTIMENT_MODELE` pour l’utiliser. Le jeu d’or et l’exemple CSV reposent sur
le modèle de démonstration.

## Supports officiels du cours

Le ZIP de départ du TP1 vient de **IA-DEV-G1**. Les scripts, tests, énoncés et
guides des TP2 à TP6 sont issus de **IA-DEV-DEP-G1**, lot « Ressources étudiants ».
Le [journal de bord](docs/journal-tp1-tp6.md) consigne les contrôles refaits
avec ces supports. Les trois fiches du TP1 et le jeu d'or rédigé pour le projet
ont été conservés. Le jeu d'or vide du kit est un canevas à remplir.

## TP et comptes rendus

1. [Cadrage](docs/cadrage) et [environnement](TP1-ENONCE.md)
2. [Données, modèle et mesures](docs/semaine2.md)
3. [API FastAPI](docs/semaine3.md)
4. [Tests, abstention et jeu d’or](docs/semaine4.md)
5. [Interface Streamlit](docs/semaine5.md)
6. [Paquet installable](docs/semaine6.md)

Le contrôle du binôme est conservé dans la suite du TP1. L’historique possède
actuellement un seul auteur, Sara Elasmar. Le deuxième membre doit publier
son propre commit pour valider ce contrôle.
