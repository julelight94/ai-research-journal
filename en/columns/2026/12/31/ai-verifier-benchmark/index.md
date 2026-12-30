---
layout: localized-post
lang: en
translation_of: /columns/2026/12/31/ai-verifier-benchmark/
permalink: /en/columns/2026/12/31/ai-verifier-benchmark/
title: "Can you trust AI-generated tests? What VerifierBench reveals about verifiers"
description: "Executable checkers can be wrong too. Read VerifierBench and AgentLens, then compare false acceptance and rejection using a reproducible synthetic order ledger."
date: 2026-12-31 00:35:00 +0900
category: "Research commentary"
section: ai
image: "/assets/images/ai-verifier-benchmark-en.svg"
image_alt: "Four synthetic order outputs compared across fixed-order, total-only and data-contract validation. Only the data-contract verifier decides correctly in all four cases."
image_caption: "Original synthetic example by the editors; illustrates the executed code below, not the paper's experiment."
sources:
  - title: "Jianing Yin et al. — VerifierBench: Benchmarking the Generation of Executable Verifiers for LLM Agents"
    url: "https://arxiv.org/abs/2610.28679v2"
    note: "arXiv preprint, first posted October 19, 2026, v2 October 30. Peer-review status not verified; checked December 31, 2026."
  - title: "Priyam Sahoo et al. — AgentLens: Revealing The Lucky Pass Problem in SWE-Agent Evaluation"
    url: "https://arxiv.org/abs/2605.12925v5"
    note: "arXiv preprint, first posted May 13, 2026, v5 November 17. Peer-review status not verified; checked December 31, 2026."
---
Handing work to an AI agent and then asking another AI to write checking code is not enough to establish reliability. **Test whether the checker accepts wrong answers and whether it improperly rejects legitimate alternatives.** In tasks where order, format, or implementation is flexible, first define what counts as equivalent.

Our earlier [guide to regression testing AI agents]({{ '/columns/2026/12/30/ai-agent-regression-test-kit/' | relative_url }}) (Korean) examined the agent itself. This time we test the program that judges its outputs.

## 1. What did VerifierBench evaluate?

VerifierBench by Yin, Chen, Wang, Sun, Jin, Song and Zhang (arXiv:2610.28679v2) evaluates agents' ability to write executable verifiers based on requirements and their environment. The researchers used 222 tasks selected from six existing agent benchmarks and 4,993 private tests covering valid variations and incorrect solutions. In their common execution environment, normalized balanced accuracy across 19 models ranged from 10.6 to 62.1. These are the paper's evaluation metrics, not general workplace accuracy rates.

A noteworthy conclusion is that rejecting bad results and accepting valid alternatives are distinct capabilities. In examples the researchers investigated, verifiers rejected legitimate answers because they assumed particular formats, tools or implementation methods. If the AI writing a verifier also generates test data based on the same assumptions, it can miss its own errors.

## 2. A tangible example: three order-ledger verifiers

This is synthetic order data created by our editors, with no customer information. All currency amounts are South Korean won (KRW).

| Order ID | Quantity | Unit price (KRW) | Expected amount (KRW) |
|---|---:|---:|---:|
| A | 2 | 12,000 | 24,000 |
| B | 3 | 8,000 | 24,000 |
| C | 1 | 9,000 | 9,000 |
| Total | | | 57,000 |

The contract requires each of the three order IDs and amounts to be correct, as well as the total. Row order is unrestricted. Compare three validators:

- **Fixed order:** pass only a literal match against the expected list.
- **Total only:** pass if amounts sum to KRW 57,000.
- **Data contract:** each ID must occur exactly once, individual amounts must match, and the total must be correct.

| Submission | Correct decision | Fixed order | Total only | Data contract |
|---|---|---|---|---|
| Order A, B, C | Pass | Pass | Pass | Pass |
| Order C, A, B | Pass | Fail | Pass | Pass |
| A, A, C (B omitted) | Fail | Fail | Pass | Fail |
| A 23,000; B 25,000; C 9,000 KRW | Fail | Fail | Pass | Fail |

The first accepts only one of the two valid answers. The second also accepts both invalid answers. The third makes the correct decision on all four examples. These are outputs from JavaScript run on synthetic cases, not AI model performance scores.

## 3. A small reproducible test

Run this in a browser developer console or Node.js. The output array corresponds to the table's row order.

```javascript
const expected = new Map([["A",24000],["B",24000],["C",9000]]);
const samples = [
  [["A",24000],["B",24000],["C",9000]],
  [["C",9000],["A",24000],["B",24000]],
  [["A",24000],["A",24000],["C",9000]],
  [["A",23000],["B",25000],["C",9000]]
];
const sum = rows => rows.reduce((s, [,v]) => s + v, 0);
const contract = rows =>
  rows.length === expected.size &&
  new Set(rows.map(([id]) => id)).size === expected.size &&
  rows.every(([id, value]) => expected.get(id) === value) &&
  sum(rows) === 57000;
console.log(samples.map(contract)); // [true, true, false, false]
```

This is a controlled batch example, not a production-grade general verifier. In practice, specify the data format, missing fields, numeric types, rounding, permissions and input-file versions first. In particular, if the original data changes, separately test whether the expected results are regenerated correctly.

## 4. Validating the result and auditing the process are different

AgentLens by Sahoo and colleagues (arXiv:2605.12925v5) examined how passing final tests can conceal the quality of code-agent behavior. It used OpenHands runs across eight model backends. Among passing traces in the 1,815 runs evaluated, 10.7% exhibited behavior the researchers categorized as a Lucky Pass. This finding is specific to the selected tasks and the study's definitions.

Even a good verifier does not tell us whether the original was damaged or prohibited access occurred. Conversely, an efficient process does not justify a wrong result that happens to emerge.

## 5. Four steps for a real team

| Step | Design question | Evidence |
|---|---|---|
| Define the contract | What must match and what may vary? | Requirements and data contract |
| Valid alternatives | Do other orders, permitted formats and implementations pass? | At least two valid solutions |
| Counterexamples | Are incomplete or plausible-looking wrong outputs caught? | Duplicates, omissions, wrong amounts |
| Process audit | Were permissions and change scope respected? | Run logs, change history, human review |

Start with numeric tasks with clear correct answers. When extending into subjective research or planning, retain a sample for direct human review. A successful checking program does not guarantee the safety or accuracy of the entire task.

**Editorial Q&A (constructed):** "If AI also writes the verifier, what should a human do?" Define the checking contract and provide independent valid alternatives and counterexamples. This is our commentary on publicly available research, not an interview with its authors.
