---
title: "Why do Excel and Sheets daily reports disagree by a day?"
description: "Keep the original offset-bearing timestamps, convert to the reporting time zone, then group by date."
permalink: "/en/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
category: "Work automation guide"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
image: "/assets/images/spreadsheet-timezone-daily-report-boundary-en.svg"
image_alt: "UTC report: Dec 31 3 events, Jan 1 0 events. Seoul report: Dec 31 1 events, Jan 1 2 events. Three fictional records · checked example"
image_caption: "Three fictional records · checked example"
date: 2027-01-01 19:35:00 +0900
sources:
  - title: "Google — Set a spreadsheet’s location & calculation settings"
    url: "https://support.google.com/docs/answer/58515?hl=en"
    note: "Shared spreadsheet locale/time zone."
  - title: "Microsoft — DateTimeZone.FromText"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-fromtext"
    note: "Parse text with offset."
  - title: "Microsoft — DateTimeZone.SwitchZone"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-switchzone"
    note: "Convert fixed offset."
  - title: "Python — zoneinfo: IANA time zone support"
    url: "https://docs.python.org/3/library/zoneinfo.html"
    note: "IANA rules and data sources."
---

When two daily reports derived from the same order or work log disagree, check the time zone used to define dates before assuming records are missing. Midnight does not arrive simultaneously everywhere.

## Displaying a date differs from defining a reporting day

An original date-time with a UTC offset identifies an instant. Preserve it, convert it to the reporting time zone, then extract the date. Assuming a timestamp with no offset is UTC, or taking the first ten characters of the raw string, can assign events to the wrong day.

Google Sheets' official help explains that the file's locale and time zone settings apply across the spreadsheet. Do not assume changing settings will restore the meaning or missing offsets of every previously imported timestamp. Test on a copy before altering shared settings. [1]

## The year-end boundary

Convert three fictional records to UTC and Seoul (UTC+09:00). Assume each row has a distinct event ID.

| ID | Original time | UTC | Seoul |
|---|---|---|---|
| A | 12/31 14:59 +00:00 | 12/31 14:59 | 12/31 23:59 |
| B | 12/31 15:00 +00:00 | 12/31 15:00 | 01/01 00:00 |
| C | 01/01 00:01 +09:00 | 12/31 15:01 | 01/01 00:01 |

December 31 is in 2026 and January 1 in 2027. UTC groups all three on December 31; Seoul groups one on December 31 and two on January 1. Both total three. Records are not missing; the definition of a reporting day differs.



## Check the calculation and apply it to work

This Python 3.9+ example converts ISO timestamps with offsets and counts them by date. IANA time zone data must be available. [4]

```python
from collections import Counter
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

rows = [
    "2026-12-31T14:59:00+00:00",
    "2026-12-31T15:00:00+00:00",
    "2027-01-01T00:01:00+09:00",
]
def counts(zone):
    result = Counter()
    for raw in rows:
        t = datetime.fromisoformat(raw)
        if t.tzinfo is None:
            raise ValueError("Missing offset")
        result[t.astimezone(zone).date().isoformat()] += 1
    return dict(result)

assert counts(timezone.utc) == {"2026-12-31": 3}
assert counts(ZoneInfo("Asia/Seoul")) == {
    "2026-12-31": 1, "2027-01-01": 2
}
print(counts(timezone.utc), counts(ZoneInfo("Asia/Seoul")) )
```

Power Query's DateTimeZone.FromText parses offset-bearing text as a datetimezone, and DateTimeZone.SwitchZone adjusts its clock time to the specified offset. This is useful for a reporting offset such as Seoul's +09:00. A fixed offset does not provide regional daylight-saving transition rules. For other regions or historical/future schedules, review the named-zone rules and data version. [2][3][4]

Keep separate columns for raw strings, converted UTC, reporting time zone and local date. Classify rows missing an offset as errors rather than guessing. Verify date counts and the overall count with test events just before, at and after midnight before actual automation. This is fictional editorial data, not a result from operating a real workplace system or spreadsheet.
