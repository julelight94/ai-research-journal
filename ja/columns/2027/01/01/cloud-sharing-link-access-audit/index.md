---
title: "クラウドの共有リンクを消しても相手がファイルを開けるのはなぜ？"
description: "リンクの対象、閲覧・編集、直接権限と継承権限を分ける3分の確認。"
permalink: "/ja/columns/2027/01/01/cloud-sharing-link-access-audit/"
category: "暮らしのIT"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/cloud-sharing-link-access-audit/"
image: "/assets/images/cloud-sharing-link-access-audit-ja.svg"
image_alt: "仮想アクセス権表: 公開閲覧＋直接編集 リンク保有者 閲覧 / 招待した編集者 編集; 公開アクセスだけ解除 なし / 編集; 直接編集だけ解除 閲覧 / 閲覧; 両方解除・継承なし なし / なし."
image_caption: "編集部の架空権限モデル。実アカウント試験ではない。"
date: 2027-01-01 11:35:00 +0900
sources:
  - title: "Google Drive — Share and manage access to files and folders"
    url: "https://support.google.com/drive/answer/7166529?co=GENIE.Platform%3Ddesktop&hl=en"
    note: "対象・役割・継承、ダウンロード設定。"
  - title: "Microsoft — Share files and folders in Microsoft OneDrive"
    url: "https://support.microsoft.com/en-us/onedrive/share-files-and-folders-in-microsoft-onedrive"
    note: "OneDrive対象、操作とアカウント差。"
  - title: "Microsoft — Manage sharing and permissions in OneDrive and SharePoint"
    url: "https://support.microsoft.com/en-us/onedrive/sharepoint/manage-sharing-and-permissions-in-onedrive-and-sharepoint"
    note: "職場・学校の複数経路管理。"
  - title: "Apple — Share files and folders in iCloud Drive on iPhone"
    url: "https://support.apple.com/guide/iphone/share-files-and-folders-in-icloud-drive-iph17f9f92a6/27/ios/27"
    note: "iOS 27ガイド、リンク変更と再共有。"
---

クラウド文書の共有リンクを消しても相手がファイルを開けるとしたら、何を確認すべきか。共有対象、可能な操作、権限の経路は別の問題だ。

## 1. リンクを送る前に三つ確認

- **対象：** 指定した人、組織内、リンクを持つ全員など、誰がアクセスできるか。Google Driveの制限付き・リンク保有者、OneDriveの対象設定、iCloud Driveの選択した人・リンク保有者は名称と条件が異なる。一般リンクが転送されると受け取った人も開ける場合がある。
- **操作：** 閲覧、コメント・レビュー、編集を確認する。閲覧のみは非公開という意味ではなく、ダウンロード制限とも別である。
- **経路：** 直接招待、リンク、グループ、親フォルダやサイトから継承した権限を確認する。Google Driveは共有フォルダの継承を説明し、Microsoftは全経路のうち最も高い権限が有効だと説明する。ファイル単体の権限を下げても別経路が残り得る。

## 2. 仮想の権限表

個人情報のない架空PDFに、リンク保有者への閲覧権限と招待アカウントBへの直接編集権限があるとする。他経路とサービス例外がない単純モデルであり、PDFの編集機能そのものを保証しない。

| 設定 | 未招待のリンク保有者 | 同じリンクを持つB |
|---|---|---|
| 公開閲覧＋直接編集 | 閲覧 | 編集権限 |
| リンク公開アクセスだけ解除 | なし | 編集権限 |
| 直接編集だけ解除 | 閲覧 | 閲覧 |
| 両方解除、継承なし | なし | なし |

各行は初期状態から独立に変更した例。Bがグループや親フォルダから閲覧権限を得ていれば、両方解除しても閲覧できる。特定URLが無効でも別の許可経路で開ける場合がある。権限と特定URLの有効性は別だ。

## 3. 共有解除はコピー回収ではない

OneDriveの職場・学校向け案内はメインリンク・追加リンク・直接・グループ・フォルダ権限を別に確認するよう説明する。個人アカウントの画面は異なる場合がある。AppleはiCloud Driveでリンク保有者から選択した人に切り替えると元のリンクが無効になり、新しい招待が必要と案内する。再共有時には旧リンクが有効に戻る場合もある。

Google Driveにはダウンロード・コピー・印刷制限があるが、共有解除だけで相手が既に保存した独立コピーを回収できるとは限らない。表示内容が別の手段で移される可能性もある。機密資料は必要最小限だけ共有し組織規則に従う。

## 4. 3分の確認手順

1. 個人資料のないテスト用ファイルを別に作り、共有が許可された環境だけで試す。機密原本の公開や実務権限の勝手な変更はしない。
2. アクセス管理で対象、閲覧・編集、直接権限、グループ、フォルダを記録。承認済みテストに受取人アカウントが参加できればそのアカウントで確認し、ログアウトした別ブラウザーでも公開アクセスを試す。所有者画面だけで判断しない。
3. テストリンクの共有を終了し、両方の視点で再確認。必要な権限は維持し不要な経路を整理する。未招待のログアウト画面が拒否されても、組織内や別のログイン済みアカウントまで遮断されたとは限らない。

3分は手順の目安。管理者が制限した設定は変えず担当者の指示に従う。公式資料は2027年1月1日確認。実ファイルやアカウントの権限を操作した試験結果ではない。
