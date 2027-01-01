---
title: "게임패드 데드존 10%를 두 번 적용하면 왜 미세 조작이 둔해질까?"
description: "스틱 드리프트 필터와 두 단계 데드존의 가상 계산으로 중립 입력과 의도적 움직임을 비교한다."
permalink: "/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
category: "게임 장비 가이드"
section: "life"
life_topic: "가전·IT"
tags: ["게임패드","데드존","드리프트","Steam Input"]
mid_article_ads: true
image: "/assets/images/controller-deadzone-drift-two-layer-test.svg"
image_alt: "두 단계 데드존 가상 모형: 입력 크기 0–1, 출력 크기 0–1. 한 단계 10%; 두 단계 10%씩; 시작점 0.10 vs 0.19."
image_caption: "편집부 1축 계산. 실제 장치나 게임 실측이 아니다."
date: 2027-01-01 14:35:00 +0900
sources:
  - title: "Godot — Controllers, gamepads, and joysticks (Dead zone)"
    url: "https://docs.godotengine.org/en/stable/tutorials/inputs/controllers_gamepads_joysticks.html#dead-zone"
    note: "중립 입력·드리프트와 데드존 설명."
  - title: "Microsoft — Getting Started With XInput (Dead Zone)"
    url: "https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput#dead-zone"
    note: "장치 편차, 원형 영역과 재정규화."
  - title: "Valve — Steamworks Input Source Modes"
    url: "https://partner.steamgames.com/doc/features/steam_controller/input_source_modes"
    note: "게임 데드존, 안티 데드존, 버퍼와 곡선."
---

게임패드 스틱에서 손을 뗐는데 카메라가 움직이거나, 조금 움직였는데 반응이 없다면 데드존부터 살펴볼 수 있다. Godot의 문서는 중립 부근의 의도하지 않은 아날로그 값을 걸러야 하지만 미세한 실제 입력을 없애지 않는 범위가 중요하다고 설명한다. Microsoft의 XInput 안내도 장치별 편차와 원형 필터·선택적 재정규화 사례를 다룬다.

## 1. 데드존과 반응 곡선 구분하기

데드존은 중립 근처 입력을 무시하는 영역이다. 반응 곡선은 그 밖의 입력을 출력으로 바꾸는 방법이다. Steam Input의 공식 문서에는 게임 자체 데드존과 이를 보상하는 안티 데드존, 중립 여유를 만드는 별도 버퍼, 응답 곡선이 나온다. 무조건 데드존을 모두 없애면 원치 않는 움직임이 발생할 수 있다. 실제 게임과 입력 매핑 계층의 설정이 다르므로 수치와 이름만으로 동일한 계산이라고 가정하지 않는다.

## 2. 가상 계산: 10%를 두 번 적용하면

한 축의 정규화 입력 x가 -1~1이고 데드존 d가 0≤d<1이라고 하자. 이 예시는 임계값을 지나면 남은 범위를 선형으로 0~1에 다시 맞춘다.

f_d(x) = sign(x) × max(0, (|x|−d)/(1−d))

첫 단계가 10%, 두 번째 단계도 10%로 재정규화된 결과에 적용된다면 두 번째 입력이 0.1을 넘어야 반응한다. 원래 입력은 0.1+0.9×0.1=0.19를 넘어야 한다. 일반식은 1−(1−d1)(1−d2)이다. 단순 합인 20%가 아니다.

| 입력 x | 한 단계 10% | 두 단계 각 10% |
|---:|---:|---:|
| 0.05 | 0.00000 | 0.00000 |
| 0.15 | 0.05556 | 0.00000 |
| 0.20 | 0.11111 | 0.01235 |
| 0.50 | 0.44444 | 0.38272 |
| 1.00 | 1.00000 | 1.00000 |

가상 모형에서 작은 입력을 더 많이 잃는 것을 보여 준다. 실제 구현은 반경 기반, 축별, 재정규화 없음, 비선형 곡선 등일 수 있다. 이 계산을 특정 게임의 실제 설정값에 그대로 적용할 수 없다.

{% include mid-ad.html %}

## 3. 직접 계산 검증

아래 Python 3의 유리수 계산은 원래·두 단계 유효 임계값 결과와 음수 대칭을 검사한다. 어떤 게임이나 장치를 조작하지 않는다.

```python
from fractions import Fraction as F
def deadzone(x, d):
    sign = -1 if x < 0 else 1
    return sign * max(F(0), (abs(x) - d) / (1 - d))

d = F(1, 10)
effective = 1 - (1 - d) ** 2
assert effective == F(19, 100)
for x in map(F, ["0.05", "0.15", "0.20", "0.50", "1"]):
    a = deadzone(x, d)
    b = deadzone(a, d)
    assert b == deadzone(x, effective)
    assert deadzone(-x, d) == -a
    assert deadzone(deadzone(-x, d), d) == -b
    print(f"{float(x):.2f} {float(a):.5f} {float(b):.5f}")
assert deadzone(deadzone(F("0.19"), d), d) == 0
print("All assertions passed")
```

## 4. 3분 동안 중립과 미세 이동을 비교한다

1. 로컬 메뉴나 훈련 공간에서 현재 게임·입력 매핑 설정을 기록한다. 앱이 입력 표시를 제공한다면 손을 떼었을 때 값과 화면 움직임을 확인한다.
2. 스틱을 천천히 아주 조금씩 기울이고 언제 처음 반응하는지, 부드럽게 움직이는지 관찰한다. 한 방향뿐 아니라 반대 방향도 비교한다.
3. 게임 또는 입력 매핑 계층 중 하나의 지원 설정만 소폭 바꾸고 같은 위치에서 다시 본 뒤 원래 값으로 돌아갈 수 있게 한다. 안티 데드존은 무조건 높이지 않는다.

3분은 점검 순서의 예시이며 고장을 진단하거나 드리프트를 치료하는 검사가 아니다. 실제 장치 편차가 의심된다면 제조사 지원을 확인한다. 분해·개조나 게임 규칙 우회 없이 실행 가능한 비교를 먼저 하자. 공식 문서는 2027-01-01 확인했다.
