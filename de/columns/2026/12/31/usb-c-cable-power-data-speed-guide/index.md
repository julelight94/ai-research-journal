---
title: "Überträgt ein 240-W-USB-C®-Kabel schneller? Drei Prüfungen für Laden, Daten und Monitor"
description: "Leistungsangabe und Datenrate getrennt prüfen, theoretische Übertragungszeit für 10 GB berechnen und nach benötigten Funktionen auswählen."
date: 2026-12-31 21:35:00 +0900
permalink: "/de/columns/2026/12/31/usb-c-cable-power-data-speed-guide/"
category: "Alltags-IT-Ratgeber"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2026/12/31/usb-c-cable-power-data-speed-guide/"
image: "/assets/images/usb-c-cable-power-data-speed-guide-de.svg"
image_alt: "Fiktiv: A 240 W und 480 Mbit/s, theoretische Untergrenze für 10 GB ca. 166,7 s; B 60 W und 5 Gbit/s, 16 s."
image_caption: "Eigene fiktive Daten und idealisierte Berechnung, keine Produktmessung oder Zertifizierungslogos."
sources:
  - title: "USB-IF — Cables and Connectors"
    url: "https://usb.org/cable_connector"
    note: "Aktuelle Zertifizierungsmarkierung sowie Leistungs-/Datenanforderungen, geprüft 31.12.2026."
  - title: "USB-IF — USB Charger (USB Power Delivery)"
    url: "https://www.usb.org/usb-charger-pd"
    note: "USB-PD-Aushandlung und Erweiterung von 100 auf 240 W."
  - title: "USB-IF — USB Type-C Cable Logo Usage Guidelines (2024-09-03)"
    url: "https://www.usb.org/sites/default/files/usb_type-c_cable_logo_usage_guidelines_20240903.pdf"
    note: "PDF 2024, Ausnahmen für USB-2.0-Leistungsmarkierungen."
  - title: "VESA — DisplayPort FAQ"
    url: "https://www.displayport.org/faq/"
    note: "DisplayPort Alt Mode und kompatible Geräte/Verbindungen."
---
Beim Kauf eines USB-C-Kabels kann die große Zahl 240 W den Eindruck schnellerer Dateiübertragung erwecken. W ist jedoch elektrische Leistung, Mbit/s oder Gbit/s die Datensignalrate. Steckerform, Leistung und Datenrate sind getrennt zu prüfen. Grundlage sind offizielle USB-IF- und VESA-Materialien, keine Markenempfehlung.

## 1. Was aktuelle Zertifizierungsmarkierungen bedeuten

Das USB-IF-Zertifizierungsprogramm für USB-C-zu-USB-C-Kabel verlangt die Angabe der Leistungsfähigkeit mit 60 W oder 240 W. USB-2.0-High-Speed-Kabel (bis 480 Mbit/s) müssen die Datenrate nicht auf der Leistungsmarkierung angeben; andere erfasste Kabel tragen auch die unterstützte Datenrate. [1][3] Ein 240-W-Kabel kann daher nur 480 Mbit/s unterstützen.

Das sind Kennzeichnungsanforderungen des Zertifizierungsprogramms, keine Garantie für Echtheit oder Funktion jedes Kabels anhand des Aussehens. Vor USB PD 3.1 spezifizierte USB-IF eine Lösung bis 100 W. [2] Ein vorhandenes, korrekt spezifiziertes 100-W-Kabel ist nicht allein wegen einer anderen Kennzeichnung unbrauchbar oder gefährlich. Tatsächliche Produktspezifikation und Kompatibilität prüfen.

## 2. Fiktive Übertragung von 10 GB

Angenommen, 10 GB (1 GB=1 Milliarde Byte) werden über zwei fiktive Kabel übertragen. Ein Byte sind acht Bit, also insgesamt 80 Milliarden Bit.

| Fiktives Kabel | Nennleistung | Signalrate | Theoretische Mindestzeit |
|---|---:|---:|---:|
| A | 240 W | 480 Mbit/s | 166,7 s |
| B | 60 W | 5 Gbit/s | 16 s |

A: 80.000.000.000 / 480.000.000 ≈ 166,7 s. B: 80.000.000.000 / 5.000.000.000 = 16 s. Das Signalratenverhältnis liegt bei etwa 10,42. Die Rechnung behandelt nominelle Signalraten wie Nutzdatenraten und ergibt eine ideale Untergrenze, keine gemessenen Produktwerte. Signalcodierung, Protokoll, Speicher, beide Ports und Controller beeinflussen die tatsächliche Kopierzeit.

## 3. Laden und Bildausgabe separat prüfen

- **Laden:** USB PD handelt zwischen kompatiblen Geräten und Stromversorgung eine Leistungsstufe aus. [2] Auch bei 240-W-Kabeln hängt die tatsächliche Leistung von gemeinsamen Fähigkeiten von Ladegerät, Gerät und Kabel sowie vom Gerätezustand ab. Die hohe Zahl garantiert keine feste Ladegeschwindigkeit.
- **Dateien kopieren:** Beide Ports und das Kabel müssen die benötigte Datenrate unterstützen. Bei einer externen SSD die empfohlene Schnittstelle in den technischen Daten prüfen.
- **Monitor:** Video über USB-C, etwa der DisplayPort Alt Mode, setzt Unterstützung durch Geräte und Verbindungskonfiguration voraus. [4] Steckerform oder hohe Nennleistung beweisen keine bestimmte Bildfunktion. Benötigte Auflösung, Bildwiederholrate und geeignetes Kabel oder Adapter separat prüfen.

## 4. Vor dem Kauf drei Anforderungen aufschreiben

Maximale Ladeanforderung, benötigte Datenrate und Monitoranschluss getrennt notieren. Beim Anschluss nur von Ladegerät und Smartphone, einer großen SSD oder eines Notebooks an einen Monitor ergeben sich unterschiedliche Prioritäten. Bestätigt die Produktbeschreibung nicht alle benötigten Funktionen, nicht aus der Form ableiten. Erfüllt ein vorhandenes Kabel den Zweck, muss kein neues gekauft werden.

USB-C und USB Type-C sind eingetragene Marken des USB Implementers Forum. Die redaktionelle Grafik verwendet keine USB-IF-Zertifizierungslogos.
