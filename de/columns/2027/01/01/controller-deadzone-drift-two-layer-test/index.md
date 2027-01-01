---
title: "Warum zweimal 10 % Controller-Deadzone die Feinsteuerung dämpfen können"
description: "Driftfilter und beabsichtigte Bewegung mit einer hypothetischen zweistufigen Rechnung vergleichen."
permalink: "/de/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
category: "Spielgeräte-Ratgeber"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
image: "/assets/images/controller-deadzone-drift-two-layer-test-de.svg"
image_alt: "Fiktive zweistufige Deadzone: Eingabebetrag 0–1, Ausgabebetrag 0–1. Eine Stufe 10 %; Zwei Stufen je 10 %; Start bei 0,10 vs. 0,19."
image_caption: "Redaktionelle Einachsrechnung, keine Hardware- oder Spielmessung."
date: 2027-01-01 14:35:00 +0900
sources:
  - title: "Godot — Controllers, gamepads, and joysticks (Dead zone)"
    url: "https://docs.godotengine.org/en/stable/tutorials/inputs/controllers_gamepads_joysticks.html#dead-zone"
    note: "Neutrale Eingabe, Drift, Deadzone."
  - title: "Microsoft — Getting Started With XInput (Dead Zone)"
    url: "https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput#dead-zone"
    note: "Gerätevariation, Kreisfilter und Neuskalierung."
  - title: "Valve — Steamworks Input Source Modes"
    url: "https://partner.steamgames.com/doc/features/steam_controller/input_source_modes"
    note: "Spiel-Deadzone, Kompensation, Puffer und Kurve."
---

Dreht die Kamera ohne Berührung des Sticks oder reagiert eine kleine Bewegung nicht, lohnt ein Blick auf die Deadzone. Godot erläutert den Ausgleich zwischen Unterdrückung unbeabsichtigter analoger Werte nahe Null und Erhalt kleiner absichtlicher Eingaben. Microsofts XInput-Leitfaden behandelt Gerätevariation und ein Beispiel für Kreisfilter mit optionaler Neuskalierung.

## 1. Deadzone und Reaktionskurve trennen

Eine Deadzone ignoriert Eingaben nahe der Mitte. Die Kurve bildet den Rest auf eine Ausgabe ab. Steam Input dokumentiert spielinterne Deadzones, Anti-Deadzone-Kompensation, einen separaten Neutralpuffer und Reaktionskurven. Alle Deadzones zu entfernen kann ungewollte Bewegung auslösen. Spiel und Mapping-Ebene unterscheiden sich; gleiche Namen oder Prozentsätze bedeuten keine gleiche Rechnung.

## 2. Fiktive Rechnung: zweimal 10 %

Normierte Einachs-Eingabe x liege zwischen -1 und 1, Deadzone d erfülle 0≤d<1. Der Restbereich wird linear auf Beträge 0–1 skaliert.

f_d(x) = sign(x) × max(0, (|x|−d)/(1−d))

Bei erster Stufe 10 % und zweiter 10 % auf deren reskaliertem Ausgang muss die zweite Eingabe 0,1 überschreiten. Der ursprüngliche Betrag muss 0,1+0,9×0,1=0,19 überschreiten. Allgemein ist die Schwelle 1−(1−d1)(1−d2), nicht die Summe 20 %.

| Eingabe x | Eine Stufe 10 % | Zwei Stufen je 10 % |
|---:|---:|---:|
| 0,05 | 0,00000 | 0,00000 |
| 0,15 | 0,05556 | 0,00000 |
| 0,20 | 0,11111 | 0,01235 |
| 0,50 | 0,44444 | 0,38272 |
| 1,00 | 1,00000 | 1,00000 |

Das fiktive Modell zeigt den Verlust weiterer kleiner Eingaben. Reale Implementierungen können radial, achsenbezogen, unskaliert oder nichtlinear sein. Die Zahlen gelten nicht als konkrete Spieleinstellungen.

## 3. Rechnung prüfen

Das Python-3-Beispiel mit rationaler Arithmetik prüft Ausgaben und effektiven Schwellenwert sowie negative Symmetrie. Es steuert kein Spiel oder Gerät.

```python
from fractions import Fraction as F
def deadzone(x, d):
    sign = -1 if x < 0 else 1
    return sign * max(F(0), (abs(x) - d) / (1 - d))

d = F(1, 10)
effective = 1 - (1 - d) ** 2
assert effective == F(19, 100)
for x in map(F, ["0.05", "0.15", "0.20", "0.50", "1"]):
    a = deadzone(x, d)
    b = deadzone(a, d)
    assert b == deadzone(x, effective)
    assert deadzone(-x, d) == -a
    assert deadzone(deadzone(-x, d), d) == -b
    print(f"{float(x):.2f} {float(a):.5f} {float(b):.5f}")
assert deadzone(deadzone(F("0.19"), d), d) == 0
print("All assertions passed")
```

## 4. In drei Minuten Neutralität und Feinbewegung vergleichen

1. In lokalem Menü oder Übungsbereich aktuelle Spiel- und Mapping-Einstellungen notieren. Falls Eingabeanzeige vorhanden, Werte und Bildschirmbewegung bei unberührtem Stick beobachten.
2. Stick sehr langsam in kleinen Schritten neigen; Reaktionsbeginn und Gleichmäßigkeit prüfen. Gegenrichtung vergleichen.
3. Eine unterstützte Einstellung entweder im Spiel oder Mapping geringfügig ändern und am gleichen Ort wiederholen. Baseline wiederherstellbar halten. Anti-Deadzone nicht wahllos erhöhen.

Drei Minuten sind ein Beispielablauf, keine Fehlerdiagnose oder Drift-Reparatur. Bei vermuteter Hardwareabweichung Hersteller-Support konsultieren. Reversibel vergleichen ohne Umbau, Zerlegung oder Umgehung von Spielregeln. Offizielle Dokumente am 1. Januar 2027 geprüft.
