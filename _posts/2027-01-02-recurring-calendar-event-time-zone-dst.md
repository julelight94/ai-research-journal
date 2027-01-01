---
title: "매주 같은 시간 회의인데 왜 한 시간 앞당겨질까?"
description: "반복 일정에서 주최자 현지 시간 고정과 UTC 고정을 구분하는 방법."
date: 2027-01-02 08:35:00 +0900
permalink: "/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
category: "디지털 생활"
section: life
life_topic: "가전·IT"
tags: ["Calendar", "Time Zone", "DST", "Recurrence"]
mid_article_ads: true
image: "/assets/images/recurring-calendar-event-time-zone-dst.svg"
image_alt: "2027년 가상 일정: 뉴욕 9시는 서울 23→22시, UTC 14시는 뉴욕 9→10시."
image_caption: "편집부 제작 시간대 비교 · 실제 일정 아님"
sources:
  - title: "RFC Editor — RFC 5545 iCalendar"
    url: "https://www.rfc-editor.org/rfc/rfc5545.html"
    note: "iCalendar 반복 예제, TZID"
  - title: "Google Calendar — Use Google Calendar in different time zones"
    url: "https://support.google.com/calendar/answer/37064?hl=en"
    note: "일정별 시간대 공식 도움말"
  - title: "IANA — Time Zones"
    url: "https://www.iana.org/time-zones"
    note: "지역 시간대 규칙 갱신"
---
해외 스터디나 원격 회의가 매주 월요일 같은 시간에 열려도 내 달력에서 한 시간 움직일 수 있다. 이것은 꼭 일정 오류가 아니다. 반복 일정에서 어느 지역의 시각을 기준으로 고정했는지가 다르기 때문이다.

## 두 가지 반복 규칙

주최자가 뉴욕 시각으로 매주 오전 9시를 원하면 뉴욕이라는 시간대에 연결된 현지 시각이 기준이다. 일광절약시간(DST)이 바뀌면 UTC 시각은 달라질 수 있다. 반대로 매주 UTC 14시를 고정하면 UTC 시각은 같지만 뉴욕의 현지 시각은 달라질 수 있다.

iCalendar 표준 RFC 5545의 반복 예제는 TZID로 지정한 지역 시간대에서 현지 시각을 유지하는 사례를 보여준다. Google Calendar의 공식 도움말도 일정별 시간대를 선택할 수 있다고 안내한다. IANA 시간대 데이터베이스는 지역별 오프셋과 DST 규칙이 변경될 때 갱신된다. [1–3]

## 2027년 3월의 가상 월요일

| 반복 기준 | 날짜 | 뉴욕 | UTC | 서울 |
|---|---|---:|---:|---:|
| 뉴욕 09:00 | 3/8 | 09:00 | 14:00 | 23:00 |
| 뉴욕 09:00 | 3/15 | 09:00 | 13:00 | 22:00 |
| UTC 14:00 | 3/8 | 09:00 | 14:00 | 23:00 |
| UTC 14:00 | 3/15 | 10:00 | 14:00 | 23:00 |

뉴욕의 오프셋이 UTC−5에서 UTC−4로 변하는 두 월요일을 가정하면 첫 규칙에서는 서울의 시간이 한 시간 앞당겨지고, 두 번째 규칙에서는 뉴욕 일정이 한 시간 늦어진다. Python zoneinfo로 네 시각을 독립적으로 검산했다. 실제 회의나 달력 계정의 동작을 시험한 것은 아니며, 미래의 시간대 규칙은 변경될 수 있다.

{% include mid-ad.html %}

## 초대장을 보내기 전 3분

1. 주최자에게 기준을 먼저 확인한다. 도시의 현지 시각 고정인지, 세계 공통 UTC 시각 고정인지 구분한다. EST처럼 특정 오프셋의 약칭만 쓰기보다 뉴욕처럼 지역을 명시한다.
2. 달력의 일정별 시간대와 반복 규칙을 확인한다. 화면 표시용 시간대를 변경하는 것과 반복의 기준을 바꾸는 것은 다르다. 기존 초대를 수정하기 전 참석자와 합의한다.
3. 실제 참석자를 초대하지 않고 개인용 가상 일정으로 DST 전후의 두 회차를 확인한다. 앱과 설정에 따라 처리 방식이 다를 수 있다. 여행 전에는 도착지의 표시 시간과 날짜도 다시 확인한다.

결국 누구에게 같은 시간이 계속 유지되어야 하는지를 정하는 것이 가장 중요하다. 새 초대의 제목이나 설명에 기준 도시와 시간, 날짜를 덧붙이면 참석자가 자신의 현지 표시와 확인하기 쉽다.
