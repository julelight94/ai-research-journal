---
layout: localized-post
lang: de
translation_of: /columns/2026/12/31/excel-csv-identifiers-validation/
title: "Warum Excel 00123 in 123 ändert: CSV-Kennungen bewahren und drei Prüfungen durchführen"
description: "Automatische Konvertierung von führenden Nullen und langen Kennungen verhindern, Importtypen festlegen und Daten prüfen."
date: 2026-12-31 16:35:00 +0900
permalink: /de/columns/2026/12/31/excel-csv-identifiers-validation/
category: "Datenmanagement im Beruf"
section: life
image: "/assets/images/excel-csv-identifiers-validation-de.svg"
image_alt: "Die fiktiven Kennungen 00123 und 123 werden als Zahl gleich, bleiben als Text aber verschieden."
image_caption: "Eigene Grafik mit fiktiven Daten, kein Excel-Screenshot."
sources:
  - title: "Microsoft Excel — Führende Nullen und lange Zahlen"
    url: "https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers"
    note: "Offizielle Hinweise, geprüft am 31.12.2026."
  - title: "Microsoft Learn — Power Query Text/CSV-Konnektor"
    url: "https://learn.microsoft.com/en-us/power-query/connectors/text-csv"
    note: "Offizielle Hinweise, geprüft am 31.12.2026."
  - title: "Microsoft Learn — Datentypen in Power Query"
    url: "https://learn.microsoft.com/en-us/power-query/data-types"
    note: "Offizielle Hinweise, geprüft am 31.12.2026."
---
Beim direkten Öffnen einer CSV-Datei in Excel können führende Nullen von Produktcodes verschwinden. Selbst eine korrekte Gesamtsumme verhindert keine Such- und Aggregationsfehler, wenn verschiedene Codes zusammenfallen. Anders als Mengen und Beträge sind Kennungen wie Produktcodes **Zeichenfolgen**, keine Rechenwerte.

## 1. Ein kleines Beispiel

Die folgenden drei Zeilen sind fiktive CSV-Daten, keine echten Produkte oder Transaktionen.

```csv
item_id,units
00123,20
123,30
```

| Prüfung | Als Text erhalten | In Zahlen konvertiert |
|---|---:|---:|
| Zeilen | 2 | 2 |
| Gesamtmenge | 50 | 50 |
| Verschiedene Kennungen | 2 | 1 |

Unter der Annahme, dass 00123 und 123 unterschiedliche Codes sind, erzeugt die Zahlenkonvertierung eine Kollision. Microsoft erklärt, dass Excel bei automatischen Konvertierungen führende Nullen entfernen und bei Zahlen über 15 Stellen Genauigkeit verlieren kann.[1] Bei der fiktiven 16-stelligen Kennung 1234567890123456 kann die letzte Stelle als Zahl verloren gehen. Zusätzliche Nullen per Zellenformat anzuzeigen ist nicht dasselbe wie die Originaldaten zu erhalten.

## 2. Original sichern und Import konfigurieren

1. Die Original-CSV unverändert aufbewahren und eine neue Excel-Arbeitsmappe öffnen.
2. In unterstützten Windows-Excel-Versionen Daten → Aus Text/CSV wählen. Trennzeichen und Codierung prüfen.
3. Wenn verfügbar, automatische Typerkennung abschalten und zunächst als Text einlesen. In Power Query automatisch erzeugte Zahlenkonvertierungsschritte ab dem Quellschritt entfernen oder ändern. Eine spätere Textkonvertierung kann verlorene Stellen nicht wiederherstellen.[2][3]
4. item_id als Text und units als ganze Zahl festlegen und laden. Die Regeln für weitere Dateien übernehmen.

Menüs unterscheiden sich je nach Version und Betriebssystem. Die passende offizielle Dokumentation beachten. Dies ist ein dokumentationsbasierter Übungsablauf, keine gemessene Excel-Demonstration.

## 3. Trotz korrekter Summe drei Prüfungen durchführen

- Stimmt die Zeilenzahl mit der Quelle überein?
- Beträgt die Mengensumme 50 und gibt es keine Fehler oder fehlenden Werte in der Zahlenspalte?
- Existieren zwei verschiedene Kennungen und sind 00123 und 123 exakt erhalten?

Die erwartete Zahl verschiedener Kennungen im echten Arbeitsablauf anhand der Quelle und Geschäftsregeln bestimmen, vermeintliche Duplikate nicht willkürlich löschen. Bei Fehlern vom Original neu importieren. Automatische Konvertierung kann auch beim erneuten Öffnen exportierter CSV-Dateien auftreten; deshalb erneut prüfen.

Automatische Berichte, die nur Summen prüfen, können Kennungskollisionen übersehen. Ein kleines Datenwörterbuch mit der Bedeutung jeder Spalte und diese drei Prüfungen helfen, Fehler bei wiederkehrender Arbeit zu entdecken.
