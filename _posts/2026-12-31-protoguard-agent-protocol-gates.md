---
title: "AI 에이전트는 왜 승인 전에 행동할까? ProtoGuard와 상태 전이 실험"
description: "ProtoGuard 연구가 제안하는 정형 통신 프로토콜을 살펴보고, 승인 전 발행 시도를 차단하는 작은 상태 머신을 직접 검산한다."
date: 2026-12-31 19:39:00 +0900
permalink: "/columns/2026/12/31/protoguard-agent-protocol-gates/"
category: "연구 해설"
section: "ai"
tags: ["AI 에이전트","ProtoGuard","상태 머신"]
mid_article_ads: true
image: "/assets/images/protoguard-agent-protocol-gates.svg"
image_alt: "연구, 검증, 사람 승인, 발행 가능, 발행 완료 순서. 검증 실패·거절·시간 초과는 중단으로 이어진다."
image_caption: "편집부 독자 제작 상태 전이 개념도. ProtoGuard의 원 그림이나 시스템 구현이 아니다."
sources:
  - title: "Tzu-Chun Chen et al. — ProtoGuard: Safe and Token-Efficient LLM Agent Interaction Through Formal Protocols"
    url: "https://arxiv.org/abs/2612.48936"
    note: "arXiv v1, 2026-12-30 17:33 UTC 제출."
  - title: "Chen et al. — Full text, §§3–5 and 6"
    url: "https://arxiv.org/html/2612.48936v1"
    note: "정형 통신·통제 및 실험 조건/제한, 2026-12-31 확인."
---
AI 팀에서 각 에이전트가 자기 일을 잘한다고 해서 전체 팀의 행동 순서까지 안전한 것은 아니다. 검토 결과가 늦게 도착할 수 있고, 요청하지 않은 결정을 다른 에이전트가 완료로 해석할 수도 있다. 2026년 12월 30일 17:33 UTC에 제출된 Tzu-Chun Chen 등 연구진의 ProtoGuard 논문은 이런 문제를 에이전트 통신 규칙의 정형화와 실행 중 강제로 다룬다. [1]

## 1. 역할 설명에서 통신 계약으로

ProtoGuard는 다자간 세션 타입(MPST)을 이용해 여러 역할이 주고받는 메시지와 순서를 전체 프로토콜로 표현한다. LLM이 처음 만든 명세는 정형 검증을 거쳐 각 역할의 계약으로 분해된다. 실행 시에는 그 계약에 따라 메시지 전달 전 허용 여부를 검사하고, 가능한 행동을 가진 역할만 실행하도록 스케줄링한다. 핵심은 에이전트에게 기다리라고 부탁하는 것과 실제 전달·실행 경로에서 막는 것을 구분하는 것이다. [2, §3–4]

논문의 4개 벤치마크×4개 모델 조합을 동등한 비중으로 집계한 목표 완료율(GCR)은 역할별 지시만 제공한 C1 구성에서 4.1%, 정형 계약·전달 제한·스케줄링을 포함한 C5에서 98.9%였다. 이는 해당 평가 기준에 따른 연구 결과이며 모든 업무의 정확도나 실서비스 성공률이 아니다. 실행 토큰 및 시간 분석에는 한 번 수행해 재사용한 프로토콜 구성 단계가 포함되지 않았다. [2, §5.1–5.2] 데이터나 모델이 달라지면 별도 검증이 필요하다.

## 2. 가상 편집 작업을 상태로 모델링한다

논문의 재현이나 실제 서비스가 아닌 편집부의 독립적인 교육 예제다. 연구 역할이 초안을 제출하면 검증 역할이 통과 또는 실패를 알린다. 통과 후에만 승인 권한이 있는 사람이 승인하거나 거절한다. 승인 후에만 발행 역할이 발행 완료 상태로 전이할 수 있다. 종료되지 않은 상태에서 타이머가 시간 초과 이벤트를 보내면 중단한다.

| 이벤트 | 허용되는 상태 | 결과 |
|---|---|---|
| researcher / submit | draft | review |
| verifier / pass 또는 fail | review | approval 또는 stopped |
| human / approve 또는 deny | approval | ready 또는 stopped |
| publisher / publish | ready | published |

역할과 이벤트를 모두 조건으로 쓰므로 발행 역할이 승인 메시지를 보내도 승인되지 않는다. 허용되지 않은 이벤트는 상태를 바꾸지 않는다. 아래 프로그램은 실제 발행이나 외부 요청을 수행하지 않고, 문자열 상태만 변경하는 파이썬 모형이다.

```python
T = {
    ("draft", "researcher", "submit"): "review",
    ("review", "verifier", "pass"): "approval",
    ("review", "verifier", "fail"): "stopped",
    ("approval", "human", "approve"): "ready",
    ("approval", "human", "deny"): "stopped",
    ("ready", "publisher", "publish"): "published",
}
def run(events):
    state = "draft"
    for actor, event in events:
        if state in ("stopped", "published"):
            break
        if (actor, event) == ("clock", "timeout"):
            state = "stopped"
        else:
            state = T.get((state, actor, event), state)
    return state

draft = [("researcher", "submit")]
passed = draft + [("verifier", "pass")]
publish = ("publisher", "publish")
assert run(draft + [publish]) == "review"
assert run(passed + [publish]) == "approval"
assert run(passed + [("human", "approve"), publish]) == "published"
assert run(draft + [("verifier", "fail"), publish]) == "stopped"
assert run(passed + [("clock", "timeout"),
                     ("human", "approve"), publish]) == "stopped"
assert run(passed + [("publisher", "approve"), publish]) == "approval"
assert run(passed + [("human", "deny"), publish]) == "stopped"
print("7 checks passed")
```

일곱 개의 assert를 실제 Python에서 실행해 모두 통과했다. 예를 들어 검증 통과 후 승인 없이 publish를 시도하면 approval에 그대로 남고, 시간 초과 후 늦은 승인 메시지가 와도 stopped에서 끝난다. 이는 검사된 일곱 사례의 결과이지 가능한 모든 분산 실행에 대한 정형 증명은 아니다.

{% include mid-ad.html %}

## 3. 상태 전이와 사실 검증은 다른 문제

이 표와 코드는 MPST 도구나 ProtoGuard 구현이 아니다. 전이 함수로 들어오는 역할 이름 자체가 신뢰된다는 가정도 포함한다. 실제 운영에서는 사람의 권한과 신원, 초안 식별자·버전, 승인 범위, 시간 초과, 재시도와 중복 실행, 지속되는 상태를 따로 검증해야 한다. 발행 API에는 오직 강제 검사를 통과한 경로만 접근할 수 있게 하고, 부작용 발생 여부를 다시 기록해야 한다. 악의적인 에이전트가 외부 도구를 우회 호출할 수 있다면 이 모형의 가정이 깨진다.

연구도 명세에 대한 통신 준수와 생성 내용의 의미적 정확성을 구분한다. [2] 검증 역할이 잘못된 사실에 통과를 주거나 사람이 잘못된 범위를 승인하면 순서가 맞아도 잘못된 결과가 나올 수 있다. 규칙을 형식화하는 일은 사실 확인, 권한 확인, 복구 가능한 실행 기록을 대체하는 것이 아니라 보완하는 일이다.

실무에서는 먼저 되돌리기 어려운 행동 하나를 고르고, 그 행동에 도달할 수 있는 조건과 거절·시간 초과의 종료 경로를 정의해 보자. 정상 흐름뿐 아니라 너무 이른 실행, 잘못된 역할의 승인, 늦은 응답을 시험하는 것부터 시작할 수 있다.
