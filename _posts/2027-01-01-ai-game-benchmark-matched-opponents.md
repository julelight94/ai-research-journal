---
title: "AI 게임 순위는 상대가 바뀌면 뒤집힌다: 같은 상대를 쓰는 평가법"
description: "AI-Esport Bench의 Base-H 보정 실험을 통해 서로 다른 상대 집단의 점수를 비교하는 위험을 확인하고, 동일한 상대 구성에서 순위를 다시 산출하는 가상 실험을 실행한다."
date: 2027-01-01 03:41:00 +0900
permalink: "/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
category: "연구 해설"
section: "ai"
tags: ["AI 에이전트","게임 평가","순위 비교"]
mid_article_ads: true
image: "/assets/images/ai-game-benchmark-matched-opponents.svg"
image_alt: "가상의 상대 불일치 비교에서는 A 90%, B 60%로 A가 앞서지만, 동일한 쉬운·강한 상대 절반씩 비교하면 A 60%, B 80%로 B가 앞선다."
image_caption: "편집부 독자 가상 승률 도해. 논문의 순위 점수나 실제 게임 측정값이 아니다."
sources:
  - title: "Chuyu Ma et al. — Return to the Rules: Black-Box LLMs Synthesizing Self-Evolving White-Box Decision Strategies on AI-Esport Bench"
    url: "https://arxiv.org/abs/2612.49047"
    note: "arXiv:2612.49047 v1, 2026-12-30 18:29 UTC 제출, 사전논문."
  - title: "Ma et al. — Full text, §5.1, §6.1, §7 and Appendices D, F"
    url: "https://arxiv.org/html/2612.49047v1"
    note: "Base-H, 정책 오류와 평가 한계. 2027-01-01 확인."
---
게임 AI의 순위를 발표할 때 점수가 높은 쪽이 무조건 더 강한 정책이라고 볼 수 있을까? 상대 구성 자체가 달랐다면 순위의 의미가 달라진다. 2026년 12월 30일 18:29 UTC에 제출된 Chuyu Ma 등 연구진의 AI-Esport Bench 사전논문은 이 문제를 별도의 공통 상대 평가로 보여 준다. [1]

## 1. 점수의 기준을 맞추는 Base-H

연구의 LLM 코딩 에이전트는 개발 단계에서 규칙 코드를 작성·연습·수정하고, 실제 평가에서는 고정한 정책이 LLM 호출 없이 플레이한다. Hearthstone Battlegrounds의 두 집단에 속한 고정 정책 16개를 공통 상대 평가 Base-H로 비교했다. 각 정책을 같은 휴리스틱 봇 7자리와 함께 플레이시키고 영웅 8종×미사용 시드 64개, 정책당 512게임을 평가했다. [2, §6.1, 부록 F]

원래 집단에서의 순위와 비교하면 집단 내 56개 쌍 중 55개 순서는 유지됐지만, 집단 간 64개 쌍 중 12개 순서가 역전됐다. 그중 11개의 보고된 차이 신뢰구간은 0을 포함하지 않았다. 이는 1~8점인 순위 점수를 비교한 결과이며 일반적인 승률이나 실력의 절대 척도가 아니다. [2] 한 유형의 기준 봇이 개발 중 이미 제공됐고 참가자마다 개발은 1회씩이었다. 최종 고정 정책과 심층강화학습(DRL) 상대의 별도 최종 시험도 없었다. 인용한 버전은 사전논문으로, 보편적인 우열 결론을 내릴 근거로 삼지 않는다.

## 2. 상대가 다르기만 해도 평가가 뒤집힌다

아래는 논문 재현이나 실게임이 아니라 편집부가 만든 독립적 가상 승패 행렬이다. 정책 A와 B를 쉬운 상대 및 강한 상대로 각각 동일한 시드 번호 0~9에서 평가했다고 가정한다. 코드의 임계값으로 가상의 승패 10개를 생성한다.

| 정책 | 쉬운 상대 승리 | 강한 상대 승리 | 동일 가중치 통합 |
|---|---:|---:|---:|
| A | 9/10 | 3/10 | 12/20 = 60% |
| B | 10/10 | 6/10 | 16/20 = 80% |

만약 A는 쉬운 상대 기록만, B는 강한 상대 기록만 발표하면 90% 대 60%로 A가 앞선다. 두 종류 상대를 10게임씩 동일하게 넣으면 60% 대 80%로 B가 앞선다. B는 각 상대 조건에서도 앞선다. 이렇게 점수 출처의 상대 구성만으로 비교의 방향을 뒤집을 수 있다.

```python
wins = {"A": {"easy": 9, "strong": 3},
        "B": {"easy": 10, "strong": 6}}

def rate(policy, opponents):
    trials = [int(seed < wins[policy][opponent])
              for opponent in opponents for seed in range(10)]
    return 100 * sum(trials) / len(trials)

raw = (rate("A", ["easy"]), rate("B", ["strong"]))
matched = (rate("A", ["easy", "strong"]),
           rate("B", ["easy", "strong"]))
assert raw == (90, 60)
assert matched == (60, 80)
assert raw[0] > raw[1] and matched[0] < matched[1]
assert all(rate("B", [o]) > rate("A", [o])
           for o in ["easy", "strong"])
print(raw, matched)
```

편집부가 Python으로 실행해 네 assertion이 통과했다. 이 10개 가상 사례는 통계적 신뢰도나 실게임의 성능을 보여 주는 표본이 아니며, 상대 가중치의 효과를 설명하는 결정적 계산이다. 공통 상대만으로 모든 플레이 유형에 대한 순위를 보장하는 것도 아니다.

{% include mid-ad.html %}

## 3. 게임 평가표에 추가할 항목

- 비교할 정책 버전과 기준 상대 목록·버전, 맵·영웅·초기 조건을 기록한다. 개발에 사용하지 않은 평가 시드를 확보하고 같은 상대·시드로 교차 평가한다.
- 집단별 원래 순위와 공통 상대 점수를 나눠 표시한다. 실제 유저 분포를 반영한 가중치를 쓰려면 그 근거를 명시한다. 순위 차이의 불확실성과 표본 수도 함께 보고한다.
- 종료나 오류 로그뿐 아니라 게임 진행을 의미하는 행동이 일어났는지 검증한다. 논문에는 구매는 했지만 보드 배치 단계가 누락돼 두 집단의 80,640게임을 빈 보드로 마치고도 예외가 발생하지 않은 정책 사례가 있다. [2, §5.1, 부록 D] 핵심 행동 횟수와 합법적 행동의 기회가 있었는지 별도로 점검한다.
- 공통 상대도 하나의 시험 조건이다. 다른 스타일과 강도의 고정 상대, 실제 사용자 중심 플레이테스트를 추가한다.

이 글의 코드와 도해는 숫자 비교 예제이며 어떤 실게임의 봇도 실행·배포하지 않는다. 대전 결과를 비교하는 핵심은 '점수'를 먼저 보는 대신 '누구와 어떤 조건에서 경기했는지'를 먼저 맞추는 것이다.
