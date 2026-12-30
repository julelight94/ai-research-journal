---
layout: localized-post
lang: de
translation_of: /columns/2026/12/30/office-ai-weekly-excel-report/
permalink: /de/columns/2026/12/30/office-ai-weekly-excel-report/
title: "KI-Automatisierung im Büro: Excel-Wochenberichte ohne Kopieren und Einfügen erstellen"
description: "CSV-Dateien in einem Ordner per Power Query zusammenführen, Summen prüfen und einen Wochenbericht mit freigegebenen Zahlen von KI entwerfen lassen."
date: 2026-12-30 23:37:00 +0900
category: "Büroautomatisierung"
section: life
image: "/assets/images/office-ai-weekly-excel-report-de.svg"
image_alt: "Zwei synthetische CSV-Dateien werden in Power Query zusammengeführt; ein Mensch prüft vier Zeilen, 45 Bestellungen und 890.000 KRW, nur freigegebene Summen gelangen in den KI-Entwurf."
image_caption: "Eigene Darstellung auf Basis synthetischer Übungsdaten; keine Firmendaten und kein automatischer Versand."
sources:
  - title: "Microsoft Support — Import data from a folder with multiple files (Power Query)"
    url: "https://support.microsoft.com/ko-kr/excel/import-data-from-a-folder-with-multiple-files-power-query"
    note: "Offizielle Anleitung zum Zusammenführen gleich aufgebauter Dateien, geprüft am 30. Dezember 2026 (Koreanisch)."
  - title: "Microsoft Support — Refresh an external data connection in Excel"
    url: "https://support.microsoft.com/ko-kr/excel/refresh-an-external-data-connection-in-excel"
    note: "Offizielle Anleitung zur Aktualisierung einer Abfrage bei geänderten Quelldaten (Koreanisch)."
  - title: "OpenAI Help Center — Data analysis with ChatGPT"
    url: "https://help.openai.com/ko-kr/articles/8437071-data-analysis-with-chatgpt"
    note: "Dateianalyse und Tabellenfunktionen hängen von Konto und Umgebung ab; geprüft am 30. Dezember 2026 (Koreanisch)."
---
Wer jeden Montag mehrere Dateien öffnet, Zeilen kopiert, Summen bildet und zuletzt einen Bericht schreibt, sollte zwei Automatisierungsaufgaben getrennt betrachten.

**Excel übernimmt wiederholendes Übertragen und Rechnen. KI kann geprüfte Zahlen in gut lesbare Sätze verwandeln.** Wer von Anfang an alles delegiert, kann fehlende Quelldaten und Zahlenfehler schwieriger auseinanderhalten.

Das Beispiel nutzt synthetische Wochenbestellungen, keine Unternehmensdaten. Power-Query-Funktionen und Menüs unterscheiden sich je nach Excel-Version und Betriebssystem. Die folgenden Schritte beschreiben einen üblichen Ablauf mit Power Query in Excel für Windows.

## 1. Dateistrukturen vereinheitlichen

Erstellen Sie einen Übungsordner und speichern Sie folgende Beispiele mit einem Texteditor als CSV-Dateien. Die synthetischen Daten enthalten nur Datum, Team, Bestellanzahl und Betrag.

**week1.csv**

```csv
date,team,orders,amount_krw
2026-12-21,A,12,240000
2026-12-22,B,8,160000
```

**week2.csv**

```csv
date,team,orders,amount_krw
2026-12-28,A,15,300000
2026-12-29,B,10,190000
```

Die Spalten stimmen überein, damit jede Woche dieselbe Verarbeitungsregel gilt. Microsoft beschreibt, wie Power Query gleich strukturierte Dateien aus einem Ordner zusammenführt. [1]

Legen Sie nur die relevanten Datendateien in den Quellordner. Die Ergebnis-Arbeitsmappe gehört außerhalb dieses Ordners. Vermischte Dateien oder alte Berichte können unerwartet oder doppelt eingelesen werden. Einheitliche Dateinamen helfen, die jeweilige Woche zu erkennen.

## 2. Ordner verbinden, statt Zeilen zu kopieren

