---
layout: localized-post
lang: en
translation_of: /columns/2026/12/31/newsletter-2026-12-31/
permalink: /en/columns/2026/12/31/newsletter-2026-12-31/
title: "AI Research Journal newsletter #2: Are faster and more numerous agents better?"
description: "Four papers announced by arXiv on December 30 suggest measuring speed, requirement satisfaction, collaboration and editable outputs separately."
date: 2026-12-31 09:35:00 +0900
category: "Daily AI newsletter"
section: newsletter
image: "/assets/images/newsletter-2026-12-31-en.svg"
image_alt: "Four questions for agents: execution time, requirements, duplicated team work and editable output state."
image_caption: "Original editorial concept map; metrics of different papers are not combined into one score."
sources:
  - title: "EchoCUA — Jian et al."
    url: "https://arxiv.org/abs/2612.47105"
    note: "v1 submitted 2026-12-29 18:18:49 UTC; listed December 30 in cs.CL. Preprint; results benchmark-specific."
  - title: "RealCodeBench — Ren et al."
    url: "https://arxiv.org/abs/2612.46964"
    note: "v1 submitted 2026-12-29 17:06:59 UTC; listed December 30 in cs.CL. Work in progress."
  - title: "MAS-World — Yang et al."
    url: "https://arxiv.org/abs/2612.46738"
    note: "v1 submitted 2026-12-29 14:55:36 UTC; December 30 cs.AI list. Preprint; game benchmark scope."
  - title: "VividWorld — Lin et al."
    url: "https://arxiv.org/abs/2612.46643"
    note: "v1 submitted 2026-12-29 14:04:40 UTC; December 30 cs.AI list. Abstract does not provide quantitative results."
  - title: "arXiv — Availability of submissions"
    url: "https://info.arxiv.org/help/availability.html"
    note: "Official Tuesday 20:00 Eastern announcement corresponds to Wednesday 10:00 KST; distinguishes submissions and announcements."
  - title: "arXiv — Computation and Language, recent submissions"
    url: "https://arxiv.org/list/cs.CL/recent"
    note: "December 30 announcement list includes EchoCUA and RealCodeBench; accessed December 31 KST, list may roll over."
  - title: "arXiv — Artificial Intelligence, recent submissions"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "December 30 list includes MAS-World and VividWorld; accessed December 31 KST, list may roll over."
---
**The past 24 hours of AI research: December 30, 09:35 to December 31, 09:35 KST.** We selected four papers on the official December 30 arXiv announcement lists. Their individual submissions are dated December 29 UTC; the official Tuesday 20:00 US Eastern announcement corresponds to Wednesday 10:00 in Korea. We use the public announcement lists and schedule, not the submission times, to define this issue. [5–7] We did not independently replicate the experiments.

The [first issue]({{ '/columns/2026/12/30/newsletter-2026-12-30/' | relative_url }}) (Korean) distinguished agent memory from verification. Today we ask whether finishing faster or assigning work to more agents improves quality. The four papers use different models, environments and metrics; their numbers cannot be combined into a ranking.

## 1. Speed: can we shorten waiting for the screen to update?

EchoCUA introduces a method for computer and mobile agents that proposes and checks candidate next tokens using earlier outputs and a lightweight draft model. While waiting for the display to stabilize after an action, it prepares shared context and speculates on candidate screenshots. On OSWorld and MobileWorld, the authors report 1.55–3.09× decoding acceleration and 39.7–53.8% shorter end-to-end task time versus an autoregressive baseline, with task success preserved. [1]

**Our interpretation:** Measure model response time separately from tool waiting. The reported effects are specific to two benchmarks, not guaranteed in your own browser. Faster inference should not finalize a click based on a screen that has not been verified as current.

## 2. Completion quality: does a high final score mean every requirement was met?

RealCodeBench constructs 100 multi-turn scenarios from recorded contributor-agent sessions. At each turn it evaluates the disclosed, still-active requirements, distinguishing changed intent from regressions. Among nine agents, GPT-6.2 Sol had the highest all-requirement completion rate, yet met every requirement in only 22% of scenarios. Its mean Final Score was 88.81/100. Intermediate failures are also evaluated. [2]

**Interpretation:** Average final score and complete requirement satisfaction are different measures. Real teams should retain versions of original and revised requirements and intermediate deliverables, checking that earlier constraints survive later changes. This preprint is explicitly work in progress, not a general workplace success rate.

## 3. Collaboration: do more builders make better things?

MAS-World evaluates constructing 71 blueprints in a shared Minecraft environment. It measures block hit rate (BHR) and view hit rate (VHR) from the final world state and connects them to execution traces. Across 213 matched model-blueprint pairs, teams of eight scored lower than teams of four on both measures under equal deadlines. At equal round counts the eight-builder teams improved VHR without clear BHR improvement. The authors suggest that growing message traffic can obscure successful-placement feedback and cause duplicated work. [3]

**Interpretation:** The economics of parallelization depend on how dependencies are divided and duplicated work prevented, not just team size. This game construction benchmark cannot directly establish real-company staffing formulas. Start with a shared record of ownership, completion and conflicting changes.

## 4. Outputs: generate an editable 3D world rather than just video

VividWorld uses several agents to generate explorable 3D worlds from text. A planner writes a shared specification for space and actions, builders model and animate assets, reviewers inspect renderings and sampled navigation and motion. A supervisor directs revisions from feedback. Explicit 3D structure rather than only generated frames supports exploration and editing. Its abstract gives no quantitative performance comparison. [4]

**Interpretation:** A striking preview and an editable source file are different deliverables. Check consistency when revisiting, ability to edit locations, assets and rules, and continued functionality after edits. This is not proof of a finished commercial product or lower production costs.

## Today's experiment: compare three approaches to one job

Prepare ten synthetic product-catalog tasks with no external sending. Specify required fields, unique IDs, price totals and editable descriptions. Compare one agent, two agents and one agent with faster tool execution against the same conditions. This is an editorial proposal, not measured research.

| Record | Criterion |
|---|---|
| Speed | Time to verified output, tool waiting separately |
| Correctness | Fraction satisfying every requirement, regressions after revision |
| Collaboration | Duplicate work, overwritten changes and coordination cost |
| Output | Editable source, inputs and version history, reproducibility |

Consider both total cost to finish ten tasks and cost per successful task. Faster drafts that increase rework can raise total cost. Choose on actual completion criteria rather than a single model leaderboard.

## Subscribe

Add the [AI newsletter Atom feed]({{ '/newsletter-feed.xml' | relative_url }}) (Korean feed) to a reader. No email or personal information registration is needed.

*Independent editorial curation of public research and announcement schedules. Reported results apply to their own data and conditions; editorial interpretations and proposals differ from research findings.*
