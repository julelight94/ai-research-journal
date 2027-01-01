---
title: "Warum verschiebt sich ein wöchentlicher Termin um eine Stunde?"
description: "Wiederholung mit lokaler Veranstalterzeit von einer festen UTC-Zeit unterscheiden."
date: 2027-01-02 08:35:00 +0900
permalink: "/de/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
category: "Digitaler Alltag"
section: life
life_topic: "가전·IT"
tags: ["Calendar", "Time Zone", "DST", "Recurrence"]
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
image: "/assets/images/recurring-calendar-event-time-zone-dst-de.svg"
image_alt: "Fiktiv 2027: NY 9 Uhr ergibt Seoul 23→22 Uhr; UTC 14 ergibt NY 9→10 Uhr."
image_caption: "Eigener Zeitzonenvergleich · kein echter Termin"
sources:
  - title: "RFC Editor — RFC 5545 iCalendar"
    url: "https://www.rfc-editor.org/rfc/rfc5545.html"
    note: "iCalendar-Wiederholungsbeispiele, TZID"
  - title: "Google Calendar — Use Google Calendar in different time zones"
    url: "https://support.google.com/calendar/answer/37064?hl=en"
    note: "Offizielle Hilfe zur Terminzeitzone"
  - title: "IANA — Time Zones"
    url: "https://www.iana.org/time-zones"
    note: "Aktualisierung regionaler Zeitzonenregeln"
---
Eine internationale Lerngruppe oder Videokonferenz kann jeden Montag zur gleichen Ortszeit stattfinden und trotzdem in deinem Kalender um eine Stunde wandern. Das muss kein Fehler sein. Entscheidend ist die Zeitbasis der Terminserie.

## Zwei Wiederholungsregeln

Möchte der Veranstalter jede Woche um 9 Uhr New Yorker Zeit beginnen, ist die lokale Uhrzeit mit der Zeitzone New York verknüpft. Bei der Sommerzeitumstellung kann sich die UTC-Zeit ändern. Wird dagegen jede Woche 14:00 UTC festgelegt, bleibt UTC gleich, während sich die lokale New Yorker Zeit verschieben kann.

Die Wiederholungsbeispiele im iCalendar-Standard RFC 5545 zeigen, wie die Ortszeit einer per TZID bezeichneten Region erhalten bleibt. Die offizielle Google-Kalender-Hilfe erklärt die Zeitzonenauswahl pro Termin. Die IANA-Zeitzonendatenbank wird bei Änderungen regionaler Offsets und Sommerzeitregeln aktualisiert. [1–3]

## Zwei fiktive Montage im März 2027

| Bezug | Datum | New York | UTC | Seoul |
|---|---|---:|---:|---:|
| New York 09:00 | 8.3. | 09:00 | 14:00 | 23:00 |
| New York 09:00 | 15.3. | 09:00 | 13:00 | 22:00 |
| UTC 14:00 | 8.3. | 09:00 | 14:00 | 23:00 |
| UTC 14:00 | 15.3. | 10:00 | 14:00 | 23:00 |

Unter der Annahme, dass diese Montage vor und nach New Yorks Wechsel von UTC−5 zu UTC−4 liegen, rückt Seoul beim ersten Modell eine Stunde vor und New York beim zweiten Modell eine Stunde nach hinten. Alle vier Zeiten wurden unabhängig mit Python zoneinfo geprüft. Kein echter Termin oder Kalenderaccount wurde getestet; künftige Zeitzonenregeln können sich ändern.



## Drei Minuten vor dem Einladen

1. Beim Veranstalter den Bezug klären: feste Ortszeit einer Stadt oder feste UTC-Zeit? Eine Region wie New York angeben, nicht nur eine Offset-Abkürzung wie EST.
2. Zeitzone des konkreten Termins und Wiederholungsregel prüfen. Die Anzeigezeitzone zu ändern ist etwas anderes als die Zeitbasis der Serie. Vor Änderung einer bestehenden Einladung mit den Teilnehmern abstimmen.
3. Zwei Termine um die Zeitumstellung anhand fiktiver privater Testtermine ohne echte Eingeladene prüfen. Verhalten variiert möglicherweise nach App und Einstellungen. Vor einer Reise auch angezeigte Uhrzeit und Datum am Zielort prüfen.

Wessen Uhr konstant bleiben soll, ist die wichtigste Frage. Bezugsstadt, Uhrzeit und Datum in der Beschreibung erleichtern die Kontrolle der lokalen Kalenderanzeige.
