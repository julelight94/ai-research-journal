---
date: 2027-01-02 15:35:00 +0900
title: "Excelのフィルター後の合計：SUMとSUBTOTAL 9・109の違い"
description: "4行の例で全体・フィルター対象・表示行の合計を区別し、報告時の集計範囲を確認する。"
permalink: "/ja/columns/2027/01/02/spreadsheet-filter-visible-row-subtotal/"
category: "業務ツール"
section: "life"
life_topic: "가전·IT"
tags: ["Excel","Google Sheets","SUBTOTAL"]
image: "/assets/images/spreadsheet-filter-visible-row-subtotal-ja.svg"
image_alt: "例：全体300、対象150、表示120。"
image_caption: "編集部作成・架空表の3種類の合計"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/02/spreadsheet-filter-visible-row-subtotal/"
sources:
  - title: "Microsoft Support — SUBTOTAL function"
    url: "https://support.microsoft.com/en-us/excel/functions/subtotal-function"
    note: "公式関数文書・コードと非表示の規則・2027-01-02確認"
  - title: "Google Docs Editors Help — SUBTOTAL function"
    url: "https://support.google.com/docs/answer/3093649?hl=en"
    note: "公式関数文書・自動フィルターと小計・2027-01-02確認"
---

## 数式が答えている問いを確認する

売上表でチームAだけに絞っても合計が変わらない場合、数式が全件を集計しているのか、表示中のデータを集計しているのか確認しましょう。ExcelとGoogleスプレッドシートの公式文書によると、合計用のSUBTOTALの9と109はどちらも自動フィルターで除外された行を集計しません。一方、手動で非表示にした行は9では含まれ、109では除外されます。[1][2]

## 4行で確認

空の練習用シートでA1をチーム、B1を金額とし、次の架空ポイントを入力します。実際の会社の数値ではありません。

| 行 | チーム | 金額 |
|---|---|---:|
| 2 | A | 120 |
| 3 | B | 80 |
| 4 | A | 30 |
| 5 | B | 70 |

表の外のD列に3つの数式を別々に入力し、フィルターの範囲をA1:B5に限定します。

```
=SUM(B2:B5)
=SUBTOTAL(9,B2:B5)
=SUBTOTAL(109,B2:B5)
```

| 状態 | SUM | SUBTOTAL 9 | SUBTOTAL 109 |
|---|---:|---:|---:|
| 非表示なし | 300 | 300 | 300 |
| Aのみ | 300 | 150 | 150 |
| Aのみ＋4行目を手動で非表示 | 300 | 150 | 120 |
| フィルターなし＋4行目のみ非表示 | 300 | 300 | 270 |

4行目の非表示は削除ではありません。状態を変更して元に戻しながら表と比較します。最後の状態はフィルターを解除し、必要なら4行目を再度非表示にして作ります。結果は公式文書の規則に基づく期待値で、独立した計算モデルで検算しました。ExcelやSheetsを実行して測定したものではありません。地域設定によって数式の区切りがセミコロンになる場合もあります。



## 報告にはどの合計を使うか

表示状態と無関係な予算全体はSUM、手動非表示を含むフィルター対象は9、表示されている明細だけなら109が適しています。常にチームAを集計する報告なら画面のフィルターに依存せず、数式や別の検証に条件を明記します。109はアクセス制御ではありません。非表示行は保護されていないので外部共有前に権限と機密データを確認してください。

## 3分間の確認

- フィルター解除時とチーム指定時の集計範囲を記録する。
- 明細1行を手動で非表示にし、9と109の違いを確認して元に戻す。
- 範囲内に小計がある場合は重複集計に注意する。SUBTOTALは入れ子のSUBTOTALを除外しますが、任意の合計セルをすべて検出するわけではありません。

これは縦方向の行データが前提です。Excelでは列を非表示にしても横方向の範囲に対する109から値が除外されるわけではありません。[1] 合計欄には全体・フィルター対象・表示行のどれかを明記しましょう。
