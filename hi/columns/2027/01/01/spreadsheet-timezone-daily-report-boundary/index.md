---
title: "Excel और Google Sheets की दैनिक रिपोर्ट एक दिन अलग क्यों हो सकती हैं?"
description: "ऑफ़सेट वाले मूल टाइमस्टैम्प रखें, रिपोर्ट के समय क्षेत्र में बदलें, फिर तारीख से समूह बनाएँ।"
permalink: "/hi/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
category: "काम ऑटोमेशन गाइड"
section: "life"
layout: "localized-post"
lang: "hi"
translation_of: "/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
image: "/assets/images/spreadsheet-timezone-daily-report-boundary-hi.svg"
image_alt: "UTC रिपोर्ट: 31 दिसंबर 3 घटनाएँ, 1 जनवरी 0 घटनाएँ. सियोल रिपोर्ट: 31 दिसंबर 1 घटनाएँ, 1 जनवरी 2 घटनाएँ. तीन काल्पनिक रिकॉर्ड · जाँचा उदाहरण"
image_caption: "तीन काल्पनिक रिकॉर्ड · जाँचा उदाहरण"
date: 2027-01-01 19:35:00 +0900
sources:
  - title: "Google — Set a spreadsheet’s location & calculation settings"
    url: "https://support.google.com/docs/answer/58515?hl=en"
    note: "साझा शीट के क्षेत्रीय और समय क्षेत्र सेटिंग।"
  - title: "Microsoft — DateTimeZone.FromText"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-fromtext"
    note: "ऑफ़सेट वाले टेक्स्ट को पढ़ना।"
  - title: "Microsoft — DateTimeZone.SwitchZone"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-switchzone"
    note: "स्थिर ऑफ़सेट बदलना।"
  - title: "Python — zoneinfo: IANA time zone support"
    url: "https://docs.python.org/3/library/zoneinfo.html"
    note: "IANA नियम और डेटा स्रोत।"
---

एक ही ऑर्डर या काम लॉग से बनी दो दैनिक रिपोर्ट अलग हों तो रिकॉर्ड गायब मानने से पहले तारीख का समय क्षेत्र जाँचें। दुनिया भर में आधी रात एक साथ नहीं आती।

## तारीख दिखाना और रिपोर्ट का दिन तय करना अलग हैं

UTC ऑफ़सेट सहित मूल तारीख-समय किसी वास्तविक क्षण को पहचानता है। उसे सुरक्षित रखें, रिपोर्ट के समय क्षेत्र में बदलें, फिर तारीख निकालें। बिना ऑफ़सेट के समय को UTC मान लेना या मूल स्ट्रिंग के पहले दस अक्षर लेना घटनाओं को गलत दिन में डाल सकता है।

Google Sheets के आधिकारिक सहायता पृष्ठ में बताया है कि फ़ाइल के क्षेत्रीय और समय क्षेत्र सेटिंग पूरी स्प्रेडशीट पर लागू होते हैं। सेटिंग बदलने से पहले से आयातित हर टाइमस्टैम्प का अर्थ या गायब ऑफ़सेट अपने आप वापस आएगा, ऐसा न मानें। साझा सेटिंग बदलने से पहले कॉपी पर परीक्षण करें। [1]

## नए साल की सीमा

तीन काल्पनिक रिकॉर्ड UTC और सियोल (UTC+09:00) में बदलें। हर पंक्ति की अलग घटना ID मानें।

| ID | मूल समय | UTC | सियोल |
|---|---|---|---|
| A | 12/31 14:59 +00:00 | 12/31 14:59 | 12/31 23:59 |
| B | 12/31 15:00 +00:00 | 12/31 15:00 | 01/01 00:00 |
| C | 01/01 00:01 +09:00 | 12/31 15:01 | 01/01 00:01 |

31 दिसंबर 2026 का है और 1 जनवरी 2027 की। UTC में 31 दिसंबर को तीन घटनाएँ हैं, सियोल में 31 दिसंबर को एक और 1 जनवरी को दो। दोनों में कुल तीन हैं। डेटा गायब नहीं; रिपोर्ट का दिन अलग परिभाषित है।



## गणना जाँचें और काम में लागू करें

Python 3.9+ का उदाहरण ऑफ़सेट वाले ISO टाइमस्टैम्प बदलता और तारीख के अनुसार गिनता है। IANA समय क्षेत्र डेटा उपलब्ध होना चाहिए। [4]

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

Power Query का DateTimeZone.FromText ऑफ़सेट वाली स्ट्रिंग को datetimezone में पढ़ता है, और DateTimeZone.SwitchZone घड़ी के समय को निर्दिष्ट ऑफ़सेट के अनुसार बदलता है। उदाहरणतः सियोल का +09:00 उपयोग कर सकते हैं। स्थिर ऑफ़सेट क्षेत्रीय डेलाइट सेविंग बदलाव के नियम नहीं देता। अन्य क्षेत्र या ऐतिहासिक/भविष्य की तारीख के लिए नाम वाले समय क्षेत्र के नियम और डेटा संस्करण जाँचें। [2][3][4]

मूल स्ट्रिंग, बदला UTC, रिपोर्ट का समय क्षेत्र और स्थानीय तारीख अलग कॉलम में रखें। ऑफ़सेट रहित पंक्ति को अनुमान लगाने के बजाय त्रुटि मानें। वास्तविक ऑटोमेशन से पहले आधी रात के ठीक पहले, ठीक उस समय और बाद की परीक्षण घटनाओं से दैनिक और कुल गिनती जाँचें। यह काल्पनिक संपादकीय डेटा है, असली काम सिस्टम या स्प्रेडशीट के संचालन का परिणाम नहीं।
