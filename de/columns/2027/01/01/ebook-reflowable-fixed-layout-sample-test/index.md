---
title: "Warum lässt sich die Schrift in diesem EPUB nicht ändern? Zwei Minuten vor dem Kauf"
description: "W3C-Umbruch und feste Layouts, eine Skalierungsrechnung und einen Probelese-Test für Romane, Comics und Bilderbücher verstehen."
date: 2027-01-01 02:35:00 +0900
permalink: "/de/columns/2027/01/01/ebook-reflowable-fixed-layout-sample-test/"
category: "Lesen und E-Books"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/ebook-reflowable-fixed-layout-sample-test/"
image: "/assets/images/ebook-reflowable-fixed-layout-sample-test-de.svg"
image_alt: "Fiktive Breite 600px auf 300px: Umbruch kann 20px halten und Zeilen ändern; feste Ganzseitenansicht skaliert auf 10px."
image_caption: "Eigener redaktioneller Beispielsatz und Geometrie, kein getestetes EPUB oder Reader-Screenshot."
sources:
  - title: "W3C — EPUB 3.3"
    url: "https://www.w3.org/TR/epub-33/"
    note: "Recommendation 13.01.2026; Struktur und Layouts."
  - title: "W3C — EPUB 3.4 Candidate Recommendation Draft (2026-12-18)"
    url: "https://www.w3.org/TR/2026/CRD-epub-34-20261218/"
    note: "Candidate Recommendation Draft, §§6.2–6.3; nicht final."
  - title: "W3C — EPUB 3 Overview (Group Note, 2026-03-09)"
    url: "https://www.w3.org/TR/epub-overview-34/"
    note: "Group Note §§7–8, Layout und Audio-Darstellung."
  - title: "W3C — EPUB Accessibility 1.1"
    url: "https://www.w3.org/TR/epub-a11y-11/"
    note: "Recommendation 17.10.2024; Barrierefreiheit und Auffindbarkeit."
  - title: "W3C — EPUB Fixed Layout Accessibility (Group Note, 2024-05-30)"
    url: "https://www.w3.org/TR/2024/NOTE-epub-fxl-a11y-20240530/"
    note: "Group Note; Grenzen und Empfehlungen für feste Layouts."
---
Die Dateiendung EPUB garantiert nicht, dass Schrift am Handy immer vergrößert werden kann. EPUB unterstützt sowohl an das Lesegerät angepasste Umbrüche als auch feste, vorab gestaltete Seiten. [1–3]

## 1. Zuerst die Art des Buches prüfen

| Aufbau | Fließlayout | Festes Layout (Pre-paginated) |
|---|---|---|
| Seite | Text kann sich an Breite und Einstellungen anpassen | Vorgesehene Positionen und Seitenaufbau bleiben |
| Kleiner Bildschirm | Schriftgröße kann gleich bleiben, Zeilen ändern sich | Ganzseitenansicht oder Verschieben beim Zoomen nötig |
| Typische Nutzung | Romane und lange Prosa | Bilderbücher, Comics, komplexe Tabellen und Grafiken |

Bei Comics sind Bild-, Sprechblasen- und Panelpositionen wichtig; festes Layout kann den Aufbau erhalten. Bei langen Romanen am Smartphone zunächst Fließlayout mit verstellbarer Schrift und Abständen erwägen. Das sind Auswahlkriterien nach Inhalt und Vorlieben, keine Funktionsgarantie. EPUB 3.3 ist W3C Recommendation; die EPUB-3.4-Fassung vom 18. Dezember 2026 ist noch Candidate Recommendation Draft. Das vorgeschlagene Roll-Layout zeigt feste Inhalte kontinuierlich; breite Reader-Unterstützung nicht voraussetzen. [1–3]

## 2. Ganzseite skalieren ist nicht Schriftgröße ändern

Nehmen wir den fiktiven Satz „Ich las im kleinen Garten bis Sonnenuntergang.“ an. Eine 600px breite Seite mit 20px Schrift wird in 300px Breite proportional ganzseitig angezeigt; die Höhe begrenzt nicht zusätzlich.

Skalierung 300/600=0,5, sichtbare Schrift 20×0,5=10px. Beim Fließlayout kann ein unterstützender Reader 20px erhalten, während Zeilenumbrüche sich ändern. Diese geprüfte Geometrie ist keine Messung eines E-Book-Readers. Geräte und Zoommodi beeinflussen das Ergebnis.

## 3. Zwei Minuten Leseprobe vor dem Kauf

Die Leseprobe des konkreten Buchs im später genutzten Gerät und App öffnen.

1. Schriftgröße im selben Absatz zwei Stufen ändern. Wird Text umbrochen oder nur die ganze Seite gezoomt?
2. Bildschirm drehen oder Fenster verengen. Auf abgeschnittenen Text und horizontales Verschieben achten.
3. Im Inhaltsverzeichnis zwischen zwei Kapiteln wechseln und bei Bedarf Suche, Vorlesen oder Screenreader ausprobieren. Lesereihenfolge und Beschreibungen von Tabellen, Bildern und Sprechblasen bei Bedarf prüfen.
4. Bei Comics und Bilderbüchern prüfen, ob Beziehungen von Panels, Text und Bildern erhalten bleiben und Zoom das gewünschte Lesen ermöglicht.

EPUB Accessibility 1.1 definiert Barrierefreiheits- und Auffindbarkeitsanforderungen separat. Die W3C-Notiz zu festen Layouts erläutert Schwierigkeiten bei Lesereihenfolge, Textalternativen und visueller Anpassung. [4][5] Dateiendung und Layout garantieren weder Barrierefreiheit noch Suche oder Vorlesen. Eine Leseprobe überprüft auch nicht die Barrierefreiheit des ganzen Buches. Fehlt die Bestätigung einer notwendigen Funktion, Kauf bis zur Klärung verschieben.
