---
title: "Pourquoi une mise à jour de 2 Go peut-elle demander 27 Go d'espace libre ?"
description: "Le téléchargement, la taille installée et l'espace temporaire sont distincts. Exemple fictif expliqué avec SteamPipe."
permalink: "/fr/columns/2027/01/01/game-update-download-temporary-disk-space/"
category: "Stockage des jeux"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/game-update-download-temporary-disk-space/"
image: "/assets/images/game-update-download-temporary-disk-space-fr.svg"
image_alt: "Ancien fichier 24 Go; Télécharg. 2 Go; Nouveau fichier 25 Go; Pic ajouté 27 Go; Après +1 Go. Exemple fictif · non mesuré"
image_caption: "Exemple fictif · non mesuré"
date: 2027-01-01 15:35:00 +0900
sources:
  - title: "Valve — Steamworks: Uploading to Steam"
    url: "https://partner.steamgames.com/doc/sdk/uploading"
    note: "Fragments modifiés et remplacement des archives."
  - title: "Valve — Steam Support: Moving a Steam Installation and Games"
    url: "https://help.steampowered.com/en/faqs/view/4BD4-4528-6B2E-8327"
    note: "Déplacement officiel et précautions pour les sauvegardes."
  - title: "Microsoft — Free up drive space in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/free-up-drive-space-in-windows"
    note: "Contrôle de l'espace libre sous Windows."
---

Une petite mise à jour de jeu peut déclencher une alerte de stockage. Le volume de données reçues par Internet ne correspond pas nécessairement au volume écrit sur le disque. La documentation SteamPipe et un calcul simple permettent de distinguer les chiffres.

## Trois tailles différentes

- **Téléchargement :** données modifiées et compressées reçues sur le réseau. Le contenu existant réutilisable n'est pas forcément téléchargé à nouveau.
- **Taille installée :** fichiers de jeu restant après la mise à jour. Elle diffère du volume compressé et peut varier selon les DLC et packs de langue.
- **Espace temporaire :** place supplémentaire nécessaire pendant l'application du correctif, parfois bien supérieure à l'augmentation finale.

Valve explique que SteamPipe découpe les fichiers en fragments et peut transférer les parties modifiées. Mais pour mettre à jour un fichier d'archive, une nouvelle version est construite à côté de l'ancienne avant son remplacement. L'activité du disque peut donc se poursuivre après la fin du téléchargement. [1]

## Budget d'espace pour un jeu fictif

Supposons un disque contenant un fichier d'archive de 24 Go, avec 18 Go libres. La mise à jour crée une nouvelle archive de 25 Go. Les 2 Go téléchargés sont stockés séparément : l'ancienne archive, la nouvelle et ces données coexistent. On suppose qu'il n'y a pas d'autres fichiers temporaires.

| Poste | Taille |
|---|---:|
| Espace libre initial | 18 Go |
| Données téléchargées séparément | 2 Go |
| Nouvelle archive | 25 Go |
| Espace supplémentaire simultané | 27 Go |
| Espace manquant dans l'exemple | 9 Go |
| Augmentation finale après suppression de l'ancien fichier et du téléchargement | 1 Go |

Les 27 Go correspondent à l'espace supplémentaire de ce scénario, pas à une formule générale des besoins de Steam. Les 24 Go existants sont déjà occupés et ne doivent pas être comptés deux fois. Une fois l'ancienne archive et le téléchargement supprimés, il reste 17 Go selon l'hypothèse. Les jeux réels peuvent placer les données temporaires sur un autre disque ou réutiliser progressivement l'espace.



## Vérification en trois minutes avant toute suppression

1. Dans les paramètres de stockage de Steam, identifier le véritable disque d'installation du jeu. Ne pas confondre son espace libre avec celui d'un autre disque. Relever aussi la capacité disponible dans l'Explorateur de fichiers Windows. [2][3]
2. Comparer la progression du transfert et l'activité du disque dans l'écran des téléchargements Steam. Une activité persistante après le transfert n'indique pas à elle seule un blocage. Revérifier l'état et l'espace disponible.
3. Si le client s'arrête faute d'espace, envisager la fonction officielle de déplacement vers une autre bibliothèque suffisamment spacieuse. Vérifier le disque de destination et sauvegarder au préalable les sauvegardes de partie, mods et réglages stockés séparément. Steam Cloud ne préserve pas nécessairement tous les fichiers. [2]

Ne pas interrompre de force une mise à jour qui progresse normalement ni supprimer au hasard des dossiers de jeu, caches ou fichiers temporaires inconnus. Si l'erreur persiste, consulter l'assistance officielle du jeu. Les valeurs sont des calculs fictifs, et non des mesures d'un jeu ou disque réel.
