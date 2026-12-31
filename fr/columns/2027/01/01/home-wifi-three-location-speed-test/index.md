---
title: "Wi-Fi lent à la maison ? Trois mesures avant de changer de routeur"
description: "Comparez le débit et la latence en filaire, près du routeur et dans la pièce difficile."
permalink: "/fr/columns/2027/01/01/home-wifi-three-location-speed-test/"
category: "Technologie au quotidien"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/home-wifi-three-location-speed-test/"
image: "/assets/images/home-wifi-three-location-speed-test-fr.svg"
image_alt: "Médianes illustratives: Filaire 490 Mbps (12 ms), Près du routeur 430 Mbps (15 ms), Pièce difficile 80 Mbps (45 ms). Dans la pièce : environ 18,6 % du débit proche."
image_caption: "Exemple fictif, pas de mesure réelle"
date: 2027-01-01 04:35:00 +0900
sources:
  - title: "Google — Test internet speed and improve your Nest or Google Wifi internet connection"
    url: "https://support.google.com/googlehome/answer/6246634"
    note: "Mesure côté routeur et variables de temps et d'appareil."
  - title: "Google — Mesh test guide: Improve your network performance"
    url: "https://support.google.com/googlehome/answer/7620337"
    note: "Liaison et placement des nœuds mesh."
  - title: "Microsoft — Wi-Fi and your home layout"
    url: "https://support.microsoft.com/en-gb/windows/experience/connectivity-networking/wi-fi-and-your-home-layout"
    note: "Mesures par lieu et différences entre bandes."
  - title: "Apple — Recommended settings for Wi-Fi routers and access points"
    url: "https://support.apple.com/en-us/102766"
    note: "Publié le 2026-12-14 ; bandes, canaux et sécurité."
---

Une connexion lente ne justifie pas nécessairement l'achat d'un routeur coûteux. Comparer l'accès internet, le routeur, l'appareil et la disposition du logement permet de mieux cibler le problème. Cette méthode aide à choisir le prochain test, sans établir de diagnostic certain.

## 1. Comparer trois endroits dans les mêmes conditions

Si possible, reliez le même ordinateur portable en Ethernet à un port LAN du routeur et désactivez le Wi-Fi (A). Puis débranchez le câble et connectez-vous en Wi-Fi près du routeur (B). Testez enfin dans la pièce où le problème se produit (C). Sans Ethernet, laissez A vide. Si le routeur possède un test de connexion intégré, notez son résultat séparément : son serveur et sa méthode peuvent différer. La documentation officielle de Google distingue la mesure côté routeur des capacités de l'appareil.

Avec le même outil et le même serveur, réalisez trois essais par lieu à des moments rapprochés. Notez les débits descendant et montant en Mbps et la latence en ms. Pour établir une référence, attendez la fin des gros téléchargements et sauvegardes. Notez l'usage du VPN, la bande de fréquences, le nœud mesh utilisé et l'heure. Si les problèmes surviennent uniquement le soir, répétez les trois tests le soir. Une faible latence est préférable, mais dépend aussi de la distance et de la charge du serveur. Comparez le même type de mesure de latence.

## 2. Interpréter un exemple fictif

| Lieu | Trois débits descendants (Mbps) | Médiane | Exemple de latence médiane |
|---|---:|---:|---:|
| A Filaire | 480, 500, 490 | 490 | 12 ms |
| B Proche | 420, 440, 430 | 430 | 15 ms |
| C Pièce | 70, 90, 80 | 80 | 45 ms |

Ces chiffres sont inventés par la rédaction, et non mesurés. La valeur centrale après tri de trois résultats est moins sensible à un pic isolé. C/B = 80/430 ≈ 18,6 %. Cette forte chute invite à examiner en priorité le trajet sans fil dans le logement. Si tous les lieux sont lents, examinez l'accès internet, le traitement par le routeur, le serveur, l'appareil et le trafic simultané. Si A est rapide mais B est lent aussi, comparez les réglages Wi-Fi, l'appareil et l'encombrement des fréquences. Aucun de ces cas ne prouve la cause.

## 3. Modifier un seul élément puis retester

Le 2,4 GHz traverse généralement mieux les murs, mais peut être encombré. Le 5 GHz et le 6 GHz permettent souvent un débit plus élevé à proximité. Les deux équipements doivent prendre en charge le 6 GHz et les règles locales s'appliquent. Changez d'abord uniquement l'emplacement, par exemple en sortant le routeur d'un placard fermé, et recommencez les tests. Pour un réseau mesh, le conseil de Google est utile : vérifiez la liaison aux nœuds existants et essayez une position intermédiaire, plutôt que de placer un nœud au fond de la pièce mal couverte.

Ne renommez pas les réseaux et ne changez pas les canaux au hasard. Apple recommande d'activer les bandes prises en charge, la sélection automatique du canal, une largeur de 20 MHz en 2,4 GHz et un nom de réseau unique commun aux bandes. Microsoft propose aussi des noms distincts pour comparer les bandes. Les consignes diffèrent selon l'équipement : sauvegardez les paramètres avant de suivre les instructions du fabricant. N'affaiblissez pas la sécurité et n'utilisez pas de canal interdit.

## 4. Décider du remplacement

Comparez avant et après les médianes du débit et de la latence dans la pièce, ainsi que les interruptions réelles en appel ou en jeu. Si plusieurs appareils restent lents même en Ethernet, contactez le fournisseur avec les heures, les mesures et les conditions de l'abonnement. Si une seule pièce pose problème et que le déplacement aide, essayez cela avant un achat. Si un seul appareil est lent, comparez un autre au même endroit. Le critère est la stabilité pour vos usages, pas un seul chiffre de débit.

Les sources officielles ci-dessous ont été vérifiées le 1er janvier 2027. Il ne s'agit ni d'une recommandation de produit ni d'un diagnostic réel, ni d'une garantie de débit contractuel ou de gain après remplacement.
