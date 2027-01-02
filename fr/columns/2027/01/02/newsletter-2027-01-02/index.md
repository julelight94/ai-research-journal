---
title: "Newsletter AI Research Journal #4 : peut-on se fier à un score d'action ?"
description: "Quatre travaux IA de la liste du 1er janvier : agents persistants, attente, comparaison appariée et surprise de généralisation."
date: 2027-01-02 09:35:00 +0900
permalink: "/fr/columns/2027/01/02/newsletter-2027-01-02/"
category: "Newsletter de recherche"
section: newsletter
tags: ["Newsletter", "AI Research", "Agents", "Evaluation"]
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/newsletter-2027-01-02/"
image: "/assets/images/newsletter-2027-01-02-fr.svg"
image_alt: "Interroger la résolution complète, l'effet de l'attente, les désaccords et les échecs nouveaux."
image_caption: "Schéma éditorial original · pas d'addition entre métriques d'études différentes."
sources:
  - title: "Zheng Jiang et al. — PersonalOSWorld"
    url: "https://arxiv.org/abs/2612.51073"
    note: "v1 12/31 18:23:48 UTC, 102 tâches tableau 3"
  - title: "Qiang Ma et al. — To Wait or Not to Wait"
    url: "https://arxiv.org/abs/2612.50894"
    note: "v1 12/31 16:57:48 UTC, attente contrefactuelle"
  - title: "Hongwei Zhang et al. — Before Declaring a Winner in LLM Evaluation"
    url: "https://arxiv.org/abs/2612.50984"
    note: "v1 12/31 17:42:53 UTC, population finie"
  - title: "Lexin Zhou et al. — Fighting Goodhart's Law: Measuring Generalization Surprise in AI"
    url: "https://arxiv.org/abs/2612.51058"
    note: "v1 12/31 18:16:51 UTC, modèle de surprise"
  - title: "arXiv — Computation and Language recent submissions"
    url: "https://arxiv.org/list/cs.CL/recent"
    note: "Liste du 1er janvier, actualisable"
  - title: "arXiv — Artificial Intelligence recent submissions"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "Liste du 1er janvier, actualisable"
  - title: "arXiv — Availability of submissions"
    url: "https://info.arxiv.org/help/availability.html"
    note: "Calendrier des annonces et jours fériés"
---
**AI Research Journal · 2 janvier 2027, 09:35 KST.** Quatre articles ont été sélectionnés dans la liste arXiv du 1er janvier, vérifiée pour les 24 heures précédentes. Leurs v1 ont été soumises le 31 décembre UTC ; l'annonce habituelle du jeudi à 20h côte Est américaine correspond au vendredi 10h KST. Jours fériés et changements de calendrier sont possibles : distinguons les dates de soumission et de liste. [5–7] Nous n'avons pas reproduit indépendamment les expériences.

## 1. Agents persistants : une réussite partielle n'est pas une résolution totale

PersonalOSWorld de Zheng Jiang et ses collègues évalue des agents sur de véritables interfaces graphiques dans 46 environnements personnels synthétiques persistants. Il couvre plus de 12 applications, 102 tâches sur 4 à 8 sessions, simulant aussi les réponses tardives et les règles d'autorisation. Dans le tableau 3, le meilleur des huit modèles, nommé GPT-6.3 Astra dans l'article, atteint 64,7% de réussite des sous-tâches après veto de sécurité et 24,5% de réussite globale. La réussite totale exige toutes les sous-conditions sans veto. Ce n'est pas un taux de succès du travail d'utilisateurs réels. [1]

**Suggestion éditoriale :** Afficher les progrès séparément des livrables vérifiés, de l'autorisation actuelle et du travail restant. Un bon score partiel ne signifie pas que tout est fini.

## 2. Attente : quand une réponse modifie-t-elle la décision actuelle ?

Qiang Ma et ses collègues comparent attendre maintenant une réponse et décider d'abord pour la traiter plus tard. Sur 17 743 parties de test GuessWhat?!, sous hypothèse de réponse invariante, une analyse contrefactuelle rétrospective exacte retire 51,4% des attentes de Qwen3-4B et 41,9% de celles du GRU sans changement de décision. D'autres expériences de dialogue montrent des classements de stratégies différents selon une notation tout-ou-rien ou partielle. Cela n'autorise pas à ignorer un consentement réel. [2]

**Suggestion éditoriale :** Avancer les préparatifs réversibles mais attendre pour les actions nécessitant consentement explicite ou réponse. Distinguer délai d'attente, erreurs de décision et coût des corrections.

## 3. Deux scores : quelles tâches communes chaque modèle manque-t-il ?

Hongwei Zhang et ses collègues comparent des résultats binaires fixes d'une paire prédéfinie sur un ensemble fini échantillonné uniformément sans remise. Sur 74 paires non ex æquo de SWE-bench Verified, ils obtiennent une borne inférieure de 287 tâches pour les seuls totaux afin d'égaler la puissance moyenne de leur test apparié Mono sur 160 tâches. Que 287 suffisent n'est pas démontré. Les nouvelles tâches arbitraires, scores pondérés et répétitions stochastiques ne sont pas directement couverts. [3]

**Suggestion éditoriale :** Conserver les réussites et échecs appariés par tâche commune. Avec les moyennes, noter combien de tâches ne sont réussies que par un modèle ou échouent pour les deux.

## 4. Généralisation : un bon score peut masquer des échecs inattendus

Lexin Zhou et ses collègues construisent GeneralBench pour cinq familles de modèles : 81 benchmarks, 533 catégories de tâches et 19 307 items. Leur métrique modélise à quel point les performances nouvelles s'écartent des attentes issues des évaluations précédentes. Sur SurpriseBench, collection de cas d'échec sélectionnés et largement synthétique, les modèles étudiés atteignent au plus 22%. C'est un ensemble spécialisé de difficultés, non l'exactitude générale de l'IA ni une mesure directe de la surprise humaine. [4]

**Suggestion éditoriale :** Même avec de bonnes moyennes, noter prévisions et résultats observés sur de nouvelles tâches ainsi que les types d'échec, et vérifier sur des exemples réservés séparément.

## Mini-vérification : mêmes 80% contre 70%, autre information

Sur dix tâches fictives, A en réussit huit et B sept. Deux tableaux possibles :

| Cas fictif | Réussite des deux | A seul | B seul | Échec des deux |
|---|---:|---:|---:|---:|
| 1 | 7 | 1 | 0 | 2 |
| 2 | 5 | 3 | 2 | 0 |

Les totaux sont identiques, les désaccords valent un et cinq. Calcul vérifié par code. Ce n'est ni une reproduction de l'expérience de puissance ni un test désignant un vainqueur statistique.

Que faut-il achever, quelle réponse attendre, où les résultats divergent-ils, quelles attentes échouent sous de nouvelles conditions ? Gardons les preuves utiles à la décision plutôt qu'un score seul.

[Édition française]({{ '/fr/' | relative_url }}) · [Flux Atom public en coréen]({{ '/newsletter-feed.xml' | relative_url }}).
