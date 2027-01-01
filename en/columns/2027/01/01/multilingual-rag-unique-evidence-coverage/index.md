---
title: "Do four translated search results count as four independent sources?"
description: "Separate document hit rate from unique evidence coverage using new multilingual retrieval research."
permalink: "/en/columns/2027/01/01/multilingual-rag-unique-evidence-coverage/"
category: "Research analysis"
section: "ai"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/multilingual-rag-unique-evidence-coverage/"
image: "/assets/images/multilingual-rag-unique-evidence-coverage-en.svg"
image_alt: "Duplicate translations: A,A,A,A; Hit rate 100%; Evidence coverage 33.3%. Diverse evidence: A,B,C,X; Hit rate 75%; Evidence coverage 100%. Fictional example · not research data"
image_caption: "Fictional example · not research data"
date: 2027-01-01 16:35:00 +0900
sources:
  - title: "Ahsanul Karim Raiyan et al. — When Does Merging by Language Help? Translated Copies in Multilingual Retrieval Evaluation"
    url: "https://arxiv.org/abs/2612.51008"
    note: "Preprint v1, 2026-12-31."
  - title: "Ahsanul Karim Raiyan et al. — Full text, arXiv:2612.51008v1"
    url: "https://arxiv.org/html/2612.51008v1"
    note: "Table 1, sections 3–6 and copy-removal evaluation."
---

In multilingual retrieval-augmented generation (RAG), all four top results may be relevant while providing just one distinct piece of evidence. Translations increase language accessibility; reading the same content repeatedly is not checking independent facts. A new paper motivates two separate retrieval metrics.

## What the study found about evaluation conditions

A preprint by Ahsanul Karim Raiyan and five coauthors was submitted on December 31, 2026 at 17:55 UTC and appeared in the January 1 arXiv listing. It compares seven encoders on seven candidate pools. Ranking within each language and then merging by rank improved nDCG@20 over cosine similarity on Belebele (10 languages) and XQuAD-R (11), where every language has translated answers. The metric accounts for relevance and order in the top 20 results. The merge also significantly beat the best correction selected on development data in nine of fourteen comparisons. [1][2]

When only one relevant copy remained in each of the two translated pools, it lost to that best correction in all fourteen cases. Yet it fell below cosine in only two, contrary to the stronger prediction made by the authors. It also underperformed corrections on two parliamentary speech pools. Copies matter, but this does not show equal language allocation always fails. The study evaluates retrieval rankings, not answer truth or web search exposure.

## A separate toy test: count evidence, not documents alone

Imagine a product-support question requires A (eligibility), B (usage limit) and C (exception). Assign all translations of A the same content ID. Suppose two retrievers return four results.

| Result IDs | Relevant document rate | Unique required-evidence coverage |
|---|---:|---:|
| A, A, A, A | 4/4 = 100% | 1/3 = 33.3% |
| A, B, C, X | 3/4 = 75% | 3/3 = 100% |

X is irrelevant. Divide the number of relevant results by four for the first metric; divide the number of distinct required IDs retrieved by all three required IDs for the second. The second retriever has a lower hit rate but retrieves every necessary piece of evidence. This is an independent hypothetical editorial example, not a reproduction or measurement of actual RAG, and not nDCG.



## A practical team audit

1. Prepare 20 human-reviewed questions with required evidence IDs and languages. Use test material without real personal data.
2. Evaluate fully translated and partially translated collections separately, using the same questions and retrieval depth. Assign the same ID to equivalent translations, but do not automatically merge distinct regional rules or revised editions.
3. Report document hit rate, unique evidence coverage, language accessibility and actual citation accuracy separately. Check whether maximizing unique evidence pushes results into languages users cannot read.

The point is not to remove translations. Present the appropriate language edition to the user while distinguishing underlying evidence in the evaluation. Treat the preprint as provisional, not final peer-reviewed proof; test on the actual service before adopting conclusions.
