---
title: "Audio Bluetooth : pourquoi les lèvres sont synchronisées mais le jeu semble en retard"
description: "Distinguer le temps entre action et son du décalage relatif image-son."
date: 2027-01-02 05:35:00 +0900
permalink: "/fr/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
category: "Vie numérique"
section: life
life_topic: "가전·IT"
tags: ["Bluetooth", "Audio", "Latency", "Gaming"]
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
image: "/assets/images/bluetooth-audio-latency-lip-sync-game-response-fr.svg"
image_alt: "Exemple fictif : image à 50ms, son à 170ms ; retarder l’image de 120ms aligne les deux à 170ms."
image_caption: "Chronologie illustrative originale · sans mesure"
sources:
  - title: "Android Developers — Audio latency"
    url: "https://developer.android.com/ndk/guides/audio/audio-latency"
    note: "Définitions et limites de mesure"
  - title: "Bluetooth SIG — Core 6.0 feature overview"
    url: "https://www.bluetooth.com/core-specification-6-feature-overview/"
    note: "Présentation Core 6.0, amélioration ISOAL"
  - title: "Bluetooth SIG — Improving latency and broadening audio horizons with Bluetooth LE Audio"
    url: "https://www.bluetooth.com/blog/improving-latency-and-broadening-audio-horizons-with-le-audio/"
    note: "Entretien technique LE Audio, pas de mesure produit"
---
Dans une vidéo, la voix peut correspondre aux lèvres alors que dans un jeu de rythme le son semble tarder après une pression. Ces situations évaluent des délais différents. Distinguons-les avant de changer d'écouteurs.

## Deux sortes de délais

La synchronisation image-son concerne le décalage relatif entre deux signaux. Le temps entre action et son comprend la transmission de l'entrée, le traitement de l'application et le chemin de sortie audio. La documentation Android distingue latences d'entrée, de sortie, aller-retour et tactile. Une latence aller-retour microphone-haut-parleur n'est pas directement celle de sortie des écouteurs. [1]

La documentation technique du Bluetooth SIG explique que le codage des trames audio, leur transport et leur réception peuvent contribuer au délai. Le transport synchronisé de LE Audio et l'amélioration du framing dans Core 6.0 peuvent réduire certains délais ; une version seule ne garantit pas la réponse réelle de tous les produits et applications. [2,3]

## Chronologie fictive : décalage nul ne veut pas dire délai nul

Une pression a lieu à 0ms. Supposons que l'image réagisse à 50ms et le son à 170ms. Le son accuse 120ms de retard sur l'image. Retarder seulement l'image de 120ms supplémentaires les aligne à 170ms, soit un décalage relatif nul. Pourtant, l'action-son dure toujours 170ms, et la réponse visuelle est retardée.

Une vidéo préenregistrée peut ajuster les instants de présentation de l'image et du son. Un jeu interactif ne peut pas jouer à l'avance une future action. Une bonne synchronisation vidéo ne garantit donc pas la réactivité en jeu. Ce modèle simple a été vérifié par code : les chiffres ne sont ni des mesures de produits Bluetooth ni des seuils recommandés.



## Comparaison de trois minutes avant l'achat

1. Sur le même appareil, comparez lèvres et son dans une vidéo courte familière. N'en déduisez pas une valeur de latence en jeu.
2. En mode entraînement d'un jeu local, pressez plusieurs fois un bouton qui déclenche immédiatement un effet sonore. Si possible, comparez haut-parleurs intégrés, sortie filaire et Bluetooth avec la même scène, application et condition de volume. C'est une vérification subjective de réactivité.
3. Si un réglage à faible latence existe, ne changez qu'une chose à la fois et notez la différence pour pouvoir restaurer les réglages. Évaluez aussi stabilité et qualité sonore. Filmer le décalage image-son avec un téléphone peut mêler les délais audio et vidéo de l'appareil d'enregistrement ; ce n'est pas une mesure absolue précise.

En vidéo, c'est la synchronisation relative qui compte ; en jeu interactif, la réponse à l'action. Comparez le chemin de connexion et l'application utilisés, pas seulement les noms de produit ou de codec.
