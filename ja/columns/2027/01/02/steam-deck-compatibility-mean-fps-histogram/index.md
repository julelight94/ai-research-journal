---
date: 2027-01-02 20:35:00 +0900
title: "Steam Deckの互換性と平均FPSはなぜ別々に見るべきか"
description: "2026年11月公開の平均フレームレートと分布を区別し、同じ平均でも体験が異なり得ることを確認する。"
permalink: "/ja/columns/2027/01/02/steam-deck-compatibility-mean-fps-histogram/"
category: "ゲーム性能ガイド"
section: "life"
life_topic: "가전·IT"
tags: ["Steam Deck","FPS","Compatibility"]
image: "/assets/images/steam-deck-compatibility-mean-fps-histogram-ja.svg"
image_alt: "架空の2ゲームの平均は45 FPS。Aは45に10標本、Bは30と60に5標本ずつ。"
image_caption: "編集部作成・同じ重みの架空10標本、Steamの実測ではない"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/02/steam-deck-compatibility-mean-fps-histogram/"
sources:
  - title: "Valve — Steam Deck and Steam Machine Compatibility Review"
    url: "https://partner.steamgames.com/doc/steamhardware/compat"
    note: "Valve公式開発者文書・互換性検査基準・2027-01-02確認"
  - title: "Valve — Steam Deck Framerate"
    url: "https://steamcommunity.com/games/593110/announcements/detail/685269801333948420"
    note: "Valve公式告知・2026-11-11更新・平均と分布の範囲"
---

## 互換性バッジは自分の目標FPSではない

Steam Deckでゲームを選ぶ際、Verifiedと実利用者の平均フレームレートを同じ意味と考えがちです。Valveの公式互換性文書はDeckのデフォルト設定で800p 30fpsという性能基準を示し、コントローラーの初期設定、ボタン表示、文字入力、ランチャー、文字の読みやすさも検査します。Steam Machineは文書上1080p 30fpsが基準であり、Deckの評価を他の機器の性能として扱うべきではありません。[1]

Verifiedは互換性検査の合格を示し、Playableでは手動設定等が必要な場合があります。Unknownは検査未完了です。Unsupportedには重要な互換性や性能上の問題が含まれ得るため詳細理由を確認します。どのバッジもすべての場面で60fpsや希望するバッテリー時間を保証しません。

## 2026年11月公開の平均FPSを読む

ValveのSteam Deck Framerate告知の2026年11月11日更新は、利用者の平均フレームレートと分布がストアとSteamクライアントで公開されたと説明しています。互換性検査済みで十分なデータが集まったゲームで表示されます。同意した利用者の匿名データで、デフォルトのフレーム制限を使うDeckだけが対象です（OLED 90fps、LCD 60fps）。ゲーム内の任意のグラフィック設定を統一した実験ではありません。[2] 機器の種類と測定範囲を確認しましょう。

## 同じ平均45fpsでも分布は違う

編集部独自の同じ重みの架空10標本を使った算術平均の例です。Steamの集計方法の再現でも、実際のゲームの測定でもありません。

| FPS標本値 | ゲームA標本数 | ゲームB標本数 |
|---|---:|---:|
| 30 | 0 | 5 |
| 45 | 10 | 0 |
| 60 | 0 | 5 |
| 算術平均FPS | 45 | 45 |
| 40fps以上の標本割合 | 100% | 50% |

Aは45×10÷10=45、Bは(30×5+60×5)÷10=45。架空の40fps目標を満たす標本割合は100%と50%で異なります。算術は独立コードで検算しました。標本割合は連続的なフレーム時間の安定性や実プレイ時間の割合と同義ではありません。実際のSteamヒストグラムも平均と低い範囲の標本を併せて見ると有用ですが、個人の体験を正確に予測するものではありません。



## 3段階の比較

- ストアの最新Steam Deck互換性詳細を開き、手動操作が必要な機能を確認する。古い評価や更新後なら最新情報を見る。
- 平均FPSと詳細がある場合はOLED/LCD、データの時点、目標FPS付近の分布を確認する。表示がないだけで性能の良否は分からない。
- 所有済みゲームを通常設定で短時間試す。メニューだけでなく複雑な場面で操作、文字の読みやすさ、カクつき、目標FPSを個別に記録する。設定は一つずつ変更する。

**互換性は機能と使いやすさ、利用者統計は選ばれた標本の性能、直接試すことは自分の条件を説明します。** ひとつのバッジや平均を過信しないために区別しましょう。
