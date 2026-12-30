---
layout: localized-post
lang: fr
translation_of: /columns/2026/12/30/long-horizon-is-not-a-clock/
permalink: /fr/columns/2026/12/30/long-horizon-is-not-a-clock/
title: "Combien d’heures dure une tâche à long horizon pour un agent IA ? Trois distinctions plus utiles"
description: "Une analyse de 1 295 articles montre un problème de mesure : longueur de la tâche, effort d’exécution et fiabilité doivent être distingués."
date: 2026-12-30 18:00:00 +0900
category: "Analyse de recherche"
section: ai
sources:
  - title: "Zihan Chen, Di Mu — How Long Is Long-Horizon?"
    url: "https://arxiv.org/abs/2612.43913"
    note: "Prépublication du 27 décembre 2026, non évaluée par les pairs."
  - title: "METR — Task-Completion Time Horizons of Frontier AI Models"
    url: "https://metr.org/time-horizons/"
    note: "Mis à jour le 8 septembre 2026 ; horizon temporel et méthodologie."
  - title: "METR — Expenditure Horizon (LinkedIn)"
    url: "https://www.linkedin.com/posts/metr-evals_introducing-expenditure-horizon-a-proposed-activity-7485426877654847488-MM0p"
    note: "Discussion publique complémentaire ; les questions éditoriales ne sont pas un véritable entretien."
---
Les équipes qui envisagent de confier du travail à une IA demandent souvent combien d’heures un agent peut travailler seul. Des recherches récentes invitent à revoir l’unité même de cette question. Dans leur prépublication du 27 décembre, Zihan Chen et Di Mu ont examiné 1 295 études d’évaluation. Parmi 369 articles traitant de tâches à long horizon et à plusieurs étapes dont le nombre d’étapes typique pouvait être déterminé, la médiane était de 30 étapes. Les 90 % centraux s’étendaient de 4,5 à 701 étapes. Seuls 6 % donnaient un seuil numérique pour définir une tâche à long horizon. Le même terme recouvre donc des difficultés très différentes. [1]

## Distinguer trois éléments

**La longueur de la tâche requise.** Définir les étapes indispensables à la livraison du résultat : préparation des données, traitement et vérification, par exemple.

**L’effort d’exécution.** Relever les appels, nouvelles tentatives, durée et coûts. Deux agents peuvent produire le même livrable par des chemins différents ; le nombre d’appels n’est pas en soi une mesure de réussite.

**La fiabilité de l’achèvement.** Définir d’abord les tests qui établissent le succès. L’horizon temporel de METR estime la probabilité de réussite de l’IA en fonction du temps nécessaire à un expert humain. Le seuil de 50 % ne signifie pas que l’IA fonctionne sans interruption pendant ce nombre d’heures : il signifie qu’elle devrait réussir environ la moitié des tâches d’évaluation correspondant à cette difficulté. METR précise que ses tâches portent principalement sur des travaux logiciels autonomes et faciles à vérifier. [2]

## Questions et objections

*Les questions qui suivent sont formulées par la rédaction à partir de sources publiques ; il ne s’agit pas d’un véritable échange.*

**Question : si les performances sur les tâches longues progressent, les entreprises peuvent-elles déléguer des processus entiers ?**

Pas nécessairement. La complexité croissante et la difficulté de juger la réussite sont deux problèmes différents. Dans l’analyse de la prépublication, 29 des 32 articles rapportant des taux de réussite de bout en bout selon la longueur constataient que le meilleur modèle comparé réussissait moins bien les tâches longues que les courtes. [1]

**Question : comment mieux utiliser les agents ?**

Prenons cinq étapes : classer une demande client, trouver la politique applicable, rédiger une réponse, vérifier les éléments probants et autoriser l’envoi. Définir un contrôle simple à chaque étape, puis consigner séparément la réussite prévue et la réussite observée. En supposant les étapes indépendantes, même un taux de réussite de 95 % par étape donne environ 77,4 % de réussite pour les cinq. C’est un calcul illustratif, non une mesure de l’étude. Des échecs corrélés ou de nouvelles tentatives changeraient le résultat. La rédaction du brouillon peut être automatisée, tandis qu’une action difficile à annuler, comme l’envoi, conserve une autorisation distincte.

## La prochaine expérience

Choisir dix processus à automatiser. Noter dans un même tableau les critères de réussite, le temps de travail humain, le coût total de l’agent, le nombre de corrections et les validations effectives. La semaine suivante, comparer l’évolution du taux de réussite des livrables vérifiables et du coût net, plutôt que la durée de fonctionnement de l’agent.

La prépublication de décembre n’évalue pas tous les agents et n’a pas encore été évaluée par les pairs. Compte tenu de ces limites, la conclusion utile aujourd’hui consiste à améliorer la définition du succès plutôt qu’à attendre simplement un modèle plus grand.
