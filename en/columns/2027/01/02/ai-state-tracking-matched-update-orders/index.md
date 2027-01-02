---
date: 2027-01-02 17:35:00 +0900
title: "An AI can be right twice yet fail a state-tracking test"
description: "Use matched update histories and answer margins to detect order sensitivity hidden by accuracy."
permalink: "/en/columns/2027/01/02/ai-state-tracking-matched-update-orders/"
category: "Research analysis"
section: "ai"
tags: ["AI","State tracking","Evaluation"]
image: "/assets/images/ai-state-tracking-matched-update-orders-en.svg"
image_alt: "Two update orders end with identical stock but fictional answer margins of 2.20 and 0.41; the control-adjusted gap is 1.79."
image_caption: "Original editorial diagram · invented example, not measured model scores"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/ai-state-tracking-matched-update-orders/"
sources:
  - title: "Xu et al. — Understanding State Tracking in Multimodal LLMs, arXiv:2612.51117"
    url: "https://arxiv.org/abs/2612.51117"
    note: "arXiv v1; submitted 2026-12-31 UTC; ICLR 2027 noted"
  - title: "Xu et al. — Understanding State Tracking in Multimodal LLMs (full paper)"
    url: "https://arxiv.org/html/2612.51117v1"
    note: "Full paper; sections 3.2 and 4.2; graph method and results"
---

## Accuracy can conceal a difference

An AI updating a state may favor the correct answer differently depending on the order of updates, even when the final state is identical. Zixiang Xu and colleagues tested this in Understanding State Tracking in Multimodal LLMs (arXiv v1, December 31, 2026 UTC). The arXiv record identifies it as an ICLR 2027 conference paper. [1][2]

The researchers added the same two graph edges in opposing orders, preserving the final graph, question, candidates and input modality. They calculated the correct-answer margin as the difference in log-likelihood between the correct answer and the strongest incorrect candidate, and adjusted general order effects using a matched question about an unaffected property.

All seven tested models showed evidence against final-state sufficiency in the four-node complete-graph study. Across eight combinations of model, question type and modality for the two core models, Qwen3-VL-8B and Gemma-4-12B, four achieved perfect accuracy in both orders; in three of those four the margin still depended on order. [2] Perfect accuracy therefore does not demonstrate an identical reasoning state. The result is limited to these graph experiments, not a conclusion about all workplaces or real-world confidence calibration.

## A miniature fictional inventory exercise

This editorial example is not a reproduction of the paper. Start with A=2, B=3, C=4 units and apply two independent changes: add one to A, add two to B. Either order yields A=3, B=5, C=4. Fix the question about A and its candidates, 3 and 2. Use unchanged C, with candidates 4 and 3, as a control question.

| Invented result | History 1 | History 2 |
|---|---:|---:|
| Assumed probability of correct 3 | 0.90 | 0.60 |
| Assumed probability of wrong 2 | 0.10 | 0.40 |
| Correct-answer margin ln(pcorrect/pwrong) | 2.20 | 0.41 |
| Control margin (0.8 versus 0.2) | 1.39 | 1.39 |

Both histories answer 3, but the control-adjusted margin difference is approximately (2.197−0.405)−(1.386−1.386)=1.79. These are natural logarithms. The probabilities were invented to explain the calculation, not produced by a model; the editorial desk checked update-order equivalence and arithmetic in independent code. Without access to log-likelihoods, separate measures such as response frequencies can assess order sensitivity, but should not be called the paper's margin.



## A small practical validation rule

- Swap only commuting updates and independently verify each final state with code or reference data.
- Hold wording, final question, candidates and model settings fixed; include an unchanged property as a control.
- Record accuracy and margins separately where available. Real evaluation needs many repeated instances and statistical uncertainty; one pair is not a model verdict.

If operations like applying a discount and rounding change the result depending on order, or if the question asks about history itself, an order-invariant answer is inappropriate. The test only applies when swapping the order leaves the semantic final state and question unchanged. Nor does it read a model's internal state or authorize real-world execution.