1. Öffnen Sie eine neue Arbeitsmappe und suchen Sie **Daten → Daten abrufen → Aus Datei → Aus Ordner**.
2. Wählen Sie den Übungsordner und prüfen Sie, ob nur die vorgesehenen Dateien darin liegen.
3. Nutzen Sie die Option zum Kombinieren und Transformieren. Prüfen Sie in der Vorschau Spaltennamen, Datumstyp und die numerischen Felder für Anzahl und Betrag.
4. Schließen und laden Sie die Abfrage in ein Arbeitsblatt. Behalten Sie Dateinamen oder Datumsangaben zur Zuordnung der Woche bei.
5. Legen Sie in der folgenden Woche eine weitere gleich strukturierte CSV-Datei ab und aktualisieren Sie die Abfrage. [1][2]

Der Ablauf basiert auf der offiziellen Dokumentation und ist keine Bildschirmanleitung aus einem tatsächlichen Excel-Test. Bei abweichenden Menüs konsultieren Sie die Anleitung für Ihre Version.

## 3. Sollzahlen prüfen, bevor KI beteiligt wird

Zwei Dateien mit je zwei Zeilen sollten zusammen vier ergeben. Addieren Sie Bestellanzahl und KRW-Beträge und vergleichen Sie:

| Zeitraum | Bestellungen | Betrag (KRW) |
|---|---:|---:|
| Synthetische Woche eins | 20 | 400.000 |
| Synthetische Woche zwei | 25 | 490.000 |
| Summe | 45 | 890.000 |

Woche zwei zählt fünf Bestellungen und 90.000 KRW mehr als Woche eins. Die Veränderungen betragen 25 % beziehungsweise 22,5 %. Dies sind Berechnungen mit synthetischen Daten, keine realen Unternehmensergebnisse.

Prüfen Sie außerdem:

- Zeilenzahl: in diesem Beispiel vier.
- Spaltennamen: alle benötigten Spalten vorhanden.
- Zahlenfelder: als Text gespeicherte Zahlen nicht unbemerkt auslassen.
- Duplikate: dieselbe Datei nicht unter anderem Namen erneut importieren. Definieren Sie tatsächliche Duplikatkriterien, statt ungeprüfte Zeilen einfach zu löschen.

## 4. KI soll geprüfte Zahlen zusammenfassen, nicht erfinden

Die offizielle ChatGPT-Hilfe beschreibt Tabellenanalyse und Tabellen- beziehungsweise Diagrammfunktionen. [3] Unternehmens-Rohdaten müssen dafür aber nicht die Organisation verlassen. Prüfen Sie interne Regeln, vertragliche Anforderungen und Zugriffsrechte; verwenden Sie nur freigegebene Informationen.

Üben Sie mit folgenden synthetischen Summen statt einer echten Datei:

> Dies sind synthetische Übungszahlen. Woche eins: 20 Bestellungen, 400.000 KRW. Woche zwei: 25 Bestellungen, 490.000 KRW. Prüfe Summen und Veränderungen und fasse sie in drei Sätzen für einen Wochenbericht zusammen. Erfinde keine Wachstumsursache; formuliere benötigte Nachweise als gesonderte Frage.

Ein gut kontrollierbarer Entwurf:

- Insgesamt ergeben die zwei synthetischen Wochen 45 Bestellungen und 890.000 KRW.
- Die zweite Woche weist fünf Bestellungen und 90.000 KRW mehr aus.
- Aus den vorliegenden Daten lässt sich die Ursache nicht bestimmen.

Prüfen Sie sämtliche Zahlen im KI-Entwurf und ergänzen Sie ihn gegebenenfalls. Ob eine echte E-Mail oder ein externer Bericht versendet wird, entscheidet eine berechtigte Person separat.

## 5. In der nächsten Woche erneut testen

Wenn eine neue Datei hinzugefügt und die Abfrage aktualisiert wird, vergewissern Sie sich, dass Zeilenzahl und Summen erwartungsgemäß steigen. Bei geänderter Struktur oder fehlender Datei muss die Ursache vor einer Erfolgsmeldung geklärt sein.

Ein umfangreicher Systemumbau ist nicht nötig. Wiederholen Sie den Übungsablauf zwei- bis dreimal und dokumentieren Sie, ob der manuelle Aufwand tatsächlich sinkt. Wenn Daten sensibel sind oder externe KI nicht zulässig ist, bereiten Sie die Zahlen lokal auf und schreiben den Text selbst.

*Unabhängiges redaktionelles Übungsbeispiel, keine tatsächlichen Firmendaten, Ergebnisse, Arbeitserfolge oder gemessenen Zeitersparnisse.*
