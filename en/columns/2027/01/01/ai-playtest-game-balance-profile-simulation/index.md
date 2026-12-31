---
title: "The average win rate did not change. Why do game balance patches affect playstyles differently?"
description: "Read Costa et al.'s preprint about different agent policies and run a tiny paired-seed experiment separating win rate and currency balance."
date: 2027-01-01 00:42:00 +0900
permalink: "/en/columns/2027/01/01/ai-playtest-game-balance-profile-simulation/"
category: "Research analysis"
section: "ai"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/ai-playtest-game-balance-profile-simulation/"
image: "/assets/images/ai-playtest-game-balance-profile-simulation-en.svg"
image_alt: "In a hypothetical experiment direct combat falls from 60% to 20%, preparation-first combat rises from 60% to 100%, and the equal-weight mean stays 60%."
image_caption: "Independent fictional editorial experiment, not the paper's measured data or an original figure."
sources:
  - title: "Costa et al. — AI Agents Replacing Human Players: Application in Game Balancing"
    url: "https://arxiv.org/abs/2612.48927"
    note: "arXiv:2612.48927 v1, submitted 2026-12-30 17:30 UTC; preprint."
  - title: "Costa et al. — Full paper, Sections III–VII and Tables I–VI"
    url: "https://arxiv.org/pdf/2612.48927"
    note: "Five-page PDF: agent profiles, adapter checks, design and results."
  - title: "arXiv — cs.AI recent submissions, December 31 2026"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "Publication listing verified for 2026-12-31."
---
If average win rates remain unchanged after a balance patch, is everything fine? Costa et al.'s preprint, submitted December 30 and listed by arXiv on December 31, 2026, shows how difficulty judgments can depend on the agent policy used. [1–3]

## 1. Define what each game exposes to the agent

For two browser games, a combat adventure and a trading game, the researchers built adapters exposing legal actions and numerical features in a common format. They compared random choice, hand-written expert rules and a feature-weighted scoring policy learned through the cross-entropy method (CEM). These agents are not LLMs. Map walking was omitted from the combat model. The authors report matching their Python ports against the originals for 20,000 combat turns and 38,267 compared states across 1,000 complete trading-game replays. [2, Tables I–II, Section IV]

## 2. Why victory alone is insufficient

In Tables IV–V for Keys of Lisbon, the random, expert and learned policies all won 100% at baseline. With opponent health and attack multiplied by 1.5, the random policy won 92.5% and fixed expert rules won 0%, each over 3,000 evaluations. Separately trained policies at twice the strength won 100%. Random play happened to accumulate strength through repeated fights, whereas the fixed expert sequence made insufficient use of that growth. In the trading game The Relic Road, the three trained runs of 10,000 games each yielded no wins with road events enabled, but their median final coins were 309–384 versus 29 for the fixed expert. [2, Tables IV–VI]

These are results for two particular models, not a claim that random play generally beats people. Whether a game was won, currency earned and defeats suffered are different metrics.

## 3. Reproduce a small patch comparison

This is an independent fictional example, not a reproduction of the study. Compare direct combat and preparation-first combat using the same ten seed numbers. Each seed determines difficulty from 1 to 10; strength at least equal to difficulty wins. Every win pays ten coins, and every attempt incurs its stated cost. The hypothetical before/after values are in the code.

```python
def test(strength, cost):
    wins, coins = [], []
    for seed in range(10):
        difficulty = (7 * seed + 3) % 10 + 1
        win = int(strength >= difficulty)
        wins.append(win)
        coins.append(10 * win - cost)
    return sum(wins), sum(coins) / len(coins)

before = [test(6, 2), test(6, 2)]
after = [test(2, 1), test(10, 5)]
assert before == [(6, 4.0), (6, 4.0)]
assert after == [(2, 1.0), (10, 5.0)]
assert sum(w for w, _ in before) == 12
assert sum(w for w, _ in after) == 12
print(before, after)
```

In an actual Python execution, all four assertions passed, yielding the table below. Currency is the mean net balance per attempt (reward minus cost).

| Profile | Before: wins / net | After: wins / net |
|---|---|---|
| Direct combat | 6/10, +4 | 2/10, +1 |
| Prepare then fight | 6/10, +4 | 10/10, +5 |
| Equal-weight aggregate | 12/20, +4 | 12/20, +3 |

The aggregate win rate remains 60%, while the first profile drops 40 percentage points and the second rises 40. Net currency also changes. These tiny fictional numbers do not establish statistical significance; they illustrate how to inspect distinct patch metrics chosen in advance.

## 4. Extend it in a real project

- Check fidelity between the original rules and the adapter. Look for missing equipment, buff, probability and reward states.
- Evaluate random, fixed-rule and learned policies and relevant playstyles. Separate training from evaluation seeds; reuse evaluation seeds before and after a patch.
- Record paired differences per seed and separate win rate, clear time, consumption and net currency by profile. Set release criteria in advance, reflecting the game's objectives and sampling uncertainty.
- Recheck extreme cases discovered by the models with human playtests. Fun, learning, fatigue, control feel and UI comprehension cannot be evaluated by these agents' win rates.

The preprint's two games do not validate difficulty predictions for actual player populations. Automated tests can flag risky patches early, not replace human experience assessment.
