---
layout: localized-post
lang: de
translation_of: /columns/2026/12/31/ai-verifier-benchmark/
permalink: /de/columns/2026/12/31/ai-verifier-benchmark/
title: "Sind KI-generierte Tests verlässlich? Was VerifierBench über Prüfprogramme zeigt"
description: "Auch ausführbare Prüfprogramme können irren. VerifierBench und AgentLens sowie ein reproduzierbares synthetisches Bestellbeispiel erklären falsche Annahmen und Ablehnungen."
date: 2026-12-31 00:35:00 +0900
category: "Forschungsanalyse"
section: ai
image: "/assets/images/ai-verifier-benchmark-de.svg"
image_alt: "Vier synthetische Bestellergebnisse im Vergleich: feste Reihenfolge, nur Summe und Datenvertrag. Nur der Datenvertrag entscheidet in allen Fällen richtig."
image_caption: "Eigenes synthetisches Beispiel der Redaktion; Ergebnis des unten ausgeführten Codes, nicht der Studien."
sources:
  - title: "Jianing Yin et al. — VerifierBench: Benchmarking the Generation of Executable Verifiers for LLM Agents"
    url: "https://arxiv.org/abs/2610.28679v2"
    note: "arXiv-Preprint, zuerst 19. Oktober 2026, v2 vom 30. Oktober. Begutachtungsstatus nicht verifiziert; geprüft 31. Dezember 2026."
  - title: "Priyam Sahoo et al. — AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation"
    url: "https://arxiv.org/abs/2605.12925v5"
    note: "arXiv-Preprint, zuerst 13. Mai 2026, v5 vom 17. November. Begutachtungsstatus nicht verifiziert; geprüft 31. Dezember 2026."
---
Einem KI-Agenten die Arbeit zu übertragen und eine weitere KI Prüflogik schreiben zu lassen, reicht nicht für Zuverlässigkeit. **Testen Sie, ob der Prüfer falsche Antworten akzeptiert oder legitime Varianten zu Unrecht ablehnt.** Bei frei wählbarer Reihenfolge, Format oder Implementierung muss zuerst feststehen, was als gleichwertig gilt.

Unser früherer [Leitfaden zu Regressionstests für KI-Agenten]({{ '/columns/2026/12/30/ai-agent-regression-test-kit/' | relative_url }}) (Koreanisch) betrachtete den Agenten. Hier prüfen wir das Programm, das dessen Ergebnisse bewertet.

## 1. Was wurde in VerifierBench untersucht?

VerifierBench von Yin, Chen, Wang, Sun, Jin, Song und Zhang (arXiv:2610.28679v2) bewertet, ob Agenten aus Anforderungen und Umgebung ausführbare Prüfprogramme erstellen können. Die Forschenden nutzten 222 Aufgaben aus sechs bestehenden Agenten-Benchmarks und 4.993 nicht öffentliche Tests gültiger Varianten und fehlerhafter Lösungen. In ihrer einheitlichen Laufzeitumgebung lag die normalisierte balancierte Genauigkeit von 19 Modellen zwischen 10,6 und 62,1. Das sind studienspezifische Kennzahlen, keine allgemeinen Erfolgsquoten im Arbeitsalltag.

Falsche Ergebnisse zurückzuweisen und zulässige Varianten zu akzeptieren sind unterschiedliche Fähigkeiten. In untersuchten Fällen lehnten Prüfprogramme korrekte Antworten aufgrund eigener Annahmen über Format, Werkzeuge oder Umsetzung ab. Erzeugt dieselbe KI Testdaten aus denselben Annahmen, kann sie eigene Fehler übersehen.

## 2. Ein konkretes Beispiel: drei Prüfer für Bestelldaten

Die Redaktion hat die Daten synthetisch erstellt; Kundendaten fehlen. Währung ist südkoreanischer Won (KRW).

| Bestell-ID | Anzahl | Einzelpreis (KRW) | Sollbetrag (KRW) |
|---|---:|---:|---:|
| A | 2 | 12.000 | 24.000 |
| B | 3 | 8.000 | 24.000 |
| C | 1 | 9.000 | 9.000 |
| Summe | | | 57.000 |

Der Vertrag verlangt drei korrekte IDs, die jeweiligen Beträge und die richtige Summe. Die Zeilenreihenfolge ist frei.

- **Feste Reihenfolge:** nur die exakt erwartete Liste besteht.
- **Nur Summe:** bestanden bei 57.000 KRW Gesamtbetrag.
- **Datenvertrag:** jede ID kommt genau einmal vor, Einzelbeträge und Summe stimmen.

