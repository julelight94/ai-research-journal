---
title: "Why can a 2 GB game update need 27 GB of free space?"
description: "Download size, installed size and temporary patch space are different quantities. Understand SteamPipe and a hypothetical budget."
permalink: "/en/columns/2027/01/01/game-update-download-temporary-disk-space/"
category: "Game storage"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/game-update-download-temporary-disk-space/"
image: "/assets/images/game-update-download-temporary-disk-space-en.svg"
image_alt: "Old file 24 GB; Download 2 GB; New file 25 GB; Extra peak 27 GB; Final growth +1 GB. Hypothetical · not measured"
image_caption: "Hypothetical · not measured"
date: 2027-01-01 15:35:00 +0900
sources:
  - title: "Valve — Steamworks: Uploading to Steam"
    url: "https://partner.steamgames.com/doc/sdk/uploading"
    note: "Changed chunks and pack-file replacement."
  - title: "Valve — Steam Support: Moving a Steam Installation and Games"
    url: "https://help.steampowered.com/en/faqs/view/4BD4-4528-6B2E-8327"
    note: "Official library move and save precautions."
  - title: "Microsoft — Free up drive space in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/free-up-drive-space-in-windows"
    note: "Checking free capacity on Windows drives."
---

A small game update can still trigger a low-storage warning. Network traffic is not the same amount of data as the files written to disk. Separate the figures using SteamPipe’s developer documentation and a simple budget.

## Three different sizes

- **Download:** compressed changed data arriving over the network. Existing reusable content may not need to be downloaded again.
- **Installed size:** game files remaining after the update. It differs from compressed transfer size and can vary with DLC or language packs.
- **Temporary space:** extra room during patching, potentially far larger than the final increase.

Valve explains that SteamPipe splits files into chunks and can transfer changed portions. Updating a pack file, however, involves building its replacement alongside the previous version before replacing it. Disk activity may therefore continue after the network transfer ends. [1]

## A fictional game's space budget

Suppose a drive holds a 24 GB pack file and has 18 GB free. The update builds a new 25 GB pack. Assume the 2 GB download is kept separately so that the old file, new file and downloaded data coexist, with no other temporary files.

| Item | Size |
|---|---:|
| Free space initially | 18 GB |
| Separate downloaded data | 2 GB |
| New pack | 25 GB |
| Simultaneous extra space needed | 27 GB |
| Hypothetical shortfall | 9 GB |
| Final growth after old file and download removed | 1 GB |

The 27 GB figure is extra space for this scenario, not a general Steam requirement formula. The existing 24 GB is already occupied and must not be added again. Assuming the old file and download are removed at completion, 17 GB remains. Real games may store temporary data on a different drive or reuse space in stages.



## Three-minute check before deleting anything

1. In Steam's storage settings identify the actual installation drive. Do not confuse free space on another drive with space on this one. Record its free capacity in Windows File Explorer. [2][3]
2. Compare transfer progress and disk activity on Steam's downloads screen. Continued disk activity after the network transfer is not by itself evidence of a stall. Check the status and available space again.
3. If the client stops because of insufficient space, consider its official option to move the game to another library with sufficient space. Check destination capacity and first back up separately stored saves, mods and settings. Do not assume Steam Cloud preserves every file. [2]

Do not force-close an update that is progressing normally or arbitrarily delete game folders, caches or unfamiliar temporary files. If errors persist, consult game-specific official support. These numbers are hypothetical calculations, not measurements of a real game or drive.
