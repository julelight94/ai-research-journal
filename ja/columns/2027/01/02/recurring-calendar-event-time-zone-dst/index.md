---
title: "毎週同じ時間の会議が1時間ずれるのはなぜ？"
description: "繰り返し予定の主催者現地時刻固定とUTC固定を区別する。"
date: 2027-01-02 08:35:00 +0900
permalink: "/ja/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
category: "デジタル生活"
section: life
life_topic: "가전·IT"
tags: ["Calendar", "Time Zone", "DST", "Recurrence"]
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/02/recurring-calendar-event-time-zone-dst/"
image: "/assets/images/recurring-calendar-event-time-zone-dst-ja.svg"
image_alt: "2027年架空予定：NY9時はソウル23→22時、UTC14時はNY9→10時。"
image_caption: "編集部作成の時差比較・実際の予定ではない"
sources:
  - title: "RFC Editor — RFC 5545 iCalendar"
    url: "https://www.rfc-editor.org/rfc/rfc5545.html"
    note: "iCalendar繰り返し例、TZID"
  - title: "Google Calendar — Use Google Calendar in different time zones"
    url: "https://support.google.com/calendar/answer/37064?hl=en"
    note: "予定のタイムゾーン公式ヘルプ"
  - title: "IANA — Time Zones"
    url: "https://www.iana.org/time-zones"
    note: "地域時間帯規則の更新"
---
海外の勉強会やオンライン会議が毎週月曜の同じ現地時刻でも、自分のカレンダーでは1時間動くことがある。必ずしも間違いではない。繰り返し予定が何を基準としているかによる。

## 二つの繰り返し規則

主催者が毎週ニューヨークの午前9時を希望するなら、ニューヨークのタイムゾーンに結び付いた現地時刻が基準だ。夏時間（DST）の変更でUTC時刻は動き得る。一方、毎週UTC14時を固定すればUTCは同じでもニューヨークの現地時刻は変わり得る。

iCalendar規格RFC 5545の繰り返し例にはTZIDで指定された地域の現地時刻を維持する例がある。Google Calendar公式ヘルプは予定ごとのタイムゾーンを選べると説明する。IANAタイムゾーンデータベースは地域のオフセットやDST規則の変更時に更新される。[1–3]

## 2027年3月の架空の月曜日

| 基準 | 日付 | ニューヨーク | UTC | ソウル |
|---|---|---:|---:|---:|
| NY 09:00 | 3/8 | 09:00 | 14:00 | 23:00 |
| NY 09:00 | 3/15 | 09:00 | 13:00 | 22:00 |
| UTC 14:00 | 3/8 | 09:00 | 14:00 | 23:00 |
| UTC 14:00 | 3/15 | 10:00 | 14:00 | 23:00 |

ニューヨークがUTC−5からUTC−4に変わる前後の月曜を想定すると、最初の規則ではソウルが1時間早まり、二番目ではニューヨークが1時間遅くなる。Python zoneinfoで4通りを検算した。実際の会議やカレンダーアカウントの試験ではなく、将来の時間帯規則は変わり得る。



## 招待前の3分チェック

1. 主催者に基準を確認する。地域の現地時刻固定かUTC固定か。ESTのようなオフセット略称のみでなくニューヨークなど地域を明記する。
2. 予定ごとのタイムゾーンと繰り返し規則を確認する。表示用の時間帯変更と繰り返しの基準変更は違う。既存の招待を変更する前に参加者と合意する。
3. 実際の参加者を招待しない個人用の架空予定でDST前後の2回を確認する。アプリや設定で動作が異なる場合がある。旅行前には到着地の表示時刻と日付も再確認する。

誰の時計を同じに保つかを先に決めることが大切だ。招待の説明に基準の都市、時刻、日付を添えると地元のカレンダー表示を確認しやすい。
