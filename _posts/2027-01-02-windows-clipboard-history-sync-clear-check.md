---
title: "윈도우 클립보드 기록과 기기 동기화, 무엇을 지워야 할까?"
description: "복사한 내용이 어디에 남는지 세 층으로 나누고 가상의 예시로 확인하는 방법."
date: 2027-01-02 03:35:00 +0900
permalink: "/columns/2027/01/02/windows-clipboard-history-sync-clear-check/"
category: "디지털 생활"
section: life
life_topic: "가전·IT"
tags: ["Windows", "Clipboard", "Privacy"]
mid_article_ads: true
image: "/assets/images/windows-clipboard-history-sync-clear-check.svg"
image_alt: "가상 예시: 기록을 정리해도 고정 항목과 별도 문서는 남는다."
image_caption: "편집부 제작 개념도 · 실제 PC 검사 아님"
sources:
  - title: "Microsoft Support — Using the clipboard"
    url: "https://support.microsoft.com/en-us/windows/apps/using-the-clipboard"
    note: "Windows 10/11 공식 도움말"
  - title: "Microsoft Learn — Policy CSP: Privacy"
    url: "https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-privacy"
    note: "기기 간 동기화 관리 정책"
  - title: "Microsoft Learn — Clipboard Formats"
    url: "https://learn.microsoft.com/en-us/windows/win32/dataxchg/clipboard-formats"
    note: "앱별 기록 및 업로드 제외 형식"
---
복사한 문자열을 다른 문자열로 바꿨다고 이전 내용까지 사라진 것은 아니다. Windows 11에서 여러 PC를 쓰거나 화면을 공유하기 직전이라면, 복사 기록과 기기 간 동기화, 이미 붙여넣은 문서를 따로 관리하는 편이 좋다.

## 세 가지 층을 구분하기

- 현재 붙여넣기: 일반적인 Ctrl+V는 현재 클립보드의 내용을 사용한다.
- 기록: Win+V로 이전 항목을 선택할 수 있다. Microsoft 안내에 따르면 기록은 최대 25개, 항목 크기는 최대 4MB이며, 고정한 항목은 일반적인 기록 정리 및 재시작의 예외다.
- 동기화: 설정에서 기기 간 기능을 켜면 같은 Microsoft 또는 회사 계정으로 연결한 기기 사이에 텍스트를 자동 또는 선택적으로 보낼 수 있다. 수동 모드는 항목마다 전송을 선택하는 방식이다.

이 셋은 같은 스위치가 아니다. 회사 관리 PC의 정책은 동기화를 제한할 수 있고, 앱도 Windows에 특정 데이터의 기록 또는 업로드를 제외하도록 요청할 수 있다. 모든 앱이 동일하게 동작한다고 가정하지 말자. [1–3]

## 가상의 카드 두 장

문자 DEMO-A를 기록에 고정하고 DEMO-B를 일반 항목으로 복사한 뒤, B를 빈 로컬 메모에 붙여넣었다고 가정하자. 기록 정리로 일반 항목만 제거하면 기록에는 A 하나가 남고 별도 메모의 B도 그대로다. 원래 2개 중 기록 1개를 제거했지만, 붙여넣은 복사본은 회수하지 못한다.

이 예시의 집합 연산은 독립적인 코드로 검산했다. 실제 Windows 장치에서 삭제하거나 기록을 조회한 결과는 아니다. 동기화 지연, 앱 자체 기록, 다른 기기의 상태까지 나타내는 모델도 아니다.

{% include mid-ad.html %}

## 공유 화면 전에 3분 점검

1. 먼저 공유를 끈 상태에서 설정의 시스템 → 클립보드로 이동하여 기록과 기기 간 동기화 설정을 각각 확인한다. 필요 없는 동기화는 사용하지 않는 편이 좋다. 회사 PC라면 관리 정책을 우회하지 않는다.
2. 기록을 검토할 때 실제 고객명이나 인증정보로 실험하지 않는다. 개인 화면에서 고정 항목을 확인하고, 지우기 전에 필요한 내용을 별도 안전한 장소에 보관한다. Microsoft의 설정 화면에서 지우기는 기기와 클라우드의 일반 기록을 대상으로 하지만 고정 항목은 예외다. Win+V 메뉴의 전체 지우기는 기기 기록용이다. 원치 않는 고정 항목은 개별 메뉴를 확인한다.
3. 이미 메모나 메일에 붙인 내용, 다른 기기나 앱에 저장된 내용은 해당 위치에서 별도로 판단한다. 민감한 문자열이 유출되었다면 클립보드 정리를 완전한 회수로 여기지 말고 해당 서비스의 보안 절차를 따른다.

기록과 동기화를 끄는 것만으로 과거 복사본이 모두 삭제되었다고 단정할 수 없다. 필요한 기능을 골라 사용하면서, 복사하기 전에 민감한 정보인지 판단하는 습관이 가장 중요하다. 이 글은 Windows 10/11 공식 문서 중 주로 Windows 11 설정을 참고했으며 버전·정책에 따라 표시 명칭은 달라질 수 있다.
