---
layout: localized-post
lang: fr
translation_of: /columns/2026/12/31/excel-csv-identifiers-validation/
title: "Pourquoi Excel transforme 00123 en 123 : préserver les identifiants CSV et faire trois vérifications"
description: "Éviter la perte des zéros initiaux et des identifiants longs, définir les types à l’importation et valider les données."
date: 2026-12-31 16:35:00 +0900
permalink: /fr/columns/2026/12/31/excel-csv-identifiers-validation/
category: "Gestion des données au travail"
section: life
image: "/assets/images/excel-csv-identifiers-validation-fr.svg"
image_alt: "Les identifiants fictifs 00123 et 123 deviennent égaux comme nombres mais restent distincts comme texte."
image_caption: "Illustration originale avec données fictives, pas une capture Excel."
sources:
  - title: "Microsoft Excel — Conserver les zéros initiaux et les grands nombres"
    url: "https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers"
    note: "Document officiel, consulté le 31 décembre 2026."
  - title: "Microsoft Learn — Connecteur Text/CSV Power Query"
    url: "https://learn.microsoft.com/en-us/power-query/connectors/text-csv"
    note: "Document officiel, consulté le 31 décembre 2026."
  - title: "Microsoft Learn — Types de données Power Query"
    url: "https://learn.microsoft.com/en-us/power-query/data-types"
    note: "Document officiel, consulté le 31 décembre 2026."
---
Ouvrir directement un CSV dans Excel peut supprimer les zéros initiaux d'un code produit. Un total exact ne protège pas des erreurs de recherche ou de regroupement si deux codes distincts fusionnent. Contrairement aux quantités et aux montants, les identifiants tels que les codes produit sont des **chaînes de caractères**, pas des valeurs à calculer.

## 1. Un petit exemple de modification

Voici trois lignes d'un CSV fictif, sans produits ni transactions réels.

```csv
item_id,units
00123,20
123,30
```

| Vérification | Préservé en texte | Converti en nombres |
|---|---:|---:|
| Lignes | 2 | 2 |
| Quantité totale | 50 | 50 |
| Identifiants distincts | 2 | 1 |

Si 00123 et 123 sont des codes différents, la conversion numérique crée une collision. Microsoft explique que les conversions automatiques d'Excel peuvent supprimer les zéros initiaux et perdre la précision au-delà de 15 chiffres.[1] Par exemple, la conversion de l'identifiant fictif à 16 chiffres 1234567890123456 peut faire perdre son dernier chiffre. Ajouter des zéros au format d’affichage n'est pas préserver la donnée originale.

## 2. Conserver l'original et configurer l'import

1. Gardez le CSV original intact et ouvrez un nouveau classeur Excel.
2. Dans une version Windows d'Excel compatible, choisissez Données → À partir d'un fichier texte/CSV. Vérifiez séparateur et encodage.
3. Si possible, désactivez la détection automatique des types et lisez d'abord en texte. Dans Power Query, supprimez ou modifiez les étapes automatiques de conversion numérique dès la source. Convertir en texte après la perte de chiffres ne les récupère pas.[2][3]
4. Définissez item_id en texte et units en nombre entier, puis chargez. Réutilisez ces règles pour les fichiers suivants.

Les menus varient selon version et système; consultez la documentation officielle applicable. Il s'agit d'un exercice fondé sur cette documentation, pas d'une démonstration Excel mesurée.

## 3. Même si le total est correct, vérifier trois éléments

- Le nombre de lignes correspond-il à la source ?
- Le total des quantités est-il 50, sans erreur ni donnée manquante dans la colonne numérique ?
- Les deux identifiants 00123 et 123 sont-ils distincts et conservés exactement ?

En travail réel, déterminez le nombre attendu d'identifiants distincts à partir de la source et des règles métier; ne supprimez pas arbitrairement des doublons supposés. Si une vérification échoue, réimportez l'original. La conversion automatique peut aussi se produire en rouvrant un CSV exporté; répétez les contrôles.

Un rapport automatique qui vérifie seulement les totaux peut manquer des collisions d'identifiants. Un petit dictionnaire définissant le sens des colonnes, associé à ces trois contrôles, aide à détecter les erreurs récurrentes.
