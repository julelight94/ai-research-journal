---
title: "Visible PDF text that won't search: three checks for OCR results"
description: "An executed synthetic PDF test distinguishes text from raster scans, followed by character and reading-order checks."
permalink: "/en/columns/2027/01/02/pdf-searchable-text-ocr-check/"
category: "Document workflow guide"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/pdf-searchable-text-ocr-check/"
image: "/assets/images/pdf-searchable-text-ocr-check-en.svg"
image_alt: "Text PDF 1 search hit; Image-only PDF 0 search hits; Fictional OCR error: Original ID-010 ≠ ID-O10. Independent test · OCR error is fictional"
image_caption: "Independent test · OCR error is fictional"
date: 2027-01-02 01:35:00 +0900
sources:
  - title: "W3C WAI — PDF7: Performing OCR on a scanned PDF document to provide actual text"
    url: "https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF7.html"
    note: "PDF7: OCR, text and reading-order validation."
  - title: "Adobe Acrobat — Recognize text in scanned PDFs with Acrobat"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
    note: "Keep originals and review OCR results."
  - title: "Google Drive Help — Convert PDF and photo files to text"
    url: "https://support.google.com/drive/answer/176692?hl=en"
    note: "Image/PDF conversion and format limitations."
---

Seeing words on a PDF page does not mean the file contains actual searchable, selectable text. A scanned PDF may contain only an image. Optical character recognition (OCR) recognizes characters corresponding to that image, but does not guarantee correctness.

## Searchability is not full accessibility

W3C's WCAG PDF7 technique describes applying OCR to scans when the authoring source is unavailable. After conversion, check each page for correctly recognized text and proper reading order. Searchable text does not automatically guarantee correct headings, table relationships or alternative text. [1]

Adobe's official Acrobat guidance also recommends keeping an original scan copy and reviewing or correcting OCR. Google Drive's image/PDF conversion guidance notes that formatting such as tables, columns and footnotes may not transfer reliably. [2][3]

## A local test using fictional documents

The editorial test used PyMuPDF 1.26.6 to create a PDF containing fictional ID-010 and another PDF containing the rendered page as an image, both in memory. Searching the embedded text without OCR returned one hit in the first and zero in the image-only PDF. The latter's text extraction was empty.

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

This is an executed synthetic-document test, not a commercial OCR accuracy evaluation. Apps with automatic OCR may return results from image PDFs, and a failed search alone does not prove a file is image-only.

Imagine OCR misreading zero as letter O and producing ID-O10. This is a fictional error example, not an observed OCR output. It differs by one character from ID-010 but could be a different identifier in a workflow. Compare copied values with the original, not only visual appearance.



## Three checks on a copy

1. **Search:** find a title or unique identifier you see on the page. Check all pages needed, not only one.
2. **Copy:** paste harmless test text into a local editor. Check 0/O, 1/I, dates, signs and units. Compare table rows, columns and totals with the original.
3. **Order:** use a screen reader or extracted text to check columns, tables and footnotes. For full accessibility, also verify structure and tags.

Keep the original and work on an OCR copy. Do not upload sensitive contracts or personal data to unauthorized conversion websites. Use an approved local or authorized processing environment and do not bypass copy restrictions. No real workplace record or personal data was used in this test.
