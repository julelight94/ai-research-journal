---
title: "Langsames WLAN zu Hause? Drei Messorte vor dem Routerkauf"
description: "Vergleiche Kabel, Routernähe und Problemzimmer bei Geschwindigkeit und Latenz."
permalink: "/de/columns/2027/01/01/home-wifi-three-location-speed-test/"
category: "Alltagstechnik"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/home-wifi-three-location-speed-test/"
image: "/assets/images/home-wifi-three-location-speed-test-de.svg"
image_alt: "Beispiel-Medianwerte: Per Kabel 490 Mbps (12 ms), Routernähe 430 Mbps (15 ms), Problemzimmer 80 Mbps (45 ms). Im Zimmer rund 18,6 % des Nahwerts."
image_caption: "Fiktives Beispiel, keine Messdaten"
date: 2027-01-01 04:35:00 +0900
sources:
  - title: "Google — Test internet speed and improve your Nest or Google Wifi internet connection"
    url: "https://support.google.com/googlehome/answer/6246634"
    note: "Routerseitige Messung; Zeit- und Gerätefaktoren."
  - title: "Google — Mesh test guide: Improve your network performance"
    url: "https://support.google.com/googlehome/answer/7620337"
    note: "Mesh-Verbindung und Position."
  - title: "Microsoft — Wi-Fi and your home layout"
    url: "https://support.microsoft.com/en-gb/windows/experience/connectivity-networking/wi-fi-and-your-home-layout"
    note: "Messungen nach Ort; Frequenzbänder."
  - title: "Apple — Recommended settings for Wi-Fi routers and access points"
    url: "https://support.apple.com/en-us/102766"
    note: "Veröffentlicht 2026-12-14; Bänder, Kanäle und Sicherheit."
---

Langsames Internet rechtfertigt nicht automatisch den Kauf eines teuren Routers. Ein Vergleich von Internetanschluss, Router, Endgerät und Raumaufteilung kann die Suche eingrenzen. Das folgende Verfahren hilft bei der Wahl des nächsten Tests; es ist keine abschließende Fehlerdiagnose.

## 1. Drei Messorte unter gleichen Bedingungen

Verbinde möglichst denselben Laptop per Ethernet mit einem LAN-Anschluss des Routers und schalte WLAN aus (A). Trenne dann das Kabel und verbinde dich per WLAN in Routernähe (B). Miss zuletzt im tatsächlich betroffenen Zimmer (C). Ist Ethernet nicht möglich, lass A leer. Falls verfügbar, notiere den integrierten Internettest des Routers separat: Er kann einen anderen Server oder ein anderes Verfahren verwenden. Google unterscheidet in seiner Dokumentation zwischen routerseitiger Messung und Leistung des Endgeräts.

Führe mit demselben Messdienst und Server in einem kurzen Zeitfenster je drei Tests durch. Notiere Download und Upload in Mbps sowie Latenz in ms. Warte für die Grundmessung auf das Ende großer Downloads oder Sicherungen. Halte VPN-Nutzung, Frequenzband, verbundenen Mesh-Knoten und Uhrzeit fest. Tritt das Problem nur abends auf, wiederhole alle drei Messungen abends. Niedrige Latenz ist günstig, hängt aber auch von Serverentfernung und Auslastung ab. Vergleiche die gleiche Art von Latenzmessung.

## 2. Ein fiktives Zahlenbeispiel auswerten

| Ort | Drei Downloads (Mbps) | Median | Beispiel: Latenzmedian |
|---|---:|---:|---:|
| A Kabel | 480, 500, 490 | 490 | 12 ms |
| B Nähe | 420, 440, 430 | 430 | 15 ms |
| C Zimmer | 70, 90, 80 | 80 | 45 ms |

Die Redaktion hat diese Zahlen erfunden; es sind keine Messdaten. Der mittlere Wert nach Sortierung dreier Ergebnisse ist weniger anfällig für einen einzelnen Spitzenwert. C/B = 80/430 ≈ 18,6 %. Dieser starke Abfall rechtfertigt zunächst einen Blick auf den drahtlosen Übertragungsweg in der Wohnung. Sind alle drei langsam, prüfe Anschluss, Routerverarbeitung, Testserver, Endgerät und gleichzeitigen Datenverkehr. Ist A schnell, B aber ebenfalls langsam, vergleiche WLAN-Konfiguration, Endgerät und Frequenzbelegung. Kein Muster beweist die Ursache.

## 3. Nur eine Änderung vornehmen und erneut testen

2,4 GHz reicht meist besser durch Wände, kann aber stark belegt sein. 5 und 6 GHz ermöglichen oft höhere Datenraten auf kurze Distanz. Für 6 GHz müssen beide Geräte geeignet sein; regionale Vorschriften gelten. Ändere zunächst nur die Position, etwa indem du den Router aus einem geschlossenen Schrank holst, und miss erneut. Bei Mesh-Systemen ist Googles Empfehlung hilfreich, die Verbindung zum vorhandenen Knoten zu prüfen und eine Zwischenposition zu testen statt einen Knoten tief im Problemzimmer aufzustellen.

Ändere Netzwerkname und Kanäle nicht wahllos. Apple empfiehlt unterstützte Bänder zu aktivieren, automatische Kanalwahl, 20 MHz Breite bei 2,4 GHz und einen gemeinsamen eindeutigen Netzwerknamen für alle Bänder. Microsoft schlägt auch getrennte Namen zum Vergleichen der Bänder vor. Da die gerätespezifischen Hinweise abweichen, sichere vorher die Einstellungen und befolge die Herstelleranleitung. Schwäche nicht die Sicherheit und nutze keine unzulässigen Kanäle.

## 4. Lohnt sich der Austausch?

Vergleiche vorher und nachher Medianwerte im Zimmer und tatsächliche Aussetzer bei Anrufen oder Spielen. Sind mehrere Geräte auch per Kabel dauerhaft langsam, kannst du mit Uhrzeiten, Werten und Tarifdetails beim Anbieter nachfragen. Betrifft es nur ein Zimmer und hilft der Standortwechsel, probiere das vor einem Kauf. Ist nur ein Gerät langsam, teste ein anderes am gleichen Ort. Entscheidend ist die Zuverlässigkeit für deine Nutzung, nicht ein einzelner Downloadwert.

Die offiziellen Quellen unten wurden am 1. Januar 2027 geprüft. Dies ist weder eine Produktempfehlung noch eine Diagnose eines realen Haushalts oder eine Garantie für Tarifgeschwindigkeit oder Austauschgewinn.
