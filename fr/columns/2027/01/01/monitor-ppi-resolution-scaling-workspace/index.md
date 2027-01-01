---
title: "Écran 27 pouces QHD ou 4K : quelle différence de texte et d'espace de travail ?"
description: "Distinguer diagonale, résolution, PPI et mise à l'échelle, puis faire un comparatif de trois minutes."
permalink: "/fr/columns/2027/01/01/monitor-ppi-resolution-scaling-workspace/"
category: "Technologie au quotidien"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/monitor-ppi-resolution-scaling-workspace/"
image: "/assets/images/monitor-ppi-resolution-scaling-workspace-fr.svg"
image_alt: "Densité physique de pixels: 24″ FHD 91,8 PPI, 27″ QHD 108,8, 27″ 4K 163,2, 32″ 4K 137,7. Exemple d'espace logique: QHD 100 % et 4K 150 %, Tous deux : environ 2560×1440."
image_caption: "Calcul éditorial, ni mesure réelle ni garantie de comportement du système"
date: 2027-01-01 10:35:00 +0900
sources:
  - title: "Microsoft — Change your screen resolution and layout in Windows"
    url: "https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-your-screen-resolution-and-layout-in-windows"
    note: "Échelle Windows et résolution recommandée."
  - title: "Microsoft — Change the size of text in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/change-the-size-of-text-in-windows"
    note: "Taille du texte et échelle globale."
  - title: "Apple — Change your Mac display’s resolution"
    url: "https://support.apple.com/en-gb/guide/mac-help/mchl86d72b76/mac"
    note: "Résolution Mac et performances de l'échelle."
  - title: "MDN — Window: devicePixelRatio property"
    url: "https://developer.mozilla.org/en-US/docs/Web/API/Window/devicePixelRatio"
    note: "Pixels physiques/CSS et zoom de page."
---

Le texte est-il forcément plus petit sur un écran 27 pouces 4K que QHD ? Une résolution supérieure peut offrir plus d'espace de travail ou dessiner des textes et icônes de taille similaire avec plus de pixels physiques. Distinguons trois nombres.

## 1. Taille, résolution et densité

Les pouces mesurent la diagonale physique ; la résolution est le nombre de pixels horizontaux et verticaux. Le PPI est le nombre de pixels par pouce. Avec des pixels carrés et la diagonale annoncée :

PPI = √(pixels horizontaux² + pixels verticaux²) / diagonale en pouces

| Taille | Résolution native | PPI calculé |
|---|---|---:|
| 24 pouces FHD | 1920×1080 | 91,8 |
| 27 pouces QHD | 2560×1440 | 108,8 |
| 27 pouces 4K UHD | 3840×2160 | 163,2 |
| 32 pouces 4K UHD | 3840×2160 | 137,7 |

Ce sont des calculs de caractéristiques fictives. À 27 pouces, la 4K UHD offre 1,5 fois le PPI et 2,25 fois le nombre de pixels du QHD. Un plus grand écran 4K a moins de PPI. Dimensions actives et caractéristiques réelles de dalle peuvent varier. Le PPI seul ne détermine ni les couleurs ni toute la qualité d'image.

## 2. Plus de pixels ne signifie pas toujours plus d'espace de travail

Dans un modèle uniforme simplifié, QHD à 100 % donne un espace logique de 2560×1440. En 4K à 150 %, 3840÷1,5=2560 et 2160÷1,5=1440 : même espace nominal. On peut ainsi dessiner des éléments de taille similaire avec plus de pixels physiques. Barre des tâches, bordures, prise en charge DPI, polices, zoom et composition du système influencent l'espace réel. Cela ne garantit pas un comportement précis de Windows, macOS ou des applications.

Microsoft distingue résolution recommandée et mise à l'échelle dans les réglages Windows et signale qu'une résolution de sortie inférieure peut réduire la netteté. Agrandir seulement le texte est une option d'accessibilité distincte. Sur Mac, Réglages Système > Moniteurs propose des résolutions adaptées ; le mode mis à l'échelle peut affecter les performances. Le devicePixelRatio du navigateur varie aussi avec le zoom de page : il n'est pas toujours identique à l'échelle système.

## 3. Vérifier le calcul

Ce modèle Python 3 ne lit pas de matériel réel et ne change aucun réglage. Sept assertions vérifient le PPI et l'échelle.

```python
from math import hypot, isclose

def ppi(w, h, diagonal):
    return hypot(w, h) / diagonal

assert round(ppi(1920, 1080, 24), 1) == 91.8
assert round(ppi(2560, 1440, 27), 1) == 108.8
assert round(ppi(3840, 2160, 27), 1) == 163.2
assert round(ppi(3840, 2160, 32), 1) == 137.7
assert isclose(ppi(3840, 2160, 27) / ppi(2560, 1440, 27), 1.5)
assert (3840 * 2160) / (2560 * 1440) == 2.25
assert (3840 / 1.5, 2160 / 1.5) == (2560, 1440)
print("7 checks passed")
```

Les jeux peuvent disposer d'une résolution de rendu ou échelle interne indépendante de l'interface du bureau. Rendre 2,25 fois plus de pixels n'implique pas une fréquence d'images exactement inverse. Moteur, réglages graphiques, GPU et mise à l'échelle du rendu comptent aussi.

## 4. Comparer en trois minutes avant d'acheter

1. Notez taille, résolution native recommandée et échelle actuelle du système.
2. Ouvrez le même document web et tableur. Gardez la résolution recommandée et testez un seul cran pris en charge de mise à l'échelle ou de taille du texte. Sachez revenir au réglage initial.
3. Depuis votre position habituelle, comparez lisibilité, colonnes et fenêtres visibles, problèmes de rendu ; restaurez les réglages. Si possible, testez ces mêmes tâches sur l'écran envisagé.

Trois minutes illustrent une démarche, pas un résultat de test réel. Déterminez d'abord l'espace voulu et la taille de texte confortable, puis comparez les densités plutôt que de vous fier à l'étiquette 4K. Sources officielles vérifiées le 1er janvier 2027. Aucune recommandation ou garantie de produit, de prix ou de bénéfice pour la santé.
