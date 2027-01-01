---
title: "PDFの文字が見えるのに検索できない？OCR結果の3点確認"
description: "架空PDFの実行テストでテキストと画像スキャンを区別し、文字と読み順を確認する。"
permalink: "/ja/columns/2027/01/02/pdf-searchable-text-ocr-check/"
category: "文書作業ガイド"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/02/pdf-searchable-text-ocr-check/"
image: "/assets/images/pdf-searchable-text-ocr-check-ja.svg"
image_alt: "テキストPDF 検索1件; 画像だけのPDF 検索0件; 架空のOCR誤認: 原本 ID-010 ≠ ID-O10. 独自テスト・誤認例は架空"
image_caption: "独自テスト・誤認例は架空"
date: 2027-01-02 01:35:00 +0900
sources:
  - title: "W3C WAI — PDF7: Performing OCR on a scanned PDF document to provide actual text"
    url: "https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF7.html"
    note: "PDF7：OCR、文字と読み順の検証。"
  - title: "Adobe Acrobat — Recognize text in scanned PDFs with Acrobat"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
    note: "原本保存とOCR確認。"
  - title: "Google Drive Help — Convert PDF and photo files to text"
    url: "https://support.google.com/drive/answer/176692?hl=en"
    note: "画像/PDF変換と書式の限界。"
---

PDFに文字が見えても検索・選択できる実テキストが含まれるとは限らない。紙のスキャンは画像だけの場合がある。光学文字認識（OCR）は画像に対応する文字を認識するが、正確さを保証しない。

## 検索可能とアクセシビリティは別

W3CのWCAG PDF7技法は原本作成ファイルがなければスキャンにOCRを適用できると説明する。変換後は各ページで文字と読み順を確認する。検索可能でも見出し構造、表の関係、代替テキストまで自動的に正しいとは限らない。[1]

Adobe Acrobatの公式資料も原本のスキャンを保存しOCR結果を確認・修正するよう勧める。Google Driveの画像・PDFテキスト変換では表、段組み、脚注などの書式が適切に移らない場合がある。[2][3]

## 架空文書でのローカル検索テスト

編集部はPyMuPDF 1.26.6で架空文字列ID-010を含むPDFと、ページを画像として挿入したPDFをメモリ内で生成した。OCRなしで埋め込みテキストを検索すると前者1件、画像のみは0件。後者のテキスト抽出は空だった。

```python
import fitz  # PyMuPDF
word = "ID-010"
text_doc = fitz.open()
page = text_doc.new_page()
page.insert_text((72, 72), word)
image = page.get_pixmap()

scan_doc = fitz.open()
scan_page = scan_doc.new_page(width=page.rect.width,
                              height=page.rect.height)
scan_page.insert_image(scan_page.rect, pixmap=image)

assert len(page.search_for(word)) == 1
assert len(scan_page.search_for(word)) == 0
assert scan_page.get_text().strip() == ""
assert word != "ID-O10"
print("Text: 1 hit; image-only: 0 hits")
```

実行済みの合成文書テストで、商用OCRの精度評価ではない。自動OCRのあるアプリなら画像PDFでも検索結果が出る場合があり、検索失敗だけで画像PDFと断定できない。

例えば数字0を英字Oと誤認してID-O10になったと仮定する。これは架空の誤り例で実際のOCR出力ではない。ID-010との差は1文字でも業務上は別識別子になり得る。見た目だけでなくコピーした値を原本と比較する。



## コピーで3点確認

1. **検索：** 見えている見出しや固有番号を検索。必要な全ページを確かめる。
2. **コピー：** 無害なテスト文をローカルエディタに貼り、0/O、1/I、日付、符号、単位を確認。表の行列や合計も原本と比較。
3. **順序：** スクリーンリーダーや抽出テキストで段組み、表、脚注の読み順を確認。全体のアクセシビリティが必要なら構造とタグも検証する。

原本を上書きせずOCRコピーで作業する。個人情報や契約書などは無許可の変換サイトにアップロードしない。許可済みのローカルまたは承認済み環境を使い、コピー制限を回避しない。このテストに実務文書や個人情報は使用していない。
