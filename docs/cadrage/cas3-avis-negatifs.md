# Fiche de cadrage : Priorisation des avis négatifs

> Remplir chaque rubrique en une à trois phrases. Les rubriques marquées (obligatoire) sont vérifiées par `pytest`.

## Besoin en une phrase (obligatoire)

Classer les avis en français pour présenter les retours négatifs en priorité au service client.

## Utilisateur final (obligatoire)

Les agents du service client consultent la file des avis négatifs et relisent les cas incertains.

## Approche retenue (obligatoire)

Cocher une seule case :

- [ ] Règles métier
- [x] Machine learning
- [ ] RAG
- [ ] Modèle génératif seul

## Justification (obligatoire, citer au moins deux critères de la grille : (a) données étiquetées, (b) vérifiabilité, (c) coût par requête, (d) conséquence d'une erreur)

(a) Des avis annotés permettent d’apprendre puis de mesurer la qualité. (c) Un modèle linéaire traite les avis à faible coût. (d) Une abstention permet d’orienter les cas ambigus vers une relecture.

## Données nécessaires et leur origine (obligatoire)

Des avis anonymisés et labellisés par le service client sont séparés en apprentissage, validation et test. Les doublons restent dans une seule partition.

## Métrique de succès et seuil d'acceptation (obligatoire)

Viser un rappel de 90 % sur les avis négatifs dans le jeu de recette et publier aussi le F1 macro et le taux d’abstention.

## Conséquence d'une erreur et validation humaine prévue (obligatoire)

Un avis négatif omis peut ralentir une prise en charge. Les agents relisent les abstentions et auditent régulièrement un échantillon d’avis positifs.

## Risques éthiques ou de confidentialité (obligatoire)

Retirer les coordonnées et identifiants avant analyse. Contrôler les performances sur les formulations régionales, l’ironie et les avis mitigés.

## Approche écartée et pourquoi (facultatif)

Des listes de mots seules couvrent mal les variantes du français et les avis qui mélangent deux sentiments.
