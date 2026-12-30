---
layout: localized-post
lang: en
translation_of: /columns/2026/12/30/office-ai-weekly-excel-report/
permalink: /en/columns/2026/12/30/office-ai-weekly-excel-report/
title: "Office AI automation: stop copying and pasting your weekly Excel reports"
description: "Combine CSV files in a folder with Power Query, verify the totals, and let AI draft a weekly report using approved figures."
date: 2026-12-30 23:37:00 +0900
category: "Office automation"
section: life
sources:
  - title: "Microsoft Support — Import data from a folder with multiple files (Power Query)"
    url: "https://support.microsoft.com/ko-kr/excel/import-data-from-a-folder-with-multiple-files-power-query"
    note: "Official documentation for combining files with matching schemas; checked December 30, 2026 (Korean page)."
  - title: "Microsoft Support — Refresh an external data connection in Excel"
    url: "https://support.microsoft.com/ko-kr/excel/refresh-an-external-data-connection-in-excel"
    note: "Official guidance on refreshing a query when source data changes (Korean page)."
  - title: "OpenAI Help Center — Data analysis with ChatGPT"
    url: "https://help.openai.com/ko-kr/articles/8437071-data-analysis-with-chatgpt"
    note: "File analysis and table capabilities depend on account and environment; checked December 30, 2026 (Korean page)."
---
If you open several files every Monday, copy rows, calculate totals and then compose a report, separate two automation jobs.

**Let Excel handle repetitive transfers and arithmetic. Use AI to turn checked figures into readable sentences.** Delegating everything at once makes omissions and mistakes harder to diagnose.

The sample uses synthetic weekly orders, not company records. Excel capabilities and menu labels differ by version and operating system. The steps below describe an ordinary Windows Excel workflow where Power Query is available.

## 1. Standardize the files

Create a practice folder and save these examples as CSV files in a text editor. The synthetic data contains only dates, team names, orders and amounts.

**week1.csv**

```csv
date,team,orders,amount_krw
2026-12-21,A,12,240000
2026-12-22,B,8,160000
```

**week2.csv**

```csv
date,team,orders,amount_krw
2026-12-28,A,15,300000
2026-12-29,B,10,190000
```

The columns match so the same processing rule can be reused every week. Microsoft explains how Power Query combines files with the same structure from a folder. [1]

Keep only relevant data files in the source folder, and save the output workbook outside it. Mixing other files or past reports can cause unexpected or duplicate imports. Consistent file names help trace each week.

## 2. Connect to the folder instead of copying

1. In a new workbook find **Data → Get Data → From File → From Folder**.
2. Choose the practice folder and check that it contains only the intended files.
3. Use the combine/transform option. In the preview confirm headers, date types, and numeric order and amount columns.
4. Close and load the query into a worksheet. Retain file names or dates that identify the data's week.
5. Next week, add another CSV with the same structure and refresh the query. [1][2]

This is a practice workflow based on official documentation, not screenshots from a tested Excel installation. Consult the documentation for your version if menus differ.

## 3. Check the expected numbers before involving AI

Two files containing two rows each should produce four rows. Sum the orders and KRW amounts and compare:

| Period | Orders | Amount (KRW) |
|---|---:|---:|
| Synthetic week one | 20 | 400,000 |
| Synthetic week two | 25 | 490,000 |
| Total | 45 | 890,000 |

The second week has five more orders and KRW 90,000 more revenue. The changes are 25% and 22.5% respectively. These are calculations on synthetic data, not real business results.

Check:

- Row count: four in this example.
- Column names: every required column exists.
- Numeric fields: values stored as text are not silently omitted.
- Duplicates: do not import one file twice under different names. Define actual duplicate criteria first rather than blindly deleting unverified rows.

## 4. Ask AI to summarize verified values, not invent them

ChatGPT's official help describes spreadsheet analysis and table/chart functions. [3] But company source records need not leave the organization. Check internal rules, contractual obligations and access permissions; use only approved information.

For practice, give an AI this synthetic aggregate, not an actual file:

> These are synthetic educational figures. Week one: 20 orders, KRW 400,000. Week two: 25 orders, KRW 490,000. Confirm the combined totals and changes, then summarize them in three sentences for a weekly report. Do not invent causes of growth; flag any needed evidence as a separate question.

A reviewable draft might say:

- The synthetic two-week total is 45 orders and KRW 890,000.
- Week two increased by five orders and KRW 90,000 over week one.
- The supplied data does not establish a cause.

Verify every number in the AI draft and revise it as needed. The authorized person decides separately whether to send a real email or external report.

## 5. Test again next week

When another file is added and the query refreshed, verify that the row count and totals increase as expected. If the schema changes or a file is missing, investigate before treating the automation as successful.

You do not need to rebuild a large internal system. Repeat the same test folder workflow two or three times and record whether manual work actually decreases. If sensitive data or policy prohibits external AI use, organize the numbers locally and write the report yourself.

*Independent editorial training example. This is not actual company data, performance, work results or a measured time saving.*
