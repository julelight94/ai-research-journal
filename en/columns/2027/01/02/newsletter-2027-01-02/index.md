---
title: "AI Research Journal Newsletter #4: Can we trust a score for acting well?"
description: "Four AI papers from the January 1 listing: persistent agents, waiting, paired evaluation and generalization surprise."
date: 2027-01-02 09:35:00 +0900
permalink: "/en/columns/2027/01/02/newsletter-2027-01-02/"
category: "Research newsletter"
section: newsletter
tags: ["Newsletter", "AI Research", "Agents", "Evaluation"]
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/newsletter-2027-01-02/"
image: "/assets/images/newsletter-2027-01-02-en.svg"
image_alt: "Ask about full completion, the effect of waiting, paired disagreements and failures on new tasks."
image_caption: "Original editorial concept · metrics from different papers are not combined."
sources:
  - title: "Zheng Jiang et al. — PersonalOSWorld"
    url: "https://arxiv.org/abs/2612.51073"
    note: "v1 12/31 18:23:48 UTC, 102 tasks Table 3"
  - title: "Qiang Ma et al. — To Wait or Not to Wait"
    url: "https://arxiv.org/abs/2612.50894"
    note: "v1 12/31 16:57:48 UTC, counterfactual waiting"
  - title: "Hongwei Zhang et al. — Before Declaring a Winner in LLM Evaluation"
    url: "https://arxiv.org/abs/2612.50984"
    note: "v1 12/31 17:42:53 UTC, finite population comparison"
  - title: "Lexin Zhou et al. — Fighting Goodhart's Law: Measuring Generalization Surprise in AI"
    url: "https://arxiv.org/abs/2612.51058"
    note: "v1 12/31 18:16:51 UTC, surprise model"
  - title: "arXiv — Computation and Language recent submissions"
    url: "https://arxiv.org/list/cs.CL/recent"
    note: "Jan 1 recent listing, subject to updates"
  - title: "arXiv — Artificial Intelligence recent submissions"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "Jan 1 recent listing, subject to updates"
  - title: "arXiv — Availability of submissions"
    url: "https://info.arxiv.org/help/availability.html"
    note: "Announcement schedule and holidays"
---
**AI Research Journal · January 2, 2027, 09:35 KST.** We selected four papers from arXiv's January 1 listing checked for the preceding 24 hours. Their v1 submissions are December 31 UTC; the usual Thursday 20:00 US Eastern announcement corresponds to Friday 10:00 KST. Holidays and schedule changes are possible, so distinguish submission timestamps from listing dates. [5–7] We did not independently reproduce the experiments.

## 1. Persistent agents: partial progress is not full resolution

Zheng Jiang and colleagues' PersonalOSWorld evaluates agents operating real GUIs in 46 synthetic persistent personal worlds. It spans 12+ apps and 102 tasks over 4–8 sessions, simulating delayed user replies and authorization rules. In Table 3, the highest-scoring of eight models, named GPT-6.3 Astra in the paper, achieved a post-safety-veto subtask pass rate of 64.7% and overall pass rate of 24.5%. Full credit requires every subtask to pass without a safety veto. This is not a success rate for real users' work. [1]

**Editorial suggestion:** Record progress while separately showing verified deliverables, current authorization status and unresolved work. A high partial score is not full completion.

## 2. Waiting: when would a user's reply change the current decision?

Qiang Ma and colleagues compared waiting for a reply now with acting first and processing that reply later. On 17,743 GuessWhat?! test games, assuming replies remain invariant, exact retrospective counterfactual pruning removed 51.4% of Qwen3-4B waits and 41.9% of GRU waits without changing decisions. Other dialogue experiments found that strategy rankings changed under all-or-nothing versus partial-credit scoring. This is not permission to skip actual consent. [2]

**Editorial suggestion:** Advance reversible preparation independently, but wait on actions requiring explicit consent or an answer. Record waiting time separately from decision errors and repair costs.

## 3. Two scores: we need to know which shared tasks each model misses

Hongwei Zhang and colleagues compare fixed binary outcomes of a prespecified pair on a finite benchmark with uniform sampling without replacement. Across 74 non-tied SWE-bench Verified pairs, the totals alone required a lower bound of 287 tasks to match the mean power of their paired test Mono on 160 tasks. The paper does not establish that 287 suffices. It does not directly cover arbitrary new tasks, weighted scores or stochastic reruns. [3]

**Editorial suggestion:** Record paired successes and failures for each shared task. Alongside mean scores, keep the number passed by only one model and failed by both.

## 4. Generalization: a high score can conceal surprising failures

Lexin Zhou and colleagues assembled GeneralBench across five model families: 81 benchmarks, 533 task labels and 19,307 items. They propose a generalization-surprise metric modeling how performance on new tasks differs from expectations based on prior results. On their largely synthetic SurpriseBench of selected failure cases, the evaluated models scored at most 22%. This is a specialized set of difficult failures, not general AI accuracy or a direct measure of human surprise. [4]

**Editorial suggestion:** Even for strong-average models, record expected versus observed performance and failure categories on new tasks, then repeat using separate held-out examples.

## Today's mini-check: the same 80% vs 70%, different information

On ten fictional tasks, A passes eight and B seven. Two possible result tables:

| Fictional case | Both pass | A only | B only | Both fail |
|---|---:|---:|---:|---:|
| 1 | 7 | 1 | 0 | 2 |
| 2 | 5 | 3 | 2 | 0 |

The totals match but the disagreement counts are one and five. We independently checked the arithmetic with code. This is not a reproduction of the paper's power study or a test declaring a statistical winner.

The practical questions across these papers: what is complete, what needs a reply, where do results disagree, and which expectations fail on new conditions? Keep the evidence needed to decide, not just one score.

[English edition]({{ '/en/' | relative_url }}) · [Public Atom feed in Korean]({{ '/newsletter-feed.xml' | relative_url }}).
