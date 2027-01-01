---
title: "Pourquoi une batterie externe de 10 000 mAh ne livre pas 10 000 mAh au téléphone"
description: "Distinguer tension de référence, Wh, W et capacité de sortie nominale ; calculer une recharge fictive."
permalink: "/fr/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
category: "Technologie au quotidien"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
image: "/assets/images/power-bank-mah-wh-output-capacity-fr.svg"
image_alt: "P15ZM: Énergie batterie indiquée 37 Wh, Sortie nominale 5V en Wh 27,5 Wh; Rapport des énergies indiquées 74,32%. NPB1055R: Conversion selon la tension 5V 29Wh, 9V 28,8Wh, 20V 28Wh. Puissance maximale séparée."
image_caption: "Calcul éditorial des spécifications, pas un rendement mesuré"
date: 2027-01-01 13:35:00 +0900
sources:
  - title: "Xiaomi — P15ZM product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000mah-integrated-cable/specs/"
    note: "P15ZM : spécifications internes et sortie nominale."
  - title: "Xiaomi — NPB1055R product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000-55w-retractable-cable/specs/"
    note: "NPB1055R : sorties nominales selon tension."
  - title: "USB-IF — USB Power Delivery"
    url: "https://usb.org/usb-charger-pd"
    note: "USB PD : négociation de puissance."
---

Une batterie externe de 10 000 mAh recharge-t-elle deux fois un téléphone de 5 000 mAh ? Il faut connaître les tensions de référence et pertes. Les mAh mesurent la charge, Wh l'énergie et W la puissance ; ils ne sont pas interchangeables.

## 1. Vérifier la tension et convertir en Wh

À tension nominale V, Wh=V×Ah et Ah=mAh÷1 000. W est la puissance instantanée V×A ; Wh est l'énergie transférée dans le temps.

Exemple réel d'étiquette : Xiaomi P15ZM indique en interne 3,7V, 10 000mAh, 37Wh, distincts des 5 500mAh nominaux en sortie à 5V/3A. On peut comparer 37Wh et 5V×5,5Ah=27,5Wh. Le rapport est environ 74,32 %, mais c'est un **rapport d'énergies indiquées**, pas un rendement mesuré. Conditions et usage influencent les valeurs. La différence entre 10 000mAh internes et 5 500mAh en sortie ne signifie pas 45 % de perte d'énergie.

## 2. Convertir différentes tensions dans la même unité

NPB1055R indique une énergie nominale interne de 38,32Wh (11,61V, 3 300mAh). Certaines capacités de sortie se convertissent ainsi.

| Sortie | Capacité nominale | Wh calculés |
|---|---:|---:|
| 5V | 5,8Ah | 29 |
| 9V | 3,2Ah | 28,8 |
| 20V | 1,4Ah | 28 |

Chaque ligne est une condition différente, sans addition possible. Les mAh à 5V paraissent beaucoup plus élevés qu'à 20V, mais l'énergie diffère peu. Les deux modèles illustrent des spécifications fabricant, sans recommandation ni comparaison mesurée.

## 3. W maximaux et nombre de recharges sont distincts

P15ZM indique 22,5W au maximum en sortie unique, 5V/3A en multiports. NPB1055R indique 55W maximum sur un port, 15W pour deux ou trois. USB PD dépend de conditions de puissance compatibles entre source et récepteur. Câble, protocole et état du dispositif peuvent limiter la puissance réelle. Le maximum W n'est ni nécessairement soutenu ni égal aux Wh stockés.

Supposons un téléphone fictif de 15Wh et l'exemple de sortie nominale 27,5Wh. Avec une fraction fictive de stockage en aval de 85 %, 27,5×0,85÷15≈1,56 équivalent recharge complète. Les 85 % ne sont pas mesurés, ni cette valeur un nombre réel de recharges. Partir des Wh de sortie évite de compter deux fois les pertes amont. Usage simultané, température, vieillissement et état de charge influencent le résultat.

## 4. Contrôle de l'étiquette en trois minutes

1. Trouvez les Wh internes et la tension de référence des mAh.
2. Convertissez les Ah nominaux à la tension nécessaire en Wh, sans additionner les conditions alternatives.
3. Vérifiez séparément le nombre de ports, compatibilité appareil/câble et W en sortie unique ou simultanée. Estimez les recharges avec hypothèses explicites.

Sept vérifications Python 3 confirment seulement l'arithmétique, sans démontage ni charge réelle.

```python
from decimal import Decimal as D
assert D("3.7") * D("10") == 37
assert D("5") * D("5.5") == D("27.5")
assert (D("27.5") / 37 * 100).quantize(D(".01")) == D("74.32")
assert D("5") * D("5.8") == 29
assert D("9") * D("3.2") == D("28.8")
assert D("20") * D("1.4") == 28
assert (D("27.5") * D(".85") / 15).quantize(D(".01")) == D("1.56")
print("7 checks passed")
```

Sources fabricant et USB-IF vérifiées le 1er janvier 2027. Pas de conseil d'achat, de sécurité ou de transport aérien, ni de garantie de performance.
