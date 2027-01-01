---
title: "Warum kann ein 2-GB-Spielupdate 27 GB freien Speicher brauchen?"
description: "Downloadgröße, Installationsgröße und temporärer Patch-Speicher sind verschiedene Größen. Ein Beispiel anhand von SteamPipe."
permalink: "/de/columns/2027/01/01/game-update-download-temporary-disk-space/"
category: "Spiele-Speicher"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/game-update-download-temporary-disk-space/"
image: "/assets/images/game-update-download-temporary-disk-space-de.svg"
image_alt: "Alte Datei 24 GB; Download 2 GB; Neue Datei 25 GB; Zusätzlich 27 GB; Am Ende +1 GB. Fiktives Beispiel · nicht gemessen"
image_caption: "Fiktives Beispiel · nicht gemessen"
date: 2027-01-01 15:35:00 +0900
sources:
  - title: "Valve — Steamworks: Uploading to Steam"
    url: "https://partner.steamgames.com/doc/sdk/uploading"
    note: "Geänderte Abschnitte und Paketdatei-Ersatz."
  - title: "Valve — Steam Support: Moving a Steam Installation and Games"
    url: "https://help.steampowered.com/en/faqs/view/4BD4-4528-6B2E-8327"
    note: "Offizieller Bibliothekswechsel und Spielstandsicherung."
  - title: "Microsoft — Free up drive space in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/free-up-drive-space-in-windows"
    note: "Freier Speicher unter Windows."
---

Auch ein kleines Spielupdate kann eine Speicherwarnung auslösen. Die empfangene Datenmenge entspricht nicht unbedingt der auf dem Laufwerk geschriebenen Menge. Die SteamPipe-Entwicklerdokumentation und eine einfache Rechnung helfen bei der Unterscheidung.

## Drei verschiedene Größen

- **Downloadgröße:** komprimierte Änderungsdaten aus dem Netz. Wiederverwendbare Inhalte müssen möglicherweise nicht erneut geladen werden.
- **Installationsgröße:** nach dem Update verbleibende Spieldateien; sie unterscheidet sich von der komprimierten Übertragungsmenge und kann durch DLC oder Sprachpakete variieren.
- **Temporärer Speicher:** zusätzlicher Platz während des Patchens, unter Umständen deutlich mehr als die endgültige Zunahme.

Valve erläutert, dass SteamPipe Dateien in kleine Abschnitte zerlegt und veränderte Teile übertragen kann. Bei einer Paketdatei wird jedoch die neue Version neben der alten aufgebaut, bevor diese ersetzt wird. Deshalb kann die Laufwerksaktivität nach dem Download andauern. [1]

## Speicherrechnung für ein fiktives Spiel

Auf einem Laufwerk liegt eine alte Paketdatei mit 24 GB; 18 GB sind frei. Das Update erzeugt eine neue Datei von 25 GB. Angenommen, die heruntergeladenen 2 GB werden getrennt aufbewahrt. Alte und neue Datei sowie der Download existieren gleichzeitig; weitere temporäre Dateien gibt es nicht.

| Posten | Größe |
|---|---:|
| Anfangs freier Speicher | 18 GB |
| Separat gespeicherter Download | 2 GB |
| Neue Paketdatei | 25 GB |
| Gleichzeitig zusätzlich benötigter Platz | 27 GB |
| Rechnerisch fehlender Platz | 9 GB |
| Endgültige Zunahme nach Löschen von Altdatei und Download | 1 GB |

27 GB sind der zusätzliche Platz in diesem Szenario, keine allgemeine Steam-Formel. Die vorhandenen 24 GB sind bereits belegt und werden nicht erneut addiert. Werden Altdatei und Download nach Abschluss entfernt, bleiben 17 GB frei. Echte Spiele können temporäre Daten auf einem anderen Laufwerk ablegen oder Platz schrittweise wiederverwenden.



## Drei Minuten prüfen, bevor man etwas löscht

1. In den Steam-Speichereinstellungen das tatsächliche Installationslaufwerk des Spiels ermitteln. Nicht mit freiem Platz auf einem anderen Laufwerk verwechseln. Auch im Windows-Datei-Explorer den freien Speicher notieren. [2][3]
2. Im Downloadbildschirm von Steam Übertragungsfortschritt und Laufwerksaktivität vergleichen. Laufwerksarbeit nach Übertragungsende allein bedeutet keinen Stillstand. Status und freien Speicher erneut prüfen.
3. Stoppt der Client wegen Platzmangels, die offizielle Funktion zum Verschieben in eine Bibliothek mit genügend Speicher erwägen. Zielkapazität prüfen, separat gespeicherte Spielstände, Mods und Einstellungen zuvor sichern. Steam Cloud bewahrt nicht automatisch jede Datei. [2]

Ein regulär laufendes Update nicht gewaltsam beenden und keine Spielordner, Caches oder unbekannten temporären Dateien willkürlich löschen. Bei anhaltenden Fehlern den offiziellen Support des Spiels konsultieren. Die Zahlen sind hypothetische Berechnungen, keine Messungen eines echten Spiels oder Laufwerks.
