---
title: "Why do AI agents act before approval? ProtoGuard and a state-transition exercise"
description: "Explore ProtoGuard's formal communication rules and test a tiny state machine that blocks publication attempts before approval."
date: 2026-12-31 19:39:00 +0900
permalink: "/en/columns/2026/12/31/protoguard-agent-protocol-gates/"
category: "Research analysis"
section: "ai"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2026/12/31/protoguard-agent-protocol-gates/"
image: "/assets/images/protoguard-agent-protocol-gates-en.svg"
image_alt: "Draft, review, human approval, ready to publish, published. Verification failure, denial or timeout lead to stopped."
image_caption: "Original editorial state-transition diagram, not the paper's figure or implementation."
sources:
  - title: "Tzu-Chun Chen et al. — ProtoGuard: Safe and Token-Efficient LLM Agent Interaction Through Formal Protocols"
    url: "https://arxiv.org/abs/2612.48936"
    note: "arXiv v1, submitted 2026-12-30 17:33 UTC."
  - title: "Chen et al. — Full text, §§3–5 and 6"
    url: "https://arxiv.org/html/2612.48936v1"
    note: "Formal communication, enforcement, experiments and limitations, checked 2026-12-31."
---
Individual agents can do their jobs well while the team still acts out of order. Reviews may arrive late, or an agent may read an unsolicited decision as completion. ProtoGuard, submitted by Tzu-Chun Chen and colleagues on 30 December 2026 at 17:33 UTC, addresses this through formalized communication rules and runtime enforcement. [1]

## 1. From role descriptions to communication contracts

ProtoGuard expresses messages and ordering among roles as a global protocol using multiparty session types (MPST). An LLM-drafted specification undergoes formal validation before being decomposed into role-specific contracts. At runtime, these contracts check whether messages may be delivered and schedule roles with permitted actions. Asking an agent to wait is different from blocking delivery and execution through the actual control path. [2, §3–4]

Across four benchmarks and four models, equally weighted goal completion rate (GCR) was 4.1% for the C1 role-instructions-only configuration and 98.9% for C5, which incorporates formal contracts, delivery gates and scheduling. These are study results under the benchmark criteria, not accuracy or success rates for all tasks or live services. Runtime token and timing analysis excluded one-time protocol construction reused across runs. [2, §5.1–5.2] Other data and models require separate validation.

## 2. Model a fictional editorial task as states

This original teaching example is neither a reproduction of the study nor a real service. A research role submits a draft; a verification role passes or fails it. Only after passing can an authorized human approve or deny. Only after approval can the publisher transition to the published state. A timeout event from the clock stops any nonterminal state.

| Event | Permitted state | Result |
|---|---|---|
| researcher / submit | draft | review |
| verifier / pass or fail | review | approval or stopped |
| human / approve or deny | approval | ready or stopped |
| publisher / publish | ready | published |

Because both role and event are conditions, an approval message from the publisher does not count. Disallowed events leave the state unchanged. The following Python model only changes strings; it does not publish anything or make external requests.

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

All seven assertions were run in Python and passed. For example, attempting publish after verification but without approval leaves the state at approval. An approval arriving after a timeout leaves the workflow stopped. These are checks of seven selected cases, not a formal proof about every possible distributed execution.

## 3. State transitions are not fact verification

This table and code are not MPST tooling or an implementation of ProtoGuard. They assume that incoming role labels are trusted. A real system must separately verify human identity and authority, draft identifier and version, approval scope, timeouts, retries and duplicates, and durable state. Publication APIs must be reachable only through enforced paths, with records of whether side effects occurred. If a malicious agent can bypass the gate and invoke external tools directly, the model's assumption fails.

The study likewise distinguishes conformance to an interaction specification from semantic correctness of generated content. [2] A verifier may approve a false claim or a human may approve the wrong scope; the sequence can be correct and the outcome wrong. Formal rules complement rather than replace fact checking, authorization and recoverable execution records.

Start by selecting one irreversible action and defining its prerequisites, denial and timeout paths. Test not just the normal sequence but premature execution, approval by the wrong role and late replies.
