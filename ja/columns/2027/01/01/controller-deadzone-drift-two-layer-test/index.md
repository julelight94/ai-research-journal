---
title: "ゲームパッドのデッドゾーン10%を2回適用すると微調整が鈍くなる理由"
description: "ドリフトと意図した小入力を分け、2段階デッドゾーンの仮想計算で比較する。"
permalink: "/ja/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
category: "ゲーム機器ガイド"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
image: "/assets/images/controller-deadzone-drift-two-layer-test-ja.svg"
image_alt: "2段階デッドゾーンの仮想モデル: 入力の大きさ 0–1, 出力の大きさ 0–1. 1段階 10%; 2段階 各10%; 開始点 0.10 対 0.19."
image_caption: "編集部の1軸計算。実機やゲームの測定ではない。"
date: 2027-01-01 14:35:00 +0900
sources:
  - title: "Godot — Controllers, gamepads, and joysticks (Dead zone)"
    url: "https://docs.godotengine.org/en/stable/tutorials/inputs/controllers_gamepads_joysticks.html#dead-zone"
    note: "中立入力・ドリフトとデッドゾーン。"
  - title: "Microsoft — Getting Started With XInput (Dead Zone)"
    url: "https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput#dead-zone"
    note: "機器差、円形フィルターと再正規化。"
  - title: "Valve — Steamworks Input Source Modes"
    url: "https://partner.steamgames.com/doc/features/steam_controller/input_source_modes"
    note: "ゲーム側デッドゾーン、補償、バッファ、曲線。"
---

スティックに触れていないのにカメラが動く、少し動かしても反応しない場合、デッドゾーンを確認できる。Godotの文書は中立付近の意図しないアナログ値を抑えつつ小さな操作を残す重要性を説明する。MicrosoftのXInput案内も機器差、円形フィルターと再正規化の例を扱う。

## 1. デッドゾーンと応答曲線

デッドゾーンは中立付近の入力を無視する領域。応答曲線は外側の入力を出力に変換する方式だ。Steam Inputの公式文書にはゲーム自体のデッドゾーン、補償するアンチデッドゾーン、中立バッファ、応答曲線がある。すべてのデッドゾーンを消すと意図しない動作が起こり得る。ゲームや入力マッピング層で名称や割合が同じでも計算は同じとは限らない。

## 2. 仮想計算：10%を2回

正規化した1軸入力xを-1〜1、デッドゾーンdを0≤d<1とする。残り範囲を線形に大きさ0〜1に再正規化するモデルだ。

f_d(x) = sign(x) × max(0, (|x|−d)/(1−d))

第1段階10%、再正規化後に第2段階10%なら第2段階の入力が0.1を超える必要がある。元の大きさは0.1+0.9×0.1=0.19を超える必要がある。一般式は1−(1−d1)(1−d2)、単純和20%ではない。

| 入力x | 1段階10% | 2段階各10% |
|---:|---:|---:|
| 0.05 | 0.00000 | 0.00000 |
| 0.15 | 0.05556 | 0.00000 |
| 0.20 | 0.11111 | 0.01235 |
| 0.50 | 0.44444 | 0.38272 |
| 1.00 | 1.00000 | 1.00000 |

小入力がさらに失われる仮想例。実装は半径ベース、軸別、再正規化なし、非線形などになり得る。特定のゲーム設定を測った値ではない。

## 3. 計算を確認

Python 3の有理数例は段階適用と有効閾値、負入力の対称性を確認する。ゲームや機器を操作しない。

```python
from fractions import Fraction as F
def deadzone(x, d):
    sign = -1 if x < 0 else 1
    return sign * max(F(0), (abs(x) - d) / (1 - d))

d = F(1, 10)
effective = 1 - (1 - d) ** 2
assert effective == F(19, 100)
for x in map(F, ["0.05", "0.15", "0.20", "0.50", "1"]):
    a = deadzone(x, d)
    b = deadzone(a, d)
    assert b == deadzone(x, effective)
    assert deadzone(-x, d) == -a
    assert deadzone(deadzone(-x, d), d) == -b
    print(f"{float(x):.2f} {float(a):.5f} {float(b):.5f}")
assert deadzone(deadzone(F("0.19"), d), d) == 0
print("All assertions passed")
```

## 4. 3分で中立と微小移動を比較

1. ローカルのメニューや練習場所で現在のゲーム・マッピング設定を記録。入力表示があれば手を離した値と動きを確認。
2. スティックをゆっくり少しずつ傾け、反応開始や滑らかさを見る。反対方向も比べる。
3. ゲームかマッピングの一方で対応する設定を一つだけ少し変え、同じ場所で再確認し元に戻せるようにする。アンチデッドゾーンをむやみに上げない。

3分は手順の例で故障診断やドリフト修理ではない。機器差が疑われる場合はメーカーサポートを確認する。分解、改造、ゲーム規則の回避なしで比較しよう。公式文書は2027年1月1日に確認した。
