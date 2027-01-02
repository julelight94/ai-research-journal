---
date: 2027-01-02 18:35:00 +0900
title: "Que perd-on en supprimant les bandes noires d’un film ? 2,39:1 contre 16:9"
description: "Distinguer composition originale, ajustement et remplissage ; calculer la largeur perdue au zoom."
permalink: "/fr/columns/2027/01/02/movie-aspect-ratio-letterbox-fill-crop/"
category: "Visionnage vidéo"
section: "life"
life_topic: "여행·여가"
tags: ["Aspect ratio","Letterbox","Film"]
image: "/assets/images/movie-aspect-ratio-letterbox-fill-crop-fr.svg"
image_alt: "Une vidéo 2,39:1 ajustée au 16:9 laisse des bandes ; agrandie pour remplir l’écran, elle conserve environ 74,4 % de la largeur centrale."
image_caption: "Schéma original · même scène fictive avec mise à l’échelle proportionnelle"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/movie-aspect-ratio-letterbox-fill-crop/"
sources:
  - title: "Adobe Premiere Help — Frame aspect ratio"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/frame-aspect-ratio.html"
    note: "Documentation officielle montage ; letterboxing et pan and scan ; vérifiée le 2027-01-02"
  - title: "Apple Support — Fix overscan or underscan on your TV or projector"
    url: "https://support.apple.com/en-gb/102202"
    note: "Assistance officielle ; surbalayage/sous-balayage ; 2026-04-09"
  - title: "YouTube Help — Video resolution & aspect ratios"
    url: "https://support.google.com/youtube/answer/6375112?hl=en"
    note: "Aide officielle ordinateur ; formats et marges ; vérifiée le 2027-01-02"
---

## Les bandes noires ne sont pas forcément un défaut

Pour supprimer les bandes noires d’un film, comparez d’abord les rapports largeur/hauteur de la vidéo et du téléviseur. Une image plus large que 16:9 nécessite des marges en haut et en bas pour être entière et proportionnée. La documentation officielle Adobe Premiere distingue le letterboxing, qui conserve le cadre entier, du pan and scan, qui recadre une image rognée sur les côtés. [1]

## Un film 2,39:1 sur un écran 16:9

Imaginons une image fictive de 2390×1000 pixels sur un écran de 1920×1080. Supposons des pixels carrés, une image centrée, aucune bande intégrée et un facteur identique sur les deux axes.

| Méthode | Ajuster (Fit) | Remplir (Fill) |
|---|---:|---:|
| Échelle | 1920/2390 | 1080/1000 |
| Dimensions obtenues | 1920×803,3 | 2581,2×1080 |
| Largeur originale visible | 100 % | environ 74,4 % |
| Résultat | Bandes haute et basse d’environ 138,3 px chacune | environ 25,6 % de la largeur originale rognée |

La hauteur ajustée vaut 1920÷2,39. Remplir met la hauteur à 1080 et rogne la largeur excédentaire des deux côtés. Comme 1920÷2581,2≈0,744, environ 74,4 % de la largeur d’origine reste visible. La proportion rognée cumule les deux côtés. L’arrondi des pixels, le format et le traitement de l’appareil peuvent modifier le résultat réel. La rédaction a vérifié ces calculs par code, sans mesurer de film ni de téléviseur.

Les deux repères extérieurs du schéma restent visibles en mode Ajuster et disparaissent en mode Remplir. Accessoires et personnages situés près des bords peuvent disparaître de la même façon.



## Vérification en deux minutes

- Mettez en pause une vidéo que vous êtes autorisé à visionner, sur une scène avec du texte ou des personnages près des bords. Notez le réglage de taille actuel.
- Si l’appareil ou l’application propose Ajuster/Remplir, ne changez qu’un réglage et comparez la même scène. Préférez l’ajustement proportionnel lorsque la composition entière compte ; adaptez le zoom si nécessaire pour l’accessibilité.
- Si même le menu TV ou d’autres contenus perdent leurs bords, envisagez le surbalayage plutôt que le format du film. L’assistance Apple décrit les bords masqués comme par un zoom et recommande de vérifier les réglages propres à l’appareil. [2] Les noms diffèrent selon le modèle.

Les bandes inscrites dans le fichier vidéo diffèrent des marges ajoutées par le lecteur selon le format. L’aide YouTube sur ordinateur explique l’adaptation du lecteur et déconseille d’intégrer des marges inutiles directement au fichier. [3] Des cadrages intentionnels ou des formats variant selon les scènes sont aussi possibles. **Remplir l’écran et voir la composition originale intégrale ne sont pas toujours le même objectif.**
