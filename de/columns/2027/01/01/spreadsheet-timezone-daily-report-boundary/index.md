---
title: "Warum Tagesberichte in Excel und Google Sheets um einen Tag abweichen"
description: "Originalzeitstempel mit Offset bewahren, in die Berichtszeitzone konvertieren und erst dann nach Datum gruppieren."
permalink: "/de/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
category: "Arbeitsautomatisierung"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
image: "/assets/images/spreadsheet-timezone-daily-report-boundary-de.svg"
image_alt: "UTC-Bericht: 31. Dez. 3 Ereignisse, 1. Jan. 0 Ereignisse. Seoul-Bericht: 31. Dez. 1 Ereignisse, 1. Jan. 2 Ereignisse. Drei fiktive Datensätze · geprüftes Beispiel"
image_caption: "Drei fiktive Datensätze · geprüftes Beispiel"
date: 2027-01-01 19:35:00 +0900
sources:
  - title: "Google — Set a spreadsheet’s location & calculation settings"
    url: "https://support.google.com/docs/answer/58515?hl=en"
    note: "Gebietsschema und Zeitzone gemeinsamer Tabellen."
  - title: "Microsoft — DateTimeZone.FromText"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-fromtext"
    note: "Text mit Offset einlesen."
  - title: "Microsoft — DateTimeZone.SwitchZone"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-switchzone"
    note: "Festoffset-Umrechnung."
  - title: "Python — zoneinfo: IANA time zone support"
    url: "https://docs.python.org/3/library/zoneinfo.html"
    note: "IANA-Regeln und Datenquellen."
---

Weichen Tagesberichte aus denselben Bestell- oder Arbeitsprotokollen ab, zunächst die Zeitzone zur Datumsbildung prüfen, bevor man fehlende Daten vermutet. Mitternacht tritt nicht weltweit gleichzeitig ein.

## Datumsanzeige und Berichtsdatum sind verschieden

Ein ursprünglicher Zeitstempel mit UTC-Offset bezeichnet einen Zeitpunkt. Den Wert bewahren, in die Berichtszeitzone umrechnen und dann das Datum extrahieren. Zeitangaben ohne Offset als UTC anzunehmen oder einfach die ersten zehn Zeichen abzuschneiden kann falsch gruppieren.

Googles Sheets-Hilfe erklärt, dass Gebietsschema und Zeitzoneneinstellungen für die gesamte Tabelle gelten. Nicht annehmen, eine Einstellungsänderung stelle automatisch die Bedeutung oder fehlende Offsets bereits importierter Zeitstempel wieder her. Vor Änderungen gemeinsamer Einstellungen in einer Kopie testen. [1]

## Jahreswechsel als Beispiel

Drei fiktive Datensätze nach UTC und Seoul (UTC+09:00) umrechnen. Jede Zeile hat eine eigene Ereignis-ID.

| ID | Originalzeit | UTC | Seoul |
|---|---|---|---|
| A | 12/31 14:59 +00:00 | 12/31 14:59 | 12/31 23:59 |
| B | 12/31 15:00 +00:00 | 12/31 15:00 | 01/01 00:00 |
| C | 01/01 00:01 +09:00 | 12/31 15:01 | 01/01 00:01 |

Der 31. Dezember liegt in 2026, der 1. Januar in 2027. UTC liefert drei Ereignisse am 31. Dezember; Seoul eines am 31. Dezember, zwei am 1. Januar. Beide ergeben drei. Es fehlen keine Datensätze; das Berichtsdatum ist anders definiert.



## Rechnung prüfen und anwenden

Das Beispiel für Python ab 3.9 konvertiert ISO-Zeitstempel mit Offset und zählt sie nach Datum. IANA-Zeitzonendaten müssen verfügbar sein. [4]

```python
from collections import Counter
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

rows = [
    "2026-12-31T14:59:00+00:00",
    "2026-12-31T15:00:00+00:00",
    "2027-01-01T00:01:00+09:00",
]
def counts(zone):
    result = Counter()
    for raw in rows:
        t = datetime.fromisoformat(raw)
        if t.tzinfo is None:
            raise ValueError("Missing offset")
        result[t.astimezone(zone).date().isoformat()] += 1
    return dict(result)

assert counts(timezone.utc) == {"2026-12-31": 3}
assert counts(ZoneInfo("Asia/Seoul")) == {
    "2026-12-31": 1, "2027-01-01": 2
}
print(counts(timezone.utc), counts(ZoneInfo("Asia/Seoul")) )
```

DateTimeZone.FromText in Power Query liest Text mit Offset als datetimezone; DateTimeZone.SwitchZone passt die Uhrzeit an den angegebenen Offset an. Das ist etwa für Seouls +09:00 nützlich. Ein fester Offset enthält aber keine regionalen Sommerzeitregeln. Für andere Regionen oder historische/künftige Termine die Regeln benannter Zeitzonen und Datenversion prüfen. [2][3][4]

Originaltext, konvertiertes UTC, Berichtszeitzone und lokales Datum in getrennten Spalten halten. Zeilen ohne Offset als Fehler einstufen, nicht raten. Mit Testereignissen unmittelbar vor, genau um und nach Mitternacht Tageszahlen und Gesamtsumme prüfen, bevor automatisiert wird. Fiktive Redaktionsdaten, kein Ergebnis aus realen Arbeitssystemen oder Tabellen.
