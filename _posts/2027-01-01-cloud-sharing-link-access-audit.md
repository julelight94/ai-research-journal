---
title: "클라우드 공유 링크를 지웠는데 왜 상대가 아직 파일을 열 수 있을까?"
description: "공유 대상, 편집·보기 권한, 직접·상속 권한의 차이를 이해하는 3분 파일 접근 점검."
permalink: "/columns/2027/01/01/cloud-sharing-link-access-audit/"
category: "생활 IT"
section: "life"
life_topic: "가전·IT"
tags: ["클라우드","공유 링크","접근 권한","개인정보"]
mid_article_ads: true
image: "/assets/images/cloud-sharing-link-access-audit.svg"
image_alt: "가상 접근 권한표: 공개 보기 링크 + 직접 편집 링크 보유자 보기 / 직접 초대한 편집자 편집; 링크 공개 접근만 제거 없음 / 편집; 직접 편집만 제거 보기 / 보기; 둘 다 제거, 상속 없음 없음 / 없음."
image_caption: "편집부 가상 권한 모형. 실제 서비스 계정 테스트 아님."
date: 2027-01-01 11:35:00 +0900
sources:
  - title: "Google Drive — Share and manage access to files and folders"
    url: "https://support.google.com/drive/answer/7166529?co=GENIE.Platform%3Ddesktop&hl=en"
    note: "대상·역할·폴더 상속 및 다운로드 설정."
  - title: "Microsoft — Share files and folders in Microsoft OneDrive"
    url: "https://support.microsoft.com/en-us/onedrive/share-files-and-folders-in-microsoft-onedrive"
    note: "OneDrive 대상과 역할, 계정별 차이."
  - title: "Microsoft — Manage sharing and permissions in OneDrive and SharePoint"
    url: "https://support.microsoft.com/en-us/onedrive/sharepoint/manage-sharing-and-permissions-in-onedrive-and-sharepoint"
    note: "업무·학교 환경의 여러 권한 경로 관리."
  - title: "Apple — Share files and folders in iCloud Drive on iPhone"
    url: "https://support.apple.com/guide/iphone/share-files-and-folders-in-icloud-drive-iph17f9f92a6/27/ios/27"
    note: "iOS 27 가이드, 링크 설정과 재공유."
---

클라우드 문서에서 공유 링크를 삭제해도 상대방이 계속 파일을 열 수 있다면 무엇을 확인해야 할까? 공유 대상과 할 수 있는 행동, 그리고 접근 권한이 생긴 경로는 서로 다르다.

## 1. 링크를 보낼 때 확인할 세 가지

- **대상:** 지정된 사람만, 조직 내부, 링크를 가진 누구나 등 누가 접근할 수 있는지 본다. Google Drive의 제한됨과 링크가 있는 모든 사용자 설정, OneDrive의 대상 설정, iCloud Drive의 선택한 사람과 링크 보유자 구분은 서비스별로 이름과 조건이 다르다. 일반 링크는 전달받은 사람도 접근할 수 있는 경우가 있다.
- **능력:** 보기, 댓글·검토, 편집 등 무엇을 할 수 있는지 확인한다. 보기 전용은 곧 비공개라는 뜻이 아니며 다운로드 제한과도 별도다.
- **경로:** 직접 초대, 공유 링크, 그룹, 상위 폴더·사이트의 상속 권한을 모두 확인한다. Google Drive는 폴더 권한이 하위 항목에 이어질 수 있고, Microsoft는 각 접근 경로 중 가장 높은 권한이 유효하다고 설명한다. 개별 파일 권한만 줄여도 다른 경로로 접근할 수 있다.

## 2. 가상의 권한표

개인정보가 없는 가상 PDF가 링크 보유자에게 보기, 특정 초대 계정 B에게 직접 편집 권한을 부여한다고 하자. 아래는 다른 경로와 서비스별 예외가 없다는 단순 모형으로, 접근 역할을 설명하기 위한 것이며 PDF 편집 기능 자체를 보장하지 않는다.

| 설정 상태 | 미초대 링크 보유자 | 동일 링크를 가진 B |
|---|---|---|
| 공개 보기 + 직접 편집 | 보기 | 편집 권한 |
| 링크 공개 접근만 제거 | 접근 없음 | 편집 권한 |
| 직접 편집 권한만 제거 | 보기 | 보기 |
| 둘 다 제거, 상속 없음 | 접근 없음 | 접근 없음 |

각 행은 처음 상태에서의 독립적 변화를 나타낸다. B가 별도 그룹 또는 상위 폴더에서 보기 권한을 얻고 있다면 두 경로를 모두 없애도 볼 수 있다. 실제 서비스에서 링크 URL이 무효화되면 B는 여전히 허용된 다른 경로로 파일을 열 수 있을 수 있다. 접근 권한과 특정 URL이 작동하는지는 별개다.

{% include mid-ad.html %}

## 3. 공유 취소와 파일 회수는 다르다

OneDrive의 업무·학교 계정 공유 문서는 기존 링크 설정이나 추가 링크, 직접·그룹·폴더 권한을 따로 확인하라고 설명한다. 개인 계정 화면은 다를 수 있다. Apple은 iCloud Drive에서 링크 보유자 접근을 선택한 사람으로 변경하면 기존 링크가 동작하지 않고 새 초대가 필요하다고 안내한다. 다시 공유할 때 예전 링크가 다시 유효해질 수도 있다.

Google Drive는 다운로드·복사·인쇄 제한을 지원하지만, 이미 상대가 저장한 별도의 사본을 공유 취소만으로 회수할 수 있다고 보장할 수는 없다. 보이는 내용이 다른 방식으로 옮겨질 가능성도 있다. 민감한 자료는 처음부터 꼭 필요한 범위만 공유하고 조직 규정을 따른다.

## 4. 3분 점검 순서

1. 개인 자료가 없는 가상의 테스트 파일을 별도로 만들고, 공유가 허용된 환경에서만 시험한다. 민감한 원본을 공개하거나 실제 업무 권한을 임의로 바꾸지 않는다.
2. 파일의 접근 관리 화면에서 링크 대상, 보기·편집, 직접 권한·그룹·폴더를 기록한다. 의도한 수신자 계정이 승인된 테스트에 참여할 수 있다면 해당 계정으로 확인하고, 로그인하지 않은 별도 브라우저 창에서도 공개 접근 여부를 시험한다. 소유자 계정의 화면만으로 판단하지 않는다.
3. 테스트 링크의 공유를 끝내고 같은 두 관점에서 다시 확인한다. 필요 권한은 유지하고 불필요한 테스트 경로를 정리한다. 미초대 로그아웃 창이 막혀도 조직이나 다른 로그인 계정의 접근까지 막혔다고 단정하지 않는다.

3분은 점검 순서의 예시다. 조직 관리자가 제한한 설정은 변경하지 말고 담당자 지침을 따른다. 아래 공식 자료는 2027-01-01 확인했다. 실제 파일이나 계정의 권한을 조작해 시험한 결과는 아니다.
