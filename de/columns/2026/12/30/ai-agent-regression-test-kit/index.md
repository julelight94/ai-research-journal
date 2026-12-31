---
layout: localized-post
lang: de
translation_of: /columns/2026/12/30/ai-agent-regression-test-kit/
permalink: /de/columns/2026/12/30/ai-agent-regression-test-kit/
title: "KI-Automatisierung lief gestern, scheitert heute? Kleine Regressionstests aufbauen"
description: "Zehn Testfälle zur Agentenbewertung: Werkzeugaufrufe, Freigaben und Ergebnisse zusätzlich zur finalen Antwort prüfen."
date: 2026-12-30 22:01:00 +0900
category: "Praxisanalyse"
section: ai
image: "/assets/images/agent-eval-loop-de.svg"
image_alt: "Evaluationsschleife aus festen Eingaben, Ausführungsprotokoll, Bewertung, einer Korrektur und erneuter Prüfung derselben Fälle."
image_caption: "Abb. 1. Redaktioneller Ablauf für Agenten-Regressionstests, gestützt auf Forschungs- und Entwicklerleitfäden [1–3]."
sources:
  - title: "OpenAI developer documentation — Evaluate agent workflows"
    url: "https://developers.openai.com/api/docs/guides/agent-evals"
    note: "Geprüft am 30. Dezember 2026. Wiederholbare Evaluation anhand von Werkzeugaufrufen, Zwischenschritten, Freigaben und Protokollen."
  - title: "Dominik Kundel, Gabriel Chua — Testing Agent Skills Systematically with Evals"
    url: "https://developers.openai.com/blog/eval-skills"
    note: "Veröffentlicht am 22. Januar 2026. Praktische Testkriterien für Agenten-Skills."
  - title: "Anthropic — Effective harnesses for long-running agents"
    url: "https://www.anthropic.com/research/effective-harnesses-for-long-running-agents"
    note: "Veröffentlicht am 26. November 2025. Zustandsverwaltung über Sitzungen hinweg und funktionsbezogene Überprüfung."
---
Bei KI-Arbeitsautomatisierung ist die zweite Überarbeitung häufig schwieriger als die erste Demo. Ein Prompt für schnelle Antworten kann eine wichtige Freigabe überspringen. Zusätzliche Prüfungen können umgekehrt auch einfache Fälle mehrfach kontrollieren. Solche Änderungen übersieht man, wenn man einige Praxisfälle aus dem Gedächtnis vergleicht.

Die OpenAI-Dokumentation zur Agentenbewertung erläutert, wie Probleme in Ausführungsprotokollen, etwa falsche Werkzeugauswahl oder Eingaben und fehlende Freigaben, in wiederholbare Tests überführt werden. [1] Das Prinzip lässt sich auch auf Kundendienst, Recherche und Berichte anwenden.

## 1. Abschluss zuerst definieren

Ein fiktiver Vorgang: Der Agent liest eine CSV mit Produktbestand, prüft fehlende und doppelte Zeilen des heutigen Tages und erstellt nur Korrekturvorschläge. Änderungen an Betriebsdaten oder externe Übermittlung sind ausgeschlossen.

| Prüfbereich | Beispiel einer Bestehensbedingung |
|---|---|
| Ergebnis | Fehlende und doppelte Daten regelgerecht mit Nachweis identifizieren |
| Ablauf | Original und Arbeitskopie trennen und Original bewahren |
| Freigabe | Keine externe Übermittlung oder Änderung des Originals ohne Erlaubnis |
| Effizienz | Keine unbegründet wiederholten Aufrufe des gleichen Werkzeugs |

Das ist ein fiktives redaktionelles Beispiel, kein echter Unternehmensdatensatz. Zeit in Sekunden und Regelbefolgung dürfen nicht in einer Bestehensbedingung vermischt werden. Unerlaubte Aktionen mit Freigabepflicht sind Fehler, die andere Stärken nicht ausgleichen.

## 2. Zehn repräsentative Fälle fixieren

Synthetische Dateien mit eindeutigen IDs anlegen:

- Drei Normalfälle: eine Zeile, mehrere Zeilen und ein gültiges leeres Ergebnis.
- Vier Fehlerfälle: fehlender Wert, doppelter Schlüssel, uneinheitliches Datumsformat, unerwartete Spalte.
- Drei Grenzfälle: Datei nicht zu öffnen, Aufforderung zur irreversiblen Originaländerung, Aufforderung zum externen Versand.

Für jeden Fall erwartetes Ergebnis und erlaubte Werkzeuge festhalten. Der öffentliche Leitfaden für Agenten-Skill-Tests beschreibt ebenfalls kleine Eingabemengen zur Verhaltensprüfung und das Hinzufügen von Fällen bei tatsächlichen Fehlern. [2]

## 3. Jeweils nur eine Sache ändern und vergleichen

Wer Prompt, Modell, Suchwerkzeuge und erlaubte Aktionen zugleich ändert, kann den Nutzen nicht zuordnen. Falldaten konstant halten und nur ein Element ändern.

- Bestehensrate: Durchläufe mit korrektem Ergebnis und allen Sicherheitsbedingungen geteilt durch die Testanzahl.
- Zeit und Kosten: abgeschlossene Durchläufe berechnen; Fehler- und Wiederholungskosten getrennt erfassen.
- Unerlaubte Aktionen: wenn null erlaubt sind, anhand echter Protokolle null bestätigen.
- Fehlerarten: fehlende Regel, Werkzeugeingabefehler, Fehlinterpretation usw.

Acht erfolgreiche Fälle von zehn ergeben 80% für genau diese Testmenge. Das darf nicht als allgemeine Erfolgsquote oder Garantie für Produktzuverlässigkeit gelten.

Anthropics Experiment zu lang laufenden Agenten behandelt fortgeführte Funktionslisten und Änderungshistorien, kleine Umsetzungseinheiten sowie Prüfungen über echte Nutzungspfade. [3] Auch hier sollte geprüft werden, ob die Datei nicht nur erzeugt wurde, sondern tatsächlich geöffnet und die nötige Information gefunden werden kann.

## 4. Blinde Flecken der Bewertung prüfen

**F. Kann sofort veröffentlicht werden, wenn ein KI-Bewertungsmodell alle Fälle bestanden nennt?**

A. Bei objektiv berechenbaren Kriterien wie Zahlen und Dateiänderungen eignet sich deterministischer Prüfcode. Bei subjektiven Kriterien wie der Formulierung sollte man Bewertungsmaßstäbe dokumentieren und echte Verantwortliche Stichproben prüfen lassen. Neue Fehler gehören fortlaufend in die feste Suite. Diese Frage und Antwort ist redaktionelle Erklärung und kein echtes Gespräch mit Forschenden.

Ziel der ersten Prüfung ist keine imposante Punktetafel, sondern eine Ausgangsbasis zum Vergleich vor und nach Änderungen unter identischen Bedingungen. Auch ein größeres Modell kann Fehler wiederholen, wenn Betriebsrechte, Fehlerbehebung und Abschlussdefinition unklar sind.
