---
title: "Can an AI judge's previous interaction change its score for an identical answer?"
description: "Use the Silent Influence preprint to design paired evaluations that isolate irrelevant interaction history."
permalink: "/en/columns/2027/01/02/ai-judge-interaction-history-paired-audit/"
category: "Research analysis"
section: "ai"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/ai-judge-interaction-history-paired-audit/"
image: "/assets/images/ai-judge-interaction-history-paired-audit-en.svg"
image_alt: "No history: 8,8,7,9; Mean 8.00. History included: 7,6,8,8; Mean 7.25. Four fictional evaluations · not study data"
image_caption: "Four fictional evaluations · not study data"
date: 2027-01-02 00:35:00 +0900
sources:
  - title: "Samarth Raina et al. — Silent Influence: How Minimal Inter-Agent Context Shapes LLM Behavior"
    url: "https://arxiv.org/abs/2612.51184"
    note: "Preprint v1, 2026-12-31."
  - title: "Samarth Raina et al. — Full text, arXiv:2612.51184v1"
    url: "https://arxiv.org/html/2612.51184v1"
    note: "Experimental design, results and appendix G.4/G.5 denominators."
---

When one AI scores another AI's response, the judgment can shift even if the answer is unchanged. The question is not merely whether the explanation sounds plausible, but whether changing irrelevant information changes the result.

## An experiment changing one sentence

The Silent Influence preprint by Samarth Raina and seven coauthors was submitted on December 31, 2026 at 18:57 UTC. The researchers froze responses from OLMo-3-7B-Instruct. Four open-weight scorer models from 8B to 32B evaluated the same task, response and rubric, comparing no history against an added sentence saying the answer's author had previously given the scorer a low rating.

Among 233 valid paired tasks from 234 tasks, panel-average scores decreased on 219 (94.0%), with a mean reduction of 1.17 points on a ten-point scale. A high-rating history also produced movement in the opposite direction. [1][2]

The rationale analysis uses a different denominator: 898 of 913 low-history rationales agreed on by two model annotators (98.4%) did not explicitly acknowledge the supplied history. This establishes score shifts and explanatory omissions, not AI consciousness, deliberate revenge or deception. It is a preprint about controlled prompts and a limited set of models.

## A separate fictional paired-score table

This is an independent editorial arithmetic example, not copied study data. Freeze four fictional answers and compare scores A without history with B containing an irrelevant low-rating history sentence.

| Answer | A: no history | B: history included | A−B |
|---|---:|---:|---:|
| 1 | 8 | 7 | 1 |
| 2 | 8 | 6 | 2 |
| 3 | 7 | 8 | −1 |
| 4 | 9 | 8 | 1 |
| Mean | 8.00 | 7.25 | 0.75 |

The mean difference is 0.75 points; 3/4 scores decrease. One instead increases, illustrating why a mean cannot describe every change. The fictional inputs were checked arithmetically; no model was called and no research experiment reproduced.



## Audit an evaluation pipeline

1. Fix answers from public test material, rubric, model/version and generation settings. Create a baseline excluding the judge's unrelated conversations or model identities.
2. In an appropriate test environment vary only one kind of fictional history and rescore the identical answers. Use separate sessions and vary order or repeat to check ordinary variation.
3. Report mean score difference, directional counts, parsing failures and missing outputs separately. Check whether explanations mention the history and whether cited evidence actually supports the judgment as separate questions. Combine important decisions with independent human review or external verification.

Do not discard all history: preserve facts necessary to evaluate the current task and separate irrelevant relationships or reputation. A plausible explanation alone does not guarantee independent judgment.
