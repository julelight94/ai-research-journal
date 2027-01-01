---
title: "Remappage et alternatives à l'appui prolongé : deux fonctions distinctes"
description: "Distinguer la position du bouton et son mode d'activation avec les tags d'accessibilité et un essai sans risque."
permalink: "/fr/columns/2027/01/01/game-input-remapping-hold-toggle-accessibility/"
category: "Guide équipement de jeu"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/game-input-remapping-hold-toggle-accessibility/"
image: "/assets/images/game-input-remapping-hold-toggle-accessibility-fr.svg"
image_alt: "Appui long: Nombre d'appuis 8, Maintien requis 32 s. Bascule: Nombre d'appuis 16, Maintien requis 0 s. 8 actions fictives · non mesurées"
image_caption: "8 actions fictives · non mesurées"
date: 2027-01-01 18:35:00 +0900
sources:
  - title: "Accessible Games Initiative — Resources for Tag Implementation"
    url: "https://accessiblegames.com/resources-for-tag-implementation/"
    note: "Critères AGI : remappage, maintien et appuis rapides."
  - title: "Microsoft — Xbox Accessibility Guideline 107: Input (archived)"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107"
    note: "Archive XAG 107 : position, durée, complexité."
  - title: "Valve — Steamworks: Getting Started for Players"
    url: "https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_players"
    note: "Groupes d’actions contextuels Steam Input."
---

Changer un bouton de jeu et supprimer l'obligation de le maintenir sont deux fonctions distinctes. Déplacer une commande peut laisser une exigence de maintien ou de succession rapide. Distinguer position, durée et séquence dans les informations d'accessibilité.

## Tags à rechercher avant l'achat

L'Accessible Games Initiative (AGI) distingue Basic Input Remapping pour les interactions numériques et Full Input Remapping pour l'attribution par action des commandes numériques et analogiques. Les deux ont des exceptions pour menus et entrées système réservées. Les préréglages seuls ou le remappage uniquement système ne satisfont pas le critère de base.

Playable without Button Holds demande des alternatives aux appuis numériques prolongés nécessaires à la progression, comme un appui simple ou une bascule; les interactions analogiques continues sont exceptées. Playable without Rapid Button Presses concerne les répétitions rapides et séquences chronométrées, pas tous les appuis simultanés. [1]

L'archive XAG 107 de Microsoft explique aussi que changer l'emplacement ne résout pas forcément durée et complexité. Steam Input peut utiliser des groupes d'actions contextuels si le jeu l'implémente, donc les affectations de menu et de jeu peuvent différer. [2][3]

## Comparaison fictive

Afficher une carte quatre secondes, huit fois. En maintien, garder le bouton enfoncé; en bascule, relâcher et appuyer de nouveau pour fermer. Dans les deux cas, 32 secondes d'affichage total, sans compter les autres commandes.

| Mode | Débuts d'appui | Maintien requis |
|---|---:|---:|
| Maintien | 8 | 32 s |
| Bascule | 16 | 0 s |

La bascule élimine le maintien mais double ici le nombre d'appuis. Zéro seconde signifie aucune durée de maintien requise, pas qu'un appui physique ne prend pas de temps. Le confort dépend de la personne et du matériel. Calcul fictif, pas mesure de fatigue ni de jeu réel.



## Vérifier dans une démo ou un menu d'entraînement sûr

1. Vérifier les tags pour la plateforme et le périphérique pris en charge. Dans les réglages, voir si l'action souhaitée peut être attribuée à un autre bouton et si l'indication correspond à l'action.
2. Chercher bascule, appui simple ou autre alternative. Commencer puis arrêter une action anodine, comme afficher brièvement la carte. Après avoir ouvert et fermé le menu, vérifier état et commande d'annulation.
3. Privilégier les réglages du jeu, ne pas modifier simultanément la configuration plateforme. Noter l'état initial pour le restaurer. Utiliser uniquement des fonctions officielles permises par les règles; éviter automatisation répétitive et macros externes.

Avant achat, vérifier si la fonction nécessaire couvre les passages obligatoires. Pour les passages absents de la démo, consulter l'assistance officielle ou les informations du développeur. Ce contrôle ne certifie pas tout le jeu; inutile de répéter une action inconfortable.
