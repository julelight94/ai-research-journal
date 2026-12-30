---
layout: localized-post
lang: en
translation_of: /columns/2026/12/30/long-horizon-is-not-a-clock/
permalink: /en/columns/2026/12/30/long-horizon-is-not-a-clock/
title: "How many hours is a long-horizon AI task? Three distinctions that matter more than the clock"
description: "A review of 1,295 papers reveals a measurement problem. Separate task length, execution effort and reliability when adopting AI agents."
date: 2026-12-30 18:00:00 +0900
category: "Research analysis"
section: ai
sources:
  - title: "Zihan Chen, Di Mu — How Long Is Long-Horizon?"
    url: "https://arxiv.org/abs/2612.43913"
    note: "Preprint, released December 27, 2026; not peer reviewed."
  - title: "METR — Task-Completion Time Horizons of Frontier AI Models"
    url: "https://metr.org/time-horizons/"
    note: "Updated September 8, 2026; task-completion time horizon and methodology."
  - title: "METR — Expenditure Horizon (public LinkedIn post)"
    url: "https://www.linkedin.com/posts/metr-evals_introducing-expenditure-horizon-a-proposed-activity-7485426877654847488-MM0p"
    note: "Related public discussion; the editorial Q&A is not a real conversation."
---
Teams considering AI automation often ask how many hours an agent can work independently. Recent research suggests the unit of that question itself needs reconsideration. In a December 27 preprint, Zihan Chen and Di Mu reviewed 1,295 evaluation papers. Among 369 papers that referred to long horizons, evaluated multi-step tasks and allowed the typical step count to be determined, the median was 30 steps. The central 90% ranged from 4.5 to 701 steps. Only 6% specified a numeric threshold for a long-horizon task. The same term therefore describes very different levels of difficulty. [1]

## Distinguish three things

**Required task length.** Identify the necessary steps for delivering real work, such as preparing data, processing it and verifying the result.

**Execution effort.** Record calls, retries, duration and costs. Different agents can produce the same deliverable through different paths; call count is not itself an accomplishment.

**Completion reliability.** First define the tests that determine success. METR's time horizon estimates an AI's probability of success relative to the time a human expert needs. The 50% point does not mean that the AI can operate continuously for that many hours; it means that the agent is predicted to succeed on approximately half the evaluation tasks of that difficulty. METR notes that its tasks emphasize relatively self-contained, readily verifiable software work. [2]

## Questions and objections

*This Q&A is constructed by the editorial desk from public material, not a real conversation.*

**Q. If long-horizon performance improves, can companies delegate entire workflows?**

Not necessarily. Increasing workflow complexity and difficulty judging success are separate problems. Of 32 papers in the preprint's analysis that reported end-to-end success by length, 29 found that the strongest comparison model performed worse on longer tasks than on shorter ones. [1]

**Q. How can teams use agents more effectively?**

Consider a five-stage workflow: classify a customer request, find the policy, draft a reply, check evidence, then approve sending. Set a lightweight verification rule for each stage. Record expected and observed completion separately. Assuming independence, even a 95% success rate at each stage gives only about 77.4% success across all five. This is a simple illustrative calculation, not a measured result from the paper. Correlated failures or retries change the calculation. Drafting can be automated while separately approving hard-to-reverse actions such as sending.

## The next experiment

Select ten workflows for adoption. In one table, record success criteria, human completion time, total agent cost, revision count and actual approval. Next week, compare whether verifiable deliverable success and net costs improved, rather than whether an agent operated longer.

The December preprint does not measure all agents and has not completed peer review. Given that limitation, the useful conclusion today is to improve definitions of success rather than simply wait for a larger model.
