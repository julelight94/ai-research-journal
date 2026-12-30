---
layout: localized-post
lang: de
translation_of: /columns/2026/12/30/ai-memory-retrieval-not-understanding/
permalink: /de/columns/2026/12/30/ai-memory-retrieval-not-understanding/
title: "Warum KI trotz gefundener Dateien falsch antwortet: Gedächtnis und Verstehen sind verschieden"
description: "Multimodale Gedächtnisforschung trennt das Auffinden von Belegen und das Lösen von Fragen mit diesen Belegen."
date: 2026-12-30 22:00:00 +0900
category: "Forschungsanalyse"
section: ai
image: "/assets/images/memory-evidence-gap-de.svg"
image_alt: "Beyond Recall meldet durchschnittlich 70,0 Prozent vollständigen Belegzugriff und 40,7 Prozent Antwortgenauigkeit innerhalb der Fälle mit vollständigem Zugriff; getrennt dargestellt."
image_caption: "Redaktionelle Grafik zweier Kennzahlen mit unterschiedlichen Bezugsgrößen. Quelle: Beyond-Recall-Abstract [1]."
sources:
  - title: "Wang et al. — Beyond Recall: A Fine-Grained Multimodal Benchmark for Agent Memory across Images, Videos, and Documents"
    url: "https://arxiv.org/abs/2612.18117"
    note: "arXiv-Veröffentlichung vom 11. Dezember 2026; die Seite nennt Annahme für AAAI-27 Main Track. Ergebnisse auf Benchmark beschränkt."
  - title: "Shi et al. — OmniMemBench: Towards Scalable Evaluation of Long-Term Omni-Modal Agent Memory"
    url: "https://arxiv.org/abs/2611.41580"
    note: "arXiv-Publikation vom 30. November 2026; Belegsuche und Antwortleistung bei langen multimodalen Gesprächen getrennt bewertet."
  - title: "Anthropic — Effective context engineering for AI agents"
    url: "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents"
    note: "Öffentlicher technischer Beitrag des Forschungsteams zum Kontextmanagement, kein Benchmarkvergleich bestimmter Gedächtnissysteme."
---
Angenommen, Sie bitten eine KI, ein letzten Montag hochgeladenes Bild und einen heute übermittelten Bericht zu verknüpfen. Auch wenn der Agent beide Dateien erfolgreich findet, ist eine richtige Antwort nicht garantiert. Zugriff, Auswahl geeigneter Belege und Interpretation sind unterschiedliche Herausforderungen.

Beyond Recall von Wang und Kollegen, veröffentlicht am 11. Dezember, formuliert diesen Unterschied als Evaluationsproblem multimodaler Agentengedächtnisse. Der Datensatz umfasst 1.865 Bilder, 85 mehrseitige PDFs und 314 Videos; Belege sind über Gespräche an verschiedenen Zeitpunkten verteilt. [1]

## Befund: Belege finden heißt nicht richtig verstehen

Der Abstract berichtet für die untersuchten Such- und Gedächtnissysteme durchschnittlich 70,0 % vollständigen Belegzugriff. Unter den Fällen mit Zugriff auf alle Belege lag die durchschnittliche Antwortgenauigkeit nur bei 40,7 %. [1]

Die beiden Kennzahlen haben unterschiedliche Bezugsgrößen und sind keine direkt vergleichbaren Werte. 40,7 % ist die Genauigkeit innerhalb der Fälle, in denen alle Belege gefunden wurden. Die Grafik behauptet keinen allgemeinen Rückgang von 70 %, sondern zeigt, **warum Sucherfolg und Antworterfolg getrennt zu messen sind**.

## Entwurf: Drei Arten von Gedächtnisfehlern

Betrachten Sie eine Aufgabe, bei der frühere Vereinbarungen und der aktuelle Stand aus Gesprächsprotokollen und Screenshots ermittelt werden. Testen Sie mit fiktiven Daten ohne personenbezogene Angaben:

1. **Zugriffsfehler:** Die benötigte Datei fehlt in den Suchergebnissen. Indexumfang, Zugriffsrechte, Datumsfilter und Suchwörter prüfen.
2. **Lesefehler:** Die Datei ist vorhanden, aber das Modell verwechselt Tabellenspalten oder übersieht Markierungen. Originalstelle und Bedeutung separat prüfen.
3. **Verknüpfungsfehler:** Einzeldateien werden verstanden, Informationen verschiedener Daten jedoch falsch verknüpft. Datum, Version und Gültigkeitszeitpunkt festhalten, um neue und verworfene Entscheidungen zu unterscheiden.

Dies ist eine praktische redaktionelle Klassifikation, keine Studie über Fehleranteile.

## Reichen Bildbeschreibungen für die Suche?

OmniMemBench vom 30. November untersuchte Gedächtnis in Langzeitgesprächen mit Bildern, Audio und Video. In mehreren Einstellungen war die Umwandlung von Medien in Beschreibungen besser als Indexierung des Originals, doch Beschreibungen können visuelle Details verlieren. [2]

Für Automatisierung können Bildbeschreibungen bei der Suche helfen; bewahren Sie auch die Fundstelle auf, um Originalausschnitte nachzuprüfen. Strategien zur effizienten Ordnung und erneuten Abfrage des Kontexts sind ebenfalls Thema von Anthropics öffentlichem Fachbeitrag. [3]

## Ein Experiment vor dem Einsatz

Für 20 gleiche Aufgabenbeispiele drei unabhängige Ergebnisse dokumentieren: (1) alle erforderlichen Originale gefunden, (2) relevante Zahlen und Daten richtig gelesen, (3) menschliche Freigabekriterien erfüllt? Auch Dokumente einbeziehen, die mehrfach unter demselben Namen aktualisiert werden.

**Frage: Kann man KI-Gedächtnis bei hinreichend hoher Suchgenauigkeit vertrauen?**

Antwort: Hohe Suchgenauigkeit ist ein wichtiger Ausgangspunkt, nicht der Abschluss. Belege für die Ergebnisbeurteilung und Prüfverfahren helfen, Fehler zu senken. Diese Frage-Antwort ist eine redaktionelle Perspektive, kein tatsächliches Interview mit den Forschenden.

Statt alles in ein Unternehmens- oder persönliches Gedächtnissystem zu laden, prüfen Sie zuerst, ob notwendige Informationen mit richtigen Berechtigungen gefunden und richtig interpretiert werden. Benchmarks gelten für Daten und Einstellungen der jeweiligen Studie; eine Zahl ist keine garantierte Leistung eines Produkts.
