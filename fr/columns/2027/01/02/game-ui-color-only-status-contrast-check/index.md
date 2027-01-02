---
title: "Le rouge et le vert suffisent-ils pour signaler un état en jeu ?"
description: "Vérifier formes et textes qui préservent le sens quand les couleurs sont difficiles à distinguer."
date: 2027-01-02 12:35:00 +0900
permalink: "/fr/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
category: "Accessibilité du jeu"
section: life
life_topic: "가전·IT"
tags: ["Game UI", "Accessibility", "Color", "Contrast"]
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
image: "/assets/images/game-ui-color-only-status-contrast-check-fr.svg"
image_alt: "Cercles rouges et verts fictifs de luminance proche ; formes et textes restent sans couleur."
image_caption: "Schéma conceptuel original · pas une simulation de vision"
sources:
  - title: "Microsoft — Xbox Accessibility Guideline 103"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103"
    note: "Directive XAG 103 archivée"
  - title: "Microsoft — Accessibility metadata"
    url: "https://learn.microsoft.com/en-us/gaming/game-publishing/concepts/metadata-accessibility"
    note: "Balise d'options de couleur archivée"
  - title: "W3C — Understanding Use of Color"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html"
    note: "Critère WCAG web d'usage de la couleur"
  - title: "W3C — Understanding Contrast (Minimum)"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html"
    note: "Luminance relative sRGB et contraste"
---
Les jeux affichent souvent de petits indicateurs colorés pour signaler une aptitude ou interaction disponible. Si la couleur porte une information importante, vérifions d'autres indices ainsi que les réglages de couleur.

## Couleur et contraste sont distincts

La directive Xbox XAG 103 archivée de Microsoft conseille de ne pas transmettre une information importante par la couleur seule. Cette page n'est plus maintenue. Le guide archivé des métadonnées d'accessibilité cite formes, motifs, icônes, textes ou couleurs clés réglables et indique que les filtres plein écran seuls ne remplissent pas ses critères de balise d'options de couleur. Ce n'est pas une règle de certification actuelle. [1,2]

Le critère d'usage de la couleur des WCAG 2.2 du W3C, pour le web, demande également des informations autres que la couleur. Son calcul distinct du contraste aide à illustrer le problème. N'appliquons pas automatiquement les critères web comme certification de tous les jeux. [3,4]

## Deux états fictifs

Imaginons deux cercles de taille égale : vert #488A4F pour disponible et rouge #D54F4F pour recharge. La formule de luminance relative sRGB du W3C donne environ 0,2012 et 0,2030 respectivement, soit un rapport de contraste d'environ 1,01:1. Paire fictive vérifiée par code, pas un score de tout l'écran ni une mesure de vision humaine.

| Interface fictive | Ce qui reste sans couleur |
|---|---|
| Deux cercles ne différant que par la couleur | Même forme |
| Coche pour disponible, indicateur de temps et texte pour recharge | Indices non chromatiques distincts |

On peut conserver la couleur et ajouter formes ou textes. Le schéma en gris n'est pas une simulation précise de déficience de vision des couleurs : vérifier la reconnaissance auprès de véritables utilisateurs.



## Trois minutes pour joueurs et concepteurs

1. Dans une scène d'entraînement, noter trois états importants (disponibilité, interaction, sélection). Identifier les indices autres que la couleur.
2. Examiner les réglages individuels des couleurs ou symboles et textes supplémentaires. Modifier une option à la fois dans une scène fictive. Ne pas juger uniquement les filtres plein écran.
3. Vérifier la visibilité sur des fonds changeants et le chevauchement avec les effets. Noter aussi contraste, taille du texte et durée. En QA de conception, poursuivre avec de vrais utilisateurs concernés.

Ce n'est ni une certification ni un diagnostic d'un jeu, mais un point de départ pour vérifier différents environnements. La couleur est utile ; un signal qui conserve son sens sans couleur est plus robuste.
