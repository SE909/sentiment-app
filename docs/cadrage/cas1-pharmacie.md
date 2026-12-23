# Fiche de cadrage : Ordonnances incomplètes en pharmacie

> Remplir chaque rubrique en une à trois phrases. Les rubriques marquées (obligatoire) sont vérifiées par `pytest`.

## Besoin en une phrase (obligatoire)

Signaler au pharmacien les champs manquants d’une ordonnance selon une liste de contrôles validée.

## Utilisateur final (obligatoire)

Le pharmacien titulaire ou son équipe consulte les alertes lorsqu’une ordonnance est présentée.

## Approche retenue (obligatoire)

Cocher une seule case :

- [x] Règles métier
- [ ] Machine learning
- [ ] RAG
- [ ] Modèle génératif seul

## Justification (obligatoire, citer au moins deux critères de la grille : (a) données étiquetées, (b) vérifiabilité, (c) coût par requête, (d) conséquence d'une erreur)

(b) Chaque alerte doit correspondre à une règle identifiable. (d) Une omission peut retarder la vérification du dossier, donc chaque alerte indique le champ à examiner.

## Données nécessaires et leur origine (obligatoire)

Un référentiel de champs requis maintenu par la pharmacie et des ordonnances fictives couvrant les cas limites servent à définir et vérifier les contrôles.

## Métrique de succès et seuil d'acceptation (obligatoire)

Sur un lot de cas fictifs revus par le pharmacien, détecter toutes les omissions critiques et limiter les alertes injustifiées à 5 %.

## Conséquence d'une erreur et validation humaine prévue (obligatoire)

Une omission non signalée peut passer inaperçue. Le pharmacien vérifie le document original et décide de la suite.

## Risques éthiques ou de confidentialité (obligatoire)

Les données de santé imposent un accès restreint et une durée de conservation minimale. Les tests utilisent uniquement des exemples fictifs.

## Approche écartée et pourquoi (facultatif)

Un modèle génératif pourrait inventer un champ manquant et rendrait les alertes difficiles à auditer.
