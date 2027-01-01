---
title: "10000mAhのモバイルバッテリーからスマホに同じmAhが届かない理由"
description: "基準電圧、Wh、W、定格出力容量を区別し、仮想の充電回数を計算する。"
permalink: "/ja/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
category: "暮らしのIT"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
image: "/assets/images/power-bank-mah-wh-output-capacity-ja.svg"
image_alt: "P15ZM: 内部電池の表記エネルギー 37 Wh, 5V定格出力の換算 27.5 Wh; 表記エネルギーの比 74.32%. NPB1055R: 出力電圧別換算 5V 29Wh, 9V 28.8Wh, 20V 28Wh. 最大Wは別指標."
image_caption: "メーカー表記による編集部計算。実測効率ではない。"
date: 2027-01-01 13:35:00 +0900
sources:
  - title: "Xiaomi — P15ZM product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000mah-integrated-cable/specs/"
    note: "P15ZM公式仕様、内部と定格出力。"
  - title: "Xiaomi — NPB1055R product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000-55w-retractable-cable/specs/"
    note: "NPB1055R公式仕様、電圧別定格出力。"
  - title: "USB-IF — USB Power Delivery"
    url: "https://usb.org/usb-charger-pd"
    note: "USB PD電力交渉の案内。"
---

10000mAhを5000mAhのスマホ電池で割れば2回充電できるのだろうか。基準電圧と損失が必要だ。mAhは電荷量、Whはエネルギー、Wは電力であり、同じ単位ではない。

## 1. 電圧を確認してWhに換算

定格電圧VでWh=V×Ah、Ah=mAh÷1000。Wは瞬時電力でV×A。Whは時間を通じて伝達されるエネルギーだ。

実例のXiaomi P15ZMは内部電池3.7V・10000mAh・37Whと、5V/3A条件の定格出力5500mAhを別記する。37Whと5V×5.5Ah=27.5Whを比較できる。比率は約74.32%だが**表記エネルギー同士の比**で実測効率ではない。条件・使用環境に左右される。内部10000mAhと出力5500mAhの差は45%のエネルギー損失を意味しない。

## 2. 出力電圧が違っても単位をそろえる

別の実例NPB1055Rの内部定格エネルギーは38.32Wh（11.61V、3300mAh）。出力定格容量の一部を換算すると次の通り。

| 出力 | 定格容量 | 計算Wh |
|---|---:|---:|
| 5V | 5.8Ah | 29 |
| 9V | 3.2Ah | 28.8 |
| 20V | 1.4Ah | 28 |

各行は異なる条件で合算できない。mAhは5Vが20Vより大きく見えるがエネルギー差は小さい。メーカーの仕様による単位説明で商品推奨や実測比較ではない。

## 3. 最大Wと充電回数は別

P15ZMの単一出力は最大22.5W、複数ポートは5V/3A。NPB1055Rは単一最大55W、2〜3ポートで最大15W。USB PDは供給・受電機器間の互換条件が重要で、ケーブル・プロトコル・機器状態も実電力を制限し得る。最大Wは常時維持される値でも蓄積Whでもない。

架空のスマホ電池15Whに対し、定格出力27.5Whを用い、出力後の蓄電比率を仮に85%とすると27.5×0.85÷15≈1.56回分のエネルギー。85%は測定値ではなく実際の満充電回数でもない。出力Whを起点にするため上流損失を再度適用しない。利用中の消費、温度、劣化、充電状態も影響する。

## 4. 3分の仕様チェック

1. 内部WhとmAhの基準電圧を確認。
2. 必要な出力電圧のAhをWhにし、別条件を合算しない。
3. ポート数、機器・ケーブル互換性、単一・同時Wを別に確認。回数推定の仮定を明記。

Python 3の七検査は算術のみを確認する。機器分解や実充電試験は行っていない。

```python
from decimal import Decimal as D
assert D("3.7") * D("10") == 37
assert D("5") * D("5.5") == D("27.5")
assert (D("27.5") / 37 * 100).quantize(D(".01")) == D("74.32")
assert D("5") * D("5.8") == 29
assert D("9") * D("3.2") == D("28.8")
assert D("20") * D("1.4") == 28
assert (D("27.5") * D(".85") / 15).quantize(D(".01")) == D("1.56")
print("7 checks passed")
```

メーカーとUSB-IF資料は2027年1月1日確認。購入、安全、航空輸送基準の判断ではなく、充電性能を保証しない。
