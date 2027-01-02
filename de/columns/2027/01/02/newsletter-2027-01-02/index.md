---
title: "AI Research Journal Newsletter #4: Wie aussagekräftig ist ein Handlungsscore?"
description: "Vier KI-Arbeiten aus der Liste vom 1. Januar: dauerhafte Agenten, Warten, Paarvergleiche und Generalisierungsüberraschung."
date: 2027-01-02 09:35:00 +0900
permalink: "/de/columns/2027/01/02/newsletter-2027-01-02/"
category: "Forschungsnewsletter"
section: newsletter
tags: ["Newsletter", "AI Research", "Agents", "Evaluation"]
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/newsletter-2027-01-02/"
image: "/assets/images/newsletter-2027-01-02-de.svg"
image_alt: "Vollständige Lösung, Wartewirkung, Paarabweichung und Fehler bei neuen Aufgaben."
image_caption: "Eigene Konzeptgrafik · Metriken unterschiedlicher Arbeiten nicht addieren."
sources:
  - title: "Zheng Jiang et al. — PersonalOSWorld"
    url: "https://arxiv.org/abs/2612.51073"
    note: "v1 12/31 18:23:48 UTC, 102 Aufgaben, Tabelle 3"
  - title: "Qiang Ma et al. — To Wait or Not to Wait"
    url: "https://arxiv.org/abs/2612.50894"
    note: "v1 12/31 16:57:48 UTC, kontrafaktisches Warten"
  - title: "Hongwei Zhang et al. — Before Declaring a Winner in LLM Evaluation"
    url: "https://arxiv.org/abs/2612.50984"
    note: "v1 12/31 17:42:53 UTC, endliche Population"
  - title: "Lexin Zhou et al. — Fighting Goodhart's Law: Measuring Generalization Surprise in AI"
    url: "https://arxiv.org/abs/2612.51058"
    note: "v1 12/31 18:16:51 UTC, Überraschungsmodell"
  - title: "arXiv — Computation and Language recent submissions"
    url: "https://arxiv.org/list/cs.CL/recent"
    note: "Liste vom 1. Januar, veränderlich"
  - title: "arXiv — Artificial Intelligence recent submissions"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "Liste vom 1. Januar, veränderlich"
  - title: "arXiv — Availability of submissions"
    url: "https://info.arxiv.org/help/availability.html"
    note: "Ankündigungstermine und Feiertage"
---
**AI Research Journal · 2. Januar 2027, 09:35 KST.** Aus der arXiv-Liste vom 1. Januar, geprüft für die vorherigen 24 Stunden, wurden vier Arbeiten ausgewählt. Ihre v1-Einreichungen stammen vom 31. Dezember UTC; die übliche Donnerstagsankündigung um 20 Uhr US-Ostzeit entspricht Freitag 10 Uhr KST. Feiertage und Terminänderungen sind möglich: Einreichungszeit und Listendatum unterscheiden. [5–7] Wir haben die Experimente nicht unabhängig reproduziert.

## 1. Dauerhafte Agenten: Teilerfolg ist keine vollständige Lösung

PersonalOSWorld von Zheng Jiang und Kollegen bewertet Agenten an realen GUIs in 46 synthetischen, dauerhaften persönlichen Umgebungen. Über 12 Apps und 102 Aufgaben mit 4–8 Sitzungen werden inklusive verspäteter Nutzerantworten und Autorisierungsregeln abgedeckt. In Tabelle 3 erreicht das höchstbewertete von acht Modellen, im Paper GPT-6.3 Astra genannt, eine Teilaufgaben-Erfolgsquote nach Sicherheitsvetos von 64,7% und eine vollständige Erfolgsquote von 24,5%. Letztere verlangt alle Teilbedingungen ohne Sicherheitsveto. Keine Erfolgsquote realer Nutzerarbeit. [1]

**Redaktioneller Vorschlag:** Fortschritt, verifizierte Ergebnisse, aktueller Autorisierungsstatus und offene Arbeit getrennt zeigen. Ein hoher Teilscore ist kein Abschluss.

