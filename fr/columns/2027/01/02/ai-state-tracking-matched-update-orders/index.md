---
date: 2027-01-02 17:35:00 +0900
title: "Une IA peut répondre juste deux fois sans réussir le suivi d’état : le test d’ordre"
description: "Comparer deux historiques au même état final et leurs marges pour détecter un effet d’ordre invisible dans l’exactitude."
permalink: "/fr/columns/2027/01/02/ai-state-tracking-matched-update-orders/"
category: "Analyse de recherche"
section: "ai"
tags: ["AI","State tracking","Evaluation"]
image: "/assets/images/ai-state-tracking-matched-update-orders-fr.svg"
image_alt: "Deux ordres aboutissent au même stock ; les marges fictives 2,20 et 0,41 donnent un écart ajusté de 1,79."
image_caption: "Schéma original · exemple fictif, pas des mesures de modèle"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/ai-state-tracking-matched-update-orders/"
sources:
  - title: "Xu et al. — Understanding State Tracking in Multimodal LLMs, arXiv:2612.51117"
    url: "https://arxiv.org/abs/2612.51117"
    note: "arXiv v1 ; déposé le 2026-12-31 UTC ; ICLR 2027 indiqué"
  - title: "Xu et al. — Understanding State Tracking in Multimodal LLMs (full paper)"
    url: "https://arxiv.org/html/2612.51117v1"
    note: "Texte intégral ; sections 3.2 et 4.2 ; méthode et résultats"
---

## L’exactitude peut masquer une différence

Une IA qui actualise un état peut-elle privilégier la bonne réponse différemment selon l’ordre des mises à jour, alors que l’état final reste identique ? Zixiang Xu et ses collègues l’ont étudié sur des graphes dans Understanding State Tracking in Multimodal LLMs (arXiv v1, 31 décembre 2026 UTC). La notice arXiv indique une communication ICLR 2027. [1][2]

Les chercheurs ont ajouté les deux mêmes arêtes dans des ordres inverses, en conservant le graphe final, la question, les candidats et la modalité d’entrée. La marge de la bonne réponse est la différence de log-vraisemblance entre la réponse correcte et le meilleur candidat incorrect. Une question témoin appariée sur une propriété inchangée sert à corriger les effets d’ordre généraux.

Sur les graphes complets à quatre sommets, les sept modèles testés ont fourni des éléments contraires à la suffisance de l’état final. Parmi huit combinaisons de modèle, type de question et modalité pour Qwen3-VL-8B et Gemma-4-12B, quatre avaient une exactitude parfaite dans les deux ordres ; pour trois de ces quatre, la marge dépendait encore de l’ordre. [2] Une exactitude parfaite ne démontre donc pas un état de raisonnement identique. Ce résultat concerne des expériences de graphes limitées, non toutes les tâches de travail ni la calibration de confiance réelle.

## Exemple fictif de stock

Cet exemple éditorial ne reproduit pas l’article scientifique. Partons de A=2, B=3, C=4. Augmentons A de 1 et B de 2, dans les deux ordres. Le résultat est toujours A=3, B=5, C=4. Fixons la question sur A et ses candidats 3 et 2. C, inchangé, avec les candidats 4 et 3, sert de question témoin.

| Résultat fictif | Historique 1 | Historique 2 |
|---|---:|---:|
| Probabilité supposée de 3 correct | 0,90 | 0,60 |
| Probabilité supposée de 2 incorrect | 0,10 | 0,40 |
| Marge ln(p_correct/p_incorrect) | 2,20 | 0,41 |
| Marge témoin (0,8 contre 0,2) | 1,39 | 1,39 |

Les deux historiques répondent 3, mais l’écart de marge ajusté vaut environ (2,197−0,405)−(1,386−1,386)=1,79. Ce sont des logarithmes naturels. Les probabilités sont inventées pour expliquer le calcul, pas produites par un modèle ; la rédaction a contrôlé indépendamment par code l’égalité des états finaux et l’arithmétique. Sans accès aux log-vraisemblances, des mesures séparées comme les fréquences de réponse peuvent évaluer la sensibilité à l’ordre, mais ne constituent pas la marge de l’étude.



## Petite règle de validation pratique

- Inversez seulement les mises à jour commutatives et vérifiez chaque état final avec un code indépendant ou des données de référence.
- Fixez la formulation, la question finale, les candidats et les paramètres du modèle ; ajoutez une propriété inchangée comme témoin.
- Notez exactitude et marges, si disponibles, séparément. Une véritable évaluation exige de nombreuses instances répétées et une incertitude statistique ; une paire seule ne juge pas le modèle.

Si l’ordre change l’état, comme lors d’une remise et d’un arrondi, ou si la question porte sur l’historique, une réponse invariante à l’ordre ne doit pas être exigée. Le test s’applique seulement quand l’état final sémantique et la question restent identiques. Il ne lit pas directement l’état interne du modèle et n’autorise aucune action réelle.
