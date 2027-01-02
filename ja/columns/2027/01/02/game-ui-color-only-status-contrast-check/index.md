---
title: "ゲームの赤・緑だけで状態は伝わる？"
description: "色の区別が難しい時も意味を伝える形や文字を確認する。"
date: 2027-01-02 12:35:00 +0900
permalink: "/ja/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
category: "ゲームアクセシビリティ"
section: life
life_topic: "가전·IT"
tags: ["Game UI", "Accessibility", "Color", "Contrast"]
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
image: "/assets/images/game-ui-color-only-status-contrast-check-ja.svg"
image_alt: "架空の赤と緑の円は輝度が近く、色をなくしても形と文字の手掛かりは残る。"
image_caption: "編集部の概念図・色覚シミュレーションではない"
sources:
  - title: "Microsoft — Xbox Accessibility Guideline 103"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103"
    note: "保存版XAG 103"
  - title: "Microsoft — Accessibility metadata"
    url: "https://learn.microsoft.com/en-us/gaming/game-publishing/concepts/metadata-accessibility"
    note: "保存版色オプションタグ"
  - title: "W3C — Understanding Use of Color"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html"
    note: "WCAGウェブ色使用基準"
  - title: "W3C — Understanding Contrast (Minimum)"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html"
    note: "sRGB相対輝度とコントラスト"
---
ゲームではスキルや操作が可能かを小さな色付き表示で知らせることがある。色が重要な意味を持つなら、色変更だけでなく別の手掛かりも確認したい。

## 色とコントラストは別

Microsoftの保存版Xboxアクセシビリティ指針XAG 103は重要な情報を色だけで伝えないよう勧める。現在更新されていないアーカイブだ。保存版のアクセシビリティメタデータ案内では形、パターン、アイコン、文字、重要色の調整などを示し、全画面フィルターだけではその色オプションタグの条件を満たさないと説明する。最新の認証規則とはみなさない。[1,2]

ウェブのW3C WCAG 2.2の色使用基準も、色以外の情報を要求する。別のコントラスト計算も参考になる。ウェブ基準を全ゲームの認証にそのまま適用するわけではない。[3,4]

## 二つの架空の状態

同じ大きさの円二つを想像する。緑#488A4Fは使用可能、赤#D54F4Fは再使用待ち。W3CのsRGB相対輝度式ではそれぞれ約0.2012、0.2030で色同士のコントラスト比は約1.01:1。コードで検算した架空の配色であり、画面全体の評価や人の色覚測定ではない。

| 架空UI | 色がなくても残るもの |
|---|---|
| 色のみ違う二つの円 | 同じ形 |
| 使用可能にはチェック、待機には時間表示と文字 | 色以外の異なる手掛かり |

色は残しつつ形や文字を追加できる。灰色の概念図は色覚特性の正確なシミュレーションではない。実利用者が識別できるか確認しよう。



## プレイヤーと設計者の3分点検

1. 練習場面でスキル準備、操作、選択など重要な状態を3つ挙げ、色以外の表示を確認する。
2. 個別色調整や記号・文字の設定を探し、架空の練習場面で一つずつ変更する。全画面フィルターだけで判断しない。
3. 背景変化でも見えるか、演出が状態変化と重ならないか確認する。コントラスト、文字サイズ、表示時間も記録する。設計QAでは実際の対象利用者による試験につなげる。

特定ゲームの認証や診断ではなく、多様な環境の手掛かりを点検する出発点だ。色を捨てる必要はないが、色なしでも意味が残る表示はより堅牢だ。
