---
date: 2027-01-02 18:35:00 +0900
title: "Was fehlt, wenn man die schwarzen Balken entfernt? 2,39:1 und 16:9"
description: "Bildkomposition, Einpassen und Ausfüllen unterscheiden und den beim Zoomen verlorenen Bildanteil berechnen."
permalink: "/de/columns/2027/01/02/movie-aspect-ratio-letterbox-fill-crop/"
category: "Medienwiedergabe"
section: "life"
life_topic: "여행·여가"
tags: ["Aspect ratio","Letterbox","Film"]
image: "/assets/images/movie-aspect-ratio-letterbox-fill-crop-de.svg"
image_alt: "2,39:1 auf 16:9 eingepasst ergibt Balken; beim Ausfüllen bleiben etwa 74,4 % der mittleren Breite sichtbar."
image_caption: "Eigene Grafik · fiktive Szene mit proportionaler Skalierung"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/movie-aspect-ratio-letterbox-fill-crop/"
sources:
  - title: "Adobe Premiere Help — Frame aspect ratio"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/frame-aspect-ratio.html"
    note: "Offizielle Schnittdokumentation; Letterbox und Pan-and-Scan; geprüft 2027-01-02"
  - title: "Apple Support — Fix overscan or underscan on your TV or projector"
    url: "https://support.apple.com/en-gb/102202"
    note: "Offizielle Hilfe; Over-/Underscan; 2026-04-09"
  - title: "YouTube Help — Video resolution & aspect ratios"
    url: "https://support.google.com/youtube/answer/6375112?hl=en"
    note: "Offizielle PC-Hilfe; Playerformate und Ränder; geprüft 2027-01-02"
---

## Schwarze Balken sind nicht zwangsläufig ein Fehler

Wer schwarze Balken eines Films entfernen möchte, sollte zuerst das Seitenverhältnis von Video und Fernseher vergleichen. Ein breiteres Bild braucht oben und unten Ränder, wenn auf 16:9 das gesamte Bild unverzerrt sichtbar bleiben soll. Die offizielle Adobe-Premiere-Dokumentation unterscheidet Letterboxing zum Erhalt des Bildes von Pan-and-Scan zur neuen Komposition durch seitlichen Beschnitt. [1]

## Ein Film in 2,39:1 auf 16:9

Angenommen, ein fiktives Bild mit 2390×1000 Pixeln wird auf 1920×1080 angezeigt. Die Pixel sind quadratisch, das Bild ist zentriert, ohne eingebettete Balken und wird in beiden Achsen gleich skaliert.

| Methode | Einpassen (Fit) | Füllen (Fill) |
|---|---:|---:|
| Skalierung | 1920/2390 | 1080/1000 |
| Skalierte Bildgröße | 1920×803,3 | 2581,2×1080 |
| Sichtbare Originalbreite | 100 % | ca. 74,4 % |
| Ergebnis | Balken oben und unten je ca. 138,3 px | ca. 25,6 % der Originalbreite abgeschnitten |

Die eingepasste Höhe ist 1920÷2,39. Beim Füllen wird auf Höhe 1080 skaliert und die überschüssige Breite auf beiden Seiten abgeschnitten. Da 1920÷2581,2≈0,744, bleiben etwa 74,4 % der Originalbreite sichtbar. Der abgeschnittene Anteil umfasst beide Seiten. Pixelrundung, Bildverhältnis und Geräteverarbeitung können das tatsächliche Ergebnis verändern. Die Redaktion hat die Rechnung per Code geprüft, keine realen Filme oder Fernseher vermessen.

Die beiden äußeren Markierungen der Grafik sind beim Einpassen sichtbar und beim Füllen abgeschnitten. Requisiten oder Figuren am Bildrand können ebenso verschwinden.



## Zwei Minuten zur Kontrolle

- Pausieren Sie ein zur Nutzung berechtigtes Video an einer Szene mit Schrift oder Figuren am Rand und notieren Sie die aktuelle Bildgrößeneinstellung.
- Gibt es Einpassen/Füllen am Gerät oder in der App, ändern Sie nur eine Einstellung und vergleichen dieselbe Szene. Ist die gesamte Komposition wichtig, wählen Sie zunächst proportionserhaltendes Einpassen; passen Sie den Zoom bei Bedarf für Barrierefreiheit an.
- Fehlen auch Ränder des TV-Menüs oder anderer Inhalte, könnte Overscan statt des Filmverhältnisses die Ursache sein. Apples offizielle Hilfe beschreibt wie beim Zoom versteckte Bildränder und verweist auf gerätespezifische Einstellungen. [2] Menünamen variieren je nach Modell.

Im Videomaterial eingebettete Balken sind nicht dasselbe wie vom Player ergänzte Ränder. YouTubes offizielle PC-Hilfe erklärt die Anpassung an das Videoformat und rät davon ab, unnötige Ränder direkt in Dateien einzubauen. [3] Bewusste Kompositionen oder wechselnde Seitenverhältnisse sind ebenfalls möglich. **Den Bildschirm zu füllen und die gesamte Originalkomposition zu sehen, sind nicht immer dasselbe Ziel.**
