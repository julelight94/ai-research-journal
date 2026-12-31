---
title: "Pourquoi le texte de cet EPUB ne s'agrandit-il pas ? Deux minutes d'extrait avant achat"
description: "Comprendre la redistribution du texte et la mise en page fixe du W3C, le calcul d'échelle et les vérifications de romans, BD et albums."
date: 2027-01-01 02:35:00 +0900
permalink: "/fr/columns/2027/01/01/ebook-reflowable-fixed-layout-sample-test/"
category: "Lecture et livres numériques"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/ebook-reflowable-fixed-layout-sample-test/"
image: "/assets/images/ebook-reflowable-fixed-layout-sample-test-fr.svg"
image_alt: "Largeur fictive 600 à 300px : texte redistribué à 20px si possible ; page fixe entière réduite de 50 % à 10px."
image_caption: "Phrase et schéma géométrique originaux, ni fichier EPUB testé ni capture de liseuse."
sources:
  - title: "W3C — EPUB 3.3"
    url: "https://www.w3.org/TR/epub-33/"
    note: "Recommendation du 13/01/2026 ; structure et mises en page."
  - title: "W3C — EPUB 3.4 Candidate Recommendation Draft (2026-12-18)"
    url: "https://www.w3.org/TR/2026/CRD-epub-34-20261218/"
    note: "Candidate Recommendation Draft, §§6.2–6.3 ; non définitif."
  - title: "W3C — EPUB 3 Overview (Group Note, 2026-03-09)"
    url: "https://www.w3.org/TR/epub-overview-34/"
    note: "Group Note §§7–8, mise en page et rendu audio."
  - title: "W3C — EPUB Accessibility 1.1"
    url: "https://www.w3.org/TR/epub-a11y-11/"
    note: "Recommendation du 17/10/2024 ; accessibilité et découvrabilité."
  - title: "W3C — EPUB Fixed Layout Accessibility (Group Note, 2024-05-30)"
    url: "https://www.w3.org/TR/2024/NOTE-epub-fxl-a11y-20240530/"
    note: "Group Note ; limites et conseils pour le fixe."
---
L'extension EPUB ne garantit pas de pouvoir agrandir le texte sur téléphone. EPUB peut prendre en charge des contenus réorganisés selon l'appareil ou une composition de page prédéfinie. [1–3]

## 1. Partir du type de livre

| Composition | Texte redistribuable | Mise en page fixe (Pre-paginated) |
|---|---|---|
| Page | Texte réorganisable selon largeur et réglages | Positions et composition prévues conservées |
| Petit écran | Taille du texte maintenue, lignes modifiées si possible | Ajustement de page entière ou déplacement après zoom |
| Utilisation courante | Romans et prose longue | Albums illustrés, BD, tableaux et diagrammes complexes |

Pour une BD, l'emplacement des images, bulles et cases compte : le fixe peut préserver la composition. Pour de longs romans sur téléphone, considérer d'abord une version redistribuable à taille et interligne réglables. Ce sont des critères de contenu et de préférence, pas des garanties. EPUB 3.3 est une recommandation W3C ; la version EPUB 3.4 du 18 décembre 2026 reste un Candidate Recommendation Draft. La mise en page roll proposée affiche des contenus fixes en continu ; ne pas supposer qu'elle est largement prise en charge. [1–3]

## 2. Réduire une page entière n'est pas ajuster les caractères

Prenons notre phrase fictive « Je lisais dans un petit jardin jusqu'au coucher du soleil. » Une page de 600px de large avec un texte de 20px est affichée sur 300px en ajustant proportionnellement toute la page, sans contrainte supplémentaire de hauteur.

Échelle 300/600=0,5 ; texte affiché 20×0,5=10px. Avec redistribution du texte, une liseuse compatible peut conserver 20px en changeant les retours à la ligne. Ce calcul géométrique vérifié n'est pas une mesure du rendu d'une liseuse. Les zooms et appareils diffèrent.

## 3. Deux minutes d'extrait avant achat

Ouvrir un extrait du livre sur l'appareil et dans l'application réellement utilisés.

1. Modifier la taille du texte de deux crans dans le même paragraphe. Le texte se redistribue-t-il ou seule la page est-elle agrandie ?
2. Tourner l'écran ou réduire la fenêtre. Vérifier coupures du texte ou nécessité de déplacer horizontalement la page.
3. Passer entre deux chapitres via la table des matières et, si besoin, essayer recherche, lecture à voix haute et lecteur d'écran. Vérifier aussi ordre de lecture et descriptions des tableaux, images et bulles si nécessaires.
4. Pour BD et albums, vérifier la préservation des relations entre cases, texte et images, et l'expérience de lecture voulue après zoom.

EPUB Accessibility 1.1 définit séparément les exigences d'accessibilité et de découvrabilité. La note W3C sur le fixe traite des difficultés d'ordre de lecture, de textes alternatifs et d'ajustements visuels. [4][5] L'extension et la mise en page seules ne garantissent ni accessibilité, ni recherche, ni lecture orale. Un extrait ne vérifie pas non plus le livre entier. Si une fonction indispensable n'est pas confirmée dans l'extrait ou la description éditoriale, reporter l'achat jusqu'à clarification.
