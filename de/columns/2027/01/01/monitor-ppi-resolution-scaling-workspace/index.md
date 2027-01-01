---
title: "27 Zoll QHD oder 4K: Wie unterscheiden sich Textgröße und Arbeitsfläche?"
description: "Bildschirmgröße, Auflösung, PPI und Skalierung trennen und vor dem Kauf in drei Minuten vergleichen."
permalink: "/de/columns/2027/01/01/monitor-ppi-resolution-scaling-workspace/"
category: "Alltagstechnik"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/monitor-ppi-resolution-scaling-workspace/"
image: "/assets/images/monitor-ppi-resolution-scaling-workspace-de.svg"
image_alt: "Physische Pixeldichte: 24″ FHD 91,8 PPI, 27″ QHD 108,8, 27″ 4K 163,2, 32″ 4K 137,7. Beispiel für logische Arbeitsfläche: QHD 100 % vs. 4K 150 %, Jeweils etwa 2560×1440."
image_caption: "Redaktionsrechnung, keine Gerätemessung oder Garantie für das Betriebssystem"
date: 2027-01-01 10:35:00 +0900
sources:
  - title: "Microsoft — Change your screen resolution and layout in Windows"
    url: "https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-your-screen-resolution-and-layout-in-windows"
    note: "Windows-Skalierung und empfohlene Auflösung."
  - title: "Microsoft — Change the size of text in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/change-the-size-of-text-in-windows"
    note: "Textgröße gegenüber Gesamtskalierung."
  - title: "Apple — Change your Mac display’s resolution"
    url: "https://support.apple.com/en-gb/guide/mac-help/mchl86d72b76/mac"
    note: "Mac-Auflösung und Leistung der Skalierung."
  - title: "MDN — Window: devicePixelRatio property"
    url: "https://developer.mozilla.org/en-US/docs/Web/API/Window/devicePixelRatio"
    note: "Physische/CSS-Pixel und Seitenzoom."
---

Ist Text auf einem 27-Zoll-4K-Monitor zwangsläufig kleiner als auf QHD? Mehr Auflösung kann größere Arbeitsfläche bieten oder ähnlich große Texte und Symbole mit mehr physischen Pixeln zeichnen. Drei Größen sind zu trennen.

## 1. Größe, Auflösung und Pixeldichte

Zoll beschreibt die physische Diagonale, die Auflösung die horizontalen und vertikalen Pixel. PPI sind Pixel pro Zoll. Bei quadratischen Pixeln und angegebener Diagonale gilt:

PPI = √(horizontale Pixel² + vertikale Pixel²) / Diagonale in Zoll

| Größe | Native Auflösung | Berechnete PPI |
|---|---|---:|
| 24 Zoll FHD | 1920×1080 | 91,8 |
| 27 Zoll QHD | 2560×1440 | 108,8 |
| 27 Zoll 4K UHD | 3840×2160 | 163,2 |
| 32 Zoll 4K UHD | 3840×2160 | 137,7 |

Das sind Rechenbeispiele fiktiver Spezifikationen. Bei 27 Zoll hat 4K UHD 1,5-mal so viele PPI und 2,25-mal so viele Pixel wie QHD. Ein größerer 4K-Bildschirm hat niedrigere PPI. Reale Anzeigeflächen und Paneleigenschaften können abweichen. PPI allein bestimmt weder Farbe noch alle Bildqualitätsaspekte.

## 2. Mehr Pixel sind nicht automatisch mehr Arbeitsfläche

In einem vereinfachten einheitlichen Skalierungsmodell bietet QHD bei 100 % eine logische Fläche von 2560×1440. Bei 4K mit 150 % ergibt 3840÷1,5=2560 und 2160÷1,5=1440 nominal dieselbe Fläche. Ähnlich große Elemente lassen sich möglicherweise mit mehr physischen Pixeln zeichnen. Taskleiste, Fensterränder, DPI-Unterstützung, Schriften, Browserzoom und Betriebssystem-Komposition beeinflussen die tatsächliche Fläche. Keine Garantie für bestimmte Apps, macOS oder Windows.

Microsoft unterscheidet in den Windows-Anzeigeeinstellungen empfohlene Auflösung und Skalierung und weist darauf hin, dass niedrigere Ausgabeauflösungen unschärfer wirken können. Nur Text zu vergrößern ist eine separate Bedienungshilfe. Auf dem Mac bieten die Systemeinstellungen unter Displays passende Auflösungsoptionen; skalierte Auflösung kann die Leistung beeinflussen. Browser-devicePixelRatio kann sich mit Seitenzoom ändern und entspricht nicht zwingend der OS-Skalierung.

## 3. Rechnung prüfen

Das folgende Python-3-Modell liest keine Hardware und verändert keine Einstellungen. Sieben Prüfungen bestätigen PPI und Skalierung.

```python
from math import hypot, isclose

def ppi(w, h, diagonal):
    return hypot(w, h) / diagonal

assert round(ppi(1920, 1080, 24), 1) == 91.8
assert round(ppi(2560, 1440, 27), 1) == 108.8
assert round(ppi(3840, 2160, 27), 1) == 163.2
assert round(ppi(3840, 2160, 32), 1) == 137.7
assert isclose(ppi(3840, 2160, 27) / ppi(2560, 1440, 27), 1.5)
assert (3840 * 2160) / (2560 * 1440) == 2.25
assert (3840 / 1.5, 2160 / 1.5) == (2560, 1440)
print("7 checks passed")
```

Spiele können unabhängig von der Desktop-Skalierung eigene Renderauflösungen oder interne Skalen haben. 2,25-mal so viele gerenderte Pixel bedeuten nicht, dass die Bildrate exakt umgekehrt proportional ist. Engine, Grafikeinstellungen, GPU und Upscaling sind weitere Faktoren.

## 4. Drei Minuten Vergleich vor dem Kauf

1. Aktuelle Bildschirmgröße, empfohlene native Auflösung und OS-Skalierung notieren.
2. Dasselbe Browserdokument und dieselbe Tabelle öffnen. Empfohlene Auflösung behalten, nur eine unterstützte Skalierungsstufe oder Textgröße ändern. Ursprüngliche Einstellung merken und wiederherstellen können.
3. Vom üblichen Sitzplatz Lesbarkeit, sichtbare Spalten und Fenster sowie Darstellungsprobleme vergleichen; danach zurückstellen. Wenn möglich, dieselben Aufgaben auf einem Kandidatenmonitor prüfen.

Drei Minuten sind ein Beispielablauf, kein Gerätetest. Gewünschte Fläche und angenehme Textgröße zuerst klären, dann Pixeldichte vergleichen statt allein nach dem 4K-Label zu entscheiden. Offizielle Quellen am 1. Januar 2027 geprüft. Keine Empfehlung oder Garantie einzelner Produkte, Preise oder Gesundheitswirkungen.
