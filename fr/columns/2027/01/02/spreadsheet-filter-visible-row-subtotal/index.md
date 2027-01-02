---
date: 2027-01-02 15:35:00 +0900
title: "Excel après filtrage : SUM et SUBTOTAL avec 9 ou 109"
description: "Quatre lignes suffisent pour distinguer total général, filtré et visible avant de produire un rapport."
permalink: "/fr/columns/2027/01/02/spreadsheet-filter-visible-row-subtotal/"
category: "Outils bureautiques"
section: "life"
life_topic: "가전·IT"
tags: ["Excel","Google Sheets","SUBTOTAL"]
image: "/assets/images/spreadsheet-filter-visible-row-subtotal-fr.svg"
image_alt: "Exemple : total 300, filtre 150, visible 120."
image_caption: "Graphique original · trois totaux d’un tableau fictif"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/spreadsheet-filter-visible-row-subtotal/"
sources:
  - title: "Microsoft Support — SUBTOTAL function"
    url: "https://support.microsoft.com/en-us/excel/functions/subtotal-function"
    note: "Documentation officielle ; codes, filtres et masquage ; vérifiée le 2027-01-02"
  - title: "Google Docs Editors Help — SUBTOTAL function"
    url: "https://support.google.com/docs/answer/3093649?hl=en"
    note: "Documentation officielle ; filtrage et sous-totaux imbriqués ; vérifiée le 2027-01-02"
---

## Quelle question pose la formule ?

Si le total d’un tableau de ventes ne change pas après avoir filtré l’équipe A, vérifiez si la formule vise toutes les données ou la vue actuelle. Les documentations officielles d’Excel et de Google Sheets indiquent que les codes de somme 9 et 109 de SUBTOTAL écartent tous deux les lignes exclues par un filtre automatique. Le code 9 compte les lignes masquées manuellement, contrairement au code 109. [1][2]

## Essai sur quatre lignes

Dans une feuille d’exercice vierge, nommez A1 Équipe et B1 Montant. Saisissez ces points fictifs, sans données d’entreprise.

| Ligne | Équipe | Montant |
|---|---|---:|
| 2 | A | 120 |
| 3 | B | 80 |
| 4 | A | 30 |
| 5 | B | 70 |

Placez les trois formules dans des cellules distinctes de la colonne D, hors du tableau. Limitez le filtre à A1:B5.

```
=SUM(B2:B5)
=SUBTOTAL(9,B2:B5)
=SUBTOTAL(109,B2:B5)
```

| État | SUM | SUBTOTAL 9 | SUBTOTAL 109 |
|---|---:|---:|---:|
| Rien de masqué | 300 | 300 | 300 |
| Filtre A | 300 | 150 | 150 |
| Filtre A + ligne 4 masquée manuellement | 300 | 150 | 120 |
| Pas de filtre + ligne 4 seule masquée | 300 | 300 | 270 |

Masquer la ligne 4 ne la supprime pas. Modifiez puis restaurez chaque état en comparant les totaux. Pour le dernier état, retirez le filtre et masquez à nouveau la ligne 4 si nécessaire. Ces valeurs attendues découlent des règles documentées et ont été vérifiées par un modèle de calcul indépendant, sans mesure dans Excel ou Sheets. Selon la langue et les paramètres régionaux, les fonctions peuvent s’appeler SOMME et SOUS.TOTAL et nécessiter des points-virgules.



## Quel chiffre présenter ?

Pour un budget total indépendant de l’affichage, utilisez SUM. Pour les résultats du filtre comprenant les lignes masquées manuellement, utilisez 9 ; pour les détails visibles, 109. Si le rapport vise toujours l’équipe A, inscrivez cette condition dans la formule ou un contrôle distinct plutôt que de dépendre du filtre visuel. 109 n’est pas un contrôle d’accès : masquer une ligne ne protège pas son contenu. Vérifiez les droits d’accès et les données sensibles avant de partager.

## Contrôle en trois minutes

- Notez le périmètre du total sans filtre puis avec une équipe sélectionnée.
- Masquez manuellement une ligne de détail, comparez 9 et 109, puis rétablissez l’état initial.
- Évitez les doubles comptes si la plage contient des sous-totaux. SUBTOTAL ignore les appels SUBTOTAL imbriqués mais ne détecte pas toutes les cellules de total arbitraires.

Cette méthode suppose des données organisées verticalement. Dans Excel, masquer une colonne ne retire pas sa valeur d’une plage horizontale résumée avec 109. [1] Indiquez près du total s’il couvre toutes les lignes, les lignes filtrées ou seulement les lignes visibles.
