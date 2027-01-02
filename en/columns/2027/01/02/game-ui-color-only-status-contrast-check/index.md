---
title: "Can game status indicators rely on red and green alone?"
description: "Check shapes and text that preserve meaning when colors are hard to distinguish."
date: 2027-01-02 12:35:00 +0900
permalink: "/en/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
category: "Game accessibility"
section: life
life_topic: "가전·IT"
tags: ["Game UI", "Accessibility", "Color", "Contrast"]
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/game-ui-color-only-status-contrast-check/"
image: "/assets/images/game-ui-color-only-status-contrast-check-en.svg"
image_alt: "Fictional red and green circles have similar luminance; shapes and labels remain when color is removed."
image_caption: "Original conceptual diagram · not a color vision simulation"
sources:
  - title: "Microsoft — Xbox Accessibility Guideline 103"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103"
    note: "Archived XAG 103 guidance"
  - title: "Microsoft — Accessibility metadata"
    url: "https://learn.microsoft.com/en-us/gaming/game-publishing/concepts/metadata-accessibility"
    note: "Archived color options tag"
  - title: "W3C — Understanding Use of Color"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html"
    note: "WCAG web color-use criterion"
  - title: "W3C — Understanding Contrast (Minimum)"
    url: "https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html"
    note: "sRGB relative luminance and contrast"
---
Games often use small colored indicators to show whether a skill or interaction is available. When color carries important meaning, check additional cues as well as color customization.

## Color and contrast are separate

Microsoft's archived Xbox Accessibility Guideline XAG 103 recommends not relying on color alone for important information. That page is no longer maintained. The archived accessibility metadata guidance describes options such as shapes, patterns, icons, labels or configurable key colors, and says whole-screen filters alone do not fulfill its color-options tag criteria. Do not treat it as a current certification rule. [1,2]

W3C WCAG 2.2's web use-of-color criterion also calls for information beyond color. Its separate contrast calculation can help illustrate the issue. Do not apply web criteria wholesale as certification for all games. [3,4]

## Two fictional status indicators

Imagine two circles of equal size. Green #488A4F means ready, and red #D54F4F means cooldown. Using W3C's sRGB relative luminance formula, their values are about 0.2012 and 0.2030 respectively; contrast between the colors is about 1.01:1. This is a fictional color pair checked with code, not a whole-screen accessibility score or a measure of human color vision.

| Fictional UI | What remains without color |
|---|---|
| Two circles differing only in color | Same shape |
| Check for ready, time indicator and label for cooldown | Distinct non-color cues |

Keep color and add shapes or labels. The grayscale concept is not a precise simulation of color vision deficiency; check whether actual users can recognize the signals.



## A three-minute check for players and designers

1. In a practice scene, list three important states such as readiness, interaction and selection. Identify cues other than color.
2. Review settings for individual color adjustments or additional symbols and text. Change one option at a time in a fictional practice scene. Do not judge only by full-screen filters.
3. Check visibility on changing backgrounds and whether effects overlap the state change. Record contrast, text size and duration as well as color. Design QA should lead to testing with actual target users.

This is not a certification or diagnosis of any game. It is a starting point for evaluating cues in varied environments. Color is useful, but a signal that retains its meaning without color is more robust.
