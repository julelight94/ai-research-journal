---
title: "Vier übersetzte Suchtreffer: vier unabhängige Belege?"
description: "Dokumenttrefferquote und Abdeckung eindeutiger Belege anhand neuer mehrsprachiger Retrieval-Forschung getrennt messen."
permalink: "/de/columns/2027/01/01/multilingual-rag-unique-evidence-coverage/"
category: "Forschungsanalyse"
section: "ai"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/multilingual-rag-unique-evidence-coverage/"
image: "/assets/images/multilingual-rag-unique-evidence-coverage-de.svg"
image_alt: "Doppelte Belege: A,A,A,A; Trefferquote 100%; Belegabdeckung 33.3%. Vielfältige Belege: A,B,C,X; Trefferquote 75%; Belegabdeckung 100%. Fiktives Beispiel · keine Forschungsdaten"
image_caption: "Fiktives Beispiel · keine Forschungsdaten"
date: 2027-01-01 16:35:00 +0900
sources:
  - title: "Ahsanul Karim Raiyan et al. — When Does Merging by Language Help? Translated Copies in Multilingual Retrieval Evaluation"
    url: "https://arxiv.org/abs/2612.51008"
    note: "Preprint v1, 31.12.2026."
  - title: "Ahsanul Karim Raiyan et al. — Full text, arXiv:2612.51008v1"
    url: "https://arxiv.org/html/2612.51008v1"
    note: "Tabelle 1, Abschnitte 3–6 und Kopienentfernung."
---

Bei mehrsprachigem Retrieval-Augmented Generation (RAG) können die vier obersten Treffer relevant sein, aber nur einen eigenständigen Beleg liefern. Übersetzungen schaffen sprachlichen Zugang. Derselbe Inhalt mehrfach ist jedoch keine unabhängige Prüfung. Eine neue Arbeit motiviert zwei getrennte Kennzahlen.

## Was die Studie über Evaluationsbedingungen fand

Der Preprint von Ahsanul Karim Raiyan und fünf Mitautoren wurde am 31. Dezember 2026 um 17:55 UTC eingereicht und erschien in der arXiv-Liste vom 1. Januar 2027. Er vergleicht sieben Encoder auf sieben Kandidatenmengen. Ranglisten pro Sprache und anschließendes Zusammenführen nach Rang verbesserten nDCG@20 gegenüber Kosinusähnlichkeit bei Belebele (10 Sprachen) und XQuAD-R (11), wo Antwortübersetzungen in jeder Sprache vorliegen. Die Kennzahl berücksichtigt Relevanz und Reihenfolge der ersten 20 Treffer. Gegen die beste auf Entwicklungsdaten ausgewählte Korrektur gewann die Methode in neun von 14 Vergleichen statistisch signifikant. [1][2]

Blieb in beiden übersetzten Mengen jeweils nur eine relevante Kopie, lag die Methode in allen 14 Fällen hinter der besten Korrektur. Unter Kosinus fiel sie jedoch nur in zwei Fällen, anders als die stärkere Vorhersage der Autoren. Auch bei zwei Sammlungen parlamentarischer Reden lag sie hinter Korrekturen. Kopien spielen eine Rolle; gleiche Sprachanteile sind deshalb nicht immer schlecht. Die Studie bewertet Suchränge, nicht die Wahrheit von Antworten oder Sichtbarkeit in Websuchen.

## Ein eigener Modelltest: Belege statt nur Dokumente

Eine fiktive Produktsupportfrage benötigt A (Voraussetzungen), B (Nutzungslimit) und C (Ausnahme). Alle Übersetzungen von A erhalten dieselbe Inhalts-ID. Zwei Suchsysteme liefern hypothetisch je vier Ergebnisse.

| Ergebnis-IDs | Relevante Dokumente | Abdeckung eindeutiger benötigter Belege |
|---|---:|---:|
| A, A, A, A | 4/4 = 100% | 1/3 = 33.3% |
| A, B, C, X | 3/4 = 75% | 3/3 = 100% |

X ist irrelevant. Für die erste Kennzahl relevante Treffer durch vier teilen; für die zweite gefundene unterschiedliche erforderliche IDs durch alle drei nötigen IDs teilen. Das zweite System hat eine geringere Trefferquote, findet aber alle nötigen Belege. Dies ist ein unabhängiges fiktives Redaktionsbeispiel, keine Reproduktion oder RAG-Messung und kein nDCG.



## Praktischer Team-Audit

1. 20 menschlich geprüfte Fragen vorbereiten und erforderliche Beleg-IDs sowie Sprachen markieren. Testmaterial ohne echte personenbezogene Daten verwenden.
2. Vollständig und teilweise übersetzte Sammlungen mit denselben Fragen und derselben Treffertiefe getrennt prüfen. Inhaltlich identischen Übersetzungen dieselbe ID geben, unterschiedliche regionale Regeln oder überarbeitete Ausgaben nicht pauschal zusammenfassen.
3. Dokumenttrefferquote, Abdeckung eigenständiger Belege, sprachliche Zugänglichkeit und tatsächliche Zitatgenauigkeit getrennt melden. Prüfen, ob mehr Belege Ergebnisse in für Nutzer unlesbare Sprachen verschieben.

Es geht nicht darum, Übersetzungen zu entfernen. Nutzer sollen passende Sprachversionen erhalten, während die Evaluation Belege unterscheidet. Den Preprint nicht als endgültigen begutachteten Nachweis behandeln; vor Nutzung im echten Dienst gesondert testen.
