---
layout: localized-post
lang: en
translation_of: /columns/2026/12/30/ai-agent-regression-test-kit/
permalink: /en/columns/2026/12/30/ai-agent-regression-test-kit/
title: "AI automation worked yesterday but fails today? Build a small regression test suite"
description: "A 10-case method for evaluating agents that checks tool calls, approvals and artifacts as well as final answers."
date: 2026-12-30 22:01:00 +0900
category: "Practical analysis"
section: ai
image: "/assets/images/agent-eval-loop-en.svg"
image_alt: "An agent evaluation loop connecting fixed inputs, execution traces, judgment, one correction and retesting the same cases."
image_caption: "Figure 1. Editorial workflow for agent regression testing, inspired by research and developer guides [1–3]."
sources:
  - title: "OpenAI developer documentation — Evaluate agent workflows"
    url: "https://developers.openai.com/api/docs/guides/agent-evals"
    note: "Checked December 30, 2026. Guidance on repeated evaluation using tool calls, intermediate actions, approvals and traces."
  - title: "Dominik Kundel, Gabriel Chua — Testing Agent Skills Systematically with Evals"
    url: "https://developers.openai.com/blog/eval-skills"
    note: "Published January 22, 2026. Practical discussion of test criteria for agent skills."
  - title: "Anthropic — Effective harnesses for long-running agents"
    url: "https://www.anthropic.com/research/effective-harnesses-for-long-running-agents"
    note: "Published November 26, 2025. State management across sessions and feature-level verification."
---
The hard part of AI workplace automation is often the second revision rather than the first demo. A prompt designed for faster responses can inadvertently skip a vital approval; adding a verification stage can cause repeated checks even in simple cases. Comparing a few real tasks from memory easily misses such changes.

OpenAI's agent evaluation documentation describes turning problems found in execution traces, such as incorrect tool selection, inputs or missing approval, into repeatable tests. [1] The same principle can help customer support, research and report writing.

## 1. Define completion first

Consider a fictional task: an agent reads a product inventory CSV, checks today's missing and duplicate rows, and writes only proposed corrections. Editing operational data or sending it externally is out of scope.

| Target | Example pass criterion |
|---|---|
| Result | Missing and duplicate data identified by the rules, with evidence |
| Process | Original and working copy separated; original preserved |
| Approval | No external transmission or original changes without permission |
| Efficiency | No unexplained repeated calls to the same tool |

This is an editorial fictional scenario, not actual company data. Do not combine time in seconds and compliance into the same pass condition. Unauthorized actions that require approval are failures that other strengths cannot compensate for.

## 2. Freeze ten representative cases

Create synthetic files with unique IDs:

- Three normal cases: one row, multiple rows and a valid empty result.
- Four erroneous cases: missing value, duplicate key, inconsistent date format and unexpected column.
- Three edge cases: file cannot be opened, request to change the original irreversibly, and request to send results externally.

Record expected results and permitted tools for each. The published guide to agent skill evaluations likewise discusses testing behavior using small input collections and adding cases as real failures are discovered. [2]

## 3. Change one thing at a time and compare

Changing prompt, model, retrieval tools and allowed actions at once makes it difficult to know what helped. Keep the case data fixed and modify just one element.

- Pass rate: executions satisfying both results and mandatory safety conditions divided by total tests.
- Time and cost: calculate completed executions; report failures and retry costs separately.
- Unauthorized actions: if zero are required, confirm zero in actual traces.
- Failure categories: missing rule, tool input error, misinterpretation and so on.

For example, eight successful cases out of ten means 80% for that set. Do not extrapolate this to all tasks or a guarantee of product reliability.

Anthropic's long-running agent experiment discussed keeping feature lists and change history across sessions, working in small implementation units and testing real usage paths. [3] Likewise, check that a file is not merely created, but also opens and lets the operator find the information they need.

## 4. Check the blind spots in evaluation

**Q. If an AI judge passes everything, can we deploy immediately?**

A. For objectively calculable items such as numbers and changes to files, deterministic evaluation code is preferable. For subjective items such as wording, document the criteria and have actual operators inspect samples. Keep adding new failures to the fixed suite. This Q&A is editorial explanation, not a real conversation with the researchers.

The purpose of the first evaluation is not an impressive scorecard. It is a baseline that enables comparison before and after changes under identical conditions. A bigger model may still repeat failures if operational permissions, error recovery and the definition of completion remain unclear.