| Eingabe | Richtige Entscheidung | Feste Reihenfolge | Nur Summe | Datenvertrag |
|---|---|---|---|---|
| A, B, C | Bestanden | Bestanden | Bestanden | Bestanden |
| C, A, B | Bestanden | Abgelehnt | Bestanden | Bestanden |
| A, A, C (B fehlt) | Abgelehnt | Abgelehnt | Bestanden | Abgelehnt |
| A 23.000; B 25.000; C 9.000 KRW | Abgelehnt | Abgelehnt | Bestanden | Abgelehnt |

Der erste Prüfer erkennt nur eine von zwei gültigen Antworten. Der zweite akzeptiert auch zwei falsche. Der dritte entscheidet in allen vier Fällen richtig. Dies sind Ergebnisse von JavaScript mit synthetischen Fällen, keine Leistungswerte von KI-Modellen.

## 3. Ein kleiner reproduzierbarer Test

Ausführbar in der Entwicklerkonsole des Browsers oder in Node.js. Das Ausgabe-Array folgt der Reihenfolge der Tabelle.

```javascript
const expected = new Map([["A",24000],["B",24000],["C",9000]]);
const samples = [
  [["A",24000],["B",24000],["C",9000]],
  [["C",9000],["A",24000],["B",24000]],
  [["A",24000],["A",24000],["C",9000]],
  [["A",23000],["B",25000],["C",9000]]
];
const sum = rows => rows.reduce((s, [,v]) => s + v, 0);
const contract = rows =>
  rows.length === expected.size &&
  new Set(rows.map(([id]) => id)).size === expected.size &&
  rows.every(([id, value]) => expected.get(id) === value) &&
  sum(rows) === 57000;
console.log(samples.map(contract)); // [true, true, false, false]
```

Das ist ein kontrolliertes Beispiel für einen festen Datensatz, kein allgemeiner produktionsreifer Prüfer. Legen Sie Datenformat, fehlende Felder, Zahlentypen, Rundung, Berechtigungen und Dateiversionen fest. Wenn Quelldaten wechseln, prüfen Sie gesondert die korrekte Neuerzeugung der Sollwerte.

## 4. Ergebnisprüfung und Prozessaudit unterscheiden

AgentLens von Sahoo und Kollegen (arXiv:2605.12925v5) untersuchte, ob abschließend bestandene Tests problematisches Verhalten von Code-Agenten verdecken können. Die Studie nutzte OpenHands-Läufe über acht Modell-Backends. Unter den erfolgreichen Spuren der 1.815 ausgewerteten Läufe zeigten 10,7 % von den Forschenden als „Lucky Pass“ klassifiziertes Verhalten. Das gilt für die gewählten Aufgaben und Definitionen.

Ein guter Prüfer zeigt nicht, ob Originale beschädigt oder unzulässige Zugriffe erfolgt sind. Umgekehrt rechtfertigt ein effizienter Prozess kein zufällig falsches Ergebnis.

## 5. Vier Schritte für ein Team

| Schritt | Gestaltungsfrage | Nachweis |
|---|---|---|
| Vertrag festlegen | Was muss gleich sein, was darf variieren? | Anforderungen, Datenvertrag |
| Gültige Varianten | Bestehen andere Reihenfolgen, Formate und Umsetzungen? | Mindestens zwei gültige Lösungen |
| Gegenbeispiele | Werden unvollständige oder plausibel falsche Ergebnisse erkannt? | Duplikate, Auslassungen, falsche Beträge |
| Prozessaudit | Wurden Rechte und Änderungsumfang eingehalten? | Laufprotokolle, Versionshistorie, menschliche Prüfung |

Beginnen Sie mit Zahlenaufgaben, deren richtige Antworten klar sind. Bei subjektiven Recherchen oder Planung behalten Sie Stichproben für menschliche Prüfung. Ein erfolgreicher Prüfer garantiert weder Sicherheit noch Genauigkeit des gesamten Arbeitsablaufs.

**Redaktionelle, konstruierte Frage:** „Wenn KI auch den Prüfer schreibt, was bleibt dem Menschen?“ Den Prüfvertrag festlegen und gültige Varianten sowie Gegenbeispiele unabhängig bereitstellen. Dies ist ein Kommentar zu öffentlichen Forschungsarbeiten und kein Interview mit den Autoren.
