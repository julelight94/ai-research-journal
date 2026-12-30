---
layout: localized-post
lang: de
translation_of: /columns/2026/12/30/long-horizon-is-not-a-clock/
permalink: /de/columns/2026/12/30/long-horizon-is-not-a-clock/
title: "Wie viele Stunden umfasst eine Langzeitaufgabe für KI-Agenten? Drei wichtigere Unterscheidungen"
description: "Eine Analyse von 1.295 Fachartikeln zeigt ein Messproblem: Aufgabenlänge, Ausführungsaufwand und Zuverlässigkeit sind nicht dasselbe."
date: 2026-12-30 18:00:00 +0900
category: "Forschungsanalyse"
section: ai
sources:
  - title: "Zihan Chen, Di Mu — How Long Is Long-Horizon?"
    url: "https://arxiv.org/abs/2612.43913"
    note: "Preprint vom 27. Dezember 2026; noch nicht begutachtet."
  - title: "METR — Task-Completion Time Horizons of Frontier AI Models"
    url: "https://metr.org/time-horizons/"
    note: "Aktualisiert am 8. September 2026; Zeithorizont und Methodik."
  - title: "METR — Expenditure Horizon (LinkedIn)"
    url: "https://www.linkedin.com/posts/metr-evals_introducing-expenditure-horizon-a-proposed-activity-7485426877654847488-MM0p"
    note: "Öffentliche weiterführende Diskussion; die redaktionellen Fragen sind kein echtes Gespräch."
---
Teams, die KI für Arbeitsabläufe einsetzen möchten, fragen häufig, wie viele Stunden ein Agent selbstständig arbeiten kann. Neuere Forschung legt nahe, dass schon die Maßeinheit dieser Frage überdacht werden muss. Zihan Chen und Di Mu untersuchten in ihrem Preprint vom 27. Dezember 1.295 Evaluationsstudien. Bei 369 Arbeiten, die lange Zeithorizonte und mehrstufige Aufgaben betrachteten und deren typische Schrittzahl bestimmbar war, lag der Median bei 30 Schritten. Die mittleren 90 % reichten von 4,5 bis 701 Schritten. Nur 6 % nannten einen numerischen Schwellenwert für lange Aufgaben. Derselbe Begriff steht also für sehr unterschiedliche Schwierigkeitsgrade. [1]

## Drei Dinge unterscheiden

**Erforderliche Aufgabenlänge.** Legen Sie fest, welche Schritte zur tatsächlichen Lieferung des Ergebnisses notwendig sind, etwa Datenaufbereitung, Verarbeitung und Prüfung.

**Ausführungsaufwand.** Erfassen Sie Aufrufe, Wiederholungsversuche, Dauer und Kosten. Verschiedene Agenten können dasselbe Ergebnis auf unterschiedlichen Wegen erreichen; die Anzahl der Aufrufe ist an sich keine Leistung.

**Zuverlässigkeit des Abschlusses.** Definieren Sie zuerst, mit welchen Tests Erfolg festgestellt wird. Der Zeithorizont von METR schätzt die Erfolgswahrscheinlichkeit einer KI bezogen auf die Zeit, die menschliche Fachleute benötigen. Der 50-%-Punkt bedeutet nicht, dass die KI so lange durchgehend arbeitet, sondern dass ihr ungefähr die Hälfte der Evaluationsaufgaben dieses Schwierigkeitsgrades gelingen dürfte. METR weist darauf hin, dass es sich vorwiegend um in sich geschlossene und leicht überprüfbare Softwareaufgaben handelt. [2]

## Fragen und Einwände

*Dieses Frage-Antwort-Format wurde von der Redaktion aus öffentlichen Quellen zusammengestellt; es ist kein echtes Gespräch.*

**Frage: Wenn sich die Leistung bei Langzeitaufgaben verbessert, können Unternehmen ganze Arbeitsabläufe delegieren?**

Nicht unbedingt. Zunehmende Komplexität und die Schwierigkeit der Erfolgsbewertung sind unterschiedliche Probleme. Von 32 Arbeiten, die in der Preprint-Analyse Gesamterfolgsraten nach Aufgabenlänge auswiesen, fanden 29 beim stärksten Vergleichsmodell schlechtere Ergebnisse für lange als für kurze Aufgaben. [1]

**Frage: Wie können Teams Agenten besser nutzen?**

Betrachten wir fünf Schritte: Kundenanfrage einordnen, Richtlinie finden, Antwort entwerfen, Belege prüfen und Versand freigeben. Legen Sie für jeden Schritt eine einfache Prüfvorschrift fest und erfassen Sie erwarteten und beobachteten Erfolg getrennt. Unter der Annahme unabhängiger Schritte führt selbst eine Erfolgsrate von 95 % je Schritt nur zu rund 77,4 % Erfolg über alle fünf Schritte. Das ist eine illustrative Rechnung und kein Messwert aus der Studie. Abhängige Fehler oder Wiederholungsversuche verändern das Ergebnis. Entwürfe lassen sich automatisieren, während schwer rückgängig zu machende Handlungen wie der Versand eine gesonderte Freigabe behalten.

## Das nächste Experiment

Wählen Sie zehn Arbeitsabläufe für die Einführung aus. Erfassen Sie Erfolgsbedingungen, menschliche Bearbeitungszeit, gesamte Agentenkosten, Zahl der Korrekturen und tatsächliche Freigaben in einer Tabelle. Vergleichen Sie in der folgenden Woche, ob sich die Erfolgsrate überprüfbarer Ergebnisse und die Nettokosten verbessert haben, statt nur darauf zu achten, wie lange ein Agent lief.

Der Dezember-Preprint misst nicht alle Agenten und ist noch nicht begutachtet. Angesichts dieser Grenzen ist es heute sinnvoller, die Erfolgskriterien zu verbessern, als lediglich auf ein größeres Modell zu warten.
