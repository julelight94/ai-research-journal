---
title: "L'IA peut-elle poser moins de questions ? Ce qu'il faut vérifier avant de prédire la réponse"
description: "Concevoir un test séparant l'efficacité des questions et l'autorisation, d'après une étude des réponses humaines et simulées."
permalink: "/fr/columns/2027/01/01/ai-clarifying-questions-approval-first/"
category: "Analyse de recherche"
section: "ai"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/ai-clarifying-questions-approval-first/"
image: "/assets/images/ai-clarifying-questions-approval-first-fr.svg"
image_alt: "100 demandes fictives. 20 nécessitent accord; 80 candidates à l'efficacité. Classement seul: Omettre les 25 derniers, 10 accords manqués. Séparer les accords d'abord: Omettre les 25 derniers, Les 20 accords restent."
image_caption: "Test fictif indépendant, pas de données de l'étude"
date: 2027-01-01 08:35:00 +0900
sources:
  - title: "Zihan Chen et al. — Asking or Confirming? How People and Simulated Users Answer AI Agents' Clarifying Questions"
    url: "https://arxiv.org/abs/2612.49042"
    note: "v1, 30-12-2026, working paper."
  - title: "Zihan Chen et al. — Full paper (PDF), arXiv:2612.49042"
    url: "https://arxiv.org/pdf/2612.49042"
    note: "Tableaux 1–2 et texte ; questions et appels distincts."
---

Si les personnes choisissent souvent la première recommandation, l'IA peut-elle poser moins de questions ? La probabilité d'une réponse différente décrit une partie de la valeur d'une question, mais ne détermine pas l'autorisation. Évaluons-les séparément.

## 1. Les personnes quittent aussi le menu

Le working paper du 30 décembre 2026 de Zihan Chen, Di Zhu, Zixuan Li et Lei Nico Zheng analyse 21 289 questions à choix unique dans les journaux publics SWE-chat et Agent Arena. Le tableau 1 compte 11 026 questions et 443 personnes côté développeurs, 10 263 et 2 838 côté utilisateurs généraux. Des dépôts servent de substitut à certaines identités de développeurs : le nombre de personnes n'est donc pas entièrement identifié.

| Résultat | Développeurs | Utilisateurs généraux |
|---|---:|---:|
| Accord avec la première option | 59 % | 33 % |
| Autre réponse | 31 % | 46 % |
| Non résolu | 10 % | 21 % |

Le classement utilise les réponses saisies comme les clics. Non résolu inclut l'absence de réponse. Sur un échantillon distinct, 17 % des développeurs et 34 % des utilisateurs généraux saisissaient une réponse ou n'y répondaient pas plutôt que de cliquer ; trois modèles Claude jouant les utilisateurs le faisaient au plus dans 4 % des cas. Cet échantillon compte 1 200 appels de l'outil de questions, non toute la population. Personnes, tâches et outils diffèrent entre journaux : ni causalité ni comportement universel ne sont établis.

## 2. Distinguer réponse différente et autorisation

L'évaluation hors ligne du classement montre qu'omettre hypothétiquement les 25 % d'appels les moins bien classés conservait 91 % (développeurs) et 85 % (utilisateurs généraux) des appels contenant une réponse qui changeait l'orientation. C'est une mesure au **niveau de l'appel d'outil**, non de réussite des tâches, d'autorisation ou de sécurité. Un choix fréquent de la première option n'autorise pas la suppression de données ni un envoi externe.

Par exemple, l'ordre des paragraphes d'un brouillon est facilement révisable dans le cadre autorisé. Une publication externe ou une modification difficilement réversible impose de vérifier les conséquences et l'autorisation d'abord. Réduire les questions vient ensuite.

## 3. Tester 100 demandes fictives

Supposons que 20 demandes sur 100 exigent un accord explicite selon une politique fictive, et que 80 soient des travaux autorisés, réversibles et peu risqués. Plaçons volontairement dix cas nécessitant un accord parmi les 25 appels les moins bien classés. C'est un contre-exemple éditorial, pas le résultat de l'étude. Le classement seul fait manquer dix questions d'accord. Protéger les 20 cas d'abord, puis omettre 25 parmi les 80 autres laisse 75 questions candidates dans les deux méthodes mais préserve les 20 cas nécessitant un accord.

```python
# 100 synthetic requests: 20 approval-required cases
risk = set(range(20))
# Lowest score first: 10 high-stakes + 90 other/later cases
order = list(range(10)) + list(range(20, 100)) + list(range(10, 20))
naive_skip = set(order[:25])
safe_skip = set([i for i in order if i not in risk][:25])
assert len(naive_skip) == len(safe_skip) == 25
assert len(naive_skip & risk) == 10
assert not (safe_skip & risk)
assert len(risk - safe_skip) == 20
print("4 checks passed")
```

Quatre assertions ont été exécutées en Python 3. Le code compare des ensembles, n'exécute aucune action et ne garantit pas la sécurité. Même en cas de faible risque, il faut demander si des informations nécessaires ou l'autorisation sont incertaines.

## 4. Ajouter des contrôles à l'évaluation

- Comparer une règle de première option ou de taux de réponse fixes. Avec des utilisateurs simulés, évaluer séparément texte libre, refus/silence et autres choix.
- Classer d'abord impact, réversibilité et accord nécessaire. Séparer classement et autorisation.
- Tester la réduction de questions peu risquées dans une copie de test, en mesurant exactitude, reprises et nombre de questions.
- Compter comme échecs l'action sans accord obligatoire, le silence pris pour consentement et le texte libre ignoré. Distinguer les mesures par appel de celles par question.

Une question collecte des informations et clarifie les limites des actions permises. Vérifier d'abord accord et conséquences, et utiliser ensuite les prévisions dans ce cadre. Le working paper a été vérifié le 1er janvier 2027.
