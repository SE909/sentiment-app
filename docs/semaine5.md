# TP5 — Interface Streamlit

## 1. Pourquoi passer par l'API ?

Le client du kit appelle `/health` et `/predict` par HTTP. La page conserve le
même contrat lorsque le modèle est réentraîné ou lorsque l'API change d'adresse.

## 2. Que montre l'interface lorsque le modèle hésite ?

L'avis « xqzvb wlkptr grombu » affiche « Je ne sais pas », 52 % et un message
de relecture. La même décision vaut en ligne de commande grâce au classifieur commun.

## 3. Que voit l'utilisateur en cas d'erreur ? Que donne le fichier d'exemple ?

La page indique « API injoignable » si le serveur est arrêté et « Texte refusé »
pour un avis blanc. Le CSV officiel produit trois avis positifs, deux négatifs
et un avis à vérifier. Le tableau et le CSV exporté reprennent les six verdicts.
