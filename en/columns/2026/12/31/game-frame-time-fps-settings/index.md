---
layout: localized-post
lang: en
translation_of: /columns/2026/12/31/game-frame-time-fps-settings/
title: "Why does a game stutter at 60 FPS? Choose settings using frame times"
description: "Compare equal average FPS with different frame intervals and test graphics options and frame caps in repeatable 60-second runs."
date: 2026-12-31 13:35:00 +0900
permalink: /en/columns/2026/12/31/game-frame-time-fps-settings/
category: "PC game performance"
section: game
image: "/assets/images/game-frame-time-fps-settings-en.svg"
image_alt: "Over 50 ms, A has three equal intervals of about 16.67 ms and B has 10, 10 and 30 ms. Both average 60 FPS but B includes a longer interval."
image_caption: "Original synthetic calculation, not a measured game or hardware benchmark."
sources:
  - title: "PresentMon official documentation — Capture metrics"
    url: "https://github.com/GameTechDev/PresentMon/blob/main/README-CaptureApplication.md"
    note: "Definitions of PresentMon presentation and display-interval metrics; checked 31 Dec 2026."
  - title: "Microsoft Learn — Frame Pacing Sample"
    url: "https://learn.microsoft.com/en-us/samples/microsoft/xbox-gdk-samples/framepacing/"
    note: "Developer sample illustrating CPU, GPU, buffering and frame scheduling effects; published 14 Sep 2026."
  - title: "AMD — FreeSync Technology FAQ"
    url: "https://www.amd.com/en/products/graphics/technologies/freesync.html"
    note: "Manufacturer FAQ on VRR, tearing and frame caps; checked 31 Dec 2026."
  - title: "NVIDIA Developer — Streamline SDK Frame Generation"
    url: "https://developer.nvidia.com/rtx/streamline/get-started"
    note: "Developer explanation of frame generation, Present calls and differing FPS measurements; checked 31 Dec 2026."
---
A game may report an average of 60 FPS yet momentarily stutter when you rotate the camera. Average FPS divides the number of frames by the duration of the whole interval. **How evenly spaced the frames are** is a separate question.

## 1. Same average, different intervals

At 60 FPS, an ideally even frame interval is 1,000 ÷ 60 ≈ 16.67 ms. At 120 FPS it is about 8.33 ms, and at 30 FPS about 33.33 ms. Compare two hypothetical sequences.

| Sequence | Three consecutive intervals (ms) | Total | Average FPS |
|---|---|---:|---:|
| A | 50/3, 50/3, 50/3 | 50 ms | 60 |
| B | 10, 10, 30 | 50 ms | 60 |

Both have three intervals ÷ 0.05 seconds = 60 FPS. In B, the third interval lasts 30 ms, so motion can feel less regular. The diagram and table are invented examples to illustrate the principle, not game measurements.

PresentMon's official documentation distinguishes the time between application Present calls from the time between display changes.[1] Check what your tool calls frame time. Microsoft's frame-pacing sample illustrates how CPU and GPU work, buffers and presentation scheduling jointly affect frame rate and latency.[2]

## 2. Repeat the same scene for 60 seconds when changing settings

1. Note the location, resolution, driver version and camera path.
2. After loading and initial shader preparation, repeat the same path for 60 seconds three times. A repeatable built-in benchmark is another option.
3. Record average FPS, the same frame-time metric and graph, and counts of long intervals (e.g. above 33.33 ms). If supported, record the 95th-percentile frame time too; lower is better for reducing long intervals.
4. Change only one setting, such as resolution, shadows or a frame cap, and measure again. Check the heaviest real combat scene too.

When targeting 60 FPS, don't let the average hide occasional 30 ms gaps. CPU and GPU costs vary by game and setting. A frame cap may help keep a sustainable rate rather than maximize peaks, but does not automatically fix the cause of stutter.

## 3. Separate refresh rate and frame generation

Refresh rate (Hz) is how often the display refreshes; FPS is the frame rate. Variable refresh rate (VRR) can align display refresh timing to frame arrivals on supported setups, reducing tearing or uneven presentation. Results depend on the supported range and settings, and VRR cannot remove the game's slow processing itself.[3]

Frame generation adds intermediate images, so the rate of engine-produced frames can differ from the rate presented for display. NVIDIA's developer documentation explains why FPS measurements can differ across tools.[4] Record results with frame generation on and off separately and, where possible, compare displayed FPS with input responsiveness. A frame interval is not the same metric as complete input-to-display latency.

The point is not to always choose either the highest FPS number or the lowest graphical quality. Comparing frame timing and response in the same scene helps you find settings that actually feel better in your game.
