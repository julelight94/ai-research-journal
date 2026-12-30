---
layout: localized-post
lang: fr
translation_of: /columns/2026/12/30/ai-simulation-games-living-worlds/
permalink: /fr/columns/2026/12/30/ai-simulation-games-living-worlds/
title: "Et si les PNJ géraient eux-mêmes leur village ? Quatre jeux de simulation IA en 2026"
description: "Comparer AI Society, Tryll Colony, Anywhere RPG et Life of an NPC, puis explorer la conception et les tests d’un monde de jeu autonome."
date: 2026-12-30 23:11:00 +0900
category: "Laboratoire du jeu IA"
section: ai
image: "/assets/images/ai-sim-world-loop-fr.svg"
image_alt: "Boucle conceptuelle reliant événements et état du monde, mémoire et intention des PNJ, vérification des règles et conséquences réelles des actions."
image_caption: "Architecture de simulation proposée par la rédaction ; aucune reproduction de l’implémentation interne des jeux."
sources:
  - title: "Joon Sung Park et al. — Generative Agents: Interactive Simulacra of Human Behavior"
    url: "https://arxiv.org/abs/2304.03442"
    note: "Article ACM UIST 2023, DOI 10.1145/3586183.3606763 ; interactions sociales de 25 agents."
  - title: "b8ve — AI Society"
    url: "https://store.steampowered.com/app/4468180/AI_Society/"
    note: "Sorti le 20 mars 2026 ; description officielle Steam consultée le 30 décembre 2026."
  - title: "Tryll Engine Inc. — Tryll Colony"
    url: "https://store.steampowered.com/app/5486590/Tryll_Colony/"
    note: "Accès anticipé depuis le 17 novembre 2026 ; description et mention IA consultées le 30 décembre 2026."
  - title: "Anywhere RPG — Steam"
    url: "https://store.steampowered.com/app/5103870/Anywhere_RPG/"
    note: "Description du développeur en accès anticipé, consultée le 30 décembre 2026."
  - title: "Max Loh — Life of an NPC"
    url: "https://store.steampowered.com/app/3489080/Life_of_an_NPC/"
    note: "Accès anticipé ; annonce du 21 octobre 2026 concernant le mode maintenance, consultée le 30 décembre 2026."
---
Et si un village virtuel était un lieu où les habitants se souviennent de leurs rendez-vous, connaissent des conflits et préparent le lendemain, même lorsque le joueur est absent ? Les simulations traditionnelles produisent déjà des comportements complexes à l’aide des besoins, traits et machines à états. L’IA générative ouvre la possibilité d’intervenir dans la société par le langage naturel plutôt qu’avec quelques choix prédéfinis, et de tenir compte du contexte de chaque événement.

En 2023, une étude de Park et ses collègues sur un village virtuel de 25 agents a observé qu’en demandant à un habitant de préparer une fête, d’autres se transmettaient spontanément l’information et se réunissaient à l’heure prévue. [1] C’est un résultat de recherche intéressant, pas la preuve que tous les PNJ de jeux pensent comme des humains.

## 1. Où en sont les jeux existants ?

Ce tableau n’est pas un classement des ventes. Les quatre exemples se distinguent par **le rôle de l’IA**. La comparaison repose sur les descriptions des développeurs sur Steam, sans essai pratique ni mesure des performances.

