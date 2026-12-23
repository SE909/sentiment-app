# TP3 — API FastAPI

## 1. Pourquoi refuser le démarrage sans le modèle ?

Le test d'intégration reçoit une `FileNotFoundError` lorsque le pipeline est
introuvable. Le chargement au démarrage évite de servir une API incapable de
prédire. Les routes renvoient 503 lorsqu'un service déjà démarré perd son classifieur.

## 2. Pourquoi contrôler un texte vide à deux endroits ?

Pydantic traduit le refus HTTP en 422 avec une liste d'erreurs dans `detail`.
La validation dans `predict()` protège aussi la commande et les scripts Python,
qui peuvent appeler la prédiction sans envoyer de requête HTTP.
