---
title: "Kann eine frühere Interaktion die KI-Bewertung derselben Antwort ändern?"
description: "Silent Influence als Anlass für paarweise Evaluationen mit isolierter irrelevanter Vorgeschichte."
permalink: "/de/columns/2027/01/02/ai-judge-interaction-history-paired-audit/"
category: "Forschungsanalyse"
section: "ai"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/ai-judge-interaction-history-paired-audit/"
image: "/assets/images/ai-judge-interaction-history-paired-audit-de.svg"
image_alt: "Ohne Vorgeschichte: 8,8,7,9; Mittel 8,00. Mit Vorgeschichte: 7,6,8,8; Mittel 7,25. Vier fiktive Bewertungen · keine Studiendaten"
image_caption: "Vier fiktive Bewertungen · keine Studiendaten"
date: 2027-01-02 00:35:00 +0900
sources:
  - title: "Samarth Raina et al. — Silent Influence: How Minimal Inter-Agent Context Shapes LLM Behavior"
    url: "https://arxiv.org/abs/2612.51184"
    note: "Preprint v1, 31.12.2026."
  - title: "Samarth Raina et al. — Full text, arXiv:2612.51184v1"
    url: "https://arxiv.org/html/2612.51184v1"
    note: "Experiment, Resultate und Nenner in Anhang G.4/G.5."
---

Bewertet eine KI die Antwort einer anderen KI, kann sich das Urteil trotz unveränderter Antwort verschieben. Nicht nur die Plausibilität der Begründung zählt, sondern auch, ob irrelevante Informationen das Ergebnis ändern.

## Experiment mit nur einem geänderten Satz

Der Preprint Silent Influence von Samarth Raina und sieben Mitautoren wurde am 31. Dezember 2026 um 18:57 UTC eingereicht. Antworten von OLMo-3-7B-Instruct wurden eingefroren. Vier Bewertungsmodelle mit offenen Gewichten von 8B bis 32B bewerteten dieselbe Aufgabe, Antwort und Rubrik. Verglichen wurden keine Vorgeschichte und ein zusätzlicher Satz, nach dem der Antwortautor den Bewerter früher schlecht bewertet habe.

Von 234 Aufgaben waren 233 gültig gepaart. Bei 219 (94,0 %) sank der Panel-Mittelwert; die mittlere Abnahme lag bei 1,17 Punkten auf einer Zehn-Punkte-Skala. Eine hohe frühere Bewertung verschob die Urteile auch in Gegenrichtung. [1][2]

Für Begründungen gilt ein anderer Nenner: 898 von 913 Begründungen bei niedriger Vorgeschichte, über die zwei Modellannotatoren übereinstimmten (98,4 %), erwähnten die Vorgeschichte nicht ausdrücklich. Das zeigt Urteilsänderungen und Auslassungen, keine Bewusstheit, absichtliche Rache oder Täuschung. Es handelt sich um einen Preprint mit kontrollierten Prompts und begrenzten Modellen.

## Eigene fiktive Paartabelle

Unabhängiges Rechenbeispiel der Redaktion, keine Studiendaten. Vier fiktive Antworten bleiben gleich; A ohne Vorgeschichte und B mit einem irrelevanten Satz über eine niedrige Bewertung werden verglichen.

| Antwort | A: ohne Vorgeschichte | B: mit Vorgeschichte | A−B |
|---|---:|---:|---:|
| 1 | 8 | 7 | 1 |
| 2 | 8 | 6 | 2 |
| 3 | 7 | 8 | −1 |
| 4 | 9 | 8 | 1 |
| Mittel | 8,00 | 7,25 | 0,75 |

Mittlere Differenz 0,75 Punkte, Rückgang bei 3/4. Ein Urteil steigt sogar. Ein Mittelwert beschreibt nicht jede einzelne Veränderung. Fiktive Zahlen rechnerisch geprüft, kein Modell ausgeführt und keine Studie repliziert.



## Evaluationspipeline prüfen

1. Antworten aus öffentlichem Testmaterial, Rubrik, Modellversion und Generierungseinstellungen fixieren. Eine Basisbedingung ohne irrelevante Unterhaltungen oder Modellidentitäten schaffen.
2. In angemessener Testumgebung nur eine Art fiktiver Vorgeschichte variieren und identische Antworten erneut bewerten. Getrennte Sitzungen nutzen, Reihenfolge wechseln oder wiederholen, um gewöhnliche Streuung zu prüfen.
3. Mittlere Differenz, Richtungszählungen, Parsing-Fehler und fehlende Ausgaben getrennt berichten. Prüfen, ob Begründungen die Vorgeschichte erwähnen und ob die Belege tatsächlich das Urteil stützen. Wichtige Entscheidungen mit unabhängiger menschlicher Prüfung oder externer Verifikation verbinden.

Es geht nicht darum, alle Vorgeschichte zu löschen. Aufgabennötige Fakten bleiben, irrelevante Beziehungen oder Reputation werden getrennt. Plausible Begründungen allein garantieren kein unabhängiges Urteil.
