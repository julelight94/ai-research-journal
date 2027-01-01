---
title: "모니터 27인치 QHD와 4K: 글씨 크기와 작업공간은 어떻게 달라질까?"
description: "화면 크기·해상도·PPI·배율을 구분하고 같은 책상에서 비교하는 3분 점검법."
permalink: "/columns/2027/01/01/monitor-ppi-resolution-scaling-workspace/"
category: "생활 IT"
section: "life"
life_topic: "가전·IT"
tags: ["모니터","PPI","해상도","배율"]
mid_article_ads: true
image: "/assets/images/monitor-ppi-resolution-scaling-workspace.svg"
image_alt: "화면의 물리적 픽셀 밀도: 24″ FHD 91.8 PPI, 27″ QHD 108.8, 27″ 4K 163.2, 32″ 4K 137.7. 논리 작업공간 예시: QHD 100%와 4K 150%, 둘 다 약 2560×1440."
image_caption: "편집부 계산 · 실제 모니터 실측 또는 OS 동작 보장 아님"
date: 2027-01-01 10:35:00 +0900
sources:
  - title: "Microsoft — Change your screen resolution and layout in Windows"
    url: "https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-your-screen-resolution-and-layout-in-windows"
    note: "Windows 배율과 권장 해상도."
  - title: "Microsoft — Change the size of text in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/change-the-size-of-text-in-windows"
    note: "텍스트 크기와 전체 배율의 구분."
  - title: "Apple — Change your Mac display’s resolution"
    url: "https://support.apple.com/en-gb/guide/mac-help/mchl86d72b76/mac"
    note: "Mac 디스플레이 해상도와 스케일 성능."
  - title: "MDN — Window: devicePixelRatio property"
    url: "https://developer.mozilla.org/en-US/docs/Web/API/Window/devicePixelRatio"
    note: "물리·CSS 픽셀과 페이지 확대."
---

같은 27인치 모니터인데 4K가 QHD보다 글씨가 무조건 작을까? 해상도가 높을수록 더 넓게 사용할 수도 있고, 글씨와 아이콘 크기를 유지하며 더 많은 픽셀로 그릴 수도 있다. 세 가지 숫자를 나누어 보자.

## 1. 화면 크기, 해상도, 픽셀 밀도

인치는 물리적 대각선 길이, 해상도는 가로·세로 픽셀 수다. PPI는 인치당 픽셀 수로, 정사각형 픽셀과 표기 대각선 크기를 가정하면 다음과 같다.

PPI = √(가로 픽셀² + 세로 픽셀²) / 대각선 인치

| 화면 크기 | 기본 해상도 | 계산 PPI |
|---|---|---:|
| 24인치 FHD | 1920×1080 | 91.8 |
| 27인치 QHD | 2560×1440 | 108.8 |
| 27인치 4K UHD | 3840×2160 | 163.2 |
| 32인치 4K UHD | 3840×2160 | 137.7 |

모두 가상 규격의 산술 예시다. 같은 27인치에서 4K UHD는 QHD보다 PPI가 1.5배이고 총 픽셀은 2.25배다. 4K라도 화면이 커지면 PPI는 낮아진다. 실제 제품의 유효 화면 크기와 패널 특성은 다를 수 있다. PPI 하나로 색감이나 모든 화질을 판단할 수 없다.

## 2. 높은 픽셀 수와 넓은 작업공간은 다르다

가상의 균일 배율 모형에서 QHD를 100%로 사용하면 논리 작업공간은 2560×1440이다. 4K를 150%로 사용하면 3840÷1.5 = 2560, 2160÷1.5 = 1440이므로 같은 명목 작업공간을 얻는다. 즉 같은 크기의 요소를 더 많은 물리 픽셀로 그리는 방식도 가능하다. 작업표시줄과 창 테두리, 앱별 DPI 지원, 글꼴, 브라우저 확대율, OS의 합성 방식은 실제 사용 공간에 영향을 준다. 이 계산은 특정 앱·macOS·Windows 동작의 보장이 아니다.

Windows의 디스플레이 설정에서 권장 해상도와 배율을 구분할 수 있으며 낮은 출력 해상도는 문자와 이미지의 선명도를 떨어뜨릴 수 있다는 Microsoft 안내가 있다. 글씨만 확대하는 접근성 옵션도 별도다. Mac은 시스템 설정의 디스플레이에서 목적에 맞는 해상도 옵션을 설정하며 스케일된 해상도는 성능에 영향을 줄 수 있다. 브라우저의 devicePixelRatio 역시 페이지 확대에 따라 달라질 수 있으므로 OS 배율과 언제나 같다고 가정하지 않는다.

{% include mid-ad.html %}

## 3. 계산을 직접 확인하기

아래 Python 3 예시는 실제 장비를 읽거나 설정을 바꾸지 않는다. 위 PPI와 배율 계산을 일곱 개의 검사로 확인했다.

```python
from math import hypot, isclose

def ppi(w, h, diagonal):
    return hypot(w, h) / diagonal

assert round(ppi(1920, 1080, 24), 1) == 91.8
assert round(ppi(2560, 1440, 27), 1) == 108.8
assert round(ppi(3840, 2160, 27), 1) == 163.2
assert round(ppi(3840, 2160, 32), 1) == 137.7
assert isclose(ppi(3840, 2160, 27) / ppi(2560, 1440, 27), 1.5)
assert (3840 * 2160) / (2560 * 1440) == 2.25
assert (3840 / 1.5, 2160 / 1.5) == (2560, 1440)
print("7 checks passed")
```

게임은 데스크톱 UI 배율과 별도로 렌더링 해상도나 내부 해상도 배율을 가질 수 있다. 렌더링 픽셀 수가 2.25배라고 프레임률이 정확히 역비례한다고 볼 수 없다. 게임 엔진과 그래픽 설정, GPU 및 업스케일링도 영향을 준다.

## 4. 구매 전 기존 화면에서 3분 비교

1. 현재 화면 크기, 권장 기본 해상도, OS 배율을 기록한다.
2. 동일한 브라우저 문서와 스프레드시트를 열어 권장 해상도를 유지하면서 지원되는 배율 또는 글씨 크기만 한 단계 바꾼다. 원래 설정을 기억하고 되돌릴 수 있어야 한다.
3. 평소 앉는 위치에서 글씨 읽기, 표시되는 열과 창 수, 앱별 깨짐을 비교하고 원래 설정으로 돌아온다. 후보 모니터에서도 가능하다면 같은 작업을 확인한다.

3분은 비교 순서의 예시이지 기기 테스트 결과가 아니다. 원하는 작업공간과 읽기 편한 크기를 함께 정한 뒤 픽셀 밀도를 비교하는 편이 4K라는 이름만 보고 고르는 것보다 낫다. 아래 공식 문서는 2027-01-01에 확인했다. 특정 제품·가격·건강 효과를 추천하거나 보장하지 않는다.
