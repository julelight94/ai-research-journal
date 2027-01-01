---
title: "Bluetoothイヤホン：映像は合うのにゲーム音が遅れる理由"
description: "操作から音が鳴るまでの時間と映像・音声の相対的なずれを区別する。"
date: 2027-01-02 05:35:00 +0900
permalink: "/ja/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
category: "デジタル生活"
section: life
life_topic: "가전·IT"
tags: ["Bluetooth", "Audio", "Latency", "Gaming"]
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
image: "/assets/images/bluetooth-audio-latency-lip-sync-game-response-ja.svg"
image_alt: "架空例：映像50ms、音170ms。映像だけ120ms遅らせると両方170msで一致。"
image_caption: "編集部作成の仮想タイムライン・実測ではない"
sources:
  - title: "Android Developers — Audio latency"
    url: "https://developer.android.com/ndk/guides/audio/audio-latency"
    note: "遅延の定義と計測の限界"
  - title: "Bluetooth SIG — Core 6.0 feature overview"
    url: "https://www.bluetooth.com/core-specification-6-feature-overview/"
    note: "Core 6.0技術解説、ISOAL改善"
  - title: "Bluetooth SIG — Improving latency and broadening audio horizons with Bluetooth LE Audio"
    url: "https://www.bluetooth.com/blog/improving-latency-and-broadening-audio-horizons-with-le-audio/"
    note: "LE Audio技術インタビュー、製品実測ではない"
---
動画では口の動きと声が合っていても、リズムゲームではボタンを押した後の音が遅く感じられることがある。異なる遅延を見ているためだ。イヤホンを替える前に区別しよう。

## 二種類の時間

映像と音声の同期は二つの信号のずれを指す。一方、操作から音が鳴るまでには入力伝達、アプリの処理、音声出力経路が含まれる。Androidの開発資料は入力、出力、往復、タッチの遅延を分けている。マイクとスピーカーの往復遅延をそのままイヤホンの出力遅延とは呼べない。[1]

Bluetooth SIGの技術解説では、音声フレームの符号化、伝送、受信処理が遅延に関係する。LE Audioの同期伝送とCore 6.0のフレーミング改善は関連遅延を減らせるが、バージョン名だけですべての製品・アプリの実際の反応時間は保証されない。[2,3]

## 架空の時間表：ずれ0と遅延0は違う

ボタン入力を0msとする。映像反応が50ms、音が170msなら、音は映像より120ms遅い。映像だけさらに120ms遅らせれば両方170msとなり、相対差は0msになる。しかし入力から音までは170msのままで、映像の反応も遅くなる。

録画済み動画では映像と音声の提示時刻を調整できるが、対話的ゲームでは将来のユーザー入力を先に再生できない。動画の同期が良いからゲームの反応も良いとは限らない。この単純モデルはコードで検算したが、実際のBluetooth製品の測定値や推奨許容値ではない。



## 購入前の3分比較

1. 同じ端末で見慣れた短い動画の口の動きと音を比較する。ゲームの遅延値に換算はしない。
2. ローカルゲームの練習モードで押すとすぐ効果音が鳴るボタンを何度か操作する。可能なら内蔵スピーカー、有線出力、Bluetooth出力を同じ場面・アプリ・音量条件で比較する。主観的な反応性チェックだ。
3. ゲームや端末に低遅延設定があれば一つずつ変更し、元に戻せるよう差を記録する。接続安定性や音質も確認する。スマートフォンで映像と音の相対差を撮影する場合、撮影機器自体の映像・音声遅延が混ざるため、正確な絶対遅延測定ではない。

動画視聴では相対同期、対話的ゲームでは操作の反応性が重要だ。製品名やコーデック名だけでなく実際の接続経路とアプリを比較しよう。
