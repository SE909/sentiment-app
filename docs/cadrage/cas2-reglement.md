# Fiche de cadrage : Questions sur le règlement intérieur

> Remplir chaque rubrique en une à trois phrases. Les rubriques marquées (obligatoire) sont vérifiées par `pytest`.

## Besoin en une phrase (obligatoire)

Aider le personnel et les étudiants à retrouver la règle applicable en citant l’article et la version du règlement.

## Utilisateur final (obligatoire)

Les étudiants et le personnel posent des questions pratiques. Le service administratif valide les réponses ambiguës.

## Approche retenue (obligatoire)

Cocher une seule case :

- [ ] Règles métier
- [ ] Machine learning
- [x] RAG
- [ ] Modèle génératif seul

## Justification (obligatoire, citer au moins deux critères de la grille : (a) données étiquetées, (b) vérifiabilité, (c) coût par requête, (d) conséquence d'une erreur)

(b) La citation permet de vérifier chaque réponse dans le texte officiel. (d) Une réponse erronée peut faire manquer une échéance, donc l’outil s’abstient lorsque les extraits sont insuffisants.

## Données nécessaires et leur origine (obligatoire)

Le secrétariat fournit le règlement officiel, ses annexes et leurs dates d’effet. Un jeu de questions avec articles de référence sert à la recette.

## Métrique de succès et seuil d'acceptation (obligatoire)

Sur 50 questions validées, viser au moins 90 % de réponses correctes avec citation et vérifier l’abstention hors périmètre.

## Conséquence d'une erreur et validation humaine prévue (obligatoire)

Une mauvaise règle peut entraîner une démarche erronée. Le secrétariat traite les cas ambigus et confirme les décisions individuelles.

## Risques éthiques ou de confidentialité (obligatoire)

Les questions peuvent contenir des informations personnelles. Limiter la journalisation et réserver les documents internes aux utilisateurs autorisés.

## Approche écartée et pourquoi (facultatif)

Un générateur seul pourrait répondre avec une ancienne version sans permettre de retrouver l’article.
