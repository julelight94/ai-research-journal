---
date: 2027-01-02 15:35:00 +0900
title: "Excel-Summen nach dem Filtern: SUM und SUBTOTAL mit 9 oder 109"
description: "An vier Zeilen unterscheiden Sie Gesamt-, Filter- und sichtbare Summe für klare Berichte."
permalink: "/de/columns/2027/01/02/spreadsheet-filter-visible-row-subtotal/"
category: "Bürowerkzeuge"
section: "life"
life_topic: "가전·IT"
tags: ["Excel","Google Sheets","SUBTOTAL"]
image: "/assets/images/spreadsheet-filter-visible-row-subtotal-de.svg"
image_alt: "Beispiel: alle 300, Filter 150, sichtbar 120."
image_caption: "Eigene redaktionelle Grafik · fiktive Tabelle, drei Summen"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/spreadsheet-filter-visible-row-subtotal/"
sources:
  - title: "Microsoft Support — SUBTOTAL function"
    url: "https://support.microsoft.com/en-us/excel/functions/subtotal-function"
    note: "Offizielle Funktionshilfe; Codes und Filter/ausgeblendete Zeilen; geprüft 2027-01-02"
  - title: "Google Docs Editors Help — SUBTOTAL function"
    url: "https://support.google.com/docs/answer/3093649?hl=en"
    note: "Offizielle Funktionshilfe; Filter und verschachtelte Teilergebnisse; geprüft 2027-01-02"
---

## Welche Frage beantwortet die Formel?

Wenn nach dem Filtern eines Umsatzblatts auf Team A die Summe unverändert bleibt, prüfen Sie zunächst, ob die Formel die gesamte Liste oder die aktuelle Ansicht erfasst. Die offiziellen Hilfen von Excel und Google Tabellen erklären: SUBTOTAL mit den Summencodes 9 und 109 übergeht stets durch einen automatischen Filter ausgeschlossene Zeilen. Manuell ausgeblendete Zeilen zählt Code 9 dagegen mit, Code 109 nicht. [1][2]

## Vier Zeilen ausprobieren

Beschriften Sie in einem leeren Übungsblatt A1 mit Team und B1 mit Betrag. Tragen Sie die fiktiven Punkte ein, keine echten Unternehmenszahlen.

| Zeile | Team | Betrag |
|---|---|---:|
| 2 | A | 120 |
| 3 | B | 80 |
| 4 | A | 30 |
| 5 | B | 70 |

Verwenden Sie drei Zellen in Spalte D außerhalb der Liste für diese Formeln. Begrenzen Sie den Filterbereich auf A1:B5.

```
=SUM(B2:B5)
=SUBTOTAL(9,B2:B5)
=SUBTOTAL(109,B2:B5)
```

| Zustand | SUM | SUBTOTAL 9 | SUBTOTAL 109 |
|---|---:|---:|---:|
| Nichts ausgeblendet | 300 | 300 | 300 |
| Filter A | 300 | 150 | 150 |
| Filter A + Zeile 4 manuell ausgeblendet | 300 | 150 | 120 |
| Kein Filter + nur Zeile 4 ausgeblendet | 300 | 300 | 270 |

Das Ausblenden löscht Zeile 4 nicht. Ändern Sie den Zustand, vergleichen Sie die Ergebnisse und stellen Sie den Ausgangszustand wieder her. Für den letzten Zustand entfernen Sie den Filter und blenden Zeile 4 bei Bedarf erneut aus. Die erwarteten Werte folgen der Dokumentation und wurden mit einem unabhängigen Rechenmodell geprüft, nicht durch eine tatsächliche Ausführung in Excel oder Google Tabellen gemessen. Je nach Spracheinstellungen heißen die Funktionen SUMME und TEILERGEBNIS und erfordern Semikolons statt Kommas.



## Welche Summe gehört in den Bericht?

Für das Gesamtbudget unabhängig von der Ansicht nutzen Sie SUM. Für den Filter einschließlich manuell ausgeblendeter Zeilen dient 9; für sichtbare Detailzeilen 109. Soll ein Bericht immer Team A umfassen, legen Sie die Bedingung in der Formel oder einer separaten Prüfung fest, statt sich auf den Ansichtsfilter zu verlassen. 109 ist keine Zugriffskontrolle. Ausblenden schützt keine Daten: Prüfen Sie Berechtigungen und sensible Quelldaten vor dem externen Teilen.

## Drei Minuten zur Kontrolle

- Notieren Sie den Umfang der Summe ohne Filter und bei ausgewähltem Team.
- Blenden Sie eine Detailzeile manuell aus, vergleichen Sie 9 und 109 und stellen Sie den Zustand wieder her.
- Achten Sie auf Doppelzählung bei Zwischensummen. SUBTOTAL überspringt verschachtelte SUBTOTAL-Aufrufe, erkennt aber nicht automatisch jede beliebige Summenzelle.

Das Verfahren setzt vertikale Datensätze voraus. In Excel bewirkt eine ausgeblendete Spalte nicht, dass 109 ihren Wert in einem horizontalen Bereich auslässt. [1] Beschriften Sie die Summe mit Gesamt, Filter oder sichtbaren Zeilen.
