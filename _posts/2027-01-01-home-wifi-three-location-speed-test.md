---
title: "집 Wi-Fi가 느리다면 공유기를 사기 전에 세 곳을 측정하자"
description: "유선·공유기 근처·불편한 방의 속도와 지연을 비교해 병목을 좁히는 실전 기록법."
permalink: "/columns/2027/01/01/home-wifi-three-location-speed-test/"
category: "생활 IT"
section: "life"
life_topic: "가전·IT"
tags: ["Wi-Fi","공유기","인터넷 속도","네트워크"]
mid_article_ads: true
image: "/assets/images/home-wifi-three-location-speed-test.svg"
image_alt: "가상 측정 중앙값: 유선 490 Mbps (12 ms), 공유기 근처 430 Mbps (15 ms), 불편한 방 80 Mbps (45 ms). 방 속도는 근처의 약 18.6%."
image_caption: "가상 예시 · 실제 측정 아님"
date: 2027-01-01 04:35:00 +0900
sources:
  - title: "Google — Test internet speed and improve your Nest or Google Wifi internet connection"
    url: "https://support.google.com/googlehome/answer/6246634"
    note: "공유기 쪽 속도 측정과 시간·기기 변수."
  - title: "Google — Mesh test guide: Improve your network performance"
    url: "https://support.google.com/googlehome/answer/7620337"
    note: "메시 노드 간 연결과 배치."
  - title: "Microsoft — Wi-Fi and your home layout"
    url: "https://support.microsoft.com/en-gb/windows/experience/connectivity-networking/wi-fi-and-your-home-layout"
    note: "위치별 전후 측정과 대역별 차이."
  - title: "Apple — Recommended settings for Wi-Fi routers and access points"
    url: "https://support.apple.com/en-us/102766"
    note: "2026-12-14 게시. 대역·채널·보안 설정."
---

인터넷 속도가 느리다고 무조건 더 비싼 공유기를 살 필요는 없다. 인터넷 회선, 공유기, 연결 기기, 방의 구조 중 무엇이 제한하는지 먼저 비교하면 불필요한 교체를 줄일 수 있다. 아래는 고장 판정이 아니라 다음 실험을 고르는 방법이다.

## 1. 같은 조건에서 세 지점을 비교한다

가능하면 같은 노트북을 공유기 LAN 포트에 유선 연결하고 Wi-Fi는 끈다(A). 다음에는 유선을 분리하고 공유기 가까이에서 Wi-Fi로 연결한다(B). 마지막으로 실제 불편한 방에서 측정한다(C). 유선이 불가능하면 A는 비워 두고, 공유기 자체의 인터넷 테스트가 지원된다면 별도 참고값으로 기록한다. 공유기 내장 테스트는 다른 서버나 방법을 사용할 수 있어 노트북 테스트와 동일한 수치로 간주하지 않는다. Google의 공식 문서도 공유기 쪽 인터넷 속도 측정과 기기 성능의 차이를 설명한다.

같은 속도 측정 도구와 서버로 가까운 시간대에 각 위치에서 세 번씩 실행한다. 다운로드·업로드(Mbps) 및 지연(ms)을 기록한다. 큰 다운로드나 백업이 끝난 상태를 기준으로 삼고 VPN 사용 여부, 주파수 대역, 연결된 메시 노드와 시간도 기록한다. 저녁에만 느리다면 저녁에도 세 지점을 다시 비교한다. 지연은 작을수록 좋지만 서버까지의 거리와 부하에 좌우된다. 속도 측정 도구가 제공하는 지연 종류도 동일하게 맞춘다.

## 2. 가상 숫자로 보는 해석

| 지점 | 다운로드 3회(Mbps) | 중앙값 | 지연 중앙값 예시 |
|---|---:|---:|---:|
| A 유선 | 480, 500, 490 | 490 | 12 ms |
| B 근처 | 420, 440, 430 | 430 | 15 ms |
| C 방 | 70, 90, 80 | 80 | 45 ms |

직접 측정한 자료가 아닌 편집부가 만든 예시다. 세 숫자를 정렬한 중간값을 쓰면 단 한 번의 최고 속도에 덜 끌린다. C/B = 80/430 ≈ 18.6%다. 방에서의 감소가 두드러지므로 우선 실내 무선 경로를 살펴볼 이유가 있다. 세 곳이 모두 느리면 회선·공유기 처리·측정 서버·기기·동시 트래픽부터 확인한다. A만 빠르고 B도 느리면 Wi-Fi 설정이나 단말, 주파수 혼잡을 비교한다. 어떠한 조합도 원인을 확정하지는 않는다.

{% include mid-ad.html %}

## 3. 한 가지씩 바꾸고 다시 측정한다

2.4 GHz는 보통 벽 너머 도달에 유리하지만 혼잡할 수 있고, 5 GHz와 6 GHz는 가까운 거리에서 넓은 대역을 활용할 수 있다. 6 GHz는 양쪽 장비가 지원해야 하며 지역별 이용 규칙을 따른다. 먼저 공유기를 막힌 수납장 밖으로 옮기는 등 배치만 바꿔 세 지점을 다시 측정한다. 메시 시스템이라면 불편한 방 안에 노드를 무조건 놓기보다 기존 노드와의 연결 상태를 확인하고 중간 지점을 시험한다는 Google 안내가 유용하다.

채널이나 이름은 무작정 변경하지 않는다. 예컨대 Apple은 지원 대역을 켜고 자동 채널 선택, 2.4 GHz 폭 20 MHz, 여러 대역의 동일한 고유 네트워크 이름을 권장한다. Microsoft는 대역을 구분해 시험하기 위한 별도 이름도 제안한다. 기기별 공식 지침이 다르므로 현재 설정을 먼저 저장하고 제조사 안내를 따른다. 보안을 낮추거나 허용되지 않은 채널을 사용하지 않는다.

## 4. 교체 여부를 판단한다

변경 전후 같은 방법으로 C의 중앙값과 지연, 영상통화나 게임의 실제 끊김을 비교한다. 여러 기기에서 유선도 계속 느리다면 ISP에 시간·측정값·상품 조건을 가지고 문의할 수 있다. 특정 방만 나쁘고 배치로 개선된다면 장비 구매보다 그 조치가 먼저다. 특정 기기만 느리면 다른 기기를 같은 위치에서 시험한다. 합격 기준은 다운로드 숫자 하나가 아니라 자신이 필요한 활동의 안정성이다.

아래 공식 자료는 2027-01-01 확인했다. 이 글은 특정 제품 추천이나 실제 가정의 진단이 아니며 요금제 성능 또는 교체 효과를 보장하지 않는다.
