---
date: 2027-01-02 18:35:00 +0900
title: "What disappears when you remove a film’s black bars? 2.39:1 versus 16:9"
description: "Distinguish original composition, fit and fill; calculate how much width zooming can hide."
permalink: "/en/columns/2027/01/02/movie-aspect-ratio-letterbox-fill-crop/"
category: "Media viewing"
section: "life"
life_topic: "여행·여가"
tags: ["Aspect ratio","Letterbox","Film"]
image: "/assets/images/movie-aspect-ratio-letterbox-fill-crop-en.svg"
image_alt: "Fitting 2.39:1 video on 16:9 leaves bars; zooming to fill retains about 74.4% of the central width."
image_caption: "Original editorial graphic · fictional scene, same-ratio scaling"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/movie-aspect-ratio-letterbox-fill-crop/"
sources:
  - title: "Adobe Premiere Help — Frame aspect ratio"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/frame-aspect-ratio.html"
    note: "Official editing documentation; letterbox and pan-and-scan; checked 2027-01-02"
  - title: "Apple Support — Fix overscan or underscan on your TV or projector"
    url: "https://support.apple.com/en-gb/102202"
    note: "Official support; overscan/underscan; 2026-04-09"
  - title: "YouTube Help — Video resolution & aspect ratios"
    url: "https://support.google.com/youtube/answer/6375112?hl=en"
    note: "Official PC help; player ratios and padding; checked 2027-01-02"
---

## Black bars are not necessarily a display fault

When you want to remove a film's black bars, first compare the video aspect ratio with the television's. A wider image requires top and bottom margins to show all of it on a 16:9 screen while preserving proportions. Adobe Premiere's documentation distinguishes letterboxing, which preserves the whole frame, from pan and scan, which reframes a cropped image. [1]

## A 2.39:1 film on a 16:9 screen

Imagine a fictional 2390×1000-pixel image displayed on a 1920×1080 screen, assuming square pixels, centered placement, no embedded bars and identical horizontal and vertical scaling.

| Method | Fit | Fill |
|---|---:|---:|
| Scale | 1920/2390 | 1080/1000 |
| Scaled image size | 1920×803.3 | 2581.2×1080 |
| Original width visible | 100% | About 74.4% |
| Result | Top and bottom bars about 138.3 px each | About 25.6% of original width cropped |

The fitted height is 1920÷2.39. Fill scales the height to 1080 and crops the excess width on both sides. Since 1920÷2581.2≈0.744, approximately 74.4% of the original width remains visible. The percentage cropped combines both sides. Pixel rounding, video ratios and device behavior can change actual results. The editorial desk checked the calculations in code; these are not measurements of real films or televisions.

The outer two markers in our diagram are visible in Fit but disappear in Fill. Props and characters near the frame edges can vanish in the same way.



## Two-minute viewing check

- Pause authorized video on a scene with text or characters near the edges and note the current display-size setting.
- If your device or app provides Fit/Fill controls, change only one setting and compare the identical scene. Prefer proportion-preserving Fit when the entire frame matters; adjust magnification if accessibility needs warrant it.
- If edges of the TV menu or unrelated content are also missing, suspect overscan rather than the film ratio. Apple's support documentation describes picture edges hidden as if zoomed and recommends checking device-specific picture settings. [2] Menu names vary by model.

Black bars embedded in a video file differ from margins added by the player to match aspect ratios. YouTube's official PC guidance explains that its player adapts to video proportions and recommends not unnecessarily baking padding into files. [3] Intentional framing and aspect ratios varying by scene are also possible. **Filling the screen and seeing the original composition are not always the same goal.**
