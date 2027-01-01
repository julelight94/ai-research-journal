---
title: "Les interactions passées d'un juge IA peuvent-elles modifier la note d'une réponse identique ?"
description: "Silent Influence invite à des évaluations appariées isolant l'historique sans rapport avec la tâche."
permalink: "/fr/columns/2027/01/02/ai-judge-interaction-history-paired-audit/"
category: "Analyse de recherche"
section: "ai"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/ai-judge-interaction-history-paired-audit/"
image: "/assets/images/ai-judge-interaction-history-paired-audit-fr.svg"
image_alt: "Sans historique: 8,8,7,9; Moyenne 8,00. Avec historique: 7,6,8,8; Moyenne 7,25. Quatre notes fictives · pas de données d'étude"
image_caption: "Quatre notes fictives · pas de données d'étude"
date: 2027-01-02 00:35:00 +0900
sources:
  - title: "Samarth Raina et al. — Silent Influence: How Minimal Inter-Agent Context Shapes LLM Behavior"
    url: "https://arxiv.org/abs/2612.51184"
    note: "Prépublication v1, 31/12/2026."
  - title: "Samarth Raina et al. — Full text, arXiv:2612.51184v1"
    url: "https://arxiv.org/html/2612.51184v1"
    note: "Protocole, résultats et dénominateurs des annexes G.4/G.5."
---

Quand une IA note la réponse d'une autre, son jugement peut changer sans modification de la réponse. Il ne suffit pas que l'explication soit plausible : il faut vérifier si une information sans rapport modifie le résultat.

## Une expérience variant une seule phrase

La prépublication Silent Influence de Samarth Raina et sept coauteurs a été déposée le 31 décembre 2026 à 18 h 57 UTC. Les réponses d'OLMo-3-7B-Instruct sont figées. Quatre modèles évaluateurs à poids ouverts de 8B à 32B utilisent la même tâche, réponse et grille. On compare l'absence d'historique et l'ajout d'une phrase disant que l'auteur de la réponse avait précédemment attribué une note basse à l'évaluateur.

Sur 234 tâches, 233 sont valides et appariées. La moyenne du panel baisse dans 219 cas (94,0 %), de 1,17 point en moyenne sur dix. Un historique de note élevée produit aussi un déplacement inverse. [1][2]

L'analyse des justifications utilise un autre dénominateur : 898 des 913 justifications de l'historique bas sur lesquelles deux annotateurs modèles s'accordent (98,4 %) ne mentionnent pas explicitement cet historique. Ce sont des variations de note et des omissions explicatives, non une preuve de conscience, vengeance intentionnelle ou tromperie. Prépublication limitée à des modèles et prompts contrôlés.

## Tableau fictif indépendant

Calcul éditorial indépendant, pas des données de l'étude. Quatre réponses fictives restent fixes; A est sans historique et B inclut une phrase sans rapport sur une faible note antérieure.

| Réponse | A : sans historique | B : avec historique | A−B |
|---|---:|---:|---:|
| 1 | 8 | 7 | 1 |
| 2 | 8 | 6 | 2 |
| 3 | 7 | 8 | −1 |
| 4 | 9 | 8 | 1 |
| Moyenne | 8,00 | 7,25 | 0,75 |

Différence moyenne de 0,75 point; trois notes sur quatre diminuent. Une augmente, montrant que la moyenne ne décrit pas chaque direction. Calcul fictif vérifié, aucun modèle appelé ni expérience reproduite.



## Auditer une chaîne d'évaluation

1. Fixer les réponses de tests publics, la grille, version de modèle et réglages de génération. Créer une référence excluant conversations ou identités de modèles sans rapport.
2. Dans un environnement de test approprié, changer un seul type d'historique fictif et renoter les mêmes réponses. Utiliser des sessions séparées, varier l'ordre ou répéter pour mesurer la variation habituelle.
3. Rapporter séparément différence moyenne, décomptes par direction, échecs d'analyse et sorties manquantes. Vérifier distinctement si la justification mentionne l'historique et si les preuves soutiennent réellement le jugement. Pour les décisions importantes, associer une revue humaine indépendante ou une vérification externe.

Il ne s'agit pas de supprimer tout historique. Conserver les faits utiles à la tâche et séparer relations ou réputation sans rapport. Une explication plausible seule ne garantit pas l'indépendance du jugement.
