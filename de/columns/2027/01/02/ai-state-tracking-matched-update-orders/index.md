---
date: 2027-01-02 17:35:00 +0900
title: "Zweimal richtig und trotzdem ein Problem beim Zustandsverfolgen: Reihenfolgetest für KI"
description: "Gleiche Endzustände und Antwortmargen vergleichen, um verborgene Reihenfolgeeffekte zu prüfen."
permalink: "/de/columns/2027/01/02/ai-state-tracking-matched-update-orders/"
category: "Forschungsanalyse"
section: "ai"
tags: ["AI","State tracking","Evaluation"]
image: "/assets/images/ai-state-tracking-matched-update-orders-de.svg"
image_alt: "Zwei Update-Reihenfolgen führen zum gleichen Bestand. Fiktive Margen 2,20 und 0,41 ergeben eine kontrollbereinigte Differenz von 1,79."
image_caption: "Eigene redaktionelle Grafik · fiktive Werte statt Modellmessung"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/ai-state-tracking-matched-update-orders/"
sources:
  - title: "Xu et al. — Understanding State Tracking in Multimodal LLMs, arXiv:2612.51117"
    url: "https://arxiv.org/abs/2612.51117"
    note: "arXiv v1; eingereicht 2026-12-31 UTC; ICLR 2027 vermerkt"
  - title: "Xu et al. — Understanding State Tracking in Multimodal LLMs (full paper)"
    url: "https://arxiv.org/html/2612.51117v1"
    note: "Volltext; Abschnitte 3.2 und 4.2; Graphmethode und Ergebnisse"
---

## Genauigkeit kann einen Unterschied verbergen

Kann eine KI bei gleichem Endzustand die richtige Antwort abhängig von der Update-Reihenfolge unterschiedlich stark bevorzugen? Zixiang Xu und Kollegen untersuchten das in Understanding State Tracking in Multimodal LLMs (arXiv v1, 31. Dezember 2026 UTC) anhand von Graphen. Der arXiv-Eintrag bezeichnet die Arbeit als Konferenzbeitrag der ICLR 2027. [1][2]

Die Forschenden fügten dieselben zwei Kanten in umgekehrter Reihenfolge hinzu und hielten Endgraph, Frage, Antwortkandidaten und Eingabemodalität konstant. Die Marge ist die Differenz der Log-Likelihood zwischen richtiger Antwort und stärkster falscher Alternative. Eine passende Kontrollfrage zu einer unveränderten Eigenschaft dient zur Bereinigung allgemeiner Reihenfolgeeffekte.

Bei vollständigen Graphen mit vier Knoten zeigten alle sieben geprüften Modelle Hinweise gegen die Suffizienz des Endzustands. Unter acht Kombinationen aus Modell, Fragetyp und Modalität für Qwen3-VL-8B und Gemma-4-12B erzielten vier in beiden Reihenfolgen perfekte Genauigkeit; in drei dieser vier hing die Marge dennoch von der Reihenfolge ab. [2] Perfekte Genauigkeit belegt also keinen identischen Schlussfolgerungszustand. Das Ergebnis gilt für diese begrenzten Graphversuche und ist keine Aussage über alle Arbeitsaufgaben oder die reale Kalibrierung von Zuverlässigkeit.

## Ein fiktives Lagerbeispiel

Dieses redaktionelle Beispiel ist keine Reproduktion der Studie. Beginnen Sie mit A=2, B=3, C=4. Erhöhen Sie A um 1 und B um 2 in jeweils anderer Reihenfolge. Beides führt zu A=3, B=5, C=4. Fragen Sie nach A mit den festen Kandidaten 3 und 2. Als Kontrolle dient das unveränderte C mit Kandidaten 4 und 3.

| Fiktives Ergebnis | Verlauf 1 | Verlauf 2 |
|---|---:|---:|
| Angenommene Wahrscheinlichkeit für richtig 3 | 0,90 | 0,60 |
| Angenommene Wahrscheinlichkeit für falsch 2 | 0,10 | 0,40 |
| Marge ln(p_richtig/p_falsch) | 2,20 | 0,41 |
| Kontrollmarge (0,8 gegenüber 0,2) | 1,39 | 1,39 |

Beide Antworten sind 3, die kontrollbereinigte Margendifferenz beträgt aber rund (2,197−0,405)−(1,386−1,386)=1,79. Es sind natürliche Logarithmen. Die Wahrscheinlichkeiten sind frei erfunden und keine Modellausgaben; die Redaktion hat Gleichheit des Endzustands und Rechnung unabhängig per Code geprüft. Ohne Log-Likelihoods lassen sich andere Maße wie Antwortfrequenzen verwenden, diese sind aber nicht die Marge aus der Studie.



## Kleine Prüfregel für die Praxis

- Vertauschen Sie ausschließlich kommutierende Updates und prüfen Sie jeden Endzustand unabhängig per Code oder Referenzdaten.
- Halten Sie Wortlaut, Schlussfrage, Kandidaten und Modelleinstellungen konstant; nutzen Sie eine unveränderte Eigenschaft als Kontrolle.
- Notieren Sie Genauigkeit und, falls verfügbar, Margen separat. Eine echte Evaluation braucht viele wiederholte Aufgaben und statistische Unsicherheit; ein einziges Paar reicht nicht zur Modellbewertung.

Bei Operationen wie Rabatt und Rundung, die den Zustand je nach Reihenfolge ändern, oder bei Fragen nach dem Verlauf selbst wäre eine reihenfolgeunabhängige Antwort falsch gefordert. Der Test setzt semantisch gleichen Endzustand und gleiche Frage voraus. Er liest weder direkt interne Modellzustände aus noch autorisiert er reale Ausführungen.
