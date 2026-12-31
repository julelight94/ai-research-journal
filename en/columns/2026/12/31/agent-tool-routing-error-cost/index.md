---
layout: localized-post
lang: en
translation_of: /columns/2026/12/31/agent-tool-routing-error-cost/
title: "When AI agents have many tools, search first: routing and failure costs"
description: "A production routing study of 1,289 agents motivates staged selection and a practical break-even calculation."
date: 2026-12-31 11:42:00 +0900
permalink: /en/columns/2026/12/31/agent-tool-routing-error-cost/
category: "Research analysis"
section: ai
image: "/assets/images/agent-tool-routing-error-cost-en.svg"
image_alt: "Illustrative flow from a request to retrieval, reranking, LLM selection, and a separate permission check."
image_caption: "Editorial diagram: the paper's three selection stages followed by a proposed operational permission check."
sources:
  - title: "Zhang, Nguyen, Bhargava — How Many Agents Can an LLM Route Over?"
    url: "https://arxiv.org/abs/2612.45484"
    note: "Yue Zhang, Nhan Nguyen, Radhika Bhargava. Submitted December 28, 2026 UTC and listed December 30; preprint by AWS-affiliated authors."
  - title: "Zhang et al. — Full text, Table 5 and §4"
    url: "https://arxiv.org/html/2612.45484v1"
    note: "Table 5 and Section 4 latency/cost discussion. Routing measures, not end-to-end task success or total product prices."
  - title: "arXiv — cs.AI new submissions"
    url: "https://arxiv.org/list/cs.AI/new"
    note: "December 30 announcement listing for the paper."
---
Does connecting more tools always make an AI more capable? The number of tools matters less than choosing the right ones for the user's request. A preprint by AWS-affiliated Yue Zhang and colleagues, listed on arXiv on December 30, examines this problem using 1,289 internal AWS Support sub-agents and 9,759 in the public AgentSearchBench. Submitted December 28, it is earlier research discussed separately today (December 31), not a claim of newly released research today. [1–3]

## Why narrow candidates in three stages?

First retrieve tools whose descriptions are semantically relevant to the request. Next reassess and reorder the candidates more closely. Finally, the LLM selects the necessary candidates. The paper applies this without additional model fine-tuning. [1]

In Table 5, with 20 final candidates for the LLM, direct retrieval achieved 73.2% recall. Retrieving 150 first and reranking to 20 achieved 78.2%, a 5.0 percentage-point difference. Recall here measures relevant agent selection, not overall task completion. The authors report mean latency of 6.7 seconds for the proposed three-stage method and describe a particular cost comparison in which the Haiku 4.5-based approach achieved Opus 4.8-level routing performance at approximately 10% of its model cost. These results do not guarantee the same cost or speed across all tools, models or tasks. [1,2]

## Lower selection cost does not mean lower failure cost

This is an **illustrative, checkable calculation**, not a measured paper result. Assume 1,000 requests with one correct tool each. Full-candidate method A costs $0.04 per request and makes 50 errors; search-based B costs $0.01 and makes 100 errors. Let the cost of checking and rerouting one error be r dollars.

| Method | Selection cost | Error cost (r=$0.50) | Total |
|---|---|---|---|
| A | $40 | $25 | $65 |
| B | $10 | $50 | $60 |

Break-even is (40−10)÷(100−50) = **$0.60 per error**. At $0.80 per error, A totals $80 and B $90, so B costs more. This arithmetic is not a real service tariff or an estimate of study performance. It illustrates the need to include rework after incorrect routing. Tool execution and customer harm are excluded. Mandatory safety conditions cannot be offset by savings.

## Apply it to work

Start with 20 synthetic requests and their correct tools. Include similarly named tools, authorization-required tools and requests for which no matching tool exists. Separately check whether the correct candidate remained after retrieval, whether final selection was correct, and whether permissions and inputs were verified before execution.

For example, a request for last month's inventory report may need reading, calculation and drafting tools, not tools that modify stock. Selecting an actual modification tool is a failure that lower cost cannot compensate for. If selection is uncertain, search descriptions again or safely abstain.

**Q. Should we always keep 20 candidates?** A. No. The candidate sizes and recalls depend on the study's data and settings. Compare different candidate counts and models using the size and similarity of your catalog and the cost of real errors. This Q&A is editorial explanation, not a conversation with the researchers.

In a system that separates selection from permission, the key is not how many tools are connected, but retaining necessary tools while preventing unnecessary execution.
