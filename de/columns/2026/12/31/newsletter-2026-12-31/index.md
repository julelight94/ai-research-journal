---
layout: localized-post
lang: de
translation_of: /columns/2026/12/31/newsletter-2026-12-31/
permalink: /de/columns/2026/12/31/newsletter-2026-12-31/
title: "KI-Forschungsjournal Newsletter #2: Sind schnellere und mehr Agenten besser?"
description: "Vier am 30. Dezember angekündigte arXiv-Arbeiten: Geschwindigkeit, Anforderungserfüllung, Zusammenarbeit und editierbare Ergebnisse getrennt messen."
date: 2026-12-31 09:35:00 +0900
category: "Täglicher KI-Newsletter"
section: newsletter
image: "/assets/images/newsletter-2026-12-31-de.svg"
image_alt: "Vier Fragen an Agenten: Ausführungszeit, Anforderungen, doppelte Teamarbeit und editierbarer Ergebniszustand."
image_caption: "Redaktionelles Konzeptbild; unterschiedliche Studienkennzahlen werden nicht zu einem Wert zusammengefasst."
sources:
  - title: "EchoCUA — Jian et al."
    url: "https://arxiv.org/abs/2612.47105"
    note: "v1 eingereicht 29.12.2026 18:18:49 UTC, am 30.12. in cs.CL gelistet. Preprint; Benchmark-spezifisch."
  - title: "RealCodeBench — Ren et al."
    url: "https://arxiv.org/abs/2612.46964"
    note: "v1 eingereicht 29.12.2026 17:06:59 UTC, am 30.12. in cs.CL gelistet. Laufende Arbeit."
  - title: "MAS-World — Yang et al."
    url: "https://arxiv.org/abs/2612.46738"
    note: "v1 eingereicht 29.12.2026 14:55:36 UTC, am 30.12. in cs.AI gelistet. Preprint; Spielbenchmark."
  - title: "VividWorld — Lin et al."
    url: "https://arxiv.org/abs/2612.46643"
    note: "v1 eingereicht 29.12.2026 14:04:40 UTC, am 30.12. in cs.AI gelistet. Abstract ohne quantitative Vergleichswerte."
  - title: "arXiv — Availability of submissions"
    url: "https://info.arxiv.org/help/availability.html"
    note: "Offizielle Ankündigung Dienstag 20 Uhr US Eastern entspricht Mittwoch 10 Uhr KST; trennt Einreichung und Veröffentlichung."
  - title: "arXiv — Computation and Language, recent submissions"
    url: "https://arxiv.org/list/cs.CL/recent"
    note: "EchoCUA und RealCodeBench in Ankündigungsliste vom 30. Dezember; Zugriff 31.12. KST, Liste kann wechseln."
  - title: "arXiv — Artificial Intelligence, recent submissions"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "MAS-World und VividWorld in Liste vom 30. Dezember; Zugriff 31.12. KST, Liste kann wechseln."
---
**KI-Forschung der letzten 24 Stunden: 30. Dezember 09:35 bis 31. Dezember 09:35 KST.** Wir haben vier Arbeiten aus den offiziellen arXiv-Ankündigungslisten vom 30. Dezember ausgewählt. Die einzelnen Einreichungen tragen das Datum 29. Dezember UTC; laut Zeitplan entspricht Dienstag 20 Uhr US Eastern dem Mittwoch um 10 Uhr in Korea. Maßgeblich sind hier die öffentliche Ankündigungsliste und der Zeitplan, nicht Einreichungszeiten. [5–7] Die Experimente wurden nicht selbst repliziert.

Die [erste Ausgabe]({{ '/columns/2026/12/30/newsletter-2026-12-30/' | relative_url }}) (Koreanisch) unterschied Gedächtnis und Überprüfung. Heute fragen wir, ob schnellere Ausführung oder Arbeitsteilung die Qualität steigert. Modelle, Umgebungen und Kennzahlen der vier Arbeiten unterscheiden sich; keine gemeinsame Rangliste.

## 1. Geschwindigkeit: Wartezeit auf Bildschirmaktualisierung reduzieren?

EchoCUA stellt für Computer- und Mobilagenten aus früheren Ausgaben und einem kleinen Entwurfsmodell Kandidaten für nächste Token zusammen und prüft sie. Während sich der Bildschirm nach Aktionen stabilisiert, bereitet es gemeinsamen Kontext und spekulative Inferenz auf Kandidatenbildern vor. In OSWorld und MobileWorld berichten die Autoren gegenüber autoregressiver Baseline 1,55–3,09-fache Dekodiergeschwindigkeit und 39,7–53,8 % kürzere Gesamtaufgabendauer bei erhaltener Erfolgsrate. [1]

**Interpretation:** Messen Sie Modellantwortzeit und Werkzeugwartezeit getrennt. Die Werte gelten nicht automatisch im eigenen Browser. Schnellere Inferenz darf einen Klick auf einem nicht als aktuell verifizierten Bildschirm nicht endgültig ausführen.

