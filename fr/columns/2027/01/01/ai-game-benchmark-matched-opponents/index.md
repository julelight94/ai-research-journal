---
title: "Le classement des IA de jeu change avec les adversaires : évaluer sur une référence commune"
description: "Lire la calibration Base-H d'AI-Esport Bench et tester une matrice fictive illustrant les inversions de classement entre groupes d'adversaires."
date: 2027-01-01 03:41:00 +0900
permalink: "/fr/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
category: "Analyse de recherche"
section: "ai"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
image: "/assets/images/ai-game-benchmark-matched-opponents-fr.svg"
image_alt: "Exemple fictif : adversaires différents A 90 %, B 60 % ; mêmes adversaires faciles et forts en parts égales A 60 %, B 80 %."
image_caption: "Graphique fictif original de victoires, ni points de classement de l'article ni mesures réelles."
sources:
  - title: "Chuyu Ma et al. — Return to the Rules: Black-Box LLMs Synthesizing Self-Evolving White-Box Decision Strategies on AI-Esport Bench"
    url: "https://arxiv.org/abs/2612.49047"
    note: "arXiv:2612.49047 v1, soumis le 30/12/2026 à 18:29 UTC ; préprint."
  - title: "Ma et al. — Full text, §5.1, §6.1, §7 and Appendices D, F"
    url: "https://arxiv.org/html/2612.49047v1"
    note: "Base-H, défauts de politique et limites ; vérifié le 01/01/2027."
---
Une IA de jeu mieux notée est-elle toujours plus forte ? Le sens du classement change si les adversaires diffèrent. Le préprint AI-Esport Bench de Chuyu Ma et collègues, soumis le 30 décembre 2026 à 18:29 UTC, le montre avec une évaluation sur adversaires communs. [1]

## 1. Base-H aligne les conditions

Les agents de codage LLM écrivent, pratiquent et modifient des règles en développement ; lors de l'évaluation finale, la politique figée joue sans appel LLM. Base-H compare 16 politiques figées de deux cohortes Hearthstone Battlegrounds face aux mêmes sept bots heuristiques, huit héros et 64 graines inédites, soit 512 parties par politique. [2, §6.1, annexe F]

Par rapport aux rangs initiaux, 55 comparaisons intra-cohorte sur 56 gardent leur ordre et 12 sur 64 entre cohortes s'inversent. Onze intervalles de confiance rapportés pour ces inversions excluent zéro. Il s'agit de points de placement de 1 à 8, non de taux de victoire génériques ni d'une compétence absolue. [2] Un type de bot de référence était accessible au développement, une seule session de développement par participant, et aucun test final indépendant des politiques figées contre l'apprentissage par renforcement profond (DRL). La version citée est un préprint, pas un fondement pour des classements universels.

## 2. Le choix des adversaires suffit à inverser un résultat

Matrice fictive originale, non une réplication ni un jeu réel. Imaginons A et B évalués contre des adversaires faciles et forts, chaque fois sur les mêmes numéros de graines 0–9. Les seuils du code génèrent dix résultats fictifs.

| Politique | Victoires faciles | Victoires fortes | Agrégat à poids égaux |
|---|---:|---:|---:|
| A | 9/10 | 3/10 | 12/20 = 60% |
| B | 10/10 | 6/10 | 16/20 = 80% |

Si A ne rapporte que les adversaires faciles et B que les forts, A mène 90 % à 60 %. Avec dix parties par type pour chacun, B mène 80 % à 60 %. B est également devant dans chaque condition. La seule répartition des adversaires suffit à inverser la comparaison.

```python
wins = {"A": {"easy": 9, "strong": 3},
        "B": {"easy": 10, "strong": 6}}

def rate(policy, opponents):
    trials = [int(seed < wins[policy][opponent])
              for opponent in opponents for seed in range(10)]
    return 100 * sum(trials) / len(trials)

raw = (rate("A", ["easy"]), rate("B", ["strong"]))
matched = (rate("A", ["easy", "strong"]),
           rate("B", ["easy", "strong"]))
assert raw == (90, 60)
assert matched == (60, 80)
assert raw[0] > raw[1] and matched[0] < matched[1]
assert all(rate("B", [o]) > rate("A", [o])
           for o in ["easy", "strong"])
print(raw, matched)
```

Les quatre assertions ont réussi en Python. Dix cas fictifs ne démontrent ni performance réelle ni confiance statistique : ce calcul déterministe illustre la pondération des adversaires. Un groupe commun ne garantit pas non plus le classement pour tous les styles.

## 3. Ajouter ces contrôles aux évaluations de jeu

- Consigner les versions des politiques et des adversaires de référence, cartes, héros et conditions initiales. Garder des graines inédites pour évaluation ; croiser les tests avec les mêmes adversaires et graines.
- Séparer classement de cohorte initial et scores communs. Si pondération selon les vrais utilisateurs, en préciser le fondement. Rapporter incertitude et taille d'échantillon avec les écarts.
- Contrôler les actions de jeu utiles, pas seulement la fin ou les erreurs. L'article décrit une politique qui achetait des unités sans les placer, terminant 80 640 parties dans deux cohortes avec un plateau vide sans exception. [2, §5.1, annexe D] Auditer séparément le nombre d'actions essentielles et les occasions légales.
- Une référence commune est une condition de test. Ajouter des adversaires fixes de forces et styles différents et des tests centrés sur les humains.

Code et schéma sont des exemples numériques ; aucun bot réel n'est exécuté ni déployé. Avant de comparer les scores, aligner qui affronte qui et sous quelles conditions.
