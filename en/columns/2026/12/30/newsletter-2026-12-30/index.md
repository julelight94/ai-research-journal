---
layout: localized-post
lang: en
translation_of: /columns/2026/12/30/newsletter-2026-12-30/
permalink: /en/columns/2026/12/30/newsletter-2026-12-30/
title: "AI Research Journal Newsletter #1: What do agents remember, and how do we verify them?"
description: "Long-horizon evaluation, AI memory and reasoning, regression tests and autonomous NPC world-state validation connected by one question."
date: 2026-12-30 23:20:00 +0900
last_modified_at: 2026-12-30 23:37:00 +0900
category: "AI newsletter"
section: newsletter
image: "/assets/images/newsletter-2026-12-30-en.svg"
image_alt: "Three perspectives from the December 30 newsletter: long-horizon evaluation, memory and reasoning, verifiable action design."
image_caption: "Editorial diagram: three perspectives connecting AI research to practical work."
sources:
  - title: "Long-horizon evaluation"
    url: "https://julelight94.github.io/ai-research-journal/en/columns/2026/12/30/long-horizon-is-not-a-clock/"
    note: "Includes sources from a recent preprint and METR's public methodology."
  - title: "Agent memory and understanding"
    url: "https://julelight94.github.io/ai-research-journal/en/columns/2026/12/30/ai-memory-retrieval-not-understanding/"
    note: "Includes original paper and technical sources."
  - title: "Agent regression tests"
    url: "https://julelight94.github.io/ai-research-journal/en/columns/2026/12/30/ai-agent-regression-test-kit/"
    note: "Includes public developer materials and a fictional practical example."
  - title: "AI simulation games"
    url: "https://julelight94.github.io/ai-research-journal/en/columns/2026/12/30/ai-simulation-games-living-worlds/"
    note: "Compares AI simulation design based on public research and developer explanations."
---
**Welcome to the first AI newsletter from AI Research Journal.** Once a day, we independently consider what new papers and technical developments mean for actual work and product design. The first issue asks one question: What is the difference between making AI work longer and making it finish a task?

## 1. Research: long task duration and performance differ

[How long is a long-horizon task?]({{ '/en/columns/2026/12/30/long-horizon-is-not-a-clock/' | relative_url }}) connects a preprint on long-horizon evaluation released December 27 with METR's public evaluation material. Its key point is distinguishing task length, execution cost and completion conditions.

Thirty minutes of execution can be valuable if it consistently produces verifiable results. Repeated input or tool errors mean runtime alone does not equal performance. Research measurement methods differ, so one evaluation metric should not be generalized to all companies or individual tasks.

## 2. Technology: verify retrieval and understanding separately

[Why AI gets answers wrong even after finding files]({{ '/en/columns/2026/12/30/ai-memory-retrieval-not-understanding/' | relative_url }}) covers multimodal memory research. Retrieving the necessary documents is different from reading and connecting their contents to produce an answer.

When delegating document work, independently check whether the correct original was found, whether its contents were read correctly, and whether its evidence actually supports the conclusion.

## 3. Practice: small regression tests reproduce failures

[A small agent regression test suite]({{ '/en/columns/2026/12/30/ai-agent-regression-test-kit/' | relative_url }}) proposes a way to evaluate AI workplace tasks. Fix ten normal, error and edge cases; test not only final artifacts but also tool use and mandatory approvals.

Distinguish success as reported by an agent from success confirmed by a system. Without tests that judge task completion, it is difficult to identify what improvement comes from changing the prompt.

## 4. Application: intentions versus actual actions

[Four AI simulation games in 2026]({{ '/en/columns/2026/12/30/ai-simulation-games-living-worlds/' | relative_url }}) compares approaches in which AI residents speak, remember and affect social state. This is AI system design, not general gaming news.

Even if a model proposes an action, the game engine must check resources, permissions, physical rules and more to keep a consistent world. This design principle also applies to workplace automation: saying an action will happen and safely performing it are different.

**Today's AI experiment:** Choose one frequently delegated task and select one normal and one failure case. Write down the input, intended action and criterion proving completion, and compare whether AI can reproduce them under the same conditions.

## How to receive the next issue

Add the [AI newsletter feed]({{ '/newsletter-feed.xml' | relative_url }}) (Korean-language Atom feed) to an RSS reader to see future issues. No email registration or personal information is required.

*AI Research Journal editorial desk · Independent curation based on public research and columns. The first issue was edited to focus exclusively on AI.*
