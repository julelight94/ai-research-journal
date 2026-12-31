---
layout: localized-post
lang: ja
translation_of: /columns/2026/12/31/game-frame-time-fps-settings/
title: "平均60 FPSなのになぜカクつく？ フレーム時間でゲーム設定を選ぶ方法"
description: "平均FPSが同じでも異なるフレーム間隔を数値で比較し、60秒の反復測定で描画設定やFPS上限を選ぶ。"
date: 2026-12-31 13:35:00 +0900
permalink: /ja/columns/2026/12/31/game-frame-time-fps-settings/
category: "PCゲーム性能"
section: game
image: "/assets/images/game-frame-time-fps-settings-ja.svg"
image_alt: "50msの間にAは約16.67msの均等な間隔が3つ、Bは10、10、30ms。どちらも平均60 FPSだがBには長い間隔がある。"
image_caption: "編集部による仮想データの計算。実際のゲームや機器のベンチマークではない。"
sources:
  - title: "PresentMon公式文書 — 計測指標"
    url: "https://github.com/GameTechDev/PresentMon/blob/main/README-CaptureApplication.md"
    note: "PresentMonのフレーム提出・表示間隔の指標定義。2026年12月31日確認。"
  - title: "Microsoft Learn — フレームペーシング開発例"
    url: "https://learn.microsoft.com/en-us/samples/microsoft/xbox-gdk-samples/framepacing/"
    note: "CPU、GPU、バッファ、フレームのスケジューリングの関係を示す開発例。2026年9月14日公開。"
  - title: "AMD — FreeSync技術FAQ"
    url: "https://www.amd.com/en/products/graphics/technologies/freesync.html"
    note: "VRR、ティアリング、フレーム上限についてのメーカーFAQ。2026年12月31日確認。"
  - title: "NVIDIA Developer — Streamline SDKフレーム生成"
    url: "https://developer.nvidia.com/rtx/streamline/get-started"
    note: "フレーム生成とPresent呼び出し、FPS測定値の差についての開発者向け説明。2026年12月31日確認。"
---
ゲームの平均FPSが60と表示されても、カメラを回した瞬間にカクつくことがある。平均FPSは区間全体のフレーム数を時間で割った数値だ。**フレーム間の時間がどれほど均等か**は別の問題である。

## 1. 平均は同じでも間隔は異なる

60 FPSの理想的な均等間隔は1,000 ÷ 60 ≈ 16.67ms。120 FPSなら約8.33ms、30 FPSなら約33.33msだ。以下の仮想データを比較する。

| 区間 | 連続する間隔3つ（ms） | 合計 | 平均FPS |
|---|---|---:|---:|
| A | 50/3, 50/3, 50/3 | 50ms | 60 |
| B | 10, 10, 30 | 50ms | 60 |

どちらも3間隔 ÷ 0.05秒 = 60 FPSだ。Bでは3つ目の間隔が30msとなり、動きが不規則に感じられる可能性がある。図と表は原理を説明する仮想値で、実際のゲームを測定したものではない。

PresentMonの公式文書はアプリによるフレーム提出間隔と、実際に画面が変化する間隔を区別する。[1] 測定ツールのフレーム時間の定義を確認しよう。Microsoftのフレームペーシング例はCPU・GPU処理、バッファ、表示スケジュールがFPSや遅延に関わることを示す。[2]

## 2. 設定変更時に同じ場面を60秒ずつ測る

1. ゲーム内の場所、解像度、ドライバーの版、カメラ経路を記録する。
2. ロードや初期シェーダー準備の終了後、同じ経路を60秒ずつ3回実行する。再現可能な内蔵ベンチマークも利用できる。
3. 平均FPS、同じ指標のフレーム時間グラフ、長い間隔の回数（例：33.33ms超）を記録する。対応ツールなら95パーセンタイルのフレーム時間も記録する。小さいほど長い間隔を抑える方向だ。
4. 解像度、影、FPS上限など1項目だけを変えて再測定する。実際の負荷が高い戦闘でも確認する。

60 FPSを目標にする場合、30msのような長い間隔を平均値だけで見落とさないようにしたい。CPUやGPUへの負荷はゲームと設定によって異なる。FPS上限で持続可能な速度を維持できる場合もあるが、カクつきの原因が自動的に解消するわけではない。

## 3. リフレッシュレートとフレーム生成を区別する

Hzは画面の更新頻度、FPSはフレーム率だ。対応環境では可変リフレッシュレート（VRR）がフレームの到着と画面更新を合わせ、ティアリングや不均等な表示を軽減できる。効果は対応範囲や設定に左右され、ゲーム自体の遅い処理をなくすものではない。[3]

フレーム生成は中間画像を追加するので、ゲームエンジンの生成フレーム率と表示用に提出されたフレーム率が異なることがある。NVIDIAの開発文書も測定ツール間のFPS差について説明している。[4] フレーム生成のオン・オフを分けて記録し、できれば表示FPSと操作への反応を比較する。フレーム間隔は入力から画面表示までの全体遅延とは同じ指標ではない。

最高のFPSや最低の描画品質を無条件に選ぶ必要はない。同じ場面でフレーム間隔と反応を比較すれば、自分のゲームに合う設定を判断できる。
