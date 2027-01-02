---
date: 2027-01-02 20:35:00 +0900
title: "Steam Deck 호환 등급과 평균 FPS는 왜 따로 봐야 할까?"
description: "2026년 11월 공개된 평균 프레임과 분포의 의미를 구분하고, 같은 평균에서도 플레이 경험이 다를 수 있음을 확인한다."
permalink: "/columns/2027/01/02/steam-deck-compatibility-mean-fps-histogram/"
category: "게임 성능 가이드"
section: "life"
life_topic: "가전·IT"
tags: ["Steam Deck","FPS","Compatibility"]
image: "/assets/images/steam-deck-compatibility-mean-fps-histogram.svg"
image_alt: "두 가상 게임의 평균은 45 FPS지만 A는 45에 10개 표본, B는 30과 60에 각각 5개가 있다."
image_caption: "편집부 제작 · 동일 가중치의 가상 10표본, 실제 Steam 통계 아님"
mid_article_ads: true
sources:
  - title: "Valve — Steam Deck and Steam Machine Compatibility Review"
    url: "https://partner.steamgames.com/doc/steamhardware/compat"
    note: "Valve 공식 개발자 문서 · 호환성 검사 기준 · 2027-01-02 확인"
  - title: "Valve — Steam Deck Framerate"
    url: "https://steamcommunity.com/games/593110/announcements/detail/685269801333948420"
    note: "Valve 공식 공지 · 2026-11-11 업데이트 · 평균과 분포의 범위"
---

## 호환성 아이콘은 내 목표 FPS가 아니다

Steam Deck에서 게임을 고를 때 완벽 호환(Verified) 표시와 실제 이용자의 평균 프레임을 한 가지 의미로 해석하기 쉽다. Valve의 공식 호환성 문서는 기본 설정 성능 기준으로 Steam Deck에서 800p 30fps를 제시하며, 컨트롤러 기본 설정, 버튼 표시, 텍스트 입력, 실행기 및 글자 가독성 같은 조건도 검토한다. Steam Machine의 문서상 성능 기준은 1080p 30fps이며 Deck의 평가를 다른 기기에서의 성능으로 그대로 해석하면 안 된다. [1]

Verified는 호환 검사를 통과했다는 표시이고, Playable은 수동 설정 등이 필요할 수 있다. Unknown은 아직 검토가 완료되지 않았다는 뜻이다. Unsupported에는 중요한 호환 문제나 성능 문제가 포함될 수 있으므로 상세 사유를 확인한다. 어떤 등급도 모든 상황에서 60fps나 원하는 배터리 시간을 보장하지 않는다.

## 2026년 11월 추가된 평균 FPS 읽는 법

Valve의 Steam Deck Framerate 공지는 2026년 11월 11일 업데이트에서 상점과 Steam 클라이언트에 이용자 평균 프레임과 분포가 공개되었다고 설명한다. 호환 검토가 완료된 게임에서 충분한 데이터를 확보한 경우 표시된다. 이용자가 제공에 동의한 익명 프레임 데이터로, 기본 프레임 제한을 사용한 Deck만 포함한다( OLED 90fps, LCD 60fps). 게임 내 임의의 그래픽 설정까지 통일한 실험은 아니다. [2] 따라서 기기 유형과 측정 범위를 확인해야 한다.

## 똑같은 평균 45fps, 다른 분포

아래는 편집부가 만든 가상 10개 표본의 단순 산술평균 예제다. Steam의 집계 알고리즘을 재현하거나 실제 게임을 측정한 결과가 아니다.

| FPS 표본값 | 게임 A 표본 수 | 게임 B 표본 수 |
|---|---:|---:|
| 30 | 0 | 5 |
| 45 | 10 | 0 |
| 60 | 0 | 5 |
| 산술평균 FPS | 45 | 45 |
| 40fps 이상인 표본 비율 | 100% | 50% |

A는 45×10÷10=45, B는 (30×5+60×5)÷10=45다. 가상의 40fps 목표를 만족하는 표본 비율은 100%와 50%로 다르다. 이 계산을 독립 코드로 검산했다. 표본 비율은 프레임 시간의 연속적인 안정성이나 실제 플레이 시간의 비율과 동일하지 않다. 실제 Steam 그래프도 낮은 구간의 표본이 얼마나 있는지 평균과 함께 확인할 때 더 유용하지만 사용자의 개인 경험을 정확히 예측하지는 못한다.

{% include mid-ad.html %}

## 3단계 비교 방법

- 상점의 현재 Steam Deck 호환성 상세를 열고 어떤 기능에 수동 조작이 필요한지 확인한다. 등급이 오래되었거나 업데이트가 있었다면 최신 정보를 확인한다.
- 평균 FPS 및 세부 분포가 제공되는 경우 OLED/LCD 구분, 자료의 시점, 본인이 원하는 FPS 근처의 분포를 확인한다. 표시가 없으면 성능이 좋거나 나쁘다고 단정하지 않는다.
- 이미 보유한 게임에서 평소 설정으로 짧게 시험한다. 메뉴뿐 아니라 복잡한 장면에서 조작과 글자가 읽히는지, 끊김이 있는지, 원하는 프레임에서 유지되는지 각각 기록한다. 설정을 바꿀 때는 한 번에 하나씩 바꾼다.

**호환성은 실행과 이용 편의 조건을, 사용자 통계는 특정 표본의 성능을, 직접 시험은 내 조건을 설명한다.** 세 가지를 구분하면 배지 하나나 평균 하나를 과신하지 않게 된다.
