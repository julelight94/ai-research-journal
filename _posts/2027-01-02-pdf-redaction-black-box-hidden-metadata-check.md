---
title: "PDF 공유 전 검은 사각형으로 가리면 끝일까?"
description: "가상 PDF 실험으로 덮기와 실제 삭제, 숨은 문서 정보의 차이를 본다."
date: 2027-01-02 11:35:00 +0900
permalink: "/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
category: "업무 문서 가이드"
section: life
life_topic: "가전·IT"
tags: ["PDF", "Redaction", "Privacy", "Metadata"]
mid_article_ads: true
image: "/assets/images/pdf-redaction-black-box-hidden-metadata-check.svg"
image_alt: "가상 PDF에서 도형으로 덮으면 검색 1건, 실제 가림 처리 후 0건, 문서 속성은 남는다."
image_caption: "편집부 독립 합성 문서 실험"
sources:
  - title: "Adobe — Redact and sanitize PDFs in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redacting-sanitizing.html"
    note: "가림 처리와 숨은 데이터 정리 구분"
  - title: "PyMuPDF — Page: redaction"
    url: "https://pymupdf.readthedocs.io/en/latest/classes/page/redaction.html"
    note: "공식 가림 처리 API와 저장 한계"
---
업무 문서를 보내기 전에 이름이나 번호를 검은 사각형으로 가리는 것만으로는 충분하지 않을 수 있다. PDF 화면에 보이는 모양과 파일에 저장된 텍스트는 다른 층이기 때문이다.

## 가리는 것과 없애는 것

도형을 위에 그리면 글자가 시각적으로 가려져도 원래 텍스트가 그대로 저장될 수 있다. 실제 가림 처리(redaction)는 선택한 내용을 문서에서 제거하는 기능이다. Adobe의 공식 안내는 본문에서 제거하는 가림 처리와 메타데이터, 첨부 내용 등 숨은 데이터를 별도로 정리하는 정화(sanitization)를 구분한다. [1]

PyMuPDF 공식 문서에서도 가림 영역을 표시하고 적용한 뒤 적절한 방식으로 저장해야 한다고 설명한다. 이미지나 주석, 다른 페이지에 재사용된 데이터는 별도 확인이 필요하다. [2]

## 직접 만든 두 가상 PDF의 실험

편집부는 PyMuPDF 1.26.6에서 가상의 문자열 DEMO-42가 적힌 한 페이지의 PDF 두 개를 메모리에 만들었다. 같은 문서 속성 subject에는 DEMO-META를 넣었다. 하나는 검은 도형으로 덮고, 다른 하나는 실제 가림 처리를 적용한 뒤 새 PDF 바이트로 저장하고 다시 열었다.

| 합성 PDF | DEMO-42의 페이지 내 검색 | 문서 속성 DEMO-META |
|---|---:|---|
| 도형 덮기 | 1건 | 남음 |
| 가림 처리 적용 | 0건 | 남음 |

이것은 실제 실행된 가상 문서 실험이다. 독자는 본인의 민감 정보 대신 아래처럼 자체 생성한 테스트 문서만 사용해 확인할 수 있다.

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

여기서 검색 0건은 이 예제의 해당 문자열에 대한 결과일 뿐, 모든 숨은 정보의 삭제나 문서의 보안을 증명하지 않는다. 실제 문서에는 이미지, OCR 레이어, 주석, 첨부, 이전 버전 등 다른 경로가 있을 수 있다.

{% include mid-ad.html %}

## 공유하기 전 3가지 확인

1. 원본을 안전하게 보존하고 별도의 배포용 사본에서 제조사가 안내하는 실제 가림 처리 기능을 사용한다. 내용 삭제는 되돌리기 어려우므로 대상 영역과 문맥을 먼저 확인한다.
2. 배포용 사본에서 필요한 숨은 정보 정리까지 수행한다. 문서 속성, 주석, 첨부 파일, 링크 등 공유 대상이 아닌 데이터가 없는지 검토한다. 민감한 문서를 승인되지 않은 온라인 도구에 올리지 않는다.
3. 저장한 사본을 다시 열어 페이지별로 검토한다. 본인이 삭제할 권한이 있는 내용과 테스트 문구의 검색·복사 결과, OCR과 이미지의 표시, 접근성을 모두 확인한다. 검색 실패 하나만으로 완료라고 판정하지 않는다.

민감한 실제 자료라면 조직이 승인한 절차와 독립 검토가 우선이다. 이 글은 테스트용 PDF만 다뤘으며 실제 개인정보나 다른 사람의 가려진 문서를 읽거나 복원하지 않았다.
