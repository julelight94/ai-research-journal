---
title: "Pourquoi une réunion hebdomadaire se décale-t-elle d'une heure ?"
description: "Distinguer une récurrence fixée à l'heure locale de l'organisateur et une récurrence fixée en UTC."
date: 2027-01-02 08:35:00 +0900
permalink: "/fr/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
category: "Vie numérique"
section: life
life_topic: "가전·IT"
tags: ["Calendar", "Time Zone", "DST", "Recurrence"]
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
image: "/assets/images/recurring-calendar-event-time-zone-dst-fr.svg"
image_alt: "Exemple fictif 2027 : NY 9h donne Séoul 23→22h ; UTC 14h donne NY 9→10h."
image_caption: "Comparaison originale des fuseaux · pas de réunion réelle"
sources:
  - title: "RFC Editor — RFC 5545 iCalendar"
    url: "https://www.rfc-editor.org/rfc/rfc5545.html"
    note: "Exemples de récurrence iCalendar, TZID"
  - title: "Google Calendar — Use Google Calendar in different time zones"
    url: "https://support.google.com/calendar/answer/37064?hl=en"
    note: "Aide officielle du fuseau d'événement"
  - title: "IANA — Time Zones"
    url: "https://www.iana.org/time-zones"
    note: "Mises à jour des règles régionales"
---
Un groupe d'étude à l'étranger ou une réunion à distance peut rester à la même heure locale chaque lundi tout en se décalant d'une heure dans votre calendrier. Ce n'est pas forcément une erreur. Tout dépend de la référence de la récurrence.

## Deux règles de récurrence

Si l'organisateur souhaite commencer chaque semaine à 9h à New York, la référence est l'heure locale associée au fuseau de New York. Lorsque l'heure d'été (DST) change, l'heure UTC peut varier. Si l'on fixe plutôt 14h UTC chaque semaine, l'heure UTC reste constante mais l'heure locale new-yorkaise peut changer.

Les exemples de récurrence du standard iCalendar RFC 5545 illustrent le maintien de l'heure locale dans une région identifiée par TZID. L'aide officielle Google Calendar explique le choix du fuseau par événement. La base IANA est actualisée lors de changements des décalages régionaux et des règles d'heure d'été. [1–3]

## Deux lundis fictifs en mars 2027

| Référence | Date | New York | UTC | Séoul |
|---|---|---:|---:|---:|
| New York 09:00 | 8/3 | 09:00 | 14:00 | 23:00 |
| New York 09:00 | 15/3 | 09:00 | 13:00 | 22:00 |
| UTC 14:00 | 8/3 | 09:00 | 14:00 | 23:00 |
| UTC 14:00 | 15/3 | 10:00 | 14:00 | 23:00 |

En supposant ces lundis de part et d'autre du passage new-yorkais d'UTC−5 à UTC−4, la première règle avance l'heure de Séoul d'une heure ; la seconde retarde celle de New York d'une heure. Les quatre horaires ont été vérifiés indépendamment avec Python zoneinfo. Ce n'est pas un essai de réunion ou de compte de calendrier réel ; les futures règles peuvent changer.



## Trois minutes avant l'invitation

1. Confirmez la référence auprès de l'organisateur : heure locale fixe d'une ville ou heure UTC fixe. Précisez la région, par exemple New York, plutôt qu'une simple abréviation de décalage comme EST.
2. Vérifiez le fuseau de l'événement et la règle de répétition. Modifier le fuseau d'affichage n'est pas modifier la référence de la récurrence. Obtenez l'accord des participants avant de modifier une invitation existante.
3. Utilisez des événements fictifs privés sans véritables invités pour vérifier deux occurrences autour du changement d'heure. Le comportement peut varier selon l'application et les réglages. Avant de voyager, revérifiez l'heure et la date affichées à destination.

L'essentiel est de décider quelle horloge doit garder la même heure. Ajouter ville de référence, heure et date à la description aide chacun à contrôler son affichage local.