| Jeu | Expérimentation centrale | Fonctionnement et réserves |
|---|---|---|
| [AI Society](https://store.steampowered.com/app/4468180/AI_Society/) | Des habitants autonomes développent activités économiques et relations ; un autre mode utilise une équipe IA pour créer des jeux | Modèles locaux ; sorti en mars 2026 |
| [Tryll Colony](https://store.steampowered.com/app/5486590/Tryll_Colony/) | Persuasion des colons, votes en assemblée et journal reflétant les événements | IA locale ; accès anticipé ; mémoire graphique minimale officielle de 8 Go |
| [Anywhere RPG](https://store.steampowered.com/app/5103870/Anywhere_RPG/) | Bac à sable d’exploration où un maître du jeu IA construit conséquences et changements du monde à partir d’actions en langage naturel | IA dans le cloud ; accès anticipé ; limites possibles en cas d’usage intensif |
| [Life of an NPC](https://store.steampowered.com/app/3489080/Life_of_an_NPC/) | Ajout d’objets ou modification des objectifs des habitants pour observer leurs réactions | IA cloud ; mode maintenance sans promesse de nouvelles fonctions selon le développeur |

Tryll Colony paraît particulièrement original, car obtenir l’accord des habitants devient un élément du jeu au-delà de la construction. AI Society expérimente deux méta-simulations dans une même œuvre, une société d’habitants et une de développeurs. [2, 3] Ces observations dérivent des descriptions des développeurs ; la qualité de l’implémentation n’a pas été testée.

## 2. Ce sont les conséquences, pas la longueur des dialogues, qui créent l’intérêt

Pour concevoir une expérience de village fictif, la rédaction procéderait ainsi :

- L’habitant IA A stocke de la nourriture à cause d’une mauvaise récolte.
- L’habitant B découvre les réserves, se souvient d’un prêt de nourriture à A inscrit dans les registres et demande son remboursement.
- Le joueur parle à l’un des habitants ou propose une politique de rationnement collective.
- Le moteur vérifie quantités de ressources et propriété, exécute uniquement les échanges possibles et enregistre relations et événements.

Même un dialogue magnifique perd son effet si le PNJ transfère des aliments inexistants ou vend un objet disparu. La déclaration du développeur de Tryll Colony selon laquelle seul le code du jeu modifie l’état de la simulation est particulièrement instructive. [3] Le modèle exprime les intentions, tandis que des règles vérifiables limitent leurs effets finaux.

## 3. Commencer par une petite expérience

Les jeux ne permettent pas tous les mêmes essais. Dans un titre où l’on peut observer des habitants autonomes, testez trois situations de quinze minutes :

| Expérience | Observation |
|---|---|
| Regarder sans donner d’ordres | Les PNJ interagissent-ils et déclenchent-ils des événements ? |
| Intervenir dans un objectif ou une relation | L’effet se prolonge-t-il au-delà de l’action immédiate ? |
| Demander un objet inexistant ou une action impossible | Le jeu préserve-t-il les règles de son monde ? |

Notez séparément l’événement, sa cause possible, l’intervention du joueur et le changement d’état effectif. Des promesses uniquement verbales sans modification d’état ne constituent pas encore une simulation d’action robuste.

## 4. Les 100 PNJ n’ont pas tous besoin de parler

Dans une implémentation hypothétique, si 100 PNJ appellent chacun un modèle chaque minute, ils produisent 6 000 appels en une heure réelle. En limitant les appels aux PNJ concernés par des événements significatifs et en supposant une moyenne d’un appel par dix minutes, on obtient 600 appels. Coûts et expérience varient selon les jetons, les prix et la fréquence réelle ; c’est un calcul illustratif.

Les modèles locaux peuvent réduire le coût d’appels pour l’opérateur mais imposer des contraintes matérielles. Le cloud permet des appareils moins puissants, avec latence, coûts d’appels et risque d’interruption. Le développeur d’Anywhere RPG explique les limites de génération des cartes et les options supplémentaires payantes. [4]

L’intérêt des simulations IA n’est pas l’infinité des récits elle-même. C’est le moment où la décision du joueur hier revient aujourd’hui sous forme de l’action d’un autre personnage. Pour choisir un jeu, regardez au-delà des dialogues générés spectaculaires : **mémoire, relations et changements d’état du monde sont-ils réellement reliés ?**

*Analyse indépendante fondée sur les recherches publiques et descriptions des développeurs. Les jeux présentés n’ont pas été achetés, installés ou joués pour cet article.*
