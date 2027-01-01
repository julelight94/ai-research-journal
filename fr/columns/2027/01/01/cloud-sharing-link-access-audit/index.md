---
title: "Pourquoi peut-on encore ouvrir un fichier cloud après avoir retiré son lien de partage ?"
description: "Un audit de trois minutes distinguant public du lien, lecture/édition et droits directs ou hérités."
permalink: "/fr/columns/2027/01/01/cloud-sharing-link-access-audit/"
category: "Technologie au quotidien"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/cloud-sharing-link-access-audit/"
image: "/assets/images/cloud-sharing-link-access-audit-fr.svg"
image_alt: "Matrice d'accès fictive: Lecture publique + édition directe Détenteur du lien Lecture / Éditeur invité Édition; Retirer seulement l'accès public Aucun / Édition; Retirer seulement l'édition directe Lecture / Lecture; Retirer les deux, sans héritage Aucun / Aucun."
image_caption: "Modèle éditorial fictif, pas un test de compte réel."
date: 2027-01-01 11:35:00 +0900
sources:
  - title: "Google Drive — Share and manage access to files and folders"
    url: "https://support.google.com/drive/answer/7166529?co=GENIE.Platform%3Ddesktop&hl=en"
    note: "Public, rôles, héritage et téléchargement."
  - title: "Microsoft — Share files and folders in Microsoft OneDrive"
    url: "https://support.microsoft.com/en-us/onedrive/share-files-and-folders-in-microsoft-onedrive"
    note: "OneDrive : public, capacités et différences de compte."
  - title: "Microsoft — Manage sharing and permissions in OneDrive and SharePoint"
    url: "https://support.microsoft.com/en-us/onedrive/sharepoint/manage-sharing-and-permissions-in-onedrive-and-sharepoint"
    note: "Chemins multiples en contexte professionnel/scolaire."
  - title: "Apple — Share files and folders in iCloud Drive on iPhone"
    url: "https://support.apple.com/guide/iphone/share-files-and-folders-in-icloud-drive-iph17f9f92a6/27/ios/27"
    note: "Guide iOS 27 ; changements d'accès et nouveau partage."
---

Si quelqu'un peut toujours ouvrir un document cloud après le retrait d'un lien, que vérifier ? Le public du partage, les actions permises et la source de l'accès sont des questions distinctes.

## 1. Trois points avant d'envoyer un lien

- **Public :** vérifiez qui peut accéder : personnes choisies, organisation ou toute personne détenant le lien. Les réglages restreint ou lien général de Google Drive, les publics de OneDrive et les personnes choisies ou détenteurs du lien d'iCloud Drive ont des noms et conditions différents. Un lien général transféré peut donner accès à d'autres personnes.
- **Capacité :** vérifiez lecture, commentaire/révision et modification. Lecture seule ne signifie pas privé ; les restrictions de téléchargement sont distinctes.
- **Chemin d'accès :** vérifiez invitations directes, liens, groupes et droits hérités d'un dossier parent ou site. Google Drive décrit l'héritage des dossiers partagés ; Microsoft indique que le droit le plus élevé parmi les sources s'applique. Réduire le droit du fichier peut laisser un autre chemin ouvert.

## 2. Une matrice fictive

Imaginons un PDF de test sans données personnelles, avec un lien public en lecture et un droit direct de modification pour le compte invité B. Ce modèle simplifié suppose l'absence d'autres chemins et d'exceptions propres au service ; il illustre des rôles, pas une fonction garantie d'édition PDF.

| Réglage | Détenteur du lien non invité | B avec le même lien |
|---|---|---|
| Lecture publique + édition directe | Lecture | Droit d'édition |
| Retirer seulement l'accès public du lien | Aucun | Droit d'édition |
| Retirer seulement le droit d'édition direct | Lecture | Lecture |
| Retirer les deux, sans héritage | Aucun | Aucun |

Chaque ligne est une modification indépendante de l'état initial. Si B possède aussi la lecture via un groupe ou dossier parent, retirer les deux chemins peut encore laisser la lecture. Une URL devenue invalide n'exclut pas un autre accès autorisé. Le droit d'accès et la validité d'une URL particulière sont distincts.

## 3. Révoquer l'accès ne reprend pas une copie

La documentation OneDrive professionnelle ou scolaire distingue lien principal, liens supplémentaires, accès directs, groupes et dossiers. Les comptes personnels peuvent afficher des écrans différents. Apple explique que passer de toute personne avec le lien aux personnes choisies dans iCloud Drive invalide le lien d'origine et nécessite une nouvelle invitation. Un ancien lien peut redevenir valide lors d'un nouveau partage.

Google Drive propose des restrictions de téléchargement, copie et impression, mais la révocation seule ne garantit pas la récupération d'une copie indépendante déjà enregistrée. Un contenu visible peut être transféré autrement. Partagez uniquement le minimum nécessaire de données sensibles et respectez les règles de l'organisation.

## 4. Audit en trois minutes

1. Créez un fichier de test distinct sans données personnelles ; testez uniquement dans un environnement autorisé. Ne publiez pas d'originaux sensibles et ne modifiez pas arbitrairement les droits de travail.
2. Notez le public, lecture/modification, droits directs, groupes et dossiers dans la gestion des accès. Si le compte destinataire prévu peut participer à un test autorisé, vérifiez depuis celui-ci ; testez aussi l'accès public dans une fenêtre séparée déconnectée. Ne vous fiez pas seulement à la vue propriétaire.
3. Arrêtez le partage du lien de test et répétez les deux points de vue. Conservez les droits nécessaires et nettoyez les chemins de test inutiles. Bloquer une fenêtre déconnectée non invitée ne prouve pas que les membres de l'organisation ou d'autres comptes connectés sont bloqués.

Trois minutes illustrent une démarche. Ne modifiez pas les réglages restreints par un administrateur et suivez ses instructions. Sources officielles vérifiées le 1er janvier 2027. Aucun droit de fichier ou compte réel n'a été modifié pour cet article.
