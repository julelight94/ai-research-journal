---
title: "Darf KI weniger nachfragen? Was vor der Antwortprognose zu prüfen ist"
description: "Ein Prüfdesign, das Frageeffizienz und Autorisierung trennt, gestützt auf eine Studie zu menschlichen und simulierten Antworten."
permalink: "/de/columns/2027/01/01/ai-clarifying-questions-approval-first/"
category: "Forschungsanalyse"
section: "ai"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/ai-clarifying-questions-approval-first/"
image: "/assets/images/ai-clarifying-questions-approval-first-de.svg"
image_alt: "100 fiktive Anfragen. 20 erfordern Freigabe; 80 Effizienzkandidaten. Nur Rangfolge: Unterste 25 auslassen, 10 Freigabefragen fehlen. Freigaben zuerst trennen: Unterste 25 auslassen, Alle 20 Freigaben bleiben."
image_caption: "Eigenes fiktives Beispiel, keine Studiendaten"
date: 2027-01-01 08:35:00 +0900
sources:
  - title: "Zihan Chen et al. — Asking or Confirming? How People and Simulated Users Answer AI Agents' Clarifying Questions"
    url: "https://arxiv.org/abs/2612.49042"
    note: "v1 vom 30.12.2026, Working Paper."
  - title: "Zihan Chen et al. — Full paper (PDF), arXiv:2612.49042"
    url: "https://arxiv.org/pdf/2612.49042"
    note: "Tabellen 1–2 und Text; Frage- versus Aufrufmetriken."
---

Wenn Menschen meist die erste Empfehlung wählen, darf KI dann seltener fragen? Die Wahrscheinlichkeit einer anderen Antwort erfasst einen Teil des Fragewerts, bestimmt aber keine Autorisierung. Beide Fragen sollten getrennt bewertet werden.

## 1. Menschen verlassen auch das Menü

Das Working Paper vom 30. Dezember 2026 von Zihan Chen, Di Zhu, Zixuan Li und Lei Nico Zheng analysiert 21.289 Einzelauswahlfragen in den öffentlichen Logs SWE-chat und Agent Arena. Tabelle 1 nennt 11.026 Fragen und 443 Personen bei Entwicklern, 10.263 Fragen und 2.838 Personen bei allgemeinen Nutzern. Teilweise dient das Repository als Ersatz für die Entwickleridentität; nicht alle Personen sind also individuell identifiziert.

| Ergebnis | Entwickler | Allgemeine Nutzer |
|---|---:|---:|
| Zustimmung zur ersten Option | 59 % | 33 % |
| Andere Antwort | 31 % | 46 % |
| Ungeklärt | 10 % | 21 % |

Die Einteilung nutzt Texteingaben ebenso wie Klicks. Ungeklärt umfasst auch Nichtantworten. In einer separaten Stichprobe tippten 17 % der Entwickler und 34 % der allgemeinen Nutzer selbst oder antworteten nicht, statt eine Option anzuklicken; drei Claude-Modelle in der Nutzerrolle taten dies höchstens in 4 %. Die Stichprobe umfasst 1.200 Werkzeugaufrufe, nicht den gesamten Datensatz. Nutzer, Aufgaben und Werkzeuge unterscheiden sich zwischen den Logs; die Ergebnisse belegen weder Kausalität noch universelles Verhalten.

## 2. Andere Antworten sind nicht Autorisierung

Die Offline-Rangbewertung der Studie zeigte: Beim hypothetischen Auslassen der untersten 25 % der Aufrufe blieben 91 % (Entwickler) und 85 % (allgemeine Nutzer) der Aufrufe mit einer abweichenden Antwort erhalten. Das misst Antworten auf **Werkzeugaufrufebene**, nicht Aufgabenerfolg, Berechtigung oder Sicherheit. Auch häufige Wahl der ersten Option erlaubt keine Datenlöschung oder externe Versendung.

Die Absatzreihenfolge eines Entwurfs kann innerhalb des genehmigten Rahmens leicht korrigierbar sein. Bei externer Veröffentlichung oder schwer rückgängig zu machenden Änderungen sind Folgen und Freigaben zuerst zu prüfen. Weniger Fragen sind ein nachrangiges Ziel.

## 3. Test mit 100 fiktiven Anfragen

Von 100 Anfragen sollen 20 nach einer hypothetischen Richtlinie ausdrückliche Freigabe erfordern; 80 seien risikoarme, reversible Arbeiten im erlaubten Rahmen. Platziere absichtlich zehn Freigabefälle unter den 25 niedrigsten Rängen. Das ist ein redaktionelles Gegenbeispiel, kein Studienergebnis. Nur nach Rang würden zehn notwendige Freigabefragen fehlen. Werden die 20 Freigabefälle zuerst geschützt und 25 der übrigen 80 weggelassen, verbleiben in beiden Regeln 75 Fragekandidaten, aber alle 20 Freigabefälle bleiben.

```python
# 100 synthetic requests: 20 approval-required cases
risk = set(range(20))
# Lowest score first: 10 high-stakes + 90 other/later cases
order = list(range(10)) + list(range(20, 100)) + list(range(10, 20))
naive_skip = set(order[:25])
safe_skip = set([i for i in order if i not in risk][:25])
assert len(naive_skip) == len(safe_skip) == 25
assert len(naive_skip & risk) == 10
assert not (safe_skip & risk)
assert len(risk - safe_skip) == 20
print("4 checks passed")
```

Vier Prüfungen liefen mit Python 3. Der Code vergleicht Mengen; er führt keine Handlung aus und garantiert keine Sicherheit. Auch bei geringem Risiko ist nachzufragen, wenn nötige Informationen fehlen oder Berechtigung unklar ist.

## 4. Ergänzende Evaluationsprüfungen

- Eine Regel für die erste Option oder feste Antwortraten als Vergleich nutzen. Bei simulierten Nutzern Freitext, Verweigerung/Schweigen und andere Optionen getrennt bewerten.
- Folgen, Reversibilität und Freigabe zuerst klassifizieren. Ranking von Autorisierung trennen.
- Weniger risikoarme Fragen in einer Testkopie erproben, Genauigkeit, Nacharbeit und Fragenzahl messen.
- Fehlende erforderliche Freigabe, Schweigen als Zustimmung oder ignorierten Freitext als Fehler erfassen. Aufruf- und Fragenmetriken unterscheiden.

Fragen beschaffen Informationen und klären erlaubte Handlungsspielräume. Freigaben und Folgen zuerst prüfen, Antwortprognosen nur innerhalb dieser Grenzen einsetzen. Die Originalstudie wurde am 1. Januar 2027 geprüft.
