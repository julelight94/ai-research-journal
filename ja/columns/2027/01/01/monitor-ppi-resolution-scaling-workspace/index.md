---
title: "27インチQHDと4K：文字サイズと作業領域はどう違う？"
description: "画面サイズ・解像度・PPI・拡大率を分けて、購入前に3分比較する。"
permalink: "/ja/columns/2027/01/01/monitor-ppi-resolution-scaling-workspace/"
category: "暮らしのIT"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/monitor-ppi-resolution-scaling-workspace/"
image: "/assets/images/monitor-ppi-resolution-scaling-workspace-ja.svg"
image_alt: "物理ピクセル密度: 24″ FHD 91.8 PPI, 27″ QHD 108.8, 27″ 4K 163.2, 32″ 4K 137.7. 論理作業領域の例: QHD 100% と4K 150%, どちらも約2560×1440."
image_caption: "編集部計算。実機測定やOS動作の保証ではない。"
date: 2027-01-01 10:35:00 +0900
sources:
  - title: "Microsoft — Change your screen resolution and layout in Windows"
    url: "https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-your-screen-resolution-and-layout-in-windows"
    note: "Windows拡大率と推奨解像度。"
  - title: "Microsoft — Change the size of text in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/change-the-size-of-text-in-windows"
    note: "文字サイズと全体拡大の区別。"
  - title: "Apple — Change your Mac display’s resolution"
    url: "https://support.apple.com/en-gb/guide/mac-help/mchl86d72b76/mac"
    note: "Mac解像度と拡大時の性能。"
  - title: "MDN — Window: devicePixelRatio property"
    url: "https://developer.mozilla.org/en-US/docs/Web/API/Window/devicePixelRatio"
    note: "物理・CSSピクセルとページ拡大。"
---

同じ27インチなら4Kの文字は必ずQHDより小さいのだろうか。解像度が高いと作業領域を広げることも、同程度の大きさの文字やアイコンを多くのピクセルで描くこともできる。三つの数値を区別しよう。

## 1. サイズ、解像度、ピクセル密度

インチは物理的な対角の長さ、解像度は縦横のピクセル数。PPIは1インチ当たりのピクセル数で、正方形ピクセルと表記対角サイズを仮定すると次のようになる。

PPI = √(横ピクセル² + 縦ピクセル²) / 対角インチ

| サイズ | ネイティブ解像度 | 計算PPI |
|---|---|---:|
| 24インチFHD | 1920×1080 | 91.8 |
| 27インチQHD | 2560×1440 | 108.8 |
| 27インチ4K UHD | 3840×2160 | 163.2 |
| 32インチ4K UHD | 3840×2160 | 137.7 |

架空仕様の計算例だ。同じ27インチで4K UHDはQHDの1.5倍のPPI、2.25倍の総ピクセル数。4Kでも画面が大きくなるとPPIは下がる。実製品の表示領域やパネル特性は異なり、PPIだけで色や画質のすべては判断できない。

## 2. ピクセル数と作業領域は別

単純な均一拡大モデルではQHDの100%は論理領域2560×1440。4Kの150%は3840÷1.5=2560、2160÷1.5=1440で名目上同じ領域になる。同程度のサイズの要素をより多くの物理ピクセルで描くこともできる。実際の領域はタスクバー、枠、アプリのDPI対応、フォント、ブラウザー拡大やOS合成方式に左右される。特定のアプリやmacOS・Windows動作の保証ではない。

MicrosoftはWindowsのディスプレイ設定で推奨解像度と拡大率を区別し、低い出力解像度では文字や画像がぼやける可能性を説明している。文字だけの拡大も別のアクセシビリティ設定だ。Macはシステム設定のディスプレイで選択でき、拡大解像度は性能に影響することがある。ブラウザーのdevicePixelRatioもページ拡大で変わるためOS拡大率と常に同じではない。

## 3. 計算を確かめる

以下のPython 3例は実機の情報を読み取らず設定も変えない。七つの検査でPPIと拡大率の計算を確認した。

```python
from math import hypot, isclose

def ppi(w, h, diagonal):
    return hypot(w, h) / diagonal

assert round(ppi(1920, 1080, 24), 1) == 91.8
assert round(ppi(2560, 1440, 27), 1) == 108.8
assert round(ppi(3840, 2160, 27), 1) == 163.2
assert round(ppi(3840, 2160, 32), 1) == 137.7
assert isclose(ppi(3840, 2160, 27) / ppi(2560, 1440, 27), 1.5)
assert (3840 * 2160) / (2560 * 1440) == 2.25
assert (3840 / 1.5, 2160 / 1.5) == (2560, 1440)
print("7 checks passed")
```

ゲームはデスクトップのUI拡大率とは別の描画解像度・内部解像度倍率を持つことがある。描画ピクセルが2.25倍でもフレームレートが正確に逆比例するとは限らない。エンジン、画質設定、GPU、アップスケーリングも影響する。

## 4. 購入前に今の画面で3分比較

1. 現在のサイズ、推奨ネイティブ解像度、OS拡大率を記録。
2. 同じブラウザー文書と表計算を開き、推奨解像度を維持しながら対応する拡大率または文字サイズだけ一段変える。元に戻す方法を確認する。
3. 普段の座る位置で文字の読みやすさ、表示列とウィンドウ数、アプリ表示の乱れを比べ、元に戻す。候補画面でも同じ作業が可能なら試す。

3分は手順の例で実機試験結果ではない。4Kの名称だけでなく、必要な作業領域と読みやすいサイズを決めてPPIを比べよう。公式資料は2027年1月1日に確認した。特定商品、価格、健康効果の推奨や保証はしない。
