---
title: "PDFを共有する前に黒い四角で隠せば十分？"
description: "架空PDFの実験で見た目の覆い、実際の削除、隠れた文書情報を区別する。"
date: 2027-01-02 11:35:00 +0900
permalink: "/ja/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
category: "業務文書ガイド"
section: life
life_topic: "가전·IT"
tags: ["PDF", "Redaction", "Privacy", "Metadata"]
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
image: "/assets/images/pdf-redaction-black-box-hidden-metadata-check-ja.svg"
image_alt: "架空PDF：図形だと検索1件、墨消し後0件、文書属性は残る。"
image_caption: "編集部による独立合成文書実験"
sources:
  - title: "Adobe — Redact and sanitize PDFs in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redacting-sanitizing.html"
    note: "墨消しとサニタイズの区別"
  - title: "PyMuPDF — Page: redaction"
    url: "https://pymupdf.readthedocs.io/en/latest/classes/page/redaction.html"
    note: "公式墨消しAPIと保存の限界"
---
文書を送る前に氏名や番号を黒い四角で覆うだけでは不十分なことがある。PDFの見た目と保存された文字は異なる層だからだ。

## 覆うことと消すこと

上に図形を描けば文字が見えなくなっても元の文字がファイルに残り得る。実際の墨消し（redaction）は選択した内容を削除する機能だ。Adobe公式案内では可視内容の墨消しと、メタデータや埋め込み内容など隠れた情報のサニタイズを分けている。[1]

PyMuPDF公式文書でも領域指定、墨消し適用、適切な保存が必要だと説明する。画像、注釈、別ページで再利用されたデータは別途確認が必要だ。[2]

## 自作した二つの架空PDFを実験

PyMuPDF 1.26.6で架空のDEMO-42を記した1ページPDFをメモリ上で二つ生成し、文書のsubject属性にDEMO-METAを入れた。一方は黒い図形で覆い、もう一方は墨消しを適用して、新しいPDFバイトとして保存後に開き直した。

| 合成PDF | DEMO-42のページ検索 | メタデータDEMO-META |
|---|---:|---|
| 図形で覆う | 1件 | 残る |
| 墨消し適用 | 0件 | 残る |

実際に行った合成文書実験だ。機密情報ではなく自作テスト文書だけで確認できる。

```python
import fitz

word = "DEMO-42"
def make(mode):
    d = fitz.open()
    d.set_metadata({"subject": "DEMO-META"})
    p = d.new_page()
    p.insert_text((72, 72), word)
    r = p.search_for(word)[0]
    if mode == "cover":
        p.draw_rect(r, color=(0,0,0), fill=(0,0,0))
    else:
        p.add_redact_annot(r, fill=(0,0,0))
        p.apply_redactions()
    return fitz.open("pdf", d.tobytes(garbage=4))

cover = make("cover")
redacted = make("redact")
assert len(cover[0].search_for(word)) == 1
assert len(redacted[0].search_for(word)) == 0
assert redacted.metadata["subject"] == "DEMO-META"
print("cover=1; redacted=0; metadata remains")
```

検索0件はこの例の文字列についての結果であり、隠れた情報すべての削除や安全性を証明しない。実文書には画像、OCR層、注釈、添付、旧版など別の経路があり得る。



## 共有前に三つ確認

1. 原本を安全に保持し、配布用コピーでメーカーの正式な墨消し機能を使う。削除は不可逆の場合があるため対象範囲と文脈を先に確認する。
2. 配布用コピーで必要な隠れた情報の整理も行う。文書属性、注釈、添付、リンクに共有不要な情報がないか確認する。機密文書を未承認のオンラインツールにアップロードしない。
3. 保存したコピーを開き直し、全ページを点検する。削除権限のある内容とテスト文字列の検索・コピー、OCRと画像の表示、アクセシビリティも確認する。検索失敗一つを完了基準にしない。

機密文書には組織の承認済み手順と独立レビューを優先する。ここでは合成テストPDFだけを扱い、実際の個人情報や他人の墨消し文書を読み取ったり復元したりしていない。
