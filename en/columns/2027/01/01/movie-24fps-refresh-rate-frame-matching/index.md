---
title: "Why 24fps films can look uneven on a 60Hz TV"
description: "Compare 3:2 and 5:5 repetition, source frame rate and display refresh, then check frame matching."
permalink: "/en/columns/2027/01/01/movie-24fps-refresh-rate-frame-matching/"
category: "Viewing guide"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/movie-24fps-refresh-rate-frame-matching/"
image: "/assets/images/movie-24fps-refresh-rate-frame-matching-en.svg"
image_alt: "60Hz output: Frame A 50ms / Frame B 33.33ms. 120Hz output: Frame A 41.67ms / Frame B 41.67ms. Illustrative cadence · same 83.33ms"
image_caption: "Illustrative cadence · same 83.33ms"
date: 2027-01-01 20:35:00 +0900
sources:
  - title: "Android Developers — Frame rate"
    url: "https://developer.android.com/media/optimize/performance/frame-rate"
    note: "24fps, 60/120Hz, pulldown and switching limits."
  - title: "Apple Support — Turn on Match Dynamic Range or Match Frame Rate on your Apple TV"
    url: "https://support.apple.com/en-gb/102277"
    note: "Match Content settings and switch caveats."
---

If a slow camera pan looks uneven in a movie, internet speed is not the only possible explanation. Mismatched source frame rate and display refresh can lead to unequal frame durations, known as judder. Actual device processing varies, so this alone does not diagnose the problem.

## 24fps is not 60Hz

24fps describes 24 original video frames each second. 60Hz describes 60 display refreshes per second. If the display repeats frames rather than synthesizing new ones, an integer multiple of the source rate allows the same number of refreshes for each source frame.

Android's developer documentation compares 3:2 pulldown for 24fps video at 60Hz with an integer-multiple presentation at 120Hz. An app's frame-rate request does not guarantee a refresh-rate switch; device and system constraints apply. [1]

## Calculate two fictional frames

Assume exactly 24fps source and exactly 60Hz or 120Hz output. At 60Hz, repeat source frames A and B three and two times alternately; at 120Hz repeat each five times.

| Output | A duration | B duration | Pair duration |
|---|---:|---:|---:|
| 60Hz, 3:2 repetition | 50.00ms | 33.33ms | 83.33ms |
| 120Hz, 5:5 repetition | 41.67ms | 41.67ms | 83.33ms |

Both pairs take the same total time, but simple repetition at 60Hz gives unequal time to individual frames. There are still only 24 distinct original frames per second at 120Hz. Repetition does not make the movie 120fps. This is an idealized editorial calculation, not a measurement of a TV or file. Fractional source rates such as 23.976fps exist; do not rely on rounded 24fps labels alone.



## A three-minute viewing-settings check

1. Look in your device's official manual for matching output to content frame rate. Apple TV has Match Content in video and audio settings; its official documentation notes a brief blank screen or flicker may occur during a supported format switch. TV and app support matter. [2]
2. Compare the same short camera pan in lawfully accessed content using your original settings and frame matching. Do not simultaneously change motion interpolation (synthesizing intermediate frames) or other settings.
3. If there is an information screen, check source input rate and output refresh. A 120Hz support label does not guarantee matching in every app or connection. Restore original settings if uncomfortable or unstable.

Matching can reduce unequal repetition, but not the inherent motion of 24fps footage, streaming interruptions, or all device processing effects. Preferred motion appearance varies by viewer and environment.
