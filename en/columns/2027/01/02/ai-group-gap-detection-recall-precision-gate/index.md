---
date: 2027-01-02 22:35:00 +0900
title: "Does a team AI improve just because it finds more problems? Separate detection from change"
description: "A fresh study on group-level gaps and an independent recall–precision evaluation rule for improvement proposals."
permalink: "/en/columns/2027/01/02/ai-group-gap-detection-recall-precision-gate/"
category: "Research analysis"
section: "ai"
tags: ["AI","Group-level gap detection","Recall","Precision"]
image: "/assets/images/ai-group-gap-detection-recall-precision-gate-en.svg"
image_alt: "Old definition finds 3 real gaps, 0 false, 2 missed; candidate finds 4 real, 2 false, 1 missed."
image_caption: "Original editorial chart · fictional validation, not paper measurements"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/ai-group-gap-detection-recall-precision-gate/"
sources:
  - title: "Cuconasu et al. — Learning What to Improve, arXiv:2612.50973"
    url: "https://arxiv.org/abs/2612.50973"
    note: "arXiv v1 preprint; submitted 2026-12-31 UTC"
  - title: "Cuconasu et al. — Learning What to Improve (full paper)"
    url: "https://arxiv.org/html/2612.50973v1"
    note: "Full paper; §4 Table 1, Appendix A.3 Table 2, responsible use statement"
---

## Start by identifying what should change

A team's AI agent can answer each question correctly while leaving a group problem unresolved. Imagine one member requests a report, another reorganizes a file already received, and a third checks the missing review status. Connecting these into a candidate improvement is different from scoring each conversation's answers.

Florin Cuconasu, Kwei-Herng Lai and Mohammad Alqudah's preprint Learning What to Improve (arXiv v1, December 31, 2026 UTC) studies learning a group's definition of an agent-addressable shortfall or gap. It separates an editable textual definition, evidence across interactions, and a policy for proposing and adopting revisions. It is not a change to model weights. [1][2]

## Higher detection recall does not erase false positives

The paper reports mean recall across four detector models and three runs per setting. The synthetic test contains 83 reference gaps; the production-channel test contains 17 expert-labeled gaps in 30 later threads. Synthetic training gates revisions using a separate validation split; production training lacks such a validation split.

| Paper mean metric (%) | Initial | Learned | Difference (percentage points) |
|---|---:|---:|---:|
| Synthetic recall | 55.3 | 63.5 | +8.2 |
| Synthetic precision | 78.4 | 79.1 | +0.7 |
| Production recall | 46.1 | 63.7 | +17.6 |
| Production precision | 93.2 | 84.2 | −9.0 |

Source: paper Tables 1 and 2. Production recall improved about 38.2% relatively as reported, but this measures detection of known gaps, not improvement in task completion. Consider the lower production precision, small evaluation set and limited environment. Continuous online adaptation is identified as future work. These preprint results do not establish successful remediation or justify unsupervised automatic changes. [2]



## Decision-making with five fictional validation cards

Imagine a team labels five real improvement issues as cards 1–5 from authorized, non-sensitive examples. Cards 6 and 7 are unrelated. In this invented outcome, the old definition flags 1, 2, 3; the candidate flags 1, 2, 3, 4, 6, 7.

| Independent example | Old | Candidate |
|---|---:|---:|
| True gaps found | 3 | 4 |
| False positives | 0 | 2 |
| Missed | 2 | 1 |
| Recall (found / 5 true gaps) | 60% | 80% |
| Precision (true / all flagged) | 100% | 66.7% |

The editorial desk independently checked this simplified unique-card example in code; it does not reproduce the paper's many-to-one and one-to-many evaluation. If a pre-agreed limit is at most one false positive, hold the candidate despite greater recall and investigate. This threshold is illustrative; choose it according to risk and review cost.

## Separate detection and execution in practice

- Set data purpose and scope, using only minimal materials with appropriate group consent and access. Define gaps from approved task examples, not private conversations or personal sentiment inference.
- Version the definition and record proposals, evidence, counterexamples and decision owners. Do not inflate counts by duplicating the same case.
- Use separate validation cards to check recall, precision, missed-gap impact and review burden. Decide whether to adopt the rule only after agreed conditions and human review are met. Changes to real permissions and external actions need separate authorization.

**A detected gap is a review candidate, not permission to act.** Evaluate the ability to discover problems and the ability to improve them safely as separate tasks.
