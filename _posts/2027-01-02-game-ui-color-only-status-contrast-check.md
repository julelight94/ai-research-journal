---
title: "게임의 빨간색·초록색 표시만으로 상태를 알 수 있을까?"
description: "색을 구분하기 어려운 상황에도 상태를 전달하는 모양·문구를 점검한다."
date: 2027-01-02 12:35:00 +0900
permalink: "/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
category: "게임 접근성"
section: life
life_topic: "가전·IT"
tags: ["Game UI", "Accessibility", "Color", "Contrast"]
mid_article_ads: true
image: "/assets/images/game-ui-color-only-status-contrast-check.svg"
image_alt: "가상의 빨강·초록 원은 비슷한 휘도, 색을 제거해도 모양과 문구가 있는 상태는 구별된다."
image_caption: "편집부 제작 개념도 · 색각 이상 시뮬레이션이 아님"
sources:
  - title: "Microsoft — Xbox Accessibility Guideline 103"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103"
    note: "보존된 XAG 103 지침"
  - title: "Microsoft — Accessibility metadata"
    url: "https://learn.microsoft.com/en-us/gaming/game-publishing/concepts/metadata-accessibility"
    note: "보존된 색상 옵션 태그 설명"
  - title: "W3C — Understanding Use of Color"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html"
    note: "WCAG 웹 색상 사용 기준"
  - title: "W3C — Understanding Contrast (Minimum)"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html"
    note: "sRGB 상대 휘도와 명암비"
---
게임에서 스킬을 사용할 수 있는지, 상호작용할 수 있는지 알려주는 작은 색상 표시가 있다. 색의 의미가 중요할수록 색을 바꾸는 기능뿐 아니라 다른 단서를 확인할 필요가 있다.

## 색상과 명암은 별개다

Microsoft의 보존된 Xbox 접근성 지침 XAG 103은 중요한 정보를 색으로만 전달하지 않도록 권고한다. 해당 페이지는 현재 갱신되지 않는 아카이브다. 보존된 접근성 메타데이터 안내에는 모양·패턴·아이콘·문구 또는 중요 색상의 조절 같은 선택지가 나오며, 전체 화면 필터만으로는 그 안내의 색상 옵션 태그 조건을 충족하지 않는다고 설명한다. 최신 인증 규칙으로 해석하지 않는다. [1,2]

웹 접근성에 관한 W3C WCAG 2.2의 색 사용 기준도 색만으로 정보를 전달하지 않도록 한다. 별도의 명암 대비 계산을 같이 참고할 수 있다. 이 웹 기준을 모든 게임의 인증 기준으로 그대로 적용하는 것은 아니다. [3,4]

## 두 상태의 가상 예시

같은 크기의 원 두 개를 상상하자. 초록색 #488A4F는 준비 완료, 빨간색 #D54F4F는 재사용 대기를 나타낸다. W3C의 sRGB 상대 휘도 공식으로 계산하면 각각 약 0.2012와 0.2030이며 두 색 사이 명암비는 약 1.01:1이다. 코드로 검산한 가상의 색 조합이다. 화면 전체의 접근성 점수나 사람의 색각을 측정한 것은 아니다.

| 가상 UI | 색을 없앴을 때 남는 것 |
|---|---|
| 두 원의 색만 다름 | 둘 다 같은 모양 |
| 준비 완료에 체크, 대기에 시간 표시와 문구 | 색이 아니어도 다른 상태 단서 |

원래 색을 유지하되 모양·문구를 추가할 수 있다. 회색조의 개념도는 색각 이상을 정확히 시뮬레이션하는 것이 아니며, 실제 사용자가 알아볼 수 있는지 확인해야 한다.

{% include mid-ad.html %}

## 플레이어와 기획자를 위한 3분 검사

1. 테스트 장면에서 스킬 준비 여부, 상호작용, 선택 대상 등 중요한 상태를 3개 적는다. 각 상태가 색 외에 무엇으로 표현되는지 확인한다.
2. 설정에서 개별 색 조절 또는 추가 아이콘·텍스트가 있는지 확인하고 가상의 연습 장면에서 한 가지씩 바꿔 본다. 화면 필터만으로 판단하지 않는다.
3. 화면 배경이 바뀌어도 표시가 눈에 띄는지, 상태 변화가 다른 연출과 겹치지 않는지 확인한다. 색뿐 아니라 대비, 글자 크기, 지속시간도 기록한다. 기획 QA라면 실제 대상 사용자 테스트로 이어간다.

이 점검은 특정 게임의 접근성 인증이나 진단이 아니다. 다양한 사용 환경의 단서를 확인하는 출발점이다. 색상은 버릴 필요가 없지만, 색 없이도 의미를 전달하는 표시가 더 견고하다.
