---
title: "30 Sekunden vor einer QR-Zahlung: drei Prüfungen bei Parken, Speisekarten und Lieferungen"
description: "Ein QR-Code belegt keine offizielle Website. Vor Zahlung oder Anmeldung Herkunft, Adressvorschau und unabhängigen Bestätigungsweg prüfen."
date: "2026-12-31 17:35:00 +0900"
permalink: "/de/columns/2026/12/31/qr-payment-three-checks/"
category: "Digitale Sicherheit im Alltag"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2026/12/31/qr-payment-three-checks/"
image: "/assets/images/qr-payment-three-checks-de.svg"
image_alt: "Entscheidungsfolge: Herkunft prüfen, Adresse ansehen, offiziell unabhängig bestätigen, fortfahren oder abbrechen."
image_caption: "Eigene redaktionelle Entscheidungsgrafik, kein echter QR-Code oder Zahlungsbildschirm."
sources:
  - title: "FTC — See a QR code parked somewhere?"
    url: "https://consumer.ftc.gov/consumer-alerts/2026/09/see-qr-code-parked-somewhere-dont-scan-ityet"
    note: "US-Verbraucherwarnung, September 2026."
  - title: "FTC — Scammers hide harmful links in QR codes"
    url: "https://consumer.ftc.gov/consumer-alerts/2023/12/scammers-hide-harmful-links-qr-codes-steal-your-information"
    note: "US-Verbraucherwarnung, Dezember 2023."
  - title: "Chromium Blog — An Update on the Lock Icon"
    url: "https://blog.chromium.org/2023/05/an-update-on-lock-icon.html"
    note: "Offizielle Erklärung des Chrome-Sicherheitsteams, Mai 2023."
---
QR-Codes auf Parkschildern, Speisekarten und Lieferhinweisen erleichtern den Zugang zu Informationen. Sie sind kein Echtheitszeichen des Betreibers. Im September 2026 warnte die US-Verbraucherschutzbehörde FTC erneut vor ausgetauschten QR-Codes für Parkgebühren. [1] Daraus leiten wir eine unabhängige Prüfroutine vor Zahlung oder Anmeldung ab. Berichte der US-Behörde belegen keine Häufigkeit in Deutschland, Korea oder anderen Ländern.

## 1. Ort und geforderte Handlung trennen

| Situation | Erster Schritt |
|---|---|
| Speisekarte | Personal nach der offiziellen Karte fragen. Abbrechen, wenn bloßes Ansehen Kartenangaben oder Anmeldung verlangt. |
| Parkgebühr | Auf überklebte Schilder achten und die unabhängig geprüfte App, Website oder den Automaten des Betreibers benutzen. |
| Unerwartete Liefernachricht | Nicht über die Nachricht zugreifen; vertraute Liefer-App oder Bestellverlauf prüfen. |

Die FTC beschreibt ausgetauschte Parkcodes sowie Nachrichten über angeblich plötzlich auftretende Liefer- oder Kontoprobleme. [1][2] Ein äußerlich unauffälliger Code ist nicht automatisch sicher.

## 2. Adresse vor dem Öffnen prüfen

Den von Kamera oder QR-Leser angezeigten Link ansehen. Fehlt die Vorschau oder lässt sich eine Kurzadresse nicht überprüfen, diesen Weg meiden. Die folgenden Beispiele sind **reine Textübungen mit reservierten .example-Domains**, keine funktionierenden Ziele.

`https://parking.example/pay` — angenommen, parking.example ist die bereits bekannte offizielle Domain.

`https://parking.example-check.example/pay` — der vollständige Host ist anders. Ein bekanntes Textstück beweist nicht die Identität des Betreibers.

HTTPS beschreibt eine verschlüsselte Verbindung, garantiert aber weder einen vertrauenswürdigen Betreiber noch eine rechtmäßige Transaktion. [3] Bis zur Zahlung kann sich die Adresse ändern; eine Adressprüfung allein genügt daher nicht zur Freigabe.

## 3. Vor der Zahlung unabhängig bestätigen

Nicht die im QR angegebene Nummer oder den Link nutzen, sondern frühere Zahlungsbelege, die etablierte App, das Personal oder eine zuvor geprüfte offizielle Website. Dort Betreibername, Bestellung oder Parkvorgang und Betrag abgleichen. Bei jeder Abweichung abbrechen. Zeitdruck ist kein Grund, auf die Prüfung zu verzichten.

## 4. Wenn die Seite bereits geöffnet wurde

Unterscheiden, ob nur eine Seite geöffnet, persönliche Daten eingegeben, eine App installiert oder eine Zahlung abgeschlossen wurde. Die verdächtige Seite schließen, nichts weiter eingeben oder installieren. Bei eingegebenem Passwort dieses über die offizielle Website ändern, ebenso auf anderen Konten mit demselben Passwort, und Mehrfaktor-Authentifizierung aktivieren. Bei übermittelten Kartendaten oder unbekannten Transaktionen umgehend Kartenaussteller oder Finanzinstitut über deren offizielle Kontaktdaten kontaktieren. Regionale Meldewege bei den örtlich zuständigen Stellen prüfen. [1][2]

**Ziel der 30-Sekunden-Prüfung:** Sie verspricht kein Sicherheitsurteil innerhalb von 30 Sekunden. Sie schafft eine Pause, um Herkunft, Adresse und unabhängigen Weg zu prüfen. Wenn das nicht gelingt, mehr Zeit nehmen oder anders bezahlen.
