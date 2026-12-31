---
title: "家のWi-Fiが遅い？ルーターを買い替える前に3か所で測ろう"
description: "有線・ルーター付近・問題のある部屋の速度と遅延を比較し、ボトルネックを絞り込む。"
permalink: "/ja/columns/2027/01/01/home-wifi-three-location-speed-test/"
category: "暮らしのIT"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/home-wifi-three-location-speed-test/"
image: "/assets/images/home-wifi-three-location-speed-test-ja.svg"
image_alt: "仮想測定の中央値: 有線 490 Mbps (12 ms), ルーター付近 430 Mbps (15 ms), 問題の部屋 80 Mbps (45 ms). 部屋の速度は近くの約18.6%."
image_caption: "架空の例・実測値ではない"
date: 2027-01-01 04:35:00 +0900
sources:
  - title: "Google — Test internet speed and improve your Nest or Google Wifi internet connection"
    url: "https://support.google.com/googlehome/answer/6246634"
    note: "ルーター側測定と時間・端末の影響。"
  - title: "Google — Mesh test guide: Improve your network performance"
    url: "https://support.google.com/googlehome/answer/7620337"
    note: "メッシュ接続と配置。"
  - title: "Microsoft — Wi-Fi and your home layout"
    url: "https://support.microsoft.com/en-gb/windows/experience/connectivity-networking/wi-fi-and-your-home-layout"
    note: "場所別測定と周波数帯の違い。"
  - title: "Apple — Recommended settings for Wi-Fi routers and access points"
    url: "https://support.apple.com/en-us/102766"
    note: "2026-12-14公開。帯域・チャネル・セキュリティ。"
---

通信が遅いからといって高価なルーターが必要とは限らない。インターネット回線、ルーター、端末、部屋の構造を比較すると、先に調べるべきポイントを絞れる。これは故障を断定する診断ではない。

## 1. 同じ条件で3か所を比較

可能なら同じノートPCをルーターのLANポートに有線接続し、Wi-Fiを切る（A）。次にケーブルを外し、ルーターの近くでWi-Fi接続する（B）。最後に実際に困っている部屋で測定する（C）。有線が使えない場合はAを空欄にし、ルーター自体の回線測定機能があれば別の参考値として記録する。測定サーバーや方法が異なることがあるので、PCの数値と同一視しない。Googleの公式案内もルーター側の測定と端末性能の違いを説明している。

同じ測定ツールとサーバーを使い、近い時間帯に各地点で3回ずつ測る。ダウンロード・アップロード（Mbps）と遅延（ms）を記録する。大きなダウンロードやバックアップが終了した状態を基準とし、VPN、周波数帯、接続先メッシュノード、時刻も控える。夜だけ遅いなら夜に3地点とも再測定する。遅延は小さいほどよいが、サーバーとの距離や負荷にも左右される。同じ種類の遅延指標を比較しよう。

## 2. 架空の数値で解釈する

| 地点 | ダウンロード3回（Mbps） | 中央値 | 遅延中央値の例 |
|---|---:|---:|---:|
| A 有線 | 480, 500, 490 | 490 | 12 ms |
| B 近く | 420, 440, 430 | 430 | 15 ms |
| C 部屋 | 70, 90, 80 | 80 | 45 ms |

編集部が作った例で実測値ではない。3つの値を並べた中央の値なら一度だけの最高速度に引きずられにくい。C/B = 80/430 ≈ 18.6%。低下が目立つので宅内の無線経路を先に調べる理由になる。全地点で遅ければ回線、ルーター処理、測定サーバー、端末、同時通信を確認する。Aは速いがBも遅ければWi-Fi設定や端末、周波数の混雑を比較する。これらのパターンだけで原因は確定できない。

## 3. 一つずつ変更して再測定

2.4 GHzは壁を隔てても届きやすい傾向があるが混雑しやすい。5 GHzや6 GHzは近距離で高い転送速度を得られることがある。6 GHzは両方の機器が対応する必要があり、地域の規則に従う。まず密閉した棚からルーターを出すなど配置だけを変え、3地点を再測定する。メッシュでは電波の悪い部屋の奥にノードを置くのではなく、既存ノードとの接続を確認し、その中間を試すというGoogleの案内が役立つ。

ネットワーク名やチャネルをむやみに変えない。Appleは対応する帯域を有効にし、チャネル自動選択、2.4 GHzで20 MHz幅、全帯域で同じ一意のネットワーク名を推奨する。Microsoftは帯域の比較のため異なる名前も提案する。機器別の指針が異なるので設定を保存してメーカーの案内に従おう。セキュリティを弱めたり許可されていないチャネルを使ったりしない。

## 4. 買い替えの必要性を判断

変更前後で部屋の速度と遅延の中央値、通話やゲームが実際に途切れるかを比較する。複数の端末で有線も遅い状態が続くなら時刻、測定値、契約条件を添えてISPに相談できる。一部屋だけ悪く配置で改善するなら購入より先にその対策を試す。一台だけ遅ければ同じ場所で別の端末を試す。必要な活動が安定するかが判断基準だ。

以下の公式資料を2027年1月1日に確認した。特定製品の推奨や実際の家庭の診断ではなく、契約回線や買い替えの効果を保証するものではない。
