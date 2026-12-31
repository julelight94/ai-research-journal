---
title: "KI-Spielrankings können sich bei anderen Gegnern umkehren: Bewertung mit gemeinsamer Referenz"
description: "Base-H aus AI-Esport Bench erklärt den Vergleich unterschiedlicher Gegnergruppen; eine fiktive Siegmatrix zeigt die Rangumkehr."
date: 2027-01-01 03:41:00 +0900
permalink: "/de/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
category: "Forschungsanalyse"
section: "ai"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
image: "/assets/images/ai-game-benchmark-matched-opponents-de.svg"
image_alt: "Fiktiv: Unterschiedliche Gegner A 90 %, B 60 %. Gleiche Anzahl leichter und starker Gegner A 60 %, B 80 %. Rangfolge kehrt sich um."
image_caption: "Eigene fiktive Siegquotengrafik, keine Platzierungspunkte oder realen Messwerte der Studie."
sources:
  - title: "Chuyu Ma et al. — Return to the Rules: Black-Box LLMs Synthesizing Self-Evolving White-Box Decision Strategies on AI-Esport Bench"
    url: "https://arxiv.org/abs/2612.49047"
    note: "arXiv:2612.49047 v1, eingereicht 30.12.2026 18:29 UTC; Preprint."
  - title: "Ma et al. — Full text, §5.1, §6.1, §7 and Appendices D, F"
    url: "https://arxiv.org/html/2612.49047v1"
    note: "Base-H, Strategiedefekte und Bewertungsgrenzen; geprüft 01.01.2027."
---
Ist die punktstärkere Spiel-KI immer die bessere Strategie? Bei verschiedenen Gegnergruppen ändert sich die Bedeutung der Rangfolge. Der Preprint AI-Esport Bench von Chuyu Ma et al., eingereicht am 30. Dezember 2026 um 18:29 UTC, zeigt dies durch eine gemeinsame Gegnerbewertung. [1]

## 1. Base-H macht Bedingungen vergleichbarer

Die LLM-Coding-Agenten schreiben, üben und überarbeiten Regelcode während der Entwicklung; in der Endauswertung spielt die eingefrorene Strategie ohne LLM-Aufrufe. Base-H verglich 16 eingefrorene Strategien aus zwei Hearthstone-Battlegrounds-Kohorten mit denselben sieben heuristischen Bot-Plätzen, acht Helden und 64 ungenutzten Seeds, also 512 Spiele pro Strategie. [2, §6.1, Anhang F]

Gegenüber den ursprünglichen Kohortenrängen blieben 55 von 56 Paarreihenfolgen innerhalb der Kohorten bestehen, während 12 von 64 kohortenübergreifenden Paaren ihre Reihenfolge umkehrten. Bei elf dieser Umkehrungen schloss das berichtete Konfidenzintervall der Differenz null aus. Es waren Platzierungspunkte von 1–8, keine allgemeinen Siegquoten oder absoluten Fähigkeiten. [2] Ein Referenzbot-Typ war in der Entwicklung verfügbar, pro Teilnehmer gab es einen Entwicklungsdurchlauf, und es gab keinen unabhängigen Abschlusstest eingefrorener Strategien gegen Deep Reinforcement Learning (DRL). Die zitierte Fassung ist ein Preprint, keine Grundlage universeller Ränge.

## 2. Allein die Gegnerwahl kann den Vergleich umkehren

Eigenes fiktives Zahlenbeispiel, keine Studienreplikation oder realer Spieltest. Angenommen, A und B treffen auf leichte und starke Gegner mit jeweils denselben Seeds 0–9. Schwellenwerte im Code erzeugen zehn fiktive Ergebnisse.

| Strategie | Siege gegen leicht | Siege gegen stark | Gleich gewichtet |
|---|---:|---:|---:|
| A | 9/10 | 3/10 | 12/20 = 60% |
| B | 10/10 | 6/10 | 16/20 = 80% |

Berichtet A nur leichte, B nur starke Gegner, führt A mit 90 zu 60 %. Bei zehn Spielen gegen jeden Gegnertyp führt B mit 80 zu 60 %. Auch je Bedingung liegt B vorn. Allein die Gegnerverteilung kann die Vergleichsrichtung umkehren.

```python
wins = {"A": {"easy": 9, "strong": 3},
        "B": {"easy": 10, "strong": 6}}

def rate(policy, opponents):
    trials = [int(seed < wins[policy][opponent])
              for opponent in opponents for seed in range(10)]
    return 100 * sum(trials) / len(trials)

raw = (rate("A", ["easy"]), rate("B", ["strong"]))
matched = (rate("A", ["easy", "strong"]),
           rate("B", ["easy", "strong"]))
assert raw == (90, 60)
assert matched == (60, 80)
assert raw[0] > raw[1] and matched[0] < matched[1]
assert all(rate("B", [o]) > rate("A", [o])
           for o in ["easy", "strong"])
print(raw, matched)
```

Alle vier Assertions bestanden in Python. Zehn fiktive Fälle belegen keine Spielleistung oder statistische Sicherheit; die deterministische Rechnung illustriert Gegnergewichte. Auch ein gemeinsamer Pool garantiert keine Ränge für alle Spielstile.

## 3. In Spielbewertungsberichte aufnehmen

- Versionen von Strategien und Referenzgegnern, Karten, Helden und Startbedingungen dokumentieren. Ungenutzte Testseeds verwenden, mit gleichen Gegnern und Seeds kreuzweise testen.
- Ursprüngliche Kohortenränge und gemeinsame Referenzwerte getrennt zeigen. Bei Gewichtung nach realer Nutzerschaft die Grundlage angeben. Unsicherheit und Stichprobenzahlen mit Rangdifferenzen berichten.
- Nicht nur Abschluss und Fehler, auch bedeutsame Spielaktionen prüfen. Die Studie berichtet eine Strategie, die Einheiten kaufte, aber deren Platzierung ausließ; 80.640 Spiele in zwei Kohorten endeten ohne Exceptions auf leerem Feld. [2, §5.1, Anhang D] Kernaktionszahlen und Gelegenheiten für erlaubte Aktionen separat prüfen.
- Ein gemeinsamer Pool ist eine Testbedingung. Feste Gegner anderer Stärke und Stile sowie menschliche Playtests ergänzen.

Code und Grafik sind Zahlenbeispiele, sie führen keinen echten Spielbot aus und stellen keinen bereit. Vor Punktvergleichen klären, wer gegen wen unter welchen Bedingungen gespielt hat.
