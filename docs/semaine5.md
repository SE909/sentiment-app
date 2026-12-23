# TP5 — Interface Streamlit

La page demande l’état de l’API au chargement. Une prédiction seule déclenche
un appel POST à /predict. L'abstention s'affiche comme « Je ne sais pas », avec
le score et un message demandant une relecture.

Le client traite les codes HTTP. Un texte vide déclenche un avertissement.
Un modèle indisponible ou une connexion refusée déclenche un message d'erreur.
Les essais de l'interface démarrent l'API en mémoire avec TestClient.

Pour un fichier, le client envoie un avis par requête. Le tableau affiche chaque
verdict ou erreur. Le bilan compte les avis positifs, négatifs, à vérifier et les
erreurs. Le CSV exporté reprend les lignes du tableau.
