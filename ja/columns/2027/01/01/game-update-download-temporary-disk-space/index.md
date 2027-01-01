---
title: "2GBのゲーム更新に、なぜ27GBの空き容量が必要になるのか"
description: "ダウンロード量・インストール容量・更新時の一時領域をSteamPipeと架空の計算例で区別する。"
permalink: "/ja/columns/2027/01/01/game-update-download-temporary-disk-space/"
category: "ゲームのストレージ"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/game-update-download-temporary-disk-space/"
image: "/assets/images/game-update-download-temporary-disk-space-ja.svg"
image_alt: "旧ファイル 24GB; DL 2GB; 新ファイル 25GB; 一時追加 27GB; 更新後 +1GB. 架空の例・実測ではない"
image_caption: "架空の例・実測ではない"
date: 2027-01-01 15:35:00 +0900
sources:
  - title: "Valve — Steamworks: Uploading to Steam"
    url: "https://partner.steamgames.com/doc/sdk/uploading"
    note: "変更チャンクの転送とパックの入れ替え。"
  - title: "Valve — Steam Support: Moving a Steam Installation and Games"
    url: "https://help.steampowered.com/en/faqs/view/4BD4-4528-6B2E-8327"
    note: "公式のライブラリ移動とセーブ保護。"
  - title: "Microsoft — Free up drive space in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/free-up-drive-space-in-windows"
    note: "Windowsで空き容量を確認。"
---

ゲームの更新量が小さくても空き容量の不足が表示されることがある。ネットワークで受信するデータ量とディスクに書き込む量は同じではない。SteamPipeの開発者向け資料と簡単な計算で整理してみよう。

## 3種類の容量を分ける

- **ダウンロード量：** ネットワークで受信する圧縮済みの変更データ。既存の内容を再利用できれば再取得は不要な場合がある。
- **インストール容量：** 更新後にディスクに残るゲームファイル。圧縮された転送量とは異なり、DLCや言語パックでも変わり得る。
- **一時的な空き容量：** パッチ適用中に追加で必要な領域。最終的な増加量を大きく上回ることがある。

ValveによるとSteamPipeはファイルを小さなチャンクに分け、変更部分を転送できる。ただしパックファイルの更新では、旧版と並行して新版を構築してから入れ替える。そのため通信が終わってもディスク処理が続く場合がある。[1]

## 架空のゲームで試算

同じドライブに24GBの既存パックファイルがあり、空きは18GBとする。更新で25GBの新パックを作る。2GBのダウンロードデータを別に保持し、旧版・新版・受信データが同時に存在するものと仮定する。他の一時ファイルはない。

| 項目 | 容量 |
|---|---:|
| 開始時の空き | 18GB |
| 別に保持する受信データ | 2GB |
| 新パック | 25GB |
| 同時に必要な追加領域 | 27GB |
| 仮定上の不足 | 9GB |
| 旧版と受信データ削除後の増加 | 1GB |

27GBはこの例の追加領域であり、Steam共通の必要容量の公式ではない。既存24GBは既に使用中なので二重に加えない。完了後に旧版と受信データを消す仮定では空きは17GBとなる。実際には別ドライブで一時データを扱ったり、順次領域を再利用したりする場合もある。



## 削除する前の3分チェック

1. Steamのストレージ設定でゲームの実際のインストール先を確認する。別ドライブの空きを混同せず、Windowsのエクスプローラーでも空き容量を記録する。[2][3]
2. Steamのダウンロード画面で転送進捗とディスク処理を比較する。通信終了後に処理が続いているだけなら停止とは断定しない。状態と空きを再確認する。
3. 容量不足でクライアントが止まった場合は、空きのある別ライブラリに移す公式機能を検討する。移動先の容量を確認し、別途保存されるセーブ、MOD、設定を先にバックアップする。Steam Cloudが全ファイルを保存するとは限らない。[2]

正常に進行中の更新を強制終了したり、ゲームフォルダ、キャッシュ、不明な一時ファイルを勝手に削除したりしない。エラーが続くならゲーム固有の公式サポートを確認しよう。数値は架空の計算であり、実際のゲームやドライブの測定結果ではない。
