---
title: "Reichen Rot und Grün als Statusanzeige im Spiel?"
description: "Formen und Texte prüfen, die Bedeutung auch ohne unterscheidbare Farben bewahren."
date: 2027-01-02 12:35:00 +0900
permalink: "/de/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
category: "Spielbarrierefreiheit"
section: life
life_topic: "가전·IT"
tags: ["Game UI", "Accessibility", "Color", "Contrast"]
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
image: "/assets/images/game-ui-color-only-status-contrast-check-de.svg"
image_alt: "Fiktive rote/grüne Kreise mit ähnlicher Leuchtdichte; Formen und Text bleiben ohne Farbe."
image_caption: "Eigene Konzeptgrafik · keine Farbseh-Simulation"
sources:
  - title: "Microsoft — Xbox Accessibility Guideline 103"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103"
    note: "Archivierte XAG 103"
  - title: "Microsoft — Accessibility metadata"
    url: "https://learn.microsoft.com/en-us/gaming/game-publishing/concepts/metadata-accessibility"
    note: "Archivierte Farboptionen"
  - title: "W3C — Understanding Use of Color"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html"
    note: "WCAG-Webkriterium zur Farbverwendung"
  - title: "W3C — Understanding Contrast (Minimum)"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html"
    note: "sRGB-Leuchtdichte und Kontrast"
---
Spiele zeigen mit kleinen farbigen Anzeigen oft an, ob eine Fertigkeit oder Interaktion verfügbar ist. Trägt Farbe wichtige Bedeutung, sollten neben Farbeinstellungen weitere Hinweise geprüft werden.

## Farbe und Kontrast sind verschieden

Microsofts archivierte Xbox-Richtlinie XAG 103 empfiehlt, wichtige Informationen nicht allein durch Farbe zu vermitteln. Die Seite wird nicht mehr gepflegt. Die archivierte Metadatenanleitung nennt Formen, Muster, Symbole, Texte oder einstellbare Schlüsselfarben und erklärt, dass Ganzbildfilter allein die Bedingungen ihres Farbanpassungs-Tags nicht erfüllen. Das ist keine aktuelle Zertifizierungsregel. [1,2]

Auch das WCAG-2.2-Webkriterium der W3C zur Farbverwendung fordert Informationen zusätzlich zur Farbe. Die separate Kontrastrechnung kann das Problem illustrieren. Webkriterien nicht pauschal als Spielzertifizierung anwenden. [3,4]

## Zwei fiktive Statusanzeigen

Zwei gleich große Kreise: Grün #488A4F bedeutet bereit, Rot #D54F4F Abklingzeit. Nach der sRGB-Leuchtdichteformel der W3C ergeben sich etwa 0,2012 bzw. 0,2030, das Kontrastverhältnis zwischen beiden Farben etwa 1,01:1. Ein per Code geprüftes fiktives Farbpaar, keine Bewertung des gesamten Bildschirms oder Messung menschlichen Farbsehens.

| Fiktive UI | Was ohne Farbe bleibt |
|---|---|
| Zwei nur farblich verschiedene Kreise | Gleiche Form |
| Häkchen für bereit, Zeitanzeige und Text für Abklingzeit | Verschiedene nichtfarbliche Hinweise |

Man kann Farbe behalten und Formen oder Texte ergänzen. Die Graustufenskizze ist keine genaue Simulation einer Farbsehschwäche. Mit tatsächlichen Nutzern prüfen, ob die Signale erkennbar sind.



## Drei Minuten für Spieler und Designer

1. In einer Übungsszene drei wichtige Zustände notieren, etwa Bereitschaft, Interaktion und Auswahl. Hinweise außer Farbe identifizieren.
2. Einstellungen für Einzelfarben oder zusätzliche Symbole und Texte ansehen. In einer fiktiven Übung jeweils eine Option ändern. Nicht nur anhand von Ganzbildfiltern urteilen.
3. Sichtbarkeit bei wechselndem Hintergrund und Überlagerung durch Effekte prüfen. Kontrast, Schriftgröße und Anzeigedauer ebenfalls erfassen. In der Design-QA mit tatsächlichen Zielnutzern testen.

Dies ist keine Zertifizierung oder Diagnose eines Spiels, sondern ein Ausgangspunkt für Prüfungen verschiedener Umgebungen. Farbe bleibt nützlich; ein Signal, das ohne Farbe verständlich bleibt, ist robuster.
