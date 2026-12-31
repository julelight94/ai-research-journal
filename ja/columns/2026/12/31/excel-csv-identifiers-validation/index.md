---
layout: localized-post
lang: ja
translation_of: /columns/2026/12/31/excel-csv-identifiers-validation/
title: "Excelで00123が123になる理由：CSVの識別子を守る3つの確認"
description: "自動変換による先頭ゼロや長い識別子の欠落を防ぐため、CSVの取り込み型と検証条件を設定する。"
date: 2026-12-31 16:35:00 +0900
permalink: /ja/columns/2026/12/31/excel-csv-identifiers-validation/
category: "業務データ管理"
section: life
image: "/assets/images/excel-csv-identifiers-validation-ja.svg"
image_alt: "架空の識別子00123と123は数値変換で同じになり、テキストなら区別できる。"
image_caption: "編集部制作の架空データ図。Excelの実測画面ではない。"
sources:
  - title: "Microsoft Excel — 先頭ゼロと長い数値を保持"
    url: "https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers"
    note: "公式資料、2026年12月31日確認。"
  - title: "Microsoft Learn — Power Query テキスト/CSV接続"
    url: "https://learn.microsoft.com/en-us/power-query/connectors/text-csv"
    note: "公式資料、2026年12月31日確認。"
  - title: "Microsoft Learn — Power Queryのデータ型"
    url: "https://learn.microsoft.com/en-us/power-query/data-types"
    note: "公式資料、2026年12月31日確認。"
---
CSVを直接Excelで開くと商品コードの先頭のゼロが消えることがある。売上の合計が正しくても異なるコードが一つになれば、検索や商品別集計は間違う可能性がある。数量や金額とは異なり、商品コードなどの識別子は計算する値ではなく**文字列**だ。

## 1. 値が変わる小さな例

以下の3行は架空のCSVで、実際の商品や取引ではない。

```csv
item_id,units
00123,20
123,30
```

| 確認 | テキスト保持 | 数値変換 |
|---|---:|---:|
| 行数 | 2 | 2 |
| 数量合計 | 50 | 50 |
| 異なる識別子の数 | 2 | 1 |

00123と123が異なるコードという前提なら、数値変換によって識別子が衝突する。MicrosoftはExcelの自動変換が先頭ゼロを削除し、15桁の精度を超える数値を失う可能性を説明している。[1] 例として架空の16桁識別子1234567890123456を数値にすると最後の桁が保持されない場合がある。表示形式でゼロを補うことと元データを保持することは違う。

## 2. 原本を保存し、取り込みから設定する

1. 元のCSVはそのまま残し、新しいExcelブックを開く。
2. 対応するWindows版Excelでデータ → テキストまたはCSVからを選び、区切り文字と文字コードを確認する。
3. 型の自動検出を無効にできる場合は無効にして、まずテキストとして読む。Power Queryに自動の数値変換ステップがあれば、元データの段階から削除または変更する。桁を失ってからテキストに変更しても復元できない。[2][3]
4. item_idをテキスト、unitsを整数にして読み込む。次のファイルにも同じ規則を適用する。

バージョンやOSによってメニューは異なる。該当製品の公式文書を確認しよう。この記事は公式文書に基づく練習手順で、Excelを実測したレビューではない。

## 3. 合計が一致しても3つを確認する

- 行数は原本と一致するか。
- 数量合計は50で、数値列にエラーや欠損がないか。
- 異なる識別子が2つあり、00123と123が元の文字列のままか。

実際の業務では予想される識別子数を原本と業務ルールで決め、重複と思われる行を勝手に削除しない。検証に失敗したら原本から取り込み直す。保存したCSVを開き直すときも自動変換が起こり得るので再度確認する。

合計だけを検査する自動レポートでは識別子の衝突を見落とす。列の意味を記録した小さなデータ辞書とこの検査を用意すると、繰り返し作業でもエラーに気づきやすい。
