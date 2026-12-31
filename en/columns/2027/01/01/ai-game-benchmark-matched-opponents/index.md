---
title: "Game AI rankings can reverse when opponents change: evaluating against a shared reference"
description: "Read AI-Esport Bench's Base-H calibration study and test a fictional score matrix showing how unmatched opponent pools can reverse rankings."
date: 2027-01-01 03:41:00 +0900
permalink: "/en/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
category: "Research analysis"
section: "ai"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
image: "/assets/images/ai-game-benchmark-matched-opponents-en.svg"
image_alt: "In the fictional unmatched comparison A leads B 90% to 60%; with equal easy and strong opponents A scores 60% and B 80%, reversing the order."
image_caption: "Original editorial win-rate diagram, not the paper's placement scores or actual game measurements."
sources:
  - title: "Chuyu Ma et al. — Return to the Rules: Black-Box LLMs Synthesizing Self-Evolving White-Box Decision Strategies on AI-Esport Bench"
    url: "https://arxiv.org/abs/2612.49047"
    note: "arXiv:2612.49047 v1, submitted 2026-12-30 18:29 UTC; preprint."
  - title: "Ma et al. — Full text, §5.1, §6.1, §7 and Appendices D, F"
    url: "https://arxiv.org/html/2612.49047v1"
    note: "Base-H, policy defects and evaluation limits; checked 2027-01-01."
---
Can the higher-scoring game AI always be called the stronger policy? The meaning of the rank changes when opponent pools differ. Chuyu Ma and colleagues' AI-Esport Bench preprint, submitted December 30, 2026 at 18:29 UTC, demonstrates this using a shared-opponent evaluation. [1]

## 1. Base-H puts scores on comparable terms

The study's LLM coding agents write, practice and revise rule programs during development; in final evaluation the frozen policy plays without LLM calls. Base-H compared 16 frozen policies from two Hearthstone Battlegrounds cohorts against the same seven heuristic bot seats, with eight heroes and 64 unseen seeds, or 512 games per policy. [2, §6.1, Appendix F]

Compared with original cohort ranks, 55 of 56 within-cohort pairwise orderings remained, while 12 of 64 cross-cohort orderings reversed. The reported confidence intervals excluded zero for 11 of those reversals. These were placement scores on a 1–8 scale, not generic win rates or absolute skill. [2] One reference bot type was available during development, there was one development run per entrant, and no final independent test of frozen policies against deep reinforcement learning (DRL). The cited version is a preprint, not a basis for universal rankings.

## 2. Opponent selection alone can flip the result

This is an independent fictional win/loss matrix, not a replication or live game. Imagine evaluating A and B against easy and strong opponents using the same seed numbers 0–9 in each condition. Code thresholds generate ten fictional outcomes.

| Policy | Wins vs easy | Wins vs strong | Equal-weight combined |
|---|---:|---:|---:|
| A | 9/10 | 3/10 | 12/20 = 60% |
| B | 10/10 | 6/10 | 16/20 = 80% |

If A reports only easy opponents and B only strong ones, A leads 90% to 60%. Use ten games of each opponent type for both and B leads 80% to 60%. B also leads within each condition. The opponent mix alone can reverse the direction of the comparison.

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

All four assertions passed when run in Python. Ten fictional cases are not a sample demonstrating game performance or statistical confidence; the deterministic calculation illustrates opponent weights. A shared pool also does not guarantee rankings across every playstyle.

## 3. Add these to a game evaluation report

- Record policy and reference-opponent versions, maps, heroes and initial conditions. Use evaluation seeds not seen during development and cross-test with the same opponents and seeds.
- Separate original cohort ranks from scores against shared opponents. If weighting toward a real user population, document the rationale. Report uncertainty and sample counts with rank differences.
- Check meaningful gameplay actions, not just completion or error logs. The paper describes a policy that bought units but omitted placement, ending 80,640 games across two cohorts with empty boards and no exceptions. [2, §5.1, Appendix D] Audit core action counts and opportunities for legal actions separately.
- A shared pool is one test condition. Add fixed opponents of different strengths and styles and human-centered playtests.

The code and diagram are numerical examples; they do not execute or deploy any live game bot. Comparing results begins with aligning who played whom and under what conditions, not just looking at scores.
