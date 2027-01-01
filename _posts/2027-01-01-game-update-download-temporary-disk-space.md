---
title: "게임 업데이트는 2GB인데 왜 디스크 27GB가 필요할까?"
description: "다운로드량과 설치 크기, 패치 중 임시 여유 공간은 서로 다른 수치다. SteamPipe의 파일 교체 방식과 가상 예제로 판별한다."
permalink: "/columns/2027/01/01/game-update-download-temporary-disk-space/"
category: "게임 저장 공간"
section: "life"
life_topic: "가전·IT"
tags: ["Steam","게임 업데이트","저장 공간"]
mid_article_ads: true
image: "/assets/images/game-update-download-temporary-disk-space.svg"
image_alt: "기존 파일 24GB; 다운로드 2GB; 새 파일 25GB; 임시 추가 27GB; 업데이트 후 +1GB. 가상 예제 · 실측 아님"
image_caption: "가상 예제 · 실측 아님"
date: 2027-01-01 15:35:00 +0900
sources:
  - title: "Valve — Steamworks: Uploading to Steam"
    url: "https://partner.steamgames.com/doc/sdk/uploading"
    note: "변경 조각 전송 및 묶음 파일 교체 방식."
  - title: "Valve — Steam Support: Moving a Steam Installation and Games"
    url: "https://help.steampowered.com/en/faqs/view/4BD4-4528-6B2E-8327"
    note: "공식 게임 라이브러리 이동 및 세이브 보존 주의."
  - title: "Microsoft — Free up drive space in Windows"
    url: "https://support.microsoft.com/en-us/windows/experience/storage-filemanagement/free-up-drive-space-in-windows"
    note: "Windows 드라이브의 여유 공간 확인."
---

게임의 업데이트 용량이 작아도 저장 공간 부족 경고가 나타날 수 있다. 네트워크로 받은 데이터의 크기와 디스크에 쓰는 데이터의 크기가 같지 않기 때문이다. SteamPipe 개발자 문서와 간단한 용량 계산으로 두 숫자를 구분해 보자.

## 세 가지 크기를 따로 보자

- **다운로드량:** 인터넷에서 받아오는 압축된 변경 데이터. 기존 파일에서 재사용할 수 있는 내용은 다시 받지 않을 수 있다.
- **설치 크기:** 업데이트 완료 후 디스크에 남는 게임 파일. 압축 전송량과 다르며 DLC나 언어팩에 따라 달라질 수 있다.
- **필요한 임시 공간:** 패치를 적용하는 동안 추가로 확보할 공간. 최종 증가량보다 훨씬 클 수 있다.

Valve는 SteamPipe가 파일을 작은 조각 단위로 나누어 변경된 부분을 전송할 수 있다고 설명한다. 그러나 묶음 파일(pack file)을 갱신할 때는 기존 파일 옆에 새 버전을 구성한 뒤 기존 파일을 교체한다. 따라서 네트워크 다운로드가 끝나도 디스크 작업이 이어질 수 있다. [1]

## 가상 게임의 공간 예산

같은 드라이브에 기존 24GB 묶음 파일이 있고 남은 공간이 18GB라고 하자. 업데이트에서 새 25GB 묶음 파일을 만든다. 다운로드한 2GB 데이터도 별도로 보관하고, 두 파일과 다운로드 데이터가 동시에 존재한다고 가정한다. 다른 임시 파일은 없다는 단순화다.

| 항목 | 용량 |
|---|---:|
| 시작 시 여유 공간 | 18GB |
| 별도 다운로드 데이터 | 2GB |
| 새 묶음 파일 | 25GB |
| 동시에 필요한 추가 여유 공간 | 27GB |
| 가정상 모자란 공간 | 9GB |
| 기존 파일과 다운로드 제거 후 최종 증가량 | 1GB |

27GB는 이 가상 상황의 추가 공간이지 실제 Steam 요구량 공식이 아니다. 시작할 때 기존 24GB는 이미 사용 중이므로 또 더하지 않는다. 완료 후에는 기존 파일과 다운로드 데이터를 제거한다고 가정해 17GB가 남는다. 실제 게임에 따라 임시 데이터가 다른 드라이브에 있거나 공간을 순차적으로 재사용할 수도 있다.

{% include mid-ad.html %}

## 파일을 지우기 전 3분 점검

1. Steam 설정의 저장 공간에서 해당 게임의 실제 설치 드라이브를 확인한다. 다른 드라이브의 여유 공간과 혼동하지 않는다. Windows 파일 탐색기에서 그 드라이브의 여유 공간도 기록한다. [2][3]
2. Steam 다운로드 화면에서 전송 진행 상태와 디스크 작업 상태를 비교한다. 다운로드가 끝나고도 디스크 작업이 진행 중이면 바로 멈춘 것으로 판단하지 않는다. 같은 화면의 상태와 드라이브 여유 공간을 다시 확인한다.
3. 클라이언트가 공간 부족으로 중단했다면 여유 공간이 있는 라이브러리로 게임을 이동하는 공식 기능을 검토한다. 이동 대상 드라이브의 공간을 확인하고 별도로 저장한 세이브, 모드와 설정을 먼저 백업한다. Steam Cloud가 모든 파일을 보존한다고 가정하지 않는다. [2]

정상적으로 진행 중인 업데이트를 강제 종료하거나 게임 폴더, 캐시, 알 수 없는 임시 파일을 임의로 삭제하지 않는다. 오류가 지속되면 게임별 공식 지원 문서를 먼저 확인하자. 이 글의 수치는 가상의 계산이며 실제 게임이나 디스크에서 측정한 결과가 아니다.
