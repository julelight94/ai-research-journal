---
title: "와우 포에버 레이드 소비품: 150분 공략에 비약 몇 개를 준비할까?"
description: "12월 11일 변경된 능력치 비약의 지속시간과 영약 재료비를 분리해 계산한다."
date: 2027-01-02 10:35:00 +0900
permalink: "/columns/2027/01/02/wow-forever-raid-elixir-duration-material-budget/"
category: "게임 가이드"
section: game
game: "World of Warcraft: Forever"
tags: ["WoW Forever", "Alchemy", "Raids", "Consumables"]
mid_article_ads: true
image: "/assets/images/wow-forever-raid-elixir-duration-material-budget.svg"
image_alt: "가상의 150분 연속 사용에서 기존 30분 비약은 5개, 변경된 60분 비약은 3개."
image_caption: "편집부 계산 도해 · 사망·공백 없는 가상 조건"
sources:
  - title: "Blizzard — WoW: Forever Hotfixes - December 18, 2026"
    url: "https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-18-2026"
    note: "12월 11일 변경의 공식 누적 기록"
  - title: "Blizzard — Adjustments to Consumables are Now Live - December 11"
    url: "https://us.forums.blizzard.com/en/wow/t/adjustments-to-consumables-are-now-live-december-11/2447585/1"
    note: "12월 11일 공식 첫 게시물"
  - title: "Blizzard — A Letter From the WoW Forever Team"
    url: "https://us.forums.blizzard.com/en/wow/t/a-letter-from-the-wow-forever-team/2455660"
    note: "12월 19일 개발팀 공식 안내"
---
레이드를 준비하면서 예전의 비약 지속시간을 기준으로 가방을 채우면 필요 이상으로 살 수 있다. 반대로 매번 사망이나 버프 소실이 있는 공략에서 시간만 나누어 준비하면 부족할 수 있다. 와우 포에버의 2026년 12월 11일 공식 변경을 기준으로 소비량과 제작비를 따로 예산화하자.

## 무엇이 바뀌었나

Blizzard의 12월 11일 공식 공지와 12월 18일까지의 핫픽스 모음에 따르면, 원래 30분 지속됐던 능력치 증가 비약은 60분으로 늘었다. 기존 60분 비약, 짧은 유틸리티·재미용 물약은 이 변경 대상이 아니다. Winterfall Firewater와 Distilled Firewater는 별도로 20분에서 30분이 됐다. [1,2]

같은 공지에서 Flask of the Titans의 Gromsblood 필요량은 30→20, Stonescale Oil은 10→6으로 감소했다. 이는 변경된 두 재료이며, 전체 레시피나 제작 수율을 의미하지 않는다. 12월 19일 개발팀은 초기 대규모 튜닝이 계속 같은 빈도로 이루어질 의도는 아니라고 설명했다. 다만 이후 변경 가능성은 있으므로 현재 게임 안 제작창과 아이템 설명을 확인한다. 새해 신규 핫픽스라고 주장하는 글이 아니다. [3]

## 150분 동안 효과가 끊기지 않는 가상 계획

한 종류의 적용 대상 비약으로 150분 동안 효과를 유지하고 싶다고 가정하자. 사망, 중첩 충돌, 공백, 조기 갱신이 없다고 가정하면:

| 지속시간 | 필요량(올림) | 가상 단가 2골드일 때 |
|---|---:|---:|
| 30분 | 5개 | 10골드 |
| 60분 | 3개 | 6골드 |

같은 가상 단가라면 4골드 차이지만 실제 서버 시세는 아니다. 효과 소실이나 필요한 여러 종류의 비약, 공략 지연에 대비한 여분은 별도로 계획한다. 물약 사용은 재사용 대기시간과 역할 요구량이 달라 이 비약 계산을 그대로 적용하지 않는다.

{% include mid-ad.html %}

## 제작비 변화를 따로 계산하기

가상의 Gromsblood 단가 0.5골드, Stonescale Oil 단가 0.8골드라면 위 영약의 두 변경 재료비는 기존 30×0.5+10×0.8=23골드, 변경 후 20×0.5+6×0.8=14.8골드다. 차이는 8.2골드다. 계산을 독립 코드로 검산했다.

이는 두 재료에 대한 가상 소계로, 기타 재료·제작 조건·특성 보너스·경매 비용·완제품 가격은 포함하지 않았다. 재료를 직접 채집해도 판매할 수 있었던 게임 내 가격을 기회비용으로 비교할 수 있다. 실제 경매장 거래나 수익을 측정한 것이 아니다.

## 레이드 전 5분

1. 자신이 사용하는 비약별 실제 지속시간과 사망 시 유지 여부를 게임에서 확인한다. 예상 사용 시간과 필요한 재적용 횟수를 따로 적는다.
2. 현재 서버·진영의 필요한 재료 가격과 완제품 가격을 확인하고 본인의 제작 수율을 반영해 비교한다.
3. 시작 전에 공략 리더와 요구 소비품을 확인하고 실제 사용량·남은 개수를 종료 후 기록한다. 다음 공략은 이 기록으로 여분을 조정한다.

12월의 공식 변경은 소비량과 재료량의 조정이지 골드 절약을 보장하지 않는다. 이 독립 가이드는 게임 내 골드 계산이며 Blizzard와 무관하다.
