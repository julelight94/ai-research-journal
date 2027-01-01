---
title: "PDF 문자는 보이는데 검색이 안 될 때: OCR 결과의 3가지 점검"
description: "텍스트 PDF와 이미지 스캔의 차이를 실제 가상 문서 테스트로 확인하고 OCR의 숫자·읽기 순서 오류를 점검한다."
permalink: "/columns/2027/01/02/pdf-searchable-text-ocr-check/"
category: "업무 문서 가이드"
section: "life"
life_topic: "가전·IT"
tags: ["PDF","OCR","문서","접근성"]
mid_article_ads: true
image: "/assets/images/pdf-searchable-text-ocr-check.svg"
image_alt: "텍스트 PDF 검색 1건; 이미지만 있는 PDF 검색 0건; 가상 OCR 오인 예: 원본 ID-010 ≠ ID-O10. 독립 테스트 · OCR 오인 예는 가상"
image_caption: "독립 테스트 · OCR 오인 예는 가상"
date: 2027-01-02 01:35:00 +0900
sources:
  - title: "W3C WAI — PDF7: Performing OCR on a scanned PDF document to provide actual text"
    url: "https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF7.html"
    note: "PDF7: OCR와 문자·읽기 순서 검증."
  - title: "Adobe Acrobat — Recognize text in scanned PDFs with Acrobat"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
    note: "원본 보존과 OCR 결과 검토."
  - title: "Google Drive Help — Convert PDF and photo files to text"
    url: "https://support.google.com/drive/answer/176692?hl=en"
    note: "이미지/PDF 변환 및 서식 한계."
---

PDF 화면에 글자가 보이더라도 검색과 복사가 가능한 실제 텍스트가 들어 있다는 뜻은 아니다. 종이를 스캔한 PDF는 페이지 이미지밖에 없을 수 있다. 광학 문자 인식(OCR)은 이미지 속 글자에 대응하는 텍스트를 인식하지만 정확성을 보장하지는 않는다.

## 검색 가능과 접근성은 다르다

W3C의 WCAG PDF7 기법은 원본 작성 파일이 없다면 스캔에 OCR을 적용할 수 있다고 설명한다. 변환 후 페이지마다 실제 문자가 정확히 인식되고 적절한 읽기 순서로 제공되는지 확인해야 한다. 텍스트가 검색된다고 제목 구조, 표 관계, 이미지 대체텍스트까지 자동으로 정확해지는 것은 아니다. [1]

Adobe Acrobat의 공식 문서도 원본 스캔 사본을 보존하고 OCR 결과를 검토·수정하도록 안내한다. Google Drive의 이미지/PDF 텍스트 변환 안내는 표, 열, 각주 등의 서식이 제대로 변환되지 않을 수 있다고 밝힌다. [2][3]

## 직접 만든 가상 문서로 검색 테스트

편집부는 PyMuPDF 1.26.6에서 가상의 문자열 ID-010을 넣은 PDF와, 그 페이지를 이미지로 바꿔 삽입한 PDF를 메모리에서 생성했다. 별도의 OCR을 적용하지 않고 내장 텍스트를 검색하자 첫 파일은 1건, 이미지 파일은 0건이었다. 후자의 텍스트 추출도 빈 문자열이었다.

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

이것은 실제 실행한 합성 문서 테스트이지 상용 OCR 엔진의 정확도 평가가 아니다. 앱에 자동 OCR이 있다면 이미지 PDF에서도 검색 결과가 나타날 수 있고, 검색 실패만으로 이미지 파일이라고 단정할 수도 없다.

가령 OCR이 숫자 0을 영문 O로 잘못 읽어 ID-O10을 만들었다고 하자. 이 문자열은 가상의 오류 예시이며 실제 OCR 결과가 아니다. 원본 ID-010과 문자 하나가 다르지만 업무상 다른 식별자가 될 수 있다. 눈에 보이는 모양뿐 아니라 복사된 값과 원본을 비교해야 한다.

{% include mid-ad.html %}

## 사본에서 세 가지 확인

1. **검색:** 눈으로 확인한 제목이나 고유 번호를 검색한다. 한 페이지가 아니라 필요한 모든 페이지를 확인한다.
2. **복사:** 민감하지 않은 테스트 문구를 로컬 메모장에 붙여 숫자 0/O, 1/I, 날짜, 부호, 단위를 확인한다. 표의 행·열과 합계도 원본과 대조한다.
3. **순서:** 화면 읽기 도구나 텍스트 추출 결과에서 다단 문서, 표, 각주의 순서가 올바른지 확인한다. 문서 접근성 전체가 필요하다면 구조와 태그까지 검증한다.

원본을 덮어쓰지 말고 OCR 사본으로 작업한다. 개인정보·계약서 등 민감한 자료는 무단으로 외부 변환 사이트에 올리지 않는다. 조직이 허용하는 로컬 또는 승인된 처리 환경을 사용하고, 파일의 복사 제한을 우회하지 않는다. 이 글의 테스트에는 실제 업무 문서나 개인 데이터가 사용되지 않았다.
