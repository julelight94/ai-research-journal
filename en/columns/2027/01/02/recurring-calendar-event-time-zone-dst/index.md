---
title: "Why does a weekly meeting move by one hour?"
description: "Distinguish a recurring event anchored to the organizer's local time from one anchored to UTC."
date: 2027-01-02 08:35:00 +0900
permalink: "/en/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
category: "Digital life"
section: life
life_topic: "가전·IT"
tags: ["Calendar", "Time Zone", "DST", "Recurrence"]
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
image: "/assets/images/recurring-calendar-event-time-zone-dst-en.svg"
image_alt: "Fictional 2027 schedule: NY 9 means Seoul 23→22; UTC 14 means NY 9→10."
image_caption: "Original time-zone comparison · not a real meeting"
sources:
  - title: "RFC Editor — RFC 5545 iCalendar"
    url: "https://www.rfc-editor.org/rfc/rfc5545.html"
    note: "iCalendar recurring-event examples, TZID"
  - title: "Google Calendar — Use Google Calendar in different time zones"
    url: "https://support.google.com/calendar/answer/37064?hl=en"
    note: "Official per-event time zone help"
  - title: "IANA — Time Zones"
    url: "https://www.iana.org/time-zones"
    note: "Regional time-zone rule updates"
---
An overseas study group or remote meeting can stay at the same local time every Monday while moving by an hour in your calendar. This is not necessarily an error. It depends on which location or time reference anchors the recurring event.

## Two recurrence rules

If the organizer wants 9 AM New York time every week, the anchor is the local clock time associated with New York's time zone. When daylight saving time (DST) changes, its UTC time may change. If instead the anchor is 14:00 UTC each week, UTC stays fixed but New York's local time can shift.

Recurrence examples in iCalendar standard RFC 5545 show local times maintained in a region identified by TZID. Google Calendar's official help explains that an event can have a selected time zone. The IANA time-zone database is updated when regional offsets and DST rules change. [1–3]

## Two fictional Mondays in March 2027

| Anchor | Date | New York | UTC | Seoul |
|---|---|---:|---:|---:|
| New York 09:00 | Mar 8 | 09:00 | 14:00 | 23:00 |
| New York 09:00 | Mar 15 | 09:00 | 13:00 | 22:00 |
| UTC 14:00 | Mar 8 | 09:00 | 14:00 | 23:00 |
| UTC 14:00 | Mar 15 | 10:00 | 14:00 | 23:00 |

Assuming these two Mondays straddle New York's change from UTC−5 to UTC−4, the first rule moves Seoul's time one hour earlier, while the second moves New York's time one hour later. We independently checked all four times with Python zoneinfo. This is not a test of a real meeting or calendar account; future time-zone rules can change.



## Three minutes before sending an invitation

1. Confirm the organizer's anchor first: city-local clock time or fixed UTC time. Specify the region, such as New York, rather than relying only on an offset abbreviation like EST.
2. Check the event's own time zone and recurrence rule. Changing the display time zone is not the same as changing the recurrence anchor. Agree with participants before modifying an existing invitation.
3. Use fictional private test events with no real invitees to inspect two occurrences around the DST change. Behavior can vary by app and settings. Before traveling, recheck the displayed time and date in your destination.

The key is deciding whose clock must stay the same. Including the anchor city, time and date in the invitation description makes it easier to check the local calendar display.
