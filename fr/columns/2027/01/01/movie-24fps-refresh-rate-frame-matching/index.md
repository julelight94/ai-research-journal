---
title: "Pourquoi un film à 24 i/s peut sembler irrégulier sur un téléviseur 60 Hz"
description: "Comparer les répétitions 3:2 et 5:5, la cadence vidéo et le rafraîchissement, puis vérifier les réglages."
permalink: "/fr/columns/2027/01/01/movie-24fps-refresh-rate-frame-matching/"
category: "Guide de visionnage"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/movie-24fps-refresh-rate-frame-matching/"
image: "/assets/images/movie-24fps-refresh-rate-frame-matching-fr.svg"
image_alt: "Sortie 60 Hz: Image A 50ms / Image B 33.33ms. Sortie 120 Hz: Image A 41.67ms / Image B 41.67ms. Cadence fictive · mêmes 83,33 ms"
image_caption: "Cadence fictive · mêmes 83,33 ms"
date: 2027-01-01 20:35:00 +0900
sources:
  - title: "Android Developers — Frame rate"
    url: "https://developer.android.com/media/optimize/performance/frame-rate"
    note: "24 i/s, 60/120 Hz, pulldown et limites de changement."
  - title: "Apple Support — Turn on Match Dynamic Range or Match Frame Rate on your Apple TV"
    url: "https://support.apple.com/en-gb/102277"
    note: "Adaptation au contenu et précautions de changement."
---

Un panoramique lent qui paraît irrégulier n'indique pas forcément une connexion lente. Des cadences source et écran différentes peuvent produire des durées d'affichage inégales (judder). Le traitement varie selon le matériel; cela ne suffit pas à diagnostiquer le problème.

## 24 i/s et 60 Hz sont différents

24 images/s décrit 24 images originales chaque seconde; 60 Hz, 60 rafraîchissements par seconde. Si l'écran répète les images sans en synthétiser, un multiple entier permet autant de rafraîchissements pour chaque image source.

La documentation Android compare le pulldown 3:2 d'une vidéo à 24 i/s sur 60 Hz et l'affichage par multiple entier à 120 Hz. La demande d'une application ne garantit pas le changement de fréquence; le matériel et le système imposent des contraintes. [1]

## Calcul sur deux images fictives

Supposons exactement 24 i/s et une sortie de 60 ou 120 Hz exacts. À 60 Hz, répéter A et B trois et deux fois alternativement; à 120 Hz, cinq fois chacune.

| Sortie | Durée A | Durée B | Total |
|---|---:|---:|---:|
| 60 Hz, répétition 3:2 | 50,00 ms | 33,33 ms | 83,33 ms |
| 120 Hz, répétition 5:5 | 41,67 ms | 41,67 ms | 83,33 ms |

Le total est identique mais les durées individuelles à 60 Hz diffèrent. À 120 Hz, il n'y a toujours que 24 images originales distinctes par seconde. La répétition ne transforme pas le film en 120 i/s. Calcul éditorial idéalisé, pas mesure d'un téléviseur ou fichier. Il existe des cadences fractionnaires comme 23,976 i/s; ne pas se fier uniquement à l'arrondi 24.



## Vérifier les réglages en trois minutes

1. Chercher dans le manuel officiel l'adaptation de la sortie à la cadence du contenu. Apple TV propose l'adaptation au contenu dans les réglages vidéo/audio; l'assistance signale un écran noir ou scintillement bref lors du changement de format pris en charge. La compatibilité du téléviseur et de l'application compte. [2]
2. Comparer le même court panoramique d'un contenu légalement accessible avec le réglage initial puis l'adaptation. Ne pas modifier simultanément l'interpolation de mouvement (images intermédiaires synthétiques) ni d'autres paramètres.
3. Si disponible, consulter l'écran d'information pour débit d'images d'entrée et fréquence de sortie. Une mention 120 Hz ne garantit pas l'adaptation pour chaque application ou connexion. Rétablir les réglages en cas d'inconfort ou d'instabilité.

L'adaptation peut réduire la répétition inégale, mais pas supprimer le mouvement inhérent aux 24 i/s, les interruptions de streaming ou tous les traitements du matériel. Les préférences varient selon les personnes et l'environnement.
