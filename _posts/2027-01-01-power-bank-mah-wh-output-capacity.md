---
title: "보조배터리 10,000mAh가 휴대폰에 그대로 전달되지 않는 이유"
description: "mAh의 기준 전압, Wh 에너지, W 출력과 정격 출력 용량을 구분하고 충전 횟수를 가상 계산한다."
permalink: "/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
category: "생활 IT"
section: "life"
life_topic: "가전·IT"
tags: ["보조배터리","Wh","mAh","USB PD"]
mid_article_ads: true
image: "/assets/images/power-bank-mah-wh-output-capacity.svg"
image_alt: "P15ZM: 배터리 표기 에너지 37 Wh, 5V 정격 출력 환산 27.5 Wh; 정격 표기의 비율 74.32%. NPB1055R: 출력 전압별 환산 5V 29Wh, 9V 28.8Wh, 20V 28Wh. 최대 W는 별도."
image_caption: "편집부 계산 · 제조사 표기값, 실측 효율 아님"
date: 2027-01-01 13:35:00 +0900
sources:
  - title: "Xiaomi — P15ZM product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000mah-integrated-cable/specs/"
    note: "P15ZM 공식 사양, 내부·출력 정격 구분."
  - title: "Xiaomi — NPB1055R product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000-55w-retractable-cable/specs/"
    note: "NPB1055R 공식 사양, 전압별 정격 출력."
  - title: "USB-IF — USB Power Delivery"
    url: "https://usb.org/usb-charger-pd"
    note: "USB PD 전력 협상 안내."
---

보조배터리의 10,000mAh를 휴대폰 배터리 5,000mAh로 나누면 두 번 충전할 수 있을까? 두 값의 기준 전압과 손실을 알아야 한다. mAh는 전하량, Wh는 에너지, W는 전력이므로 같은 숫자처럼 비교할 수 없다.

## 1. 전압을 확인하고 Wh로 변환한다

정격 전압 V에서 Wh = V × Ah, Ah = mAh ÷ 1,000이다. W는 순간 전력으로 V × A로 계산할 수 있다. Wh는 일정 시간 동안 전달되는 에너지다.

실제 표시 사례로 Xiaomi P15ZM 사양은 내부 배터리 3.7V·10,000mAh·37Wh와 출력 조건 5V/3A의 정격 5,500mAh를 따로 제시한다. 내부 37Wh와 5V × 5.5Ah = 27.5Wh는 비교할 수 있다. 후자를 전자로 나누면 약 74.32%이지만 **사양에 표기한 두 에너지의 비율**이지 실제 측정 효율이 아니다. 정격 조건과 사용 환경에 따라 값이 달라진다. 내부 10,000mAh와 외부 5,500mAh의 차이를 단순히 45% 손실로 해석할 수 없다.

## 2. 출력 전압이 달라도 단위는 맞춰 보자

또 다른 실제 사양 NPB1055R은 내부 정격 에너지 38.32Wh(11.61V, 3,300mAh)를 기재한다. 다른 전압에서의 정격 출력 용량 일부를 아래처럼 환산할 수 있다.

| 출력 조건 | 정격 용량 | 계산 Wh |
|---|---:|---:|
| 5V | 5.8Ah | 29 |
| 9V | 3.2Ah | 28.8 |
| 20V | 1.4Ah | 28 |

각 행은 서로 다른 조건이며 합산할 수 없다. mAh만 보면 5V가 20V보다 훨씬 커 보이지만 에너지 차이는 작다. 두 모델 모두 제조사의 공개 사양을 단위 설명에 이용한 사례이며 제품 추천이나 실측 비교가 아니다.

## 3. 최대 출력 W와 충전 횟수는 다른 문제

P15ZM의 단일 출력 최대는 22.5W이고 여러 포트 사용 시 표기는 5V/3A다. NPB1055R은 단일 포트 최대 55W, 두세 포트 사용 시 최대 15W를 표기한다. USB PD에서는 공급 장치와 수신 장치의 호환 전력 조건이 중요하다. 케이블·충전 프로토콜·기기 상태도 실제 전력을 제한할 수 있다. 최고 W는 항상 유지되는 값이 아니며 저장 에너지 Wh와도 다르다.

가상의 휴대폰 배터리가 15Wh이고 P15ZM의 27.5Wh 정격 출력 예시를 사용한다고 가정하자. 출력 이후 휴대폰에 저장되는 비율을 가상으로 85%라 두면 27.5 × 0.85 ÷ 15 ≈ 1.56회 상당의 에너지다. 85%는 측정값이 아니며 실제 완충 횟수도 아니다. 출력 정격 Wh부터 계산했으므로 이미 반영된 앞단 손실을 또 적용하지 않는다. 사용 중 소비, 온도, 노화, 충전 상태에 따라 달라진다.

{% include mid-ad.html %}

## 4. 3분 사양 점검

1. 배터리 Wh와 mAh의 기준 전압을 찾는다.
2. 필요한 출력 전압의 정격 Ah를 Wh로 바꾸고 다른 조건과 합산하지 않는다.
3. 필요한 포트 수, 기기와 케이블의 호환 조건, 단일·동시 출력 W를 별도 확인한다. 충전 횟수는 가정을 명시해 추정한다.

다음 Python 3 일곱 검사는 위 산술만 확인한다. 기기를 분해하거나 실제 충전 테스트를 수행하지 않는다.

```python
from decimal import Decimal as D
assert D("3.7") * D("10") == 37
assert D("5") * D("5.5") == D("27.5")
assert (D("27.5") / 37 * 100).quantize(D(".01")) == D("74.32")
assert D("5") * D("5.8") == 29
assert D("9") * D("3.2") == D("28.8")
assert D("20") * D("1.4") == 28
assert (D("27.5") * D(".85") / 15).quantize(D(".01")) == D("1.56")
print("7 checks passed")
```

제조사와 USB-IF 자료는 2027-01-01 확인했다. 구매·안전·항공 운송 기준을 판단하는 글이 아니며 실제 충전 성능을 보장하지 않는다.
