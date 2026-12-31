---
title: "Die mittlere Siegquote bleibt gleich: Warum wirken Balance-Patches je nach Spielstil anders?"
description: "Costa et al.s Preprint erklärt unterschiedliche Agentenstrategien; ein kleiner Vergleich mit gleichen Seeds trennt Siege von Währungsbilanz."
date: 2027-01-01 00:42:00 +0900
permalink: "/de/columns/2027/01/01/ai-playtest-game-balance-profile-simulation/"
category: "Forschungsanalyse"
section: "ai"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/ai-playtest-game-balance-profile-simulation/"
image: "/assets/images/ai-playtest-game-balance-profile-simulation-de.svg"
image_alt: "Fiktiv: direkter Kampf von 60 auf 20 %, vorbereiteter Kampf von 60 auf 100 %, gleich gewichtetes Gesamtmittel weiter 60 %."
image_caption: "Eigenes fiktives redaktionelles Experiment, keine Messung oder Abbildung der Studie."
sources:
  - title: "Costa et al. — AI Agents Replacing Human Players: Application in Game Balancing"
    url: "https://arxiv.org/abs/2612.48927"
    note: "arXiv:2612.48927 v1, eingereicht 30.12.2026 17:30 UTC; Preprint."
  - title: "Costa et al. — Full paper, Sections III–VII and Tables I–VI"
    url: "https://arxiv.org/pdf/2612.48927"
    note: "Fünf PDF-Seiten: Profile, Adapter-Prüfung, Design und Ergebnisse."
  - title: "arXiv — cs.AI recent submissions, December 31 2026"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "Eintrag vom 31.12.2026 geprüft."
---
Ist alles in Ordnung, wenn die durchschnittliche Siegquote nach einem Balance-Patch unverändert bleibt? Der am 30. Dezember eingereichte und am 31. Dezember 2026 bei arXiv gelistete Preprint von Costa et al. zeigt, wie Schwierigkeitsurteile von der Agentenstrategie abhängen können. [1–3]

## 1. Definieren, welche Aktionen das Spiel dem Agenten zeigt

Für zwei Browserspiele, ein Kampfabenteuer und ein Handelsspiel, implementierte das Team Adapter, die zulässige Aktionen und numerische Merkmale in einem gemeinsamen Format anbieten. Verglichen wurden Zufallsauswahl, handgeschriebene Expertenregeln und eine mittels Cross-Entropy-Methode (CEM) gelernte gewichtete Merkmalssumme. Es handelt sich nicht um LLMs. Kartenbewegung war im Kampfmodell ausgelassen. Die Autoren berichten übereinstimmende Ergebnisse der Python-Übertragungen und Originale für 20.000 Kampfrunden sowie 38.267 verglichene Zustände aus 1.000 vollständigen Handels-Replays. [2, Tabellen I–II, Abschnitt IV]

## 2. Warum die Siegquote allein nicht genügt

In Keys of Lisbon (Tabellen IV–V) erzielten Zufall, Expertenregeln und gelernte Strategien unter Ausgangsbedingungen 100 % Siege. Bei Gegnergesundheit und Angriff ×1,5 gewann Zufall 92,5 %, die festen Expertenregeln 0 %, jeweils bei 3.000 Auswertungen. Bei ×2 separat trainierte Strategien erreichten 100 %. Zufallskämpfe bauten unbeabsichtigt Stärke auf, die feste Expertenfolge nutzte dieses Wachstum unzureichend. Im Handelsspiel The Relic Road erzielten drei gelernte Durchläufe mit jeweils 10.000 Spielen und aktiven Wegeereignissen keine Siege; der Median der Endmünzen betrug jedoch 309–384 gegenüber 29 beim festen Experten. [2, Tabellen IV–VI]

Das sind Ergebnisse zweier spezifischer Modelle, kein Beleg, dass Zufall allgemein Menschen übertrifft. Siege, verdiente Währung und Niederlagen sind verschiedene Kennzahlen.

## 3. Einen kleinen Patchvergleich reproduzieren

Ein eigenes fiktives Beispiel, keine Studienreproduktion. Direkter Kampf und vorbereiteter Kampf werden mit denselben zehn Seed-Nummern verglichen. Der Seed ergibt Schwierigkeit 1–10; Stärke mindestens gleich Schwierigkeit bedeutet Sieg. Jeder Sieg bringt zehn Münzen, jeder Versuch kostet den angegebenen Betrag. Die angenommenen Werte vor und nach dem Patch stehen im Code.

```python
def test(strength, cost):
    wins, coins = [], []
    for seed in range(10):
        difficulty = (7 * seed + 3) % 10 + 1
        win = int(strength >= difficulty)
        wins.append(win)
        coins.append(10 * win - cost)
    return sum(wins), sum(coins) / len(coins)

before = [test(6, 2), test(6, 2)]
after = [test(2, 1), test(10, 5)]
assert before == [(6, 4.0), (6, 4.0)]
assert after == [(2, 1.0), (10, 5.0)]
assert sum(w for w, _ in before) == 12
assert sum(w for w, _ in after) == 12
print(before, after)
```

Alle vier Assertions wurden in Python ausgeführt und bestanden. Währung ist die mittlere Nettobilanz je Versuch (Belohnung minus Kosten).

| Profil | Vorher: Siege / Netto | Nachher: Siege / Netto |
|---|---|---|
| Direkter Kampf | 6/10, +4 | 2/10, +1 |
| Erst vorbereiten | 6/10, +4 | 10/10, +5 |
| Gleich gewichtetes Gesamtmittel | 12/20, +4 | 12/20, +3 |

Die Gesamtsiegquote bleibt 60 %, während das erste Profil 40 Prozentpunkte verliert und das zweite 40 gewinnt. Auch die Währungsbilanz ändert sich. Die kleinen fiktiven Zahlen belegen keine statistische Signifikanz, sondern zeigen die Auswertung vorab getrennter Kennzahlen.

## 4. Im echten Projekt ausbauen

- Zuerst Übereinstimmung von Originalregeln und Adapter prüfen. Fehlende Ausrüstungs-, Buff-, Wahrscheinlichkeits- und Belohnungszustände suchen.
- Zufällige, feste und gelernte Strategien sowie relevante Spielstile bewerten. Trainings- und Testseeds trennen und vor/nach Patch dieselben Testseeds nutzen.
- Gepaarte Differenzen je Seed sowie Siegquote, Abschlusszeit, Verbrauch und Währungsnetto je Profil separat erfassen. Release-Kriterien anhand Spielzielen und Stichprobenunsicherheit vorab setzen.
- Extreme Modellfälle mit menschlichen Playtests nachprüfen. Spaß, Lernen, Ermüdung, Steuerungsgefühl und UI-Verständnis sind durch Agentensiege nicht verifiziert.

Die beiden Spiele des Preprints validieren keine Schwierigkeitsprognose für echte Spielerpopulationen. Automatisierung ist ein Frühfilter riskanter Patches, kein Ersatz für menschliche Erfahrungsbewertung.
