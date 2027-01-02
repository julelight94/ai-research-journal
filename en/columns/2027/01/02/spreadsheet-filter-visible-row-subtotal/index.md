---
date: 2027-01-02 15:35:00 +0900
title: "Excel totals after filtering: SUM versus SUBTOTAL 9 and 109"
description: "Use a four-row example to distinguish full, filtered and visible-row totals before reporting numbers."
permalink: "/en/columns/2027/01/02/spreadsheet-filter-visible-row-subtotal/"
category: "Office tools"
section: "life"
life_topic: "가전·IT"
tags: ["Excel","Google Sheets","SUBTOTAL"]
image: "/assets/images/spreadsheet-filter-visible-row-subtotal-en.svg"
image_alt: "Example totals: all 300, filtered 150, visible 120."
image_caption: "Original editorial graphic · three totals in an invented table"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/spreadsheet-filter-visible-row-subtotal/"
sources:
  - title: "Microsoft Support — SUBTOTAL function"
    url: "https://support.microsoft.com/en-us/excel/functions/subtotal-function"
    note: "Official function documentation; codes and hidden/filter behavior; checked 2027-01-02"
  - title: "Google Docs Editors Help — SUBTOTAL function"
    url: "https://support.google.com/docs/answer/3093649?hl=en"
    note: "Official function documentation; autofilter and nested subtotals; checked 2027-01-02"
---

## The formula may be answering a different question

If filtering a sales sheet to team A leaves the total unchanged, check whether the formula describes all records or the current display. The official Excel and Google Sheets documentation explains that both SUBTOTAL sum codes 9 and 109 omit rows excluded by an automatic filter; they differ in their treatment of manually hidden rows. Code 9 includes those rows, whereas 109 excludes them. [1][2]

## Try four rows

In a blank practice sheet label A1 Team and B1 Amount. Enter the fictional points below; these are not company data.

| Row | Team | Amount |
|---|---|---:|
| 2 | A | 120 |
| 3 | B | 80 |
| 4 | A | 30 |
| 5 | B | 70 |

Place the three formulas in separate cells in column D, outside the table. Restrict the filter range to A1:B5.

```
=SUM(B2:B5)
=SUBTOTAL(9,B2:B5)
=SUBTOTAL(109,B2:B5)
```

| State | SUM | SUBTOTAL 9 | SUBTOTAL 109 |
|---|---:|---:|---:|
| Nothing hidden | 300 | 300 | 300 |
| Filter to A | 300 | 150 | 150 |
| Filter to A + manually hide row 4 | 300 | 150 | 120 |
| No filter + only row 4 hidden | 300 | 300 | 270 |

Hiding row 4 does not delete it. Change and restore each state, comparing totals with the table. For the final state, clear the filter and manually hide row 4 again if needed. These are expected results derived from the documented rules and independently checked with a calculation model, not measured Excel or Sheets executions. Some locale settings require semicolons as formula separators.



## Which number belongs in the report?

For a whole-budget total independent of the display, use SUM. For the filtered selection including manually hidden rows, use 9. For visible detail rows, use 109. If the report always means team A, encode the criterion in a formula or a separate validation instead of relying on a display filter. 109 is not an access control: hiding a row does not protect its contents. Check access and sensitive source data before sharing externally.

## Three-minute audit

- Record the subtotal scope with filters cleared and a specific team selected.
- Manually hide one detail row to check 9 against 109, then restore the original state.
- Beware of double-counting if the range already contains subtotal rows. SUBTOTAL skips nested SUBTOTAL calls, but does not automatically detect every arbitrary total cell.

The method assumes vertical row records. In Excel, hiding a column does not remove that value from a horizontal range summarized with 109. [1] Label the summary as all, filtered or visible rows; the label matters as much as the formula.
