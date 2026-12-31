---
title: "Why can't I resize text in this EPUB? A two-minute sample test before buying"
description: "Understand W3C's reflowable and fixed layouts, a width-fit calculation, and checks for novels, comics and picture books on your reading device."
date: 2027-01-01 02:35:00 +0900
permalink: "/en/columns/2027/01/01/ebook-reflowable-fixed-layout-sample-test/"
category: "Reading and ebooks"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/ebook-reflowable-fixed-layout-sample-test/"
image: "/assets/images/ebook-reflowable-fixed-layout-sample-test-en.svg"
image_alt: "Fictional width change 600px to 300px: reflow can retain 20px text with extra lines; fixed whole-page fit scales 50% to 10px."
image_caption: "Original editorial sentence and geometry diagram, not a tested EPUB file or reader screenshot."
sources:
  - title: "W3C — EPUB 3.3"
    url: "https://www.w3.org/TR/epub-33/"
    note: "Recommendation 2026-01-13; EPUB structure and layouts."
  - title: "W3C — EPUB 3.4 Candidate Recommendation Draft (2026-12-18)"
    url: "https://www.w3.org/TR/2026/CRD-epub-34-20261218/"
    note: "Candidate Recommendation Draft; §§6.2–6.3; not final."
  - title: "W3C — EPUB 3 Overview (Group Note, 2026-03-09)"
    url: "https://www.w3.org/TR/epub-overview-34/"
    note: "Group Note §§7–8, layout and aural rendering."
  - title: "W3C — EPUB Accessibility 1.1"
    url: "https://www.w3.org/TR/epub-a11y-11/"
    note: "Recommendation 2024-10-17; accessibility and discoverability."
  - title: "W3C — EPUB Fixed Layout Accessibility (Group Note, 2024-05-30)"
    url: "https://www.w3.org/TR/2024/NOTE-epub-fxl-a11y-20240530/"
    note: "Group Note; fixed-layout limitations and guidance."
---
An EPUB file extension does not promise that text can always be enlarged on a phone. EPUB can support content that rearranges for the reading device as well as layouts that retain predetermined page composition. [1–3]

## 1. Start with what you read

| Composition | Reflowable | Fixed layout (pre-paginated) |
|---|---|---|
| Page | Text can rearrange for viewport and user settings | Retains intended positions and page composition |
| Small screen | Font size can stay the same while lines change | May require fitting the whole page and panning when zoomed |
| Usual uses | Novels and long prose | Picture books, comics and complex tables or diagrams |

Where placement of pictures, speech bubbles and panels matters, fixed layout may preserve the composition. For long novels on a phone, consider a reflowable edition with adjustable text and spacing first. These are content and preference criteria, not guarantees of every ebook's functions. EPUB 3.3 is a W3C Recommendation; EPUB 3.4 published December 18, 2026 is still a Candidate Recommendation Draft. Its proposed roll layout presents fixed contents continuously; do not assume broad reader support. [1–3]

## 2. Whole-page scaling is not changing the font

Consider our fictional sentence, 'I read in a small garden until sunset.' Assume a 600px-wide page with 20px text, displayed in a 300px viewport by fitting the whole page proportionally, without a separate height constraint.

Scale = 300/600 = 0.5; displayed text = 20×0.5 = 10px. With reflow, a supporting reader may keep text at 20px while line breaks change. This checked geometric calculation is not a measured rendering in an ebook reader. Results depend on device and application zoom modes.

## 3. A two-minute sample test before buying

Open a sample of the actual book on the same device and app you will read it on.

1. Change text size two steps in the same paragraph. Does text rearrange, or does the entire page zoom?
2. Rotate the screen or narrow the window. Is text clipped or is horizontal panning needed?
3. Move between two chapters via contents and, if needed, test search, read-aloud and screen reading. Check reading order and descriptions of tables, illustrations and speech bubbles if necessary.
4. For comics or picture books, check whether panel, text and image relationships are preserved and whether zoom enables your preferred reading experience.

EPUB Accessibility 1.1 separately specifies accessibility and discoverability requirements. W3C's fixed-layout accessibility note discusses difficulties with reading order, text alternatives and visual adjustments. [4][5] File extension and layout alone cannot guarantee accessibility, search or read-aloud support. A sample also does not verify the entire book's accessibility. If a necessary feature is not confirmed by sample or publisher description, postpone purchase until you know.
