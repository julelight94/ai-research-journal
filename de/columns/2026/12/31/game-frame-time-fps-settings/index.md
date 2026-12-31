---
layout: localized-post
lang: de
translation_of: /columns/2026/12/31/game-frame-time-fps-settings/
title: "Warum ruckelt ein Spiel bei 60 FPS? Grafikeinstellungen mit Framezeiten wählen"
description: "Gleiche Durchschnitts-FPS bei verschiedenen Frameabständen vergleichen und Grafikoptionen sowie FPS-Limits in reproduzierbaren 60-Sekunden-Läufen testen."
date: 2026-12-31 13:35:00 +0900
permalink: /de/columns/2026/12/31/game-frame-time-fps-settings/
category: "PC-Spieleleistung"
section: game
image: "/assets/images/game-frame-time-fps-settings-de.svg"
image_alt: "Über 50 ms hat A drei gleichmäßige Abstände von etwa 16,67 ms, B hat 10, 10 und 30 ms. Beide erreichen im Mittel 60 FPS, B enthält eine längere Lücke."
image_caption: "Eigene synthetische Berechnung, kein gemessener Spiele- oder Hardwarebenchmark."
sources:
  - title: "PresentMon-Dokumentation — Messmetriken"
    url: "https://github.com/GameTechDev/PresentMon/blob/main/README-CaptureApplication.md"
    note: "Definitionen der PresentMon-Metriken für Ausgabe- und Anzeigeintervalle, geprüft am 31.12.2026."
  - title: "Microsoft Learn — Frame-Pacing-Beispiel"
    url: "https://learn.microsoft.com/en-us/samples/microsoft/xbox-gdk-samples/framepacing/"
    note: "Entwicklerbeispiel zu CPU, GPU, Puffern und Frameplanung, veröffentlicht am 14.09.2026."
  - title: "AMD — FreeSync-Technologie-FAQ"
    url: "https://www.amd.com/en/products/graphics/technologies/freesync.html"
    note: "Hersteller-FAQ zu VRR, Tearing und FPS-Begrenzung, geprüft am 31.12.2026."
  - title: "NVIDIA Developer — Streamline SDK Framegenerierung"
    url: "https://developer.nvidia.com/rtx/streamline/get-started"
    note: "Entwicklererklärung zu Framegenerierung, Present-Aufrufen und unterschiedlichen FPS-Messungen, geprüft am 31.12.2026."
---
Ein Spiel kann durchschnittlich 60 FPS anzeigen und dennoch beim Drehen der Kamera kurz ruckeln. Durchschnitts-FPS ergeben sich aus der Bildanzahl geteilt durch die Dauer des gesamten Messintervalls. **Wie gleichmäßig die Bildabstände sind**, ist eine andere Frage.

## 1. Gleicher Durchschnitt, verschiedene Abstände

Bei 60 FPS beträgt der ideale gleichmäßige Frameabstand 1.000 ÷ 60 ≈ 16,67 ms. Bei 120 FPS sind es etwa 8,33 ms, bei 30 FPS etwa 33,33 ms. Vergleichen wir zwei hypothetische Sequenzen.

| Sequenz | Drei aufeinanderfolgende Abstände (ms) | Gesamt | Durchschnitts-FPS |
|---|---|---:|---:|
| A | 50/3, 50/3, 50/3 | 50 ms | 60 |
| B | 10, 10, 30 | 50 ms | 60 |

Beide ergeben drei Abstände ÷ 0,05 Sekunden = 60 FPS. Bei B dauert der dritte Abstand 30 ms, wodurch die Bewegung unregelmäßiger wirken kann. Grafik und Tabelle sind konstruierte Beispiele, keine Messwerte aus einem Spiel.

Die offizielle PresentMon-Dokumentation unterscheidet die Zeit zwischen Present-Aufrufen der Anwendung von der Zeit zwischen tatsächlichen Anzeigewechseln.[1] Prüfe die Definition der Framezeit im verwendeten Tool. Microsofts Frame-Pacing-Beispiel zeigt, wie CPU- und GPU-Arbeit, Puffer und Ausgabepositionierung gemeinsam Bildrate und Latenz beeinflussen.[2]

## 2. Nach Einstellungsänderungen dieselbe Szene je 60 Sekunden messen

1. Ort im Spiel, Auflösung, Treiberversion und Kamerapfad notieren.
2. Nach Laden und anfänglicher Shader-Vorbereitung den gleichen Pfad dreimal je 60 Sekunden ausführen. Auch ein reproduzierbarer integrierter Benchmark ist geeignet.
3. Durchschnitts-FPS, das Diagramm derselben Framezeit-Metrik und die Zahl langer Abstände (z. B. über 33,33 ms) notieren. Falls unterstützt, auch das 95. Perzentil der Framezeit erfassen; niedrigere Werte sprechen für kürzere lange Abstände.
4. Nur eine Option ändern, etwa Auflösung, Schatten oder FPS-Limit, und erneut messen. Auch die anspruchsvollste reale Kampfszene prüfen.

Bei angestrebten 60 FPS sollten längere Lücken wie 30 ms nicht im Durchschnitt untergehen. CPU- und GPU-Kosten hängen vom Spiel und der Einstellung ab. Ein FPS-Limit kann helfen, eine dauerhaft erreichbare statt einer maximalen Bildrate zu halten, behebt aber nicht automatisch die Ruckelursache.

## 3. Bildwiederholrate und Framegenerierung unterscheiden

Hz bezeichnet die Aktualisierungshäufigkeit des Displays, FPS die Bildrate. Variable Bildwiederholrate (VRR) kann auf unterstützten Systemen Anzeigeaktualisierungen auf eingehende Frames abstimmen und Tearing oder ungleichmäßige Darstellung reduzieren. Das hängt vom unterstützten Bereich und den Einstellungen ab und entfernt nicht die langsame Spielverarbeitung selbst.[3]

Framegenerierung fügt Zwischenbilder hinzu, wodurch sich die von der Game Engine produzierte Bildrate von der zur Anzeige übergebenen Bildrate unterscheiden kann. Auch die NVIDIA-Entwicklerdokumentation erläutert unterschiedliche FPS-Messungen je nach Tool.[4] Ergebnisse mit ein- und ausgeschalteter Framegenerierung getrennt dokumentieren und, wenn möglich, angezeigte FPS mit der Eingabereaktion vergleichen. Der Frameabstand ist nicht gleich der gesamten Eingabe-bis-Anzeige-Latenz.

Es geht nicht darum, stets die höchste FPS-Anzeige oder die niedrigste Grafikqualität zu wählen. Ein Vergleich von Framezeiten und Reaktion in derselben Szene hilft, angenehmere Einstellungen für das eigene Spiel zu finden.