## 2. Warten: Wann ändert eine Nutzerantwort die aktuelle Entscheidung?

Qiang Ma und Kollegen verglichen das sofortige Warten auf eine Antwort mit einer frühen Entscheidung und späterer Antwortverarbeitung. Bei 17.743 Testspielen von GuessWhat?! wurden unter der Annahme unveränderlicher Antworten durch exakte rückblickende kontrafaktische Prüfung 51,4% der Wartevorgänge von Qwen3-4B und 41,9% bei GRU ohne Entscheidungsänderung entfernt. Andere Dialogexperimente zeigten Rangwechsel zwischen Alles-oder-nichts-Wertung und Teilpunkten. Das erlaubt kein Überspringen tatsächlicher Zustimmung. [2]

**Redaktioneller Vorschlag:** Umkehrbare Vorbereitung selbstständig vorantreiben, bei zustimmungs- oder antwortpflichtigen Handlungen warten. Wartezeit, Fehlentscheidungen und Reparaturkosten getrennt erfassen.

## 3. Zwei Scores: Welche gemeinsamen Aufgaben verfehlt jedes Modell?

Hongwei Zhang und Kollegen vergleichen feste binäre Ergebnisse eines vorab bestimmten Paars durch gleichmäßige Stichproben ohne Zurücklegen aus einem endlichen Benchmark. Bei 74 nicht gleichauf liegenden SWE-bench-Verified-Paaren ergab sich für bloße Erfolgszahlen eine Untergrenze von 287 Aufgaben, um die mittlere Teststärke des Paartests Mono mit 160 Aufgaben zu erreichen. Dass 287 ausreichen, wurde nicht bewiesen. Beliebige neue Aufgaben, gewichtete Scores und stochastische Wiederholungen sind nicht direkt abgedeckt. [3]

**Redaktioneller Vorschlag:** Pro gemeinsamer Aufgabe Erfolg und Misserfolg paarweise speichern. Neben Mittelwerten zählen, wie oft nur eines oder keines der Modelle erfolgreich war.

## 4. Generalisierung: Ein hoher Score kann überraschende Fehler verdecken

Lexin Zhou und Kollegen erstellten GeneralBench für fünf Modellfamilien: 81 Benchmarks, 533 Aufgabenbezeichnungen und 19.307 Items. Ihre Metrik modelliert, wie sehr Leistungen bei neuen Aufgaben von Erwartungen aus früheren Bewertungen abweichen. Auf ihrer weitgehend synthetischen Sammlung ausgewählter Fehlerfälle SurpriseBench erreichten die untersuchten Modelle höchstens 22%. Das ist ein spezieller Datensatz schwieriger Fehler, keine allgemeine KI-Genauigkeit oder direkte Messung menschlicher Überraschung. [4]

**Redaktioneller Vorschlag:** Auch bei hohen Mittelwerten erwartete und tatsächliche Ergebnisse sowie Fehlerkategorien neuer Aufgaben erfassen und mit unabhängig zurückgehaltenen Beispielen nachprüfen.

## Heutiger Minicheck: gleiche 80% gegen 70%, andere Information

Bei zehn fiktiven Aufgaben löst A acht, B sieben. Zwei mögliche Ergebnistabellen:

| Fiktiver Fall | Beide Erfolg | Nur A | Nur B | Beide Fehler |
|---|---:|---:|---:|---:|
| 1 | 7 | 1 | 0 | 2 |
| 2 | 5 | 3 | 2 | 0 |

Die Summen sind gleich, doch die Zahl der Abweichungen beträgt eins bzw. fünf. Per Code geprüft. Keine Reproduktion des Teststärkeexperiments und kein statistischer Siegertest.

Die praktischen Fragen lauten: Was ist abgeschlossen, worauf warten wir, wo unterscheiden sich Ergebnisse und welche Erwartungen scheitern in neuen Bedingungen? Entscheidungsevidenz statt nur eines Scores festhalten.

[Deutsche Ausgabe]({{ '/de/' | relative_url }}) · [Öffentlicher koreanischer Atom-Feed]({{ '/newsletter-feed.xml' | relative_url }}).
