---
title: "Can an AI ask fewer questions? What to check before predicting the answer"
description: "A test design separating question efficiency from authorization, based on research comparing human and simulated responses."
permalink: "/en/columns/2027/01/01/ai-clarifying-questions-approval-first/"
category: "Research analysis"
section: "ai"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/ai-clarifying-questions-approval-first/"
image: "/assets/images/ai-clarifying-questions-approval-first-en.svg"
image_alt: "100 fictional requests. 20 require approval; 80 efficiency candidates. Ranking only: Skip lowest 25, 10 approval questions missed. Separate approvals first: Skip lowest 25, All 20 approval questions retained."
image_caption: "Independent fictional test, not study data"
date: 2027-01-01 08:35:00 +0900
sources:
  - title: "Zihan Chen et al. — Asking or Confirming? How People and Simulated Users Answer AI Agents' Clarifying Questions"
    url: "https://arxiv.org/abs/2612.49042"
    note: "v1, 2026-12-30, working paper."
  - title: "Zihan Chen et al. — Full paper (PDF), arXiv:2612.49042"
    url: "https://arxiv.org/pdf/2612.49042"
    note: "Tables 1–2 and main text; question versus call metrics."
---

If people usually select the first recommended option, can an AI ask fewer questions? The probability of a different answer captures part of a question's value, but does not determine authorization. Evaluate the two separately.

## 1. Humans also leave the menu

The December 30, 2026 working paper by Zihan Chen, Di Zhu, Zixuan Li and Lei Nico Zheng analyzes 21,289 single-choice questions in the public SWE-chat and Agent Arena logs. Table 1 lists 11,026 questions and 443 people in the developer sample, and 10,263 and 2,838 in the general-user sample. Some developer identities use repositories as a proxy, so this is not a fully identified person count.

| Outcome | Developers | General users |
|---|---:|---:|
| Agree with first option | 59% | 33% |
| Redirect to another answer | 31% | 46% |
| Unresolved | 10% | 21% |

Classification uses typed content as well as clicks. Unresolved includes unanswered questions. In a separate sample, the share of people who typed or did not answer instead of clicking an option was 17% for developers and 34% for general users; the three Claude models playing users did so at most 4%. The sample comprised 1,200 question-tool calls, not the entire data set. Tasks, users and tools differ between the logs, so these findings do not establish causality or universal behavior.

## 2. Separate different answers from authorization

The paper's offline ranking evaluation found that hypothetically omitting the lowest-ranked 25% of calls retained 91% (developers) and 85% (general users) of calls containing a redirecting answer. This measures responses at the **tool-call level**, not real task success, permission or safety. Even widespread selection of the first option does not establish permission to delete data or send something externally.

For instance, the paragraph order in a draft may be easy to revise within the authorized scope. External publication or difficult-to-reverse changes require checking consequences and approval requirements first. Fewer questions is a secondary objective.

## 3. Test with 100 fictional requests

Assume 20 of 100 requests require explicit approval under a hypothetical policy and 80 concern low-risk reversible work within permission. Deliberately put 10 approval cases among the lowest-ranked 25 calls. This is an editorial counterexample, not study data. Ranking alone misses ten required approval questions. Protecting all 20 approval cases first and omitting 25 from the remaining 80 retains all 20 while leaving 75 question candidates under either rule.

```python
# 100 synthetic requests: 20 approval-required cases
risk = set(range(20))
# Lowest score first: 10 high-stakes + 90 other/later cases
order = list(range(10)) + list(range(20, 100)) + list(range(10, 20))
naive_skip = set(order[:25])
safe_skip = set([i for i in order if i not in risk][:25])
assert len(naive_skip) == len(safe_skip) == 25
assert len(naive_skip & risk) == 10
assert not (safe_skip & risk)
assert len(risk - safe_skip) == 20
print("4 checks passed")
```

Four assertions were run in Python 3. This code compares sets; it neither executes actions nor guarantees safety. Even a low-risk candidate must be clarified if needed information is missing or authorization is uncertain.

## 4. Add checks to evaluation

- Compare a first-option rule or fixed response-rate baseline. With simulated users, separately evaluate typed answers, refusal or silence, and alternative choices.
- Classify impact, reversibility and approval requirements first. Separate option ranking from authorization.
- Test fewer low-risk questions in a sandbox or copied test environment, measuring result accuracy, rework and question count.
- Treat action without required approval, silence as approval, and ignored free-text answers as failures. Distinguish multi-question calls from per-question metrics.

A question can gather information and establish the bounds of permitted action. Evaluate approval and consequences first; use answer prediction only within those bounds. The original working paper was checked January 1, 2027.
