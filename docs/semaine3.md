# TP3 — API FastAPI

Le démarrage charge le pipeline. Un fichier absent fait échouer le démarrage afin que le
service ne soit pas déclaré prêt. Le code 503 couvre la perte de disponibilité du modèle
dans un processus qui a déjà démarré.

Pydantic protège l'entrée HTTP. La fonction de prédiction contrôle aussi le texte vide
car elle est appelée depuis d'autres points d'entrée. Le TP4 harmonise le refus d'un
texte composé uniquement d'espaces avec les autres erreurs de validation.

Les tests exercent /health, les deux classes et les réponses 422. La CI reconstruit
le modèle avant d'exécuter les tests.
