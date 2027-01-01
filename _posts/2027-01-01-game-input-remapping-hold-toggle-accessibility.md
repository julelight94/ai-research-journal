---
title: "게임 조작키 변경과 길게 누르기 해제는 왜 다른 기능일까?"
description: "입력 재배치와 홀드·토글 설정의 차이를 알아보고, 구매 전 접근성 태그와 안전한 체험 점검으로 확인한다."
permalink: "/columns/2027/01/01/game-input-remapping-hold-toggle-accessibility/"
category: "게임 기기 가이드"
section: "life"
life_topic: "가전·IT"
tags: ["게임 접근성","입력 재배치","홀드","토글"]
mid_article_ads: true
image: "/assets/images/game-input-remapping-hold-toggle-accessibility.svg"
image_alt: "길게 누르기: 누름 횟수 8, 지속 누름 32 s. 토글: 누름 횟수 16, 지속 누름 0 s. 가상 8회 동작 · 실측 아님"
image_caption: "가상 8회 동작 · 실측 아님"
date: 2027-01-01 18:35:00 +0900
sources:
  - title: "Accessible Games Initiative — Resources for Tag Implementation"
    url: "https://accessiblegames.com/resources-for-tag-implementation/"
    note: "AGI 태그 공개 기술 기준, 입력 재배치·홀드·연타."
  - title: "Microsoft — Xbox Accessibility Guideline 107: Input (archived)"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107"
    note: "보존 문서 XAG 107: 입력 위치와 시간·복잡성."
  - title: "Valve — Steamworks: Getting Started for Players"
    url: "https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_players"
    note: "Steam Input 행동 집합과 상황별 설정."
---

게임에서 버튼을 바꿀 수 있는 것과 오래 누르지 않아도 되는 것은 다른 기능이다. 편한 위치로 키를 옮겨도 계속 누르거나 특정 시간 안에 여러 번 누르는 조건이 남아 있을 수 있다. 게임의 접근성 설명을 볼 때는 입력 위치·지속시간·입력 순서를 구분하자.

## 구매 전 태그 세 가지

Accessible Games Initiative(AGI)의 공개 기준은 Basic Input Remapping(디지털 입력 재배치)과 Full Input Remapping(디지털·아날로그 조작을 포함하는 행동별 재배치)을 구분한다. 두 태그의 요구사항에는 메뉴 조작과 예약된 시스템 입력의 예외가 있다. 단순히 여러 프리셋만 제공하거나 시스템에 의존하는 것은 기본 재배치 기준을 충족하지 못한다.

Playable without Button Holds는 진행에 필요한 디지털 홀드의 대체 방법을 요구한다. 예컨대 한 번 누르기나 토글이 있지만 아날로그 연속 조작은 예외다. Playable without Rapid Button Presses는 빠른 반복·정해진 시간의 연속 입력을 피할 수 있는 기능이다. 동시 입력까지 모두 제거한다는 뜻은 아니다. [1]

Microsoft의 XAG 107 보존 문서도 입력 위치만 바꾸는 것으로는 지속시간과 복잡성 문제가 해결되지 않을 수 있다고 설명한다. Steam Input은 게임이 지원하는 경우 상황별 행동 집합을 사용할 수 있어 메뉴와 실제 플레이의 매핑이 다를 수 있다. [2][3]

## 가상의 버튼 사용량 비교

연습 중 지도 오버레이를 4초씩 8번 표시한다고 가정하자. 홀드 방식은 버튼을 누르고 유지해야 표시된다. 토글은 눌렀다 떼어도 표시가 유지되고 다시 누르면 닫힌다. 둘 다 오버레이를 총 32초 표시하며, 다른 조작은 제외한다.

| 방식 | 누르기 시작 횟수 | 요구되는 지속 누름 시간 |
|---|---:|---:|
| 홀드 | 8회 | 32초 |
| 토글 | 16회 | 0초 |

토글은 지속 누름을 없애지만 이 예에서는 누르기 횟수가 두 배다. 0초는 요구되는 유지 시간이 없다는 뜻으로, 실제 탭에 물리적 시간이 전혀 걸리지 않는다는 말이 아니다. 어느 쪽이 편한지는 개인과 장치에 따라 다르다. 이 수치는 가상의 산술 예시이며 피로도나 실제 게임을 측정하지 않았다.

{% include mid-ad.html %}

## 체험판 또는 안전한 연습 메뉴에서 확인

1. 지원 기기와 플랫폼의 접근성 태그를 먼저 확인한다. 재배치 메뉴에서 원하는 행동을 선택해 다른 버튼에 옮길 수 있는지, 새 안내 문구와 실제 동작이 일치하는지 본다.
2. 토글, 단일 입력 또는 홀드 대체 기능이 있는지 확인한다. 짧은 지도 표시 같은 위험 없는 동작을 한 번 시작하고 멈춰 본다. 메뉴를 열고 닫은 뒤 상태와 취소 입력을 다시 확인한다.
3. 필요한 경우 게임 안의 설정을 우선 바꾸고, 플랫폼 매핑을 동시에 바꾸지 않는다. 기존 설정을 기록해 쉽게 되돌릴 수 있게 한다. 공식 지원과 게임 규칙이 허용하는 기능만 사용하고 반복 자동화나 외부 매크로를 피한다.

구매 전 필요한 기능이 필수 진행 구간에 적용되는지 확인하고, 체험판에서 볼 수 없는 구간은 공식 지원 정보나 개발자 안내를 참고하자. 이 점검은 전체 게임의 접근성 인증이 아니며 불편한 동작을 반복할 필요는 없다.
