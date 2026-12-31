---
title: "Pourquoi les agents IA agissent-ils avant validation ? ProtoGuard et un test de transitions d'état"
description: "Découvrez les règles de communication formelles de ProtoGuard et testez une petite machine à états qui bloque la publication prématurée."
date: 2026-12-31 19:39:00 +0900
permalink: "/fr/columns/2026/12/31/protoguard-agent-protocol-gates/"
category: "Analyse de recherche"
section: "ai"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2026/12/31/protoguard-agent-protocol-gates/"
image: "/assets/images/protoguard-agent-protocol-gates-fr.svg"
image_alt: "Brouillon, vérification, validation humaine, prêt, publié. Échec, refus et expiration conduisent à l'arrêt."
image_caption: "Schéma original de la rédaction, ni figure ni implémentation de l'article."
sources:
  - title: "Tzu-Chun Chen et al. — ProtoGuard: Safe and Token-Efficient LLM Agent Interaction Through Formal Protocols"
    url: "https://arxiv.org/abs/2612.48936"
    note: "arXiv v1, soumis le 30/12/2026 à 17:33 UTC."
  - title: "Chen et al. — Full text, §§3–5 and 6"
    url: "https://arxiv.org/html/2612.48936v1"
    note: "Communication formelle, contrôle, expériences et limites, vérifié le 31/12/2026."
---
Des agents IA peuvent accomplir leur rôle tout en agissant dans le désordre au niveau de l'équipe. Une vérification peut arriver tard ou une décision non sollicitée être interprétée comme une étape terminée. ProtoGuard, soumis par Tzu-Chun Chen et ses collègues le 30 décembre 2026 à 17:33 UTC, aborde ce problème par des règles de communication formalisées et leur contrôle à l'exécution. [1]

## 1. Des descriptions de rôles aux contrats de communication

ProtoGuard représente les messages et leur ordre entre plusieurs rôles dans un protocole global à l'aide des types de sessions multipartites (MPST). La spécification rédigée par un LLM est validée formellement puis décomposée en contrats propres aux rôles. À l'exécution, ces contrats contrôlent l'autorisation avant transmission des messages et planifient les rôles ayant des actions permises. Demander d'attendre diffère d'empêcher la transmission et l'exécution sur le chemin de contrôle réel. [2, §3–4]

Sur quatre benchmarks et quatre modèles avec une pondération égale, le taux de réalisation des objectifs (GCR) atteint 4,1 % pour C1, instructions de rôle seules, contre 98,9 % pour C5, intégrant contrats formels, contrôle de transmission et planification. Il s'agit des résultats selon les critères étudiés, pas de taux de précision ou de réussite universels en production. L'analyse des tokens et du temps d'exécution exclut la construction unique du protocole réutilisé. [2, §5.1–5.2] D'autres données et modèles exigent leur propre validation.

## 2. Modéliser une rédaction fictive en états

Cet exemple pédagogique original n'est ni une reproduction de l'étude ni un service réel. Un rôle de recherche soumet un brouillon ; le rôle de vérification annonce réussite ou échec. Après réussite seulement, une personne autorisée peut approuver ou refuser. Après approbation seulement, le rôle de publication peut passer à l'état publié. Un événement d'expiration de l'horloge arrête tout état non terminal.

| Événement | État autorisé | Résultat |
|---|---|---|
| researcher / submit | draft | review |
| verifier / pass ou fail | review | approval ou stopped |
| human / approve ou deny | approval | ready ou stopped |
| publisher / publish | ready | published |

Le rôle et l'événement étant tous deux des conditions, un message d'approbation du publieur n'est pas valable. Les événements non autorisés ne changent pas l'état. Ce modèle Python ne modifie que des chaînes, ne publie rien et ne fait aucune requête externe.

```python
T = {
    ("draft", "researcher", "submit"): "review",
    ("review", "verifier", "pass"): "approval",
    ("review", "verifier", "fail"): "stopped",
    ("approval", "human", "approve"): "ready",
    ("approval", "human", "deny"): "stopped",
    ("ready", "publisher", "publish"): "published",
}
def run(events):
    state = "draft"
    for actor, event in events:
        if state in ("stopped", "published"):
            break
        if (actor, event) == ("clock", "timeout"):
            state = "stopped"
        else:
            state = T.get((state, actor, event), state)
    return state

draft = [("researcher", "submit")]
passed = draft + [("verifier", "pass")]
publish = ("publisher", "publish")
assert run(draft + [publish]) == "review"
assert run(passed + [publish]) == "approval"
assert run(passed + [("human", "approve"), publish]) == "published"
assert run(draft + [("verifier", "fail"), publish]) == "stopped"
assert run(passed + [("clock", "timeout"),
                     ("human", "approve"), publish]) == "stopped"
assert run(passed + [("publisher", "approve"), publish]) == "approval"
assert run(passed + [("human", "deny"), publish]) == "stopped"
print("7 checks passed")
```

Les sept assertions ont été exécutées en Python et réussies. Par exemple, une tentative publish après vérification mais sans approbation laisse l'état à approval. Après expiration, une approbation tardive laisse le processus à stopped. Ce sont des vérifications de sept cas choisis, pas une preuve formelle de toutes les exécutions distribuées possibles.

## 3. Transition d'état et vérification des faits sont différentes

Ce tableau et ce code ne sont ni des outils MPST ni une implémentation de ProtoGuard. Ils supposent que les rôles entrants sont fiables. En production, il faut vérifier séparément l'identité et les droits humains, l'identifiant et la version du brouillon, la portée de l'approbation, les délais, tentatives et doublons, et la persistance de l'état. Les API de publication ne doivent être accessibles que via les contrôles imposés et leurs effets doivent être consignés. Si un agent malveillant peut contourner le contrôle en appelant directement des outils externes, l'hypothèse du modèle ne tient plus.

L'étude distingue aussi la conformité à une spécification de communication de la justesse sémantique des contenus générés. [2] Un vérificateur peut valider un fait faux et une personne une mauvaise portée ; l'ordre peut être correct et le résultat erroné. Les règles formelles complètent la vérification des faits, des autorisations et les journaux d'exécution récupérables, sans les remplacer.

Commencer par une action difficile à annuler, en définir les prérequis, les sorties en cas de refus ou d'expiration. Tester le déroulement normal, mais aussi les actions prématurées, les approbations du mauvais rôle et les réponses tardives.
