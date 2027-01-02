---
title: "Before sharing a PDF: is a black rectangle enough?"
description: "A synthetic PDF experiment separates visual covering, actual redaction and hidden document data."
date: 2027-01-02 11:35:00 +0900
permalink: "/en/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
category: "Document guide"
section: life
life_topic: "가전·IT"
tags: ["PDF", "Redaction", "Privacy", "Metadata"]
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
image: "/assets/images/pdf-redaction-black-box-hidden-metadata-check-en.svg"
image_alt: "In a synthetic PDF, covering leaves one search hit, redaction zero, while metadata remains."
image_caption: "Original independent synthetic document test"
sources:
  - title: "Adobe — Redact and sanitize PDFs in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redacting-sanitizing.html"
    note: "Redaction versus sanitization"
  - title: "PyMuPDF — Page: redaction"
    url: "https://pymupdf.readthedocs.io/en/latest/classes/page/redaction.html"
    note: "Official redaction API and save limits"
---
Drawing a black rectangle over a name or number before sending a document may not be enough. A PDF's visual appearance and stored text are different layers.

## Covering versus removing

A shape drawn on top can hide text visually while leaving the original text in the file. Actual redaction removes selected content. Adobe's official guide distinguishes redaction of visible content from sanitization of hidden data such as metadata and embedded content. [1]

PyMuPDF's documentation likewise explains that marking a redaction region, applying it and saving appropriately are distinct steps. Images, annotations and data reused on other pages require separate attention. [2]

## Testing two synthetic PDFs

Using PyMuPDF 1.26.6 we generated two one-page PDFs in memory, each containing fictional DEMO-42 and a subject property of DEMO-META. One was covered with a black shape; the other had redaction applied. Both were saved as fresh PDF bytes and reopened.

| Synthetic PDF | Page search for DEMO-42 | Metadata DEMO-META |
|---|---:|---|
| Shape overlay | 1 hit | Remains |
| Applied redaction | 0 hits | Remains |

This is an actually executed synthetic-document test. Readers can check the concept using only their own generated test documents, not sensitive information.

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

Zero search hits applies only to this string and example. It does not establish removal of all hidden data or document security. Real documents can contain images, OCR layers, annotations, attachments, earlier versions and other paths.



## Three checks before sharing

1. Preserve the original securely and use the vendor's actual redaction feature on a separate distribution copy. Removal can be irreversible: inspect the intended region and context first.
2. Perform necessary hidden-data cleanup on the distribution copy. Review properties, annotations, attachments and links for data that should not be shared. Do not upload sensitive documents to unapproved online tools.
3. Reopen the saved copy and inspect every page. Check search and copy for content you are authorized to remove and test strings, how OCR and images appear, and accessibility. One unsuccessful search is not a completion test.

For genuinely sensitive material, use an approved organizational workflow and independent review. Only synthetic test PDFs were used here; no real personal information or another person's redacted document was read or recovered.