## 2. Qualität: Erfüllt ein hoher Endwert alle Anforderungen?

RealCodeBench erstellt 100 mehrstufige Szenarien aus aufgezeichneten Beitrags- und Agentensitzungen. Es prüft pro Runde die offenbarten, weiterhin gültigen Anforderungen und unterscheidet Intentionsänderungen von Regressionen. Unter neun Agenten erzielte GPT-6.2 Sol die höchste vollständige Erfüllungsrate, erfüllte aber nur in 22 % aller Szenarien sämtliche Anforderungen. Der mittlere Endscore lag bei 88,81/100. Zwischenfehler werden ebenfalls bewertet. [2]

**Interpretation:** Durchschnittlicher Endscore und Erfüllung aller Anforderungen sind getrennte Maße. Teams sollten ursprüngliche, geänderte Anforderungen und Zwischenstände versionieren und prüfen, ob frühere Bedingungen erhalten bleiben. Die Arbeit ist ausdrücklich noch im Gange, keine generelle Erfolgsrate im Büro.

## 3. Zusammenarbeit: Bauen größere Teams besser?

MAS-World testet 71 Baupläne in einer gemeinsamen Minecraft-Welt. Blocktrefferquote (BHR) und Ansichtstrefferquote (VHR) werden aus dem Endzustand gemessen und mit Ablaufspuren verknüpft. In 213 gepaarten Modell-Bauplan-Kombinationen schneiden Teams mit acht statt vier Bauagenten unter gleicher Frist bei beiden Kennzahlen schlechter ab. Bei gleicher Rundenzahl steigt VHR, aber ohne klaren BHR-Gewinn. Die Autoren vermuten, dass mehr Nachrichten Feedback über erfolgreiche Platzierungen verdrängen und doppelte Arbeit verursachen können. [3]

**Interpretation:** Wirtschaftlichkeit der Parallelisierung hängt von Abhängigkeiten und Doppelarbeit ab, nicht nur der Teamgröße. Der Spielbenchmark liefert keine Personalformel für Unternehmen. Zuerst gemeinsamen Überblick über Zuständigkeit, Abschluss und kollidierende Änderungen schaffen.

## 4. Ergebnis: editierbare 3D-Welt statt bloßes Video

VividWorld erzeugt erkundbare 3D-Welten aus Text mit mehreren Agenten. Planung erstellt eine gemeinsame Spezifikation, Bauagenten modellieren und animieren, Prüfer betrachten Renderbilder sowie Stichproben von Navigation und Bewegung, Aufsicht steuert Überarbeitungen. Explizite 3D-Strukturen statt nur erzeugter Frames ermöglichen Erkundung und Bearbeitung. Der Abstract nennt keine quantitativen Leistungsvergleiche. [4]

**Interpretation:** Beeindruckende Vorschau und bearbeitbarer Quellstand sind verschieden. Prüfen Sie Konsistenz beim erneuten Besuch, Änderbarkeit von Orten, Assets und Regeln sowie Funktion nach Änderungen. Kein Nachweis eines fertigen kommerziellen Produkts oder geringerer Produktionskosten.

## Heutiges Experiment: drei Wege für dieselbe Aufgabe

Bereiten Sie zehn synthetische Produktkatalog-Aufgaben ohne externen Versand vor. Definieren Sie Pflichtfelder, eindeutige IDs, Preissummen und editierbare Beschreibungen. Vergleichen Sie Einzelagent, zwei Agenten und Einzelagent mit schnellerer Werkzeugausführung unter denselben Bedingungen. Redaktioneller Vorschlag, keine Messung.

| Aufzeichnen | Kriterium |
|---|---|
| Geschwindigkeit | Zeit bis verifiziertes Ergebnis, Werkzeugwartezeit separat |
| Genauigkeit | Alle Bedingungen erfüllt, Regression nach Änderung |
| Zusammenarbeit | Doppelarbeit, Überschreiben und Koordinationskosten |
| Ergebnis | Editierbarer Quellstand, Eingaben und Versionen, Wiederholbarkeit |

Vergleichen Sie Gesamtkosten für zehn Aufgaben und Kosten je erfolgreicher Aufgabe. Schnellere Entwürfe können bei mehr Nacharbeit teurer werden. Wählen Sie nach echten Abschlussbedingungen statt einer Modellrangliste.

## Abonnieren

Den [KI-Newsletter-Atom-Feed]({{ '/newsletter-feed.xml' | relative_url }}) (Koreanisch) zum Reader hinzufügen. Keine E-Mail- oder persönliche Dateneingabe nötig.

*Unabhängige redaktionelle Auswahl öffentlicher Forschung und offizieller Ankündigungen. Ergebnisse gelten für jeweilige Daten und Bedingungen; Interpretationen und Vorschläge sind keine Forschungsergebnisse.*
