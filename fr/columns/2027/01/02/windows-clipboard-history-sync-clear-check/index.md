---
title: "Presse-papiers Windows : distinguer historique, synchronisation et effacement"
description: "Trois endroits où des copies peuvent subsister, avec un exemple fictif."
date: 2027-01-02 03:35:00 +0900
permalink: "/fr/columns/2027/01/02/windows-clipboard-history-sync-clear-check/"
category: "Vie numérique"
section: life
life_topic: "가전·IT"
tags: ["Windows", "Clipboard", "Privacy"]
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/windows-clipboard-history-sync-clear-check/"
image: "/assets/images/windows-clipboard-history-sync-clear-check-fr.svg"
image_alt: "Exemple fictif : un élément épinglé et une note distincte subsistent."
image_caption: "Schéma original · pas de contrôle d’un PC"
sources:
  - title: "Microsoft Support — Using the clipboard"
    url: "https://support.microsoft.com/en-us/windows/apps/using-the-clipboard"
    note: "Aide officielle Windows 10/11"
  - title: "Microsoft Learn — Policy CSP: Privacy"
    url: "https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-privacy"
    note: "Politique de synchronisation des appareils"
  - title: "Microsoft Learn — Clipboard Formats"
    url: "https://learn.microsoft.com/en-us/windows/win32/dataxchg/clipboard-formats"
    note: "Formats d'exclusion propres aux applications"
---
Copier un nouveau texte n'efface pas forcément toutes les copies précédentes. Si vous utilisez plusieurs PC Windows 11 ou allez partager votre écran, gérez séparément l'historique, la synchronisation entre appareils et les documents dans lesquels vous avez déjà collé du contenu.

## Trois niveaux

- Collage actuel : Ctrl+V utilise normalement le contenu actuel du presse-papiers.
- Historique : Win+V permet de sélectionner des éléments antérieurs. Microsoft indique une limite de 25 éléments et de 4 Mo par élément ; les éléments épinglés font exception à l'effacement habituel et au redémarrage.
- Synchronisation : activée entre appareils, elle permet de transférer du texte automatiquement ou sélectivement vers des appareils utilisant le même compte Microsoft ou professionnel. Le mode manuel laisse choisir chaque transfert.

Ces fonctions ne dépendent pas d'un seul bouton. Les politiques de gestion peuvent restreindre la synchronisation ; les applications peuvent aussi demander l'exclusion de certaines données de l'historique Windows ou du téléversement. Ne supposez pas que toutes les applications fonctionnent de la même façon. [1–3]

## Deux cartes fictives

Supposons que DEMO-A soit épinglé dans l'historique, puis que DEMO-B soit copié comme élément ordinaire et collé dans une note locale vide. Si l'on efface uniquement l'historique non épinglé, A reste dans l'historique et B dans la note distincte. Un élément sur deux est retiré de l'historique, mais la copie collée n'est pas rappelée.

Cette opération illustrative sur des ensembles a été vérifiée par du code indépendant. Ce n'est ni une inspection ni un effacement réel de l'historique Windows ; elle ne modélise pas les délais de synchronisation, les traces propres aux applications ou l'état d'autres appareils.



## Trois minutes avant un partage d'écran

1. Partage arrêté, ouvrez les paramètres système du presse-papiers et vérifiez séparément l'historique et la synchronisation. Évitez la synchronisation inutile et ne contournez pas les politiques professionnelles.
2. Ne testez jamais avec de vrais noms de clients ou identifiants. Vérifiez les éléments épinglés en privé et conservez le nécessaire en lieu sûr avant d'effacer. Selon Microsoft, l'effacement dans les paramètres concerne l'historique non épinglé de l'appareil et du cloud ; la commande d'effacement global de Win+V concerne l'historique de l'appareil. Consultez le menu individuel des éléments épinglés indésirables.
3. Évaluez séparément ce qui a déjà été collé dans une note ou un courriel, ou conservé dans une application ou sur un autre appareil. Si une chaîne sensible a été exposée, suivez les procédures de sécurité du service concerné plutôt que de considérer l'effacement comme un rappel complet.

Désactiver l'historique et la synchronisation ne prouve pas la disparition de toutes les copies antérieures. Utilisez les fonctions nécessaires et évaluez la sensibilité avant de copier. Ce guide s'appuie sur les documents officiels Windows 10/11, surtout les paramètres de Windows 11 ; les libellés peuvent varier selon la version et les politiques.
