---
title: "Warum Zahlen allein nicht genügen, wenn KI Tabellenänderungen rückgängig macht"
description: "Selektives Rückgängigmachen: Formel und Festwert können dasselbe anzeigen, nach Rücknahme aber auseinanderlaufen."
permalink: "/de/columns/2027/01/01/ai-spreadsheet-selective-undo-audit/"
category: "Forschungsanalyse"
section: "ai"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/ai-spreadsheet-selective-undo-audit/"
image: "/assets/images/ai-spreadsheet-selective-undo-audit-de.svg"
image_alt: "Fiktive Rücknahme: A1=15, B1=30. Frühere A1-Änderung zurücknehmen: A1=10; Formel bleibt B1=20; Festwert bleibt B1=30. Späterer Festwert B1=40 lässt Ergebnisse übereinstimmen."
image_caption: "Redaktionelles Beispiel, kein Excel-Test und keine Replikation."
date: 2027-01-01 06:35:00 +0900
sources:
  - title: "Tianyi Huang et al. — What Must an Agent Remember to Undo Its Work?"
    url: "https://arxiv.org/abs/2612.48887"
    note: "v1 vom 30.12.2026, AAAI-2027-Workshop."
  - title: "Tianyi Huang et al. — Full text, arXiv:2612.48887v1"
    url: "https://arxiv.org/html/2612.48887v1"
    note: "Volltext, Tabelle 1, Kandidaten, Replay und Grenzen."
---

Wer eine KI mehrfach eine Tabelle bearbeiten lässt, möchte vielleicht nur eine Änderung zurücknehmen. Eine ältere Dateiversion entfernt auch spätere Arbeit; nur eine Zelle zurückzusetzen kann der Absicht späterer Änderungen widersprechen. Welche Informationen braucht selektives Rückgängigmachen?

## 1. Gleiche Zahlen, unterschiedliche Absichten

Eine fiktive Tabelle beginnt mit A1=10 und B1=20 (Festwert). Zuerst wird A1=15 gesetzt, dann soll B1 den Wert 30 anzeigen. Sind nur die Anzeigewerte protokolliert, passen zwei Erklärungen.

- Setzt der zweite Schritt die Formel `=A1*2`, ergibt die Rücknahme auf A1=10 den Wert B1=20.
- Wird ein Festwert 30 eingetragen, bleibt B1 bei der Rücknahme 30.

Beide zeigen zunächst 30, doch die Ergebnisse der Rücknahme unterscheiden sich. Gespeicherte tatsächliche Formeln und Werttypen können diesen Fall unterscheiden. Das ist ein fiktives Beispiel für Absicht, kein Test der Excel-Rückgängig-Funktion.

## 2. Die Studie betrachtet die Übereinstimmung des Endergebnisses

Der Preprint von Tianyi Huang und Kollegen vom 30. Dezember 2026 schlägt vor, Bearbeitungsanfragen, Vorher-/Nachher-Zustände, passende Operationskandidaten und zusätzliche Beispiele zu speichern und nach Rücknahme mögliche Interpretationen der verbleibenden Änderungen erneut auszuführen. Eine Reparatur wird ausgegeben, wenn die Kandidaten dieselbe definierte endgültige Arbeitsmappe erzeugen. Der Eintrag nennt die Annahme beim AAAI-2027-Workshop Neuro-Symbolic AI in Large Foundation Models, nicht eine vollständige Begutachtung im Hauptprogramm.

Tabelle 1 stellt bestätigte ursprüngliche Schreibvorgänge bereit, um Wiederherstellung von Vorwärtsausführung zu trennen. Unter 32 unbenutzten LLM-generierten Verläufen (16 Workflow-Familien) waren 26 eindeutige Ziele, zwei mit verschiedenen Ergebnissen und vier mit undefinierten Pflichtoperationen. Bei gleichen Kandidaten und simulierten Nutzerantworten lieferte die Forderung einer eindeutigen Operation pro Änderung fünf exakte Reparaturen, die Übereinstimmung der endgültigen Arbeitsmappe 19. Alle übrigen Fälle wurden zurückgestellt. Das ist ein kleiner generierter Test, keine Erfolgsquote im Büroalltag. Fehlende plausible Operationen können falsche Übereinstimmung erzeugen.

## 3. Ein kleines reproduzierbares Modell

Wenn eine spätere Änderung B1 ausdrücklich mit Festwert 40 überschreibt und bestehen bleibt, stimmen beide Deutungen am Ende überein. Das eigene redaktionelle Python-Modell unterscheidet Typen (Formel/Festwert) und Werte. Es ist weder der Code der Studie noch Excel. Vier Prüfungen wurden mit Python 3 ausgeführt.

```python
def replay(a, mode, overwrite=False):
    b = ("formula", "=A1*2", a * 2) if mode == "formula" else ("literal", 30)
    if overwrite:
        b = ("literal", 40)
    return (a, b)

assert replay(15, "formula")[1][-1] == replay(15, "literal")[1][-1] == 30
assert replay(10, "formula")[1][-1] == 20
assert replay(10, "literal")[1][-1] == 30
assert replay(10, "formula", True) == replay(10, "literal", True)
print("4 checks passed")
```

Eine spätere Änderung kann einen Zwischenunterschied beseitigen. Eine undefinierte erforderliche Änderung darf jedoch nicht als erfolgreich gelten, nur weil ihr Ergebnis später überschrieben würde. Die Aufzählung der Studie erhält mögliche Ergebnisse und stellt bei mehr als 2.048 Zuständen zurück. Reale Systeme müssen auch externe Eingaben und Berechnungsumgebungen bewahren oder prüfen.

## 4. Kurze Checkliste für kollaborative Tools

- Protokollieren: Originalanfrage, Bearbeitungs-ID und Reihenfolge, Zellen/Bereiche, tatsächliche Vorher-/Nachher-Werte und Formeln, Bezüge, Dateiversion, externe Eingaben und Zeit.
- Wiederholen: auf einer Kopie die gewählte Änderung entfernen und verbleibende zulässige Änderungen erneut ausführen; plausible Deutungen und Fehlerpfade anzeigen.
- Prüfen: nicht nur Anzeigewerte, sondern relevante Formeln, Bezüge, Typen und Zeilenreihenfolge vergleichen. Bei unterschiedlichen Ergebnissen oder fraglicher Abdeckung konkret nachfragen.
- Anwenden: Übereinstimmung ist keine Autorisierung. Berechtigungen, externe Auswirkungen und Freigaben separat prüfen; sensible Protokolldaten minimieren und Zugriff beschränken.

Es geht nicht darum, wahllos Daten zu speichern, sondern Belege zu erhalten, die künftige Rücknahmeergebnisse unterscheiden. Die Originalquellen wurden am 1. Januar 2027 geprüft.
