---
title: "PDF में अक्षर दिखते हैं पर खोज नहीं होती? OCR की तीन जाँच"
description: "चलाए गए काल्पनिक PDF परीक्षण से टेक्स्ट और स्कैन इमेज का अंतर, फिर अक्षर तथा पढ़ने का क्रम जाँचें।"
permalink: "/hi/columns/2027/01/02/pdf-searchable-text-ocr-check/"
category: "दस्तावेज़ गाइड"
section: "life"
layout: "localized-post"
lang: "hi"
translation_of: "/columns/2027/01/02/pdf-searchable-text-ocr-check/"
image: "/assets/images/pdf-searchable-text-ocr-check-hi.svg"
image_alt: "टेक्स्ट PDF 1 खोज परिणाम; केवल इमेज PDF 0 खोज परिणाम; काल्पनिक OCR गलती: मूल ID-010 ≠ ID-O10. स्वतंत्र परीक्षण · OCR गलती काल्पनिक"
image_caption: "स्वतंत्र परीक्षण · OCR गलती काल्पनिक"
date: 2027-01-02 01:35:00 +0900
sources:
  - title: "W3C WAI — PDF7: Performing OCR on a scanned PDF document to provide actual text"
    url: "https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF7.html"
    note: "PDF7: OCR, अक्षर और पढ़ने का क्रम।"
  - title: "Adobe Acrobat — Recognize text in scanned PDFs with Acrobat"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
    note: "मूल रखें, OCR जाँचें।"
  - title: "Google Drive Help — Convert PDF and photo files to text"
    url: "https://support.google.com/drive/answer/176692?hl=en"
    note: "इमेज/PDF कन्वर्ज़न और फ़ॉर्मैट सीमाएँ।"
---

PDF पन्ने में शब्द दिखने का मतलब उसमें खोजने और चुनने योग्य वास्तविक टेक्स्ट होना नहीं है। स्कैन किया PDF केवल इमेज हो सकता है। ऑप्टिकल कैरेक्टर रिकग्निशन (OCR) इमेज से अक्षर पहचानता है, पर सही होने की गारंटी नहीं।

## खोज योग्य होना पूरी एक्सेसिबिलिटी नहीं

W3C की WCAG PDF7 तकनीक स्रोत फ़ाइल न मिलने पर स्कैन में OCR लगाने की बात करती है। बदलने के बाद हर पन्ने पर सही अक्षर और पढ़ने का क्रम जाँचें। खोज योग्य टेक्स्ट से शीर्षक संरचना, तालिका संबंध या वैकल्पिक टेक्स्ट अपने आप सही नहीं हो जाते। [1]

Adobe Acrobat की आधिकारिक जानकारी मूल स्कैन की कॉपी रखने और OCR परिणाम समीक्षा/सुधार की सलाह देती है। Google Drive की इमेज/PDF से टेक्स्ट गाइड बताती है कि तालिका, कॉलम और फुटनोट जैसे फ़ॉर्मैट सही नहीं आ सकते। [2][3]

## काल्पनिक दस्तावेज़ों का स्थानीय परीक्षण

संपादकीय परीक्षण में PyMuPDF 1.26.6 से काल्पनिक ID-010 वाला PDF और उसी पन्ने की रेंडर की गई इमेज वाला दूसरा PDF मेमोरी में बनाया। OCR बिना अंदर के टेक्स्ट में खोजने पर पहले में एक परिणाम, केवल इमेज में शून्य आया। दूसरे से निकला टेक्स्ट खाली था।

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

यह चलाया गया कृत्रिम दस्तावेज़ परीक्षण है, व्यावसायिक OCR की सटीकता का मूल्यांकन नहीं। ऑटो OCR वाले ऐप इमेज PDF में भी परिणाम दे सकते हैं; खोज विफल होने से ही फ़ाइल को केवल इमेज नहीं कह सकते।

मान लें OCR ने अंक 0 को अंग्रेज़ी O पढ़कर ID-O10 बना दिया। यह काल्पनिक गलती है, वास्तविक OCR आउटपुट नहीं। ID-010 से एक अक्षर अलग होने पर भी काम में अलग पहचान बन सकती है। केवल दिखावट नहीं, कॉपी किए मान की मूल से तुलना करें।



## कॉपी पर तीन जाँच

1. **खोज:** दिखाई देने वाला शीर्षक या अनोखी ID खोजें। सभी ज़रूरी पन्ने देखें।
2. **कॉपी:** हानिरहित परीक्षण टेक्स्ट स्थानीय एडिटर में पेस्ट करें। 0/O, 1/I, तारीख, चिह्न और इकाइयाँ जाँचें; तालिका की पंक्ति, कॉलम और योग मूल से मिलाएँ।
3. **क्रम:** स्क्रीन रीडर या निकाले टेक्स्ट में कॉलम, तालिका, फुटनोट का क्रम जाँचें। पूरी एक्सेसिबिलिटी के लिए संरचना और टैग भी सत्यापित करें।

मूल सुरक्षित रखें और OCR कॉपी पर काम करें। संवेदनशील अनुबंध या निजी डेटा अनधिकृत कन्वर्ज़न साइट पर अपलोड न करें। स्वीकृत स्थानीय या अधिकृत प्रोसेसिंग वातावरण इस्तेमाल करें और कॉपी प्रतिबंध न तोड़ें। परीक्षण में कोई असली काम दस्तावेज़ या निजी डेटा नहीं था।
