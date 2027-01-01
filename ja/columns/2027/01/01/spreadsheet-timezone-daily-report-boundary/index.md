---
title: "Excel・Googleスプレッドシートの日次集計が1日ずれる理由"
description: "オフセット付きの原本を保存し、基準タイムゾーンへの変換後に日付で集計する。"
permalink: "/ja/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
category: "業務自動化ガイド"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
image: "/assets/images/spreadsheet-timezone-daily-report-boundary-ja.svg"
image_alt: "UTC基準: 12月31日 3 件, 1月1日 0 件. ソウル基準: 12月31日 1 件, 1月1日 2 件. 架空の3件・検算例"
image_caption: "架空の3件・検算例"
date: 2027-01-01 19:35:00 +0900
sources:
  - title: "Google — Set a spreadsheet’s location & calculation settings"
    url: "https://support.google.com/docs/answer/58515?hl=en"
    note: "共有シートのロケール・タイムゾーン。"
  - title: "Microsoft — DateTimeZone.FromText"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-fromtext"
    note: "オフセット文字列の解析。"
  - title: "Microsoft — DateTimeZone.SwitchZone"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-switchzone"
    note: "固定オフセット変換。"
  - title: "Python — zoneinfo: IANA time zone support"
    url: "https://docs.python.org/3/library/zoneinfo.html"
    note: "IANA規則とデータ元。"
---

同じ注文記録や業務ログから作った日次報告が一致しないとき、データ欠落と決めつける前に日付の基準タイムゾーンを確認しよう。世界中で同時に午前0時になるわけではない。

## 日付表示と日次集計の基準は別

原本の日時にUTCオフセットがあれば実際の時点を識別できる。その値を保存し、報告の基準タイムゾーンに変換してから日付を抽出する。オフセットのない文字列を勝手にUTCと仮定したり、原本の先頭10文字を取ったりすると別の日に集計され得る。

Google Sheetsの公式ヘルプによると、ファイルのロケールとタイムゾーン設定はスプレッドシート全体に適用される。設定変更だけで取り込み済みの全日時の意味や欠けたオフセットが自動復元されるとは考えない。共有設定を変更する前にコピーで試す。[1]

## 年末の境界

架空の3件をUTCとソウル（UTC+09:00）に変換する。各行は異なるイベントIDと仮定する。

| ID | 原本時刻 | UTC | ソウル |
|---|---|---|---|
| A | 12/31 14:59 +00:00 | 12/31 14:59 | 12/31 23:59 |
| B | 12/31 15:00 +00:00 | 12/31 15:00 | 01/01 00:00 |
| C | 01/01 00:01 +09:00 | 12/31 15:01 | 01/01 00:01 |

12月31日は2026年、1月1日は2027年。UTCでは12月31日に3件、ソウルでは12月31日に1件・1月1日に2件となる。どちらも合計3件で、欠落ではなく集計日付の定義の違いだ。



## 検算と業務への適用

Python 3.9以降の例でオフセット付きISO日時を変換し日付ごとに数える。IANAタイムゾーンデータが必要。[4]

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

Power QueryのDateTimeZone.FromTextはオフセット付き文字列をdatetimezoneとして読み込み、DateTimeZone.SwitchZoneは指定オフセットに合わせて時刻を調整する。例えばソウルの+09:00を集計に使用できる。ただし固定オフセットは地域の夏時間切替規則を提供しない。他地域や過去・未来の予定では名前付きタイムゾーンの規則とデータ版を確認する。[2][3][4]

原本文字列、変換済みUTC、報告の基準タイムゾーンと現地日付を別列にする。オフセットの欠けた行は推測せずエラーに分類する。自動化前に午前0時直前、ちょうど、直後のテストで日別件数と全件数を確かめる。架空の編集部データであり実際の業務システムや表計算ソフトでの運用結果ではない。
