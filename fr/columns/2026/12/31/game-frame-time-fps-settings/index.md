---
layout: localized-post
lang: fr
translation_of: /columns/2026/12/31/game-frame-time-fps-settings/
title: "Pourquoi un jeu saccade-t-il à 60 FPS ? Choisir les réglages grâce aux temps d’image"
description: "Comparer des FPS moyens identiques avec des intervalles différents et tester les réglages graphiques et limites de FPS sur des parcours reproductibles de 60 secondes."
date: 2026-12-31 13:35:00 +0900
permalink: /fr/columns/2026/12/31/game-frame-time-fps-settings/
category: "Performances des jeux PC"
section: game
image: "/assets/images/game-frame-time-fps-settings-fr.svg"
image_alt: "Sur 50 ms, A comporte trois intervalles égaux d’environ 16,67 ms, B trois intervalles de 10, 10 et 30 ms. Les deux atteignent 60 FPS en moyenne, mais B présente un intervalle plus long."
image_caption: "Calcul synthétique original de la rédaction, et non un benchmark mesuré sur un jeu ou du matériel."
sources:
  - title: "Documentation PresentMon — métriques de capture"
    url: "https://github.com/GameTechDev/PresentMon/blob/main/README-CaptureApplication.md"
    note: "Définition des métriques d’intervalles de présentation et d’affichage de PresentMon, consultée le 31 décembre 2026."
  - title: "Microsoft Learn — exemple de Frame Pacing"
    url: "https://learn.microsoft.com/en-us/samples/microsoft/xbox-gdk-samples/framepacing/"
    note: "Exemple de développement montrant les effets du CPU, du GPU, des tampons et de la planification des images, publié le 14 septembre 2026."
  - title: "AMD — FAQ technologie FreeSync"
    url: "https://www.amd.com/en/products/graphics/technologies/freesync.html"
    note: "FAQ du fabricant sur VRR, déchirures et limites de FPS, consultée le 31 décembre 2026."
  - title: "NVIDIA Developer — génération d’images Streamline SDK"
    url: "https://developer.nvidia.com/rtx/streamline/get-started"
    note: "Explication technique de la génération d’images, des appels Present et des mesures FPS différentes, consultée le 31 décembre 2026."
---
Un jeu peut afficher une moyenne de 60 FPS et pourtant saccader brièvement lorsque l’on tourne la caméra. Les FPS moyens correspondent au nombre d’images divisé par la durée de l’intervalle entier. **La régularité des intervalles entre images** est une autre question.

## 1. Même moyenne, intervalles différents

À 60 FPS, l’intervalle uniforme idéal est de 1 000 ÷ 60 ≈ 16,67 ms. Il est d’environ 8,33 ms à 120 FPS et de 33,33 ms à 30 FPS. Comparons deux séquences hypothétiques.

| Séquence | Trois intervalles consécutifs (ms) | Total | FPS moyens |
|---|---|---:|---:|
| A | 50/3, 50/3, 50/3 | 50 ms | 60 |
| B | 10, 10, 30 | 50 ms | 60 |

Les deux donnent trois intervalles ÷ 0,05 seconde = 60 FPS. Dans B, le troisième intervalle dure 30 ms ; le mouvement peut donc sembler moins régulier. Le schéma et le tableau illustrent le principe par des valeurs fictives, pas des mesures de jeu.

La documentation officielle de PresentMon distingue le temps séparant les appels Present de l’application du temps entre les changements réels d’affichage.[1] Vérifiez la définition du temps d’image de votre outil. L’exemple Microsoft sur le frame pacing montre comment travail du CPU et du GPU, tampons et planification de l’affichage influencent ensemble fréquence d’images et latence.[2]

## 2. Mesurer la même scène durant 60 secondes à chaque modification

1. Notez le lieu dans le jeu, la résolution, la version du pilote et le trajet de caméra.
2. Après le chargement et la préparation initiale des shaders, répétez le même trajet durant 60 secondes, trois fois. Un benchmark intégré reproductible peut aussi convenir.
3. Relevez les FPS moyens, le graphique de la même métrique de temps d’image et le nombre d’intervalles longs (p. ex. plus de 33,33 ms). Si disponible, relevez également le 95e percentile du temps d’image : une valeur plus basse indique des intervalles longs plus courts.
4. Modifiez une seule option, comme résolution, ombres ou limite FPS, puis mesurez à nouveau. Vérifiez aussi une scène de combat réelle très exigeante.

Pour un objectif de 60 FPS, ne laissez pas la moyenne masquer les intervalles longs de 30 ms. Le coût CPU/GPU des options dépend du jeu. Une limite de FPS peut aider à maintenir un rythme soutenable plutôt que des pics, sans corriger automatiquement la cause des saccades.

## 3. Distinguer fréquence de rafraîchissement et génération d’images

La fréquence (Hz) indique le rythme de rafraîchissement de l’écran ; les FPS représentent la fréquence d’images. Sur une configuration compatible, le rafraîchissement variable (VRR) peut synchroniser ces mises à jour avec l’arrivée des images et réduire les déchirures ou l’irrégularité d’affichage. Son effet dépend de la plage prise en charge et des réglages ; il ne supprime pas les traitements lents du jeu lui-même.[3]

La génération d’images ajoute des images intermédiaires, ce qui peut différencier le rythme des images produites par le moteur et celui des images soumises à l’affichage. La documentation développeur NVIDIA explique pourquoi les mesures FPS diffèrent entre outils.[4] Notez séparément les résultats avec et sans génération, et comparez si possible les FPS affichés avec la réactivité des commandes. L’intervalle entre images n’est pas la latence totale entre action et affichage.

Il ne s’agit pas de privilégier systématiquement le chiffre FPS le plus élevé ou la qualité graphique la plus basse. Comparer intervalles et réactivité dans la même scène aide à choisir des réglages réellement plus agréables pour son jeu.
