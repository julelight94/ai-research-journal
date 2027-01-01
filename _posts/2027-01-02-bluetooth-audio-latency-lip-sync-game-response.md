---
title: "블루투스 이어폰, 영상 싱크는 맞는데 게임 소리는 늦는 이유"
description: "입력부터 들리는 소리까지의 시간과 영상·오디오의 상대차를 구분한다."
date: 2027-01-02 05:35:00 +0900
permalink: "/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
category: "디지털 생활"
section: life
life_topic: "가전·IT"
tags: ["Bluetooth", "Audio", "Latency", "Gaming"]
mid_article_ads: true
image: "/assets/images/bluetooth-audio-latency-lip-sync-game-response.svg"
image_alt: "가상 예시: 영상 50ms, 소리 170ms. 영상만 120ms 지연하면 둘은 일치하지만 반응은 170ms."
image_caption: "편집부 제작 가상 타임라인 · 실측 아님"
sources:
  - title: "Android Developers — Audio latency"
    url: "https://developer.android.com/ndk/guides/audio/audio-latency"
    note: "오디오 지연의 정의와 측정 한계"
  - title: "Bluetooth SIG — Core 6.0 feature overview"
    url: "https://www.bluetooth.com/core-specification-6-feature-overview/"
    note: "Core 6.0 기술 해설, ISOAL 개선"
  - title: "Bluetooth SIG — Improving latency and broadening audio horizons with Bluetooth LE Audio"
    url: "https://www.bluetooth.com/blog/improving-latency-and-broadening-audio-horizons-with-le-audio/"
    note: "LE Audio 관련 기술 인터뷰, 제품 실측 아님"
---
동영상에서는 입 모양과 음성이 잘 맞는데 리듬 게임에서는 버튼을 누른 뒤 소리가 늦게 들릴 수 있다. 두 상황은 서로 다른 지연을 판단하기 때문이다. 이어폰을 바꾸기 전에 무엇이 늦는지 구분하자.

## 두 종류의 시간

영상과 소리의 동기화는 두 신호가 서로 얼마나 어긋났는지를 본다. 반면 조작에서 소리가 날 때까지의 시간은 입력 전달, 앱 처리, 오디오 출력 경로를 함께 포함한다. Android 개발 문서는 입력·출력·왕복·터치 지연을 따로 정의한다. 마이크로 입력하고 다시 듣는 왕복 지연 수치를 이어폰 출력 지연이라고 그대로 부르면 안 된다. [1]

Bluetooth SIG의 기술 해설은 오디오 프레임의 코덱 처리, 전송 및 수신 단계가 지연에 영향을 줄 수 있음을 설명한다. LE Audio의 동기화 전송과 Core 6.0의 프레이밍 개선은 관련 지연을 줄일 수 있는 기능이지만, 버전명 하나가 모든 제품·앱의 실제 반응 시간을 보증하지 않는다. [2,3]

## 가상의 시간표: 싱크가 0이라고 지연도 0은 아니다

버튼 입력을 0ms라고 하자. 화면 반응은 50ms, 소리는 170ms에 나타난다는 가상 조건이라면 소리가 화면보다 120ms 늦다. 화면만 120ms 더 늦춰 두 신호를 170ms에 맞추면 상대차는 0ms가 된다. 그러나 입력에서 소리까지는 여전히 170ms이고 화면 반응도 늦어졌다.

미리 녹화된 동영상은 프레임과 음성의 표시 시점을 조절할 수 있지만, 실시간 게임에서는 앞으로 발생할 사용자 입력을 미리 재생할 수 없다. 이런 차이 때문에 영상 재생에서 잘 맞는 기기가 게임에서도 잘 맞는다고 단정할 수 없다. 위 계산은 단순 모델을 코드로 검산한 것이며, 실제 블루투스 제품 측정값이나 권장 허용 기준이 아니다.

{% include mid-ad.html %}

## 구매 전 3분 비교

1. 같은 기기에서 잘 아는 짧은 영상의 입 모양과 소리를 비교하되, 이 결과를 게임 지연으로 환산하지 않는다.
2. 로컬 게임의 연습 모드에서 버튼 누르기와 즉시 발생하는 효과음을 여러 번 확인한다. 가능한 경우 내장 스피커, 유선 출력, 블루투스 출력 순으로 같은 장면·앱·음량 조건을 유지한다. 실제 플레이의 반응성을 비교하려는 주관적 점검이다.
3. 게임·기기에 저지연 설정이 있으면 한 번에 한 가지만 바꿔 차이를 기록하고 원래 설정으로 되돌릴 수 있게 한다. 연결 안정성이나 음질도 함께 본다. 영상과 소리의 상대차를 휴대폰 영상으로 보는 경우 촬영 장치의 오디오·영상 지연도 섞일 수 있으므로 정확한 절대 지연 측정으로 취급하지 않는다.

결국 영상 시청은 상대적인 싱크, 인터랙티브 게임은 조작 반응이 핵심이다. 제품이나 코덱 명칭이 아닌 자신이 사용하는 연결 경로와 앱의 동작을 비교하자.
