---
title: "Warum handeln KI-Agenten vor der Freigabe? ProtoGuard und ein Zustandsübergangstest"
description: "Formale Kommunikationsregeln von ProtoGuard verstehen und einen kleinen Zustandsautomaten testen, der vorzeitiges Publizieren blockiert."
date: 2026-12-31 19:39:00 +0900
permalink: "/de/columns/2026/12/31/protoguard-agent-protocol-gates/"
category: "Forschungsanalyse"
section: "ai"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2026/12/31/protoguard-agent-protocol-gates/"
image: "/assets/images/protoguard-agent-protocol-gates-de.svg"
image_alt: "Entwurf, Prüfung, menschliche Freigabe, bereit, veröffentlicht. Fehler, Ablehnung und Timeout führen zum Stopp."
image_caption: "Eigene redaktionelle Zustandsgrafik, keine Abbildung oder Implementierung aus der Studie."
sources:
  - title: "Tzu-Chun Chen et al. — ProtoGuard: Safe and Token-Efficient LLM Agent Interaction Through Formal Protocols"
    url: "https://arxiv.org/abs/2612.48936"
    note: "arXiv v1, eingereicht 30.12.2026 17:33 UTC."
  - title: "Chen et al. — Full text, §§3–5 and 6"
    url: "https://arxiv.org/html/2612.48936v1"
    note: "Formale Kommunikation, Kontrollen, Experimente und Grenzen, geprüft am 31.12.2026."
---
Einzelne KI-Agenten können ihre Aufgaben gut erledigen, während das Team in falscher Reihenfolge handelt. Prüfergebnisse können zu spät eintreffen oder eine unaufgeforderte Entscheidung als Abschluss interpretiert werden. ProtoGuard, eingereicht von Tzu-Chun Chen und weiteren Forschenden am 30. Dezember 2026 um 17:33 UTC, begegnet dem mit formalisierten Kommunikationsregeln und Laufzeitkontrollen. [1]

## 1. Von Rollenbeschreibungen zu Kommunikationsverträgen

ProtoGuard drückt Nachrichten und Reihenfolgen zwischen Rollen mithilfe von Multiparty Session Types (MPST) als globales Protokoll aus. Der LLM-Entwurf wird formal validiert und in rollenspezifische Verträge zerlegt. Zur Laufzeit prüfen diese Verträge die Zulässigkeit vor der Nachrichtenzustellung und planen Rollen mit erlaubten Aktionen ein. Einen Agenten zum Warten aufzufordern ist etwas anderes, als Zustellung und Ausführung im tatsächlichen Kontrollpfad zu verhindern. [2, §3–4]

Über vier Benchmarks und vier Modelle betrug die gleich gewichtete Zielerreichungsrate (GCR) für C1 mit reinen Rollenanweisungen 4,1 %, bei C5 mit formalen Verträgen, Zustellkontrolle und Planung 98,9 %. Dies sind Ergebnisse nach den Kriterien der Studie, keine Genauigkeits- oder Erfolgsquoten aller Aufgaben und Produktivdienste. Die Analyse von Laufzeittoken und Zeit schloss die einmalige, wiederverwendete Protokollerstellung aus. [2, §5.1–5.2] Andere Daten und Modelle erfordern eigene Validierung.

## 2. Eine fiktive Redaktion als Zustände modellieren

Dieses eigene Lehrbeispiel ist weder Studienreproduktion noch realer Dienst. Eine Rechercherolle reicht einen Entwurf ein, eine Prüfrolle meldet Bestehen oder Fehler. Erst nach Bestehen darf ein berechtigter Mensch freigeben oder ablehnen. Erst nach Freigabe darf die Publikationsrolle zum Zustand „veröffentlicht“ wechseln. Ein Timeout-Ereignis der Uhr stoppt jeden noch nicht terminalen Zustand.

| Ereignis | Zulässiger Zustand | Ergebnis |
|---|---|---|
| researcher / submit | draft | review |
| verifier / pass oder fail | review | approval oder stopped |
| human / approve oder deny | approval | ready oder stopped |
| publisher / publish | ready | published |

Weil Rolle und Ereignis Bedingungen sind, gilt eine Freigabenachricht der Publikationsrolle nicht. Unzulässige Ereignisse ändern den Zustand nicht. Das folgende Python-Modell ändert nur Zeichenketten; es veröffentlicht nichts und stellt keine externen Anfragen.

```python
T = {
    ("draft", "researcher", "submit"): "review",
    ("review", "verifier", "pass"): "approval",
    ("review", "verifier", "fail"): "stopped",
    ("approval", "human", "approve"): "ready",
    ("approval", "human", "deny"): "stopped",
    ("ready", "publisher", "publish"): "published",
}
def run(events):
    state = "draft"
    for actor, event in events:
        if state in ("stopped", "published"):
            break
        if (actor, event) == ("clock", "timeout"):
            state = "stopped"
        else:
            state = T.get((state, actor, event), state)
    return state

draft = [("researcher", "submit")]
passed = draft + [("verifier", "pass")]
publish = ("publisher", "publish")
assert run(draft + [publish]) == "review"
assert run(passed + [publish]) == "approval"
assert run(passed + [("human", "approve"), publish]) == "published"
assert run(draft + [("verifier", "fail"), publish]) == "stopped"
assert run(passed + [("clock", "timeout"),
                     ("human", "approve"), publish]) == "stopped"
assert run(passed + [("publisher", "approve"), publish]) == "approval"
assert run(passed + [("human", "deny"), publish]) == "stopped"
print("7 checks passed")
```

Alle sieben Assertions wurden in Python ausgeführt und bestanden. Beispielsweise bleibt ein Versuch von publish nach bestandener Prüfung, aber vor menschlicher Freigabe auf approval. Nach Timeout bleibt auch bei verspäteter Freigabe stopped bestehen. Dies sind Prüfungen von sieben ausgewählten Fällen, kein formaler Beweis aller möglichen verteilten Ausführungen.

## 3. Zustandsübergänge sind keine Faktenprüfung

Tabelle und Code sind weder MPST-Werkzeuge noch ProtoGuard-Implementierung. Sie setzen vertrauenswürdige eingehende Rollenbezeichnungen voraus. Im Betrieb müssen Identität und Befugnis des Menschen, Entwurfs-ID und Version, Freigabeumfang, Timeouts, Wiederholungen und Duplikate sowie dauerhaft gespeicherte Zustände separat geprüft werden. Publikations-APIs dürfen nur über erzwungene Kontrollpfade erreichbar sein; erfassen, ob Nebenwirkungen eingetreten sind. Wenn ein böswilliger Agent externe Werkzeuge unter Umgehung der Kontrolle aufrufen kann, gilt die Modellannahme nicht mehr.

Auch die Studie unterscheidet die Einhaltung einer Kommunikationsspezifikation von der inhaltlichen Korrektheit erzeugter Aussagen. [2] Prüfer können Falsches durchlassen und Menschen den falschen Umfang freigeben; auch bei korrekter Reihenfolge kann das Resultat falsch sein. Formale Regeln ergänzen die Fakten- und Berechtigungsprüfung sowie nachvollziehbare, wiederherstellbare Ausführungsprotokolle, ersetzen sie aber nicht.

Zuerst eine schwer rückgängig zu machende Handlung wählen und Voraussetzungen, Ablehnung und Timeout-Pfad definieren. Neben dem Normalfall vorzeitige Ausführung, Freigabe durch die falsche Rolle und verspätete Nachrichten testen.
