---
layout: localized-post
lang: de
translation_of: /columns/2026/12/31/agent-tool-routing-error-cost/
title: "Viele KI-Agenten-Werkzeuge? Erst suchen: Routing- und Fehlerkosten"
description: "Eine Produktionsstudie mit 1.289 Agenten erklärt die gestufte Auswahl und eine praktische Break-even-Rechnung."
date: 2026-12-31 11:42:00 +0900
permalink: /de/columns/2026/12/31/agent-tool-routing-error-cost/
category: "Forschungsanalyse"
section: ai
image: "/assets/images/agent-tool-routing-error-cost-de.svg"
image_alt: "Beispielablauf von Anfrage über Suche, Neusortierung und LLM-Auswahl zur separaten Berechtigungsprüfung."
image_caption: "Redaktioneller Entwurf: drei Auswahlstufen der Studie plus vorgeschlagene operative Berechtigungsprüfung."
sources:
  - title: "Zhang, Nguyen, Bhargava — How Many Agents Can an LLM Route Over?"
    url: "https://arxiv.org/abs/2612.45484"
    note: "Yue Zhang, Nhan Nguyen, Radhika Bhargava. Eingereicht am 28. Dezember 2026 UTC, gelistet am 30. Dezember; Preprint von AWS-Autoren."
  - title: "Zhang et al. — Full text, Table 5 and §4"
    url: "https://arxiv.org/html/2612.45484v1"
    note: "Tabelle 5 und Abschnitt 4 zu Kosten und Latenz; Routingmetriken, kein Gesamterfolg von Aufgaben oder Gesamtpreis eines Produkts."
  - title: "arXiv — cs.AI new submissions"
    url: "https://arxiv.org/list/cs.AI/new"
    note: "Die Veröffentlichungsliste vom 30. Dezember bestätigt die Bekanntgabe."
---
Machen mehr angeschlossene Werkzeuge eine KI immer leistungsfähiger? Wichtiger als ihre Anzahl ist die richtige Zuordnung zur Anfrage. Ein am 30. Dezember auf arXiv gelisteter Preprint von Yue Zhang und Kollegen bei AWS untersucht das Problem mit 1.289 internen AWS-Support-Subagenten und 9.759 im öffentlichen AgentSearchBench. Die Einreichung war am 28. Dezember; dieser Beitrag vom 31. Dezember ist eine separate Analyse bereits veröffentlichter Forschung, keine Behauptung einer heutigen Neuveröffentlichung. [1–3]

## Warum die Kandidaten in drei Stufen eingrenzen?

Zunächst werden Werkzeuge mit semantisch relevanten Beschreibungen gesucht, dann die Kandidaten genauer bewertet und neu sortiert; zuletzt wählt das LLM die notwendigen aus. Die Studie kommt ohne zusätzliches Modell-Finetuning aus. [1]

Bei 20 finalen Kandidaten für das LLM zeigt Tabelle 5 für die direkte Suche 73,2% Recall; bei zunächst 150 gefundenen und auf 20 neu sortierten Kandidaten sind es 78,2%, ein Unterschied von 5,0 Prozentpunkten. Recall misst hier das Finden relevanter Agenten, nicht die vollständige Aufgabenerledigung. Die Autoren berichten 6,7 Sekunden mittlere Latenz für die drei Stufen und beschreiben einen konkreten Kostenvergleich, in dem der Haiku-4.5-basierte Ansatz Routing auf Opus-4.8-Niveau für etwa 10% seiner Modellkosten erreicht. Daraus folgt keine Garantie gleicher Kosten oder Geschwindigkeit für andere Werkzeuge, Modelle und Aufgaben. [1,2]

## Niedrigere Auswahlkosten sind nicht automatisch günstigere Fehler

Dies ist ein **nachrechenbares fiktives Beispiel**, kein Messergebnis der Studie. Bei 1.000 Anfragen mit jeweils einem richtigen Werkzeug kostet Methode A mit allen Kandidaten $0,04 pro Anfrage und macht 50 Fehler. Suchmethode B kostet $0,01 mit 100 Fehlern. Für Überprüfung und erneutes Routing eines Fehlers fallen r Dollar an.

| Methode | Auswahlkosten | Fehlerkosten (r=$0,50) | Summe |
|---|---|---|---|
| A | $40 | $25 | $65 |
| B | $10 | $50 | $60 |

Der Break-even beträgt (40−10)÷(100−50) = **$0,60 je Fehler**. Bei $0,80 je Fehler kostet A $80 und B $90, mithin mehr. Das sind keine realen Tarife oder Prognosen für die Studienleistung, sondern eine Rechenillustration, die Fehlernacharbeit zu berücksichtigen. Werkzeugausführung und Kundenschäden sind nicht enthalten. Zwingende Sicherheitsbedingungen sind nicht mit Kostenersparnissen verrechenbar.

## Für die Praxis

Zunächst 20 synthetische Anfragen mit richtigen Werkzeugen erstellen. Ähnlich benannte Werkzeuge, freigabepflichtige Werkzeuge sowie Anfragen ohne passende Lösung einschließen. Getrennt erfassen, ob die Suche den richtigen Kandidaten behielt, die Auswahl korrekt war und Rechte und Eingaben vor Ausführung geprüft wurden.

Eine Inventarübersicht des letzten Monats braucht etwa Lese-, Rechen- und Entwurfswerkzeuge, jedoch keine Änderung von Beständen. Die Wahl eines Änderungswerkzeugs ist ein Fehler, der nicht durch Kostenvorteile ausgeglichen wird. Bei Unsicherheit erneut suchen oder sicher aussetzen.

**F. Sollten immer 20 Kandidaten bleiben?** A. Nein. Werte und Kandidatenzahlen gelten für die untersuchten Daten und Modelle. Vergleichen Sie Alternativen nach Größe und Ähnlichkeit der Werkzeugbeschreibungen sowie den realen Fehlerkosten. Dies ist eine redaktionelle Erläuterung, kein Gespräch mit den Autoren.

Bei getrenntem Routing und Berechtigungsentscheid zählt nicht die Menge an Werkzeugen, sondern die nötigen zu finden und unnötige Ausführung zu verhindern.
