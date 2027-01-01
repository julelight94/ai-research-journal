---
title: "Bluetooth-Audio: Warum Lippenbewegungen passen, Spieltöne aber spät kommen"
description: "Reaktionszeit von Eingabe bis Ton und relativen Bild-Ton-Versatz unterscheiden."
date: 2027-01-02 05:35:00 +0900
permalink: "/de/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
category: "Digitaler Alltag"
section: life
life_topic: "가전·IT"
tags: ["Bluetooth", "Audio", "Latency", "Gaming"]
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
image: "/assets/images/bluetooth-audio-latency-lip-sync-game-response-de.svg"
image_alt: "Fiktiv: Bild 50ms, Ton 170ms; Bild um 120ms verzögert, beide bei 170ms."
image_caption: "Eigene illustrative Zeitleiste · keine Messung"
sources:
  - title: "Android Developers — Audio latency"
    url: "https://developer.android.com/ndk/guides/audio/audio-latency"
    note: "Definitionen und Messgrenzen"
  - title: "Bluetooth SIG — Core 6.0 feature overview"
    url: "https://www.bluetooth.com/core-specification-6-feature-overview/"
    note: "Core 6.0 Übersicht, ISOAL-Verbesserung"
  - title: "Bluetooth SIG — Improving latency and broadening audio horizons with Bluetooth LE Audio"
    url: "https://www.bluetooth.com/blog/improving-latency-and-broadening-audio-horizons-with-le-audio/"
    note: "Technisches LE-Audio-Interview, keine Produktmessung"
---
Bei einem Video können Stimme und Lippenbewegung passen, während im Rhythmusspiel der Ton nach dem Tastendruck verspätet wirkt. Hier werden unterschiedliche Verzögerungen beurteilt. Vor einem Kopfhörerwechsel sollte man sie trennen.

## Zwei Arten von Zeit

Die Bild-Ton-Synchronität betrachtet den relativen Versatz zweier Signale. Die Zeit von der Eingabe bis zum Ton umfasst dagegen Eingabeübermittlung, App-Verarbeitung und Audioausgabeweg. Die Android-Entwicklerdokumentation unterscheidet Eingabe-, Ausgabe-, Umlauf- und Touch-Latenz. Eine gemessene Mikrofon-Lautsprecher-Umlaufzeit ist nicht direkt die Ausgabelatenz eines Ohrhörers. [1]

Die technische Übersicht der Bluetooth SIG erläutert, wie Kodierung, Übertragung und Empfang von Audioframes zur Verzögerung beitragen können. Synchronisierte LE-Audio-Übertragung und die Framing-Verbesserung in Core 6.0 können einschlägige Verzögerungen senken. Eine Versionsbezeichnung allein garantiert aber keine tatsächliche Reaktionszeit für alle Produkte und Apps. [2,3]

## Fiktive Zeitleiste: null Versatz ist nicht null Verzögerung

Der Tastendruck sei bei 0ms. Reagiert das Bild bei 50ms und ertönt der Ton bei 170ms, liegt der Ton 120ms hinter dem Bild. Verzögert man nur das Bild um weitere 120ms, treffen beide bei 170ms zusammen; der relative Versatz ist null. Von Eingabe bis Ton vergehen jedoch weiterhin 170ms und das Bild reagiert später.

Ein aufgezeichnetes Video kann seine Bild- und Tonpräsentation zeitlich anpassen. Ein interaktives Spiel kann zukünftige Eingaben nicht im Voraus abspielen. Gute Videosynchronität bedeutet deshalb nicht automatisch gute Spielreaktion. Dieses einfache Modell wurde per Code überprüft; die Zahlen sind weder Messwerte eines Bluetooth-Produkts noch empfohlene Toleranzen.



## Drei Minuten Vergleich vor dem Kauf

1. Auf demselben Gerät bei einem vertrauten kurzen Video Lippenbewegungen und Ton vergleichen. Daraus keinen Wert für Spiellatenz ableiten.
2. Im Trainingsmodus eines lokalen Spiels wiederholt eine Taste drücken, die sofort einen Effektton auslöst. Falls möglich eingebaute Lautsprecher, Kabelausgabe und Bluetooth bei gleicher Szene, App und Lautstärkebedingung vergleichen. Es ist ein subjektiver Reaktionstest.
3. Falls Spiel oder Gerät eine latenzarme Einstellung bieten, nur eine Sache pro Durchgang ändern und den Unterschied notieren, damit die Ausgangseinstellung wiederherstellbar bleibt. Verbindungsstabilität und Klangqualität mitbeurteilen. Bei einer Handyaufnahme des relativen Bild-Ton-Versatzes können die Verzögerungen des Aufnahmegeräts einfließen; das ist keine präzise absolute Latenzmessung.

Beim Video zählt relative Synchronität, beim interaktiven Spiel die Reaktion. Vergleiche den tatsächlich genutzten Verbindungsweg und die App, nicht nur Produkt- oder Codec-Namen.
