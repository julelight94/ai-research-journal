---
layout: localized-post
lang: fr
translation_of: /columns/2026/12/30/office-ai-weekly-excel-report/
permalink: /fr/columns/2026/12/30/office-ai-weekly-excel-report/
title: "Automatisation au bureau avec l’IA : des rapports Excel hebdomadaires sans copier-coller"
description: "Regroupez les fichiers CSV d’un dossier avec Power Query, vérifiez les totaux et faites rédiger un rapport à partir des chiffres autorisés."
date: 2026-12-30 23:37:00 +0900
category: "Automatisation au bureau"
section: life
image: "/assets/images/office-ai-weekly-excel-report-fr.svg"
image_alt: "Deux CSV synthétiques sont combinés avec Power Query ; une personne vérifie quatre lignes, 45 commandes et 890 000 KRW avant de transmettre uniquement les totaux autorisés à l’IA."
image_caption: "Schéma original à partir de données d’exercice synthétiques ; aucune donnée d’entreprise ni aucun envoi automatique."
sources:
  - title: "Microsoft Support — Import data from a folder with multiple files (Power Query)"
    url: "https://support.microsoft.com/ko-kr/excel/import-data-from-a-folder-with-multiple-files-power-query"
    note: "Documentation officielle sur la combinaison de fichiers de même structure, consultée le 30 décembre 2026 (page coréenne)."
  - title: "Microsoft Support — Refresh an external data connection in Excel"
    url: "https://support.microsoft.com/ko-kr/excel/refresh-an-external-data-connection-in-excel"
    note: "Instructions officielles pour actualiser une requête après changement des données sources (page coréenne)."
  - title: "OpenAI Help Center — Data analysis with ChatGPT"
    url: "https://help.openai.com/ko-kr/articles/8437071-data-analysis-with-chatgpt"
    note: "Analyse de fichiers et tableaux selon le compte et le contexte ; consultée le 30 décembre 2026 (page coréenne)."
---
Si chaque lundi vous ouvrez plusieurs fichiers, copiez des lignes, calculez des totaux puis rédigez un rapport, distinguez deux tâches d’automatisation.

**Excel prend en charge les transferts et les calculs répétitifs ; l’IA transforme des chiffres vérifiés en phrases lisibles.** Tout déléguer d’emblée rend les omissions et erreurs numériques plus difficiles à diagnostiquer.

L’exemple utilise des commandes hebdomadaires synthétiques, et non des documents d’entreprise. Les menus et fonctions de Power Query varient selon la version d’Excel et le système d’exploitation. Voici un déroulement ordinaire d’Excel sous Windows lorsque Power Query est disponible.

## 1. Uniformiser les fichiers

Créez un dossier d’exercice et enregistrez ces exemples au format CSV à l’aide d’un éditeur de texte. Les données synthétiques comportent uniquement la date, l’équipe, le nombre de commandes et le montant.

**week1.csv**

```csv
date,team,orders,amount_krw
2026-12-21,A,12,240000
2026-12-22,B,8,160000
```

**week2.csv**

```csv
date,team,orders,amount_krw
2026-12-28,A,15,300000
2026-12-29,B,10,190000
```

Les colonnes coïncident pour réutiliser chaque semaine la même règle de traitement. Microsoft explique comment Power Query combine des fichiers de même structure depuis un dossier. [1]

Ne placez dans le dossier source que les fichiers de données pertinents, et enregistrez le classeur de sortie ailleurs. Mélanger d’autres fichiers ou d’anciens rapports peut provoquer des imports indésirables ou des doublons. Des noms cohérents aident à retrouver chaque semaine.

## 2. Connecter le dossier au lieu de copier

1. Dans un nouveau classeur, cherchez **Données → Obtenir des données → À partir d’un fichier → À partir d’un dossier**.
2. Sélectionnez le dossier d’exercice et vérifiez qu’il contient uniquement les fichiers souhaités.
3. Choisissez l’option de combinaison et transformation. Dans l’aperçu, vérifiez les en-têtes, le type de date et les champs numériques des commandes et montants.
4. Fermez et chargez la requête dans une feuille. Conservez les noms des fichiers ou dates permettant d’identifier leur semaine.
5. La semaine suivante, ajoutez un CSV de même structure et actualisez la requête. [1][2]

Il s’agit d’un exercice basé sur l’aide officielle, pas d’une procédure illustrée par des captures d’un test réel d’Excel. Si les menus diffèrent, consultez la documentation de votre version.

## 3. Vérifier les résultats attendus avant d’utiliser l’IA

Deux fichiers de deux lignes doivent produire quatre lignes. Additionnez les commandes et les montants en wons sud-coréens (KRW) et comparez :

| Période | Commandes | Montant (KRW) |
|---|---:|---:|
| Première semaine synthétique | 20 | 400 000 |
| Deuxième semaine synthétique | 25 | 490 000 |
| Total | 45 | 890 000 |

La deuxième semaine compte cinq commandes et 90 000 KRW de plus que la première. Les variations sont respectivement de 25 % et 22,5 %. Ce sont des calculs sur données synthétiques, pas des résultats réels d’entreprise.

Vérifiez aussi :

- Nombre de lignes : quatre dans cet exemple.
- Noms des colonnes : présence de toutes les colonnes requises.
- Champs numériques : aucune valeur stockée sous forme de texte n’est ignorée.
- Doublons : ne réimportez pas le même fichier sous un autre nom. Définissez les critères réels de duplication avant de supprimer des lignes non vérifiées.

## 4. Demander à l’IA de résumer les chiffres vérifiés, non de les inventer

L’aide officielle de ChatGPT décrit l’analyse de feuilles de calcul et la création de tableaux ou graphiques. [3] Mais les documents sources de l’entreprise n’ont pas besoin de quitter l’organisation. Vérifiez les règles internes, obligations contractuelles et autorisations d’accès, puis utilisez uniquement des informations approuvées.

Pour l’exercice, transmettez ces agrégats synthétiques plutôt qu’un vrai fichier :

> Ces chiffres sont synthétiques et pédagogiques. Première semaine : 20 commandes, 400 000 KRW. Deuxième semaine : 25 commandes, 490 000 KRW. Vérifie les totaux et les variations, puis résume-les en trois phrases pour un rapport hebdomadaire. N’invente pas de cause à la hausse, et formule séparément toute question sur les preuves nécessaires.

Un brouillon facile à vérifier :

- Les deux semaines synthétiques totalisent 45 commandes et 890 000 KRW.
- La deuxième semaine compte cinq commandes et 90 000 KRW de plus.
- Les données fournies ne permettent pas d’établir une cause.

Vérifiez tous les chiffres du brouillon de l’IA et corrigez-les si nécessaire. Seule une personne autorisée décide séparément d’envoyer un véritable courriel ou rapport externe.

## 5. Tester de nouveau la semaine suivante

Lorsqu’un fichier est ajouté et la requête actualisée, vérifiez que les lignes et les totaux augmentent comme prévu. Si la structure change ou qu’un fichier manque, identifiez la cause avant de déclarer l’automatisation réussie.

Inutile de transformer d’emblée un vaste système interne. Répétez deux ou trois fois le même exercice et notez si le travail manuel diminue réellement. Si les données sont sensibles ou si les règles interdisent l’IA externe, organisez localement les chiffres et rédigez le rapport vous-même.

*Exemple pédagogique éditorial indépendant. Il ne s’agit ni de données d’entreprise, ni de résultats ou performances réels, ni de gains de temps mesurés.*
