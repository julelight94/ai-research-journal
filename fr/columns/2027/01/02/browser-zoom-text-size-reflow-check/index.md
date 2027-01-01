---
title: "Zoom du navigateur ou taille du texte ? Comprendre le défilement horizontal"
description: "Comprendre la redistribution du contenu et vérifier un réglage de lecture plus confortable."
date: 2027-01-02 06:35:00 +0900
permalink: "/fr/columns/2027/01/02/browser-zoom-text-size-reflow-check/"
category: "Vie numérique"
section: life
life_topic: "가전·IT"
tags: ["Browser", "Zoom", "Web Accessibility", "Reflow"]
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/browser-zoom-text-size-reflow-check/"
image: "/assets/images/browser-zoom-text-size-reflow-check-fr.svg"
image_alt: "Zone fictive de 320 CSS px : largeur fixe 480 dépasse de 160, largeur flexible 320 tient."
image_caption: "Illustration originale de largeur · pas une mesure du navigateur"
sources:
  - title: "Mozilla — Font size and zoom"
    url: "https://support.mozilla.org/en-US/kb/font-size-and-zoom-increase-size-of-web-pages"
    note: "Aide officielle du navigateur"
  - title: "W3C — Understanding WCAG 2.2 SC 1.4.4 Resize Text"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html"
    note: "WCAG 2.2 explication du redimensionnement"
  - title: "W3C — Understanding WCAG 2.2 SC 1.4.10 Reflow"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/reflow"
    note: "WCAG 2.2 redistribution et exceptions"
---
Quand agrandir le texte oblige à défiler latéralement pour chaque ligne, la mise en page peut compter davantage que la taille physique de l'écran. Distinguer zoom et redistribution du contenu aide à trouver une solution indépendamment de la résolution du moniteur.

## Zoom de page, zoom du texte et redistribution

- Le zoom de page agrandit généralement texte, images et autres éléments, et peut réduire la largeur CSS disponible pour la mise en page.
- Le zoom du texte modifie la taille du texte plutôt que celle des images. L'aide officielle Firefox décrit la sélection du zoom texte seul dans le menu d'affichage. Selon la page, libellés et boutons peuvent se chevaucher : vérifiez-les. [1]
- La redistribution (reflow) adapte la disposition à l'espace réduit, par exemple par retour à la ligne ou passage de plusieurs colonnes à une. Ce n'est pas le facteur de zoom.

Les explications W3C des WCAG 2.2 distinguent redimensionnement du texte (1.4.4) et redistribution (1.4.10). Le premier vise un agrandissement jusqu'à 200% par un mécanisme pris en charge sans perte d'informations ou de fonctionnalités. La seconde concerne le contenu à défilement vertical sur 320 pixels CSS sans défilement dans deux directions, avec des exceptions pour les parties nécessitant une disposition bidimensionnelle, comme les cartes. [2,3]

## Exemple de largeur fictive

Dans l'exemple du W3C, une zone d'affichage de 1280 CSS px zoomée à 400% correspond à une largeur effective de 320 CSS px. Un bloc de paragraphe fixe de 480px déborde alors de 160px. Un bloc limité à 480px qui se réduit à la largeur disponible peut tenir dans 320px.

Supposons l'absence de marges et du texte pouvant revenir à la ligne. Nous avons vérifié par code 1280÷4=320, 480−320=160 et min(480,320)=320. Ce ne sont ni des mesures de rendu du navigateur ni un jugement de conformité. Les pixels CSS ne sont pas assimilés ici aux pixels physiques du moniteur.



## Trois minutes de vérification

1. Notez le zoom actuel et essayez 150% ou 200% dans le menu du navigateur. Vérifiez aussi que menus, liens et boutons restent visibles et utilisables.
2. Sur un navigateur compatible, essayez le zoom texte seul ou une taille minimale de caractères. Comparez au zoom de page si images ou tableaux comptent. Si vous devez défiler latéralement à répétition ou si le texte est tronqué, revenez au réglage initial et essayez une autre méthode.
3. Comparez le mode lecture s'il existe, mais vérifiez que formulaires, tableaux et fonctions interactives nécessaires ne sont pas omis. Utilisez un article public ou un document fictif, pas un paiement réel ni des données personnelles.

Cette vérification aide à configurer les pages souvent lues ; ce n'est pas un audit complet WCAG ni une raison de retirer des aides nécessaires. Articles, cartes et tableaux peuvent nécessiter des réglages différents.
