---
title: "Why remembering numbers alone is not enough when AI undoes spreadsheet edits"
description: "Selective undo: formulas and fixed values may display the same result but diverge after an earlier change is withdrawn."
permalink: "/en/columns/2027/01/01/ai-spreadsheet-selective-undo-audit/"
category: "Research analysis"
section: "ai"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/ai-spreadsheet-selective-undo-audit/"
image: "/assets/images/ai-spreadsheet-selective-undo-audit-en.svg"
image_alt: "Hypothetical edit and undo: A1=15, B1=30. Undo earlier A1 edit: A1=10; Keep formula B1=20; Keep literal B1=30. Later literal B1=40 makes them converge."
image_caption: "Original fictional illustration, not an Excel test or paper replication."
date: 2027-01-01 06:35:00 +0900
sources:
  - title: "Tianyi Huang et al. — What Must an Agent Remember to Undo Its Work?"
    url: "https://arxiv.org/abs/2612.48887"
    note: "v1, 2026-12-30, AAAI 2027 workshop acceptance."
  - title: "Tianyi Huang et al. — Full text, arXiv:2612.48887v1"
    url: "https://arxiv.org/html/2612.48887v1"
    note: "Full text, Table 1, candidates, replay and limits."
---

After asking an AI to edit a spreadsheet several times, a user may want to retract just one change. Restoring an old file also removes later work. Restoring only a previous cell can conflict with the intent of subsequent edits. What evidence should we retain to undo selectively?

## 1. Identical numbers can reflect different intentions

An imaginary sheet begins with A1=10 and B1=20 (a literal). The first edit sets A1=15; a second changes B1's displayed value to 30. If the record contains only displayed values, two explanations fit.

- If the second edit sets B1 to the formula `=A1*2`, restoring A1 to 10 gives B1=20.
- If it enters literal 30 in B1, restoring A1 leaves B1=30.

Both initially display 30, but the undo outcomes differ. Preserving the actual spreadsheet's formulas and value types could distinguish this case. This is a fictional example of intent, not a test of Excel's undo feature.

## 2. The paper examines agreement on the final result

Tianyi Huang and colleagues' December 30, 2026 preprint proposes keeping edit requests, before/after states, operations consistent with observed changes and additional examples, then replaying possible interpretations of surviving edits after withdrawal. It returns a repair when candidates produce the same defined final workbook. The record lists acceptance at the AAAI 2027 Neuro-Symbolic AI in Large Foundation Models workshop, not evidence of full main-conference review.

In Table 1, confirmed original writes were supplied to isolate recovery from forward execution. The 32 held-out LLM-generated histories (16 workflow families) comprised 26 uniquely defined targets, two with differing outcomes and four with undefined required operations. With identical candidates and simulated user replies, requiring one operation per edit gave five exact repairs; requiring agreement on the final workbook gave 19. Remaining cases were deferred. These are results on a small generated-history test, not a workplace success rate. Missing plausible operations can create false agreement.

## 3. A tiny reproducible model

If a later edit explicitly overwrites B1 with literal 40 and survives withdrawal, the two interpretations converge. This original editorial Python model distinguishes formula and literal types as well as values; it is not the paper's code or Excel implementation. Four assertions were run in Python 3.

```python
def replay(a, mode, overwrite=False):
    b = ("formula", "=A1*2", a * 2) if mode == "formula" else ("literal", 30)
    if overwrite:
        b = ("literal", 40)
    return (a, b)

assert replay(15, "formula")[1][-1] == replay(15, "literal")[1][-1] == 30
assert replay(10, "formula")[1][-1] == 20
assert replay(10, "literal")[1][-1] == 30
assert replay(10, "formula", True) == replay(10, "literal", True)
print("4 checks passed")
```

A later edit may erase an intermediate difference. But an undefined required edit must not be treated as successful merely because a later assignment overwrites its result. The paper's enumeration preserves possible outcomes and defers above 2,048 states. Real systems also need to preserve or check external inputs and calculation environments.

## 4. A short undo checklist for collaboration tools

- Record: original request, edit ID and order, target cells/ranges, actual before/after values and formulas, references, file version, external inputs and time.
- Replay: on a copy, remove the selected edit and rerun surviving permitted changes; identify plausible interpretations and failure paths.
- Verify: compare not just displayed values but formulas, references, types and row order as relevant. If results differ or coverage is doubtful, ask a concrete question.
- Apply: agreement is not authorization. Check permissions, external effects and approvals separately. Minimize sensitive journal data and limit access.

The aim is not to store every possible datum but to retain evidence that distinguishes future undo outcomes. The original sources below were checked January 1, 2027.
