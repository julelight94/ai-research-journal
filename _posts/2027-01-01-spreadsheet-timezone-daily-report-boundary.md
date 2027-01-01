---
title: "엑셀·구글 시트 일별 집계가 왜 하루씩 어긋날까?"
description: "시간대가 붙은 원본 기록을 보존하고 기준 시간대로 바꾼 뒤 날짜를 집계하는 방법."
permalink: "/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
category: "업무 자동화 가이드"
section: "life"
life_topic: "가전·IT"
tags: ["엑셀","Google Sheets","시간대","집계"]
mid_article_ads: true
image: "/assets/images/spreadsheet-timezone-daily-report-boundary.svg"
image_alt: "UTC 기준: 12월 31일 3 건, 1월 1일 0 건. 서울 기준: 12월 31일 1 건, 1월 1일 2 건. 가상 기록 3건 · 검산 예제"
image_caption: "가상 기록 3건 · 검산 예제"
date: 2027-01-01 19:35:00 +0900
sources:
  - title: "Google — Set a spreadsheet’s location & calculation settings"
    url: "https://support.google.com/docs/answer/58515?hl=en"
    note: "공유 시트 기준 지역/시간대 설정."
  - title: "Microsoft — DateTimeZone.FromText"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-fromtext"
    note: "오프셋 문자열 파싱."
  - title: "Microsoft — DateTimeZone.SwitchZone"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-switchzone"
    note: "고정 오프셋 변환."
  - title: "Python — zoneinfo: IANA time zone support"
    url: "https://docs.python.org/3/library/zoneinfo.html"
    note: "IANA 규칙 및 데이터 원본."
---

같은 주문 기록이나 업무 로그로 만든 두 일별 보고서가 서로 다를 때, 데이터가 빠졌다고 단정하기 전에 날짜를 어느 시간대에서 나눴는지 확인하자. 자정은 전 세계에서 동시에 오지 않는다.

## 날짜 표시와 집계 기준은 다르다

원본의 날짜·시간에 UTC 오프셋이 있으면 실제 시점을 식별할 수 있다. 이 값을 보존하면서 보고서가 사용할 시간대로 변환한 다음 날짜를 추출해야 한다. 시간대가 없는 문자열을 임의로 UTC라고 가정하거나 원본에서 앞 열 글자만 자르면 다른 날에 집계될 수 있다.

Google Sheets 공식 도움말은 파일 설정의 지역과 시간대가 전체 스프레드시트에 적용된다고 설명한다. 설정 변경만으로 이미 가져온 모든 타임스탬프의 의미나 누락된 오프셋이 자동 복구된다고 가정하지 말자. 공유 파일 설정을 바꾸기 전 복사본에서 테스트한다. [1]

## 연말 경계에서 생기는 차이

가상의 세 기록을 UTC와 서울(UTC+09:00)으로 변환해 보자. 원본 행마다 서로 다른 이벤트 ID가 있다고 가정한다.

| ID | 원본 시간 | UTC | 서울 |
|---|---|---|---|
| A | 12/31 14:59 +00:00 | 12/31 14:59 | 12/31 23:59 |
| B | 12/31 15:00 +00:00 | 12/31 15:00 | 01/01 00:00 |
| C | 01/01 00:01 +09:00 | 12/31 15:01 | 01/01 00:01 |

12월 31일은 2026년, 1월 1일은 2027년이다. UTC 기준으로는 12월 31일 3건, 서울 기준으로는 12월 31일 1건·1월 1일 2건이다. 두 경우 모두 총 3건이므로 누락이 아니다. 보고서의 날짜 정의가 다른 것이다.

{% include mid-ad.html %}

## 검산과 업무 적용

아래 Python 3.9 이상 예제는 오프셋 포함 ISO 형식 기록을 변환하고 날짜별로 집계한다. IANA 시간대 데이터가 설치되어 있어야 한다. [4]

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

Power Query의 DateTimeZone.FromText는 오프셋이 포함된 문자열을 datetimezone 값으로 읽고, DateTimeZone.SwitchZone은 시간 값을 해당 오프셋에 맞게 바꾼다. 예를 들어 서울의 +09:00을 기준으로 할 때 이를 활용할 수 있다. 다만 고정 오프셋은 지역의 일광절약시간 변경 규칙을 제공하지 않는다. 다른 지역이나 과거·미래 일정을 다루려면 지역별 시간대 규칙과 데이터 버전을 검토한다. [2][3][4]

원본 문자열, 변환된 UTC, 보고서 기준 시간대와 현지 날짜를 별도 열에 기록하자. 오프셋이 없는 행은 추측하지 않고 별도 오류로 분류한다. 자정 직전·정각·직후의 테스트 행으로 날짜별 건수와 전체 건수를 확인한 뒤 실제 자동화에 적용한다. 이 예는 편집부가 만든 가상 데이터이며 실제 업무 시스템이나 스프레드시트에서 운용한 결과가 아니다.
