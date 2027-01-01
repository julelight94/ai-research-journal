---
title: "Warum 24-fps-Filme auf einem 60-Hz-TV ungleichmäßig wirken können"
description: "3:2- und 5:5-Wiederholung erklären Bildrate und Bildwiederholfrequenz; passende Einstellungen prüfen."
permalink: "/de/columns/2027/01/01/movie-24fps-refresh-rate-frame-matching/"
category: "Filmratgeber"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/movie-24fps-refresh-rate-frame-matching/"
image: "/assets/images/movie-24fps-refresh-rate-frame-matching-de.svg"
image_alt: "60-Hz-Ausgabe: Bild A 50ms / Bild B 33.33ms. 120-Hz-Ausgabe: Bild A 41.67ms / Bild B 41.67ms. Fiktive Kadenz · gleiche 83,33 ms"
image_caption: "Fiktive Kadenz · gleiche 83,33 ms"
date: 2027-01-01 20:35:00 +0900
sources:
  - title: "Android Developers — Frame rate"
    url: "https://developer.android.com/media/optimize/performance/frame-rate"
    note: "24 fps, 60/120 Hz, Pulldown und Wechselgrenzen."
  - title: "Apple Support — Turn on Match Dynamic Range or Match Frame Rate on your Apple TV"
    url: "https://support.apple.com/en-gb/102277"
    note: "Anpassung der Inhaltsbildrate und Wechselhinweis."
---

Wirkt ein langsamer Kameraschwenk ungleichmäßig, muss nicht die Internetverbindung schuld sein. Unterschiedliche Quellbildrate und Bildwiederholfrequenz können zu ungleichen Anzeigedauern führen (Judder). Geräte verarbeiten Bilder unterschiedlich; dies allein ist keine Diagnose.

## 24 fps und 60 Hz sind verschieden

24 fps bedeutet 24 ursprüngliche Videobilder je Sekunde, 60 Hz 60 Bildschirmaktualisierungen pro Sekunde. Werden Bilder wiederholt statt Zwischenbilder berechnet, erlaubt ein ganzzahliges Vielfaches gleich viele Aktualisierungen pro Quellbild.

Androids Entwicklerdokumentation vergleicht 3:2-Pulldown für 24-fps-Video bei 60 Hz mit ganzzahliger Darstellung bei 120 Hz. Die Bildratenanforderung einer App garantiert keinen Wechsel; Geräte- und Systemgrenzen gelten. [1]

## Rechnung mit zwei fiktiven Bildern

Genau 24 fps Quelle und genau 60 bzw. 120 Hz Ausgabe angenommen. Bei 60 Hz Bilder A und B abwechselnd drei- und zweimal wiederholen, bei 120 Hz jeweils fünfmal.

| Ausgabe | Dauer A | Dauer B | Gesamt |
|---|---:|---:|---:|
| 60 Hz, 3:2-Wiederholung | 50,00 ms | 33,33 ms | 83,33 ms |
| 120 Hz, 5:5-Wiederholung | 41,67 ms | 41,67 ms | 83,33 ms |

Die Gesamtdauer ist gleich, aber einfache Wiederholung bei 60 Hz bewirkt verschiedene Einzeldauern. Auch bei 120 Hz existieren weiterhin nur 24 unterschiedliche Quellbilder pro Sekunde. Wiederholung macht keinen 120-fps-Film daraus. Idealisierte Redaktionsrechnung, keine Messung eines Fernsehers oder einer Datei. Nicht allein auf gerundete 24-fps-Angaben verlassen; beispielsweise gibt es 23,976 fps.



## Einstellungen in drei Minuten prüfen

1. Im offiziellen Gerätehandbuch die Anpassung an die Inhaltsbildrate suchen. Apple TV bietet „Inhalt anpassen“ in Video und Audio; laut Support kann beim Wechsel unterstützter Formate kurz ein schwarzer Bildschirm oder Flackern auftreten. Fernseher und App müssen mitspielen. [2]
2. Denselben kurzen Kameraschwenk legal zugänglicher Inhalte mit alter Einstellung und Bildratenanpassung vergleichen. Bewegungsinterpolation (berechnete Zwischenbilder) und andere Einstellungen nicht gleichzeitig ändern.
3. Wenn verfügbar, im Infobildschirm Eingangsbildrate und Ausgabefrequenz prüfen. Eine 120-Hz-Angabe garantiert kein Matching in jeder App oder Verbindung. Bei Unbehagen oder Instabilität zurückstellen.

Anpassung kann ungleiche Wiederholung verringern, beseitigt aber nicht die Eigenbewegung von 24-fps-Aufnahmen, Streaming-Unterbrechungen oder alle Verarbeitungseffekte. Vorlieben hängen von Person und Umgebung ab.
