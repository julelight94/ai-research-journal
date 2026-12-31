---
layout: localized-post
lang: en
translation_of: /columns/2026/12/31/excel-csv-identifiers-validation/
title: "Why Excel changes 00123 to 123: preserving CSV identifiers and three validation checks"
description: "Prevent automatic conversion from losing leading zeros and long identifiers, choose import types, and validate the data."
date: 2026-12-31 16:35:00 +0900
permalink: /en/columns/2026/12/31/excel-csv-identifiers-validation/
category: "Workplace data management"
section: life
image: "/assets/images/excel-csv-identifiers-validation-en.svg"
image_alt: "Fictional identifiers 00123 and 123 become the same number but remain distinct as text."
image_caption: "Original illustration with fictional data; not an Excel screenshot."
sources:
  - title: "Microsoft Excel — Keeping leading zeros and large numbers"
    url: "https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers"
    note: "Official guidance, checked 31 Dec 2026."
  - title: "Microsoft Learn — Power Query Text/CSV connector"
    url: "https://learn.microsoft.com/en-us/power-query/connectors/text-csv"
    note: "Official guidance, checked 31 Dec 2026."
  - title: "Microsoft Learn — Data types in Power Query"
    url: "https://learn.microsoft.com/en-us/power-query/data-types"
    note: "Official guidance, checked 31 Dec 2026."
---
Opening a CSV directly in Excel can remove the leading zeros of a product code. A correct sales total does not prevent lookup errors when two distinct codes merge. Unlike quantities and amounts, identifiers such as product codes are **text strings**, not values to calculate with.

## 1. A small example of changed values

These three lines are fictional CSV data, not actual products or transactions.

```csv
item_id,units
00123,20
123,30
```

| Check | Preserved as text | Converted to numbers |
|---|---:|---:|
| Rows | 2 | 2 |
| Total units | 50 | 50 |
| Distinct identifiers | 2 | 1 |

Under the example's assumption that 00123 and 123 are different codes, numeric conversion creates a collision. Microsoft explains that Excel's automatic conversions may remove leading zeros or lose precision beyond 15 digits.[1] For example, converting the fictional 16-digit identifier 1234567890123456 to a number may lose its final digit. Displaying extra zeros in a cell format differs from preserving the data.

## 2. Keep the source and configure import first

1. Preserve the original CSV and open a new Excel workbook.
2. In supported Windows Excel, select Data → From Text/CSV. Check delimiter and encoding.
3. If automatic type detection is available, turn it off and initially read as text. In Power Query, remove or change any automatic number conversion starting from the source stage. Converting to text only after losing digits cannot recover them.[2][3]
4. Set item_id to Text and units to Whole Number, then load. Apply the same rules to the next file.

Menus vary by version and OS; consult the applicable official documentation. This is a learning workflow based on documentation, not a measured Excel demonstration.

## 3. After totals match, run three additional checks

- Does the row count match the source?
- Do units sum to 50, without errors or missing values in the numeric column?
- Are there two distinct identifiers, with both 00123 and 123 preserved exactly?

Set expected distinct counts according to the real source and business rules; never delete presumed duplicates arbitrarily. If checks fail, re-import from the original. Automatic conversion may also occur when reopening exported CSVs, so repeat validation on the next import.

An automated report that checks only totals can miss identifier collisions. A small data dictionary recording each column's meaning, together with these checks, can catch errors in recurring work.
