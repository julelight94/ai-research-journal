---
title: "Bluetooth audio: why lip sync can be fine while games sound late"
description: "Separate input-to-sound response time from the relative audio-video offset."
date: 2027-01-02 05:35:00 +0900
permalink: "/en/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
category: "Digital life"
section: life
life_topic: "가전·IT"
tags: ["Bluetooth", "Audio", "Latency", "Gaming"]
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/02/bluetooth-audio-latency-lip-sync-game-response/"
image: "/assets/images/bluetooth-audio-latency-lip-sync-game-response-en.svg"
image_alt: "Hypothetical example: picture at 50ms, sound at 170ms. Delaying picture by 120ms aligns both at 170ms."
image_caption: "Original illustrative timeline · not measured"
sources:
  - title: "Android Developers — Audio latency"
    url: "https://developer.android.com/ndk/guides/audio/audio-latency"
    note: "Latency definitions and measurement limits"
  - title: "Bluetooth SIG — Core 6.0 feature overview"
    url: "https://www.bluetooth.com/core-specification-6-feature-overview/"
    note: "Core 6.0 overview, ISOAL improvement"
  - title: "Bluetooth SIG — Improving latency and broadening audio horizons with Bluetooth LE Audio"
    url: "https://www.bluetooth.com/blog/improving-latency-and-broadening-audio-horizons-with-le-audio/"
    note: "LE Audio technical interview; not product measurements"
---
Voices may match lip movement in a video even when a rhythm game's sound feels late after a button press. The two situations assess different delays. Distinguish them before replacing earbuds.

## Two kinds of timing

Audio-video synchronization concerns how far apart the two signals are. Input-to-sound time instead includes input delivery, app processing and the audio output path. Android's developer documentation distinguishes input, output, round-trip and touch latency. A microphone-to-speaker round-trip figure is not directly an earbud output-latency figure. [1]

Bluetooth SIG's technical overview explains how audio-frame coding, transport and reception can contribute to delay. Synchronized LE Audio transport and the Core 6.0 framing improvement can reduce relevant delays, but a version label alone does not guarantee actual response time across products and apps. [2,3]

## An imaginary timeline: zero offset is not zero delay

Let a button press occur at 0ms. Suppose the picture reacts at 50ms and sound arrives at 170ms. Sound is 120ms behind the picture. Delay only the picture by another 120ms and both occur at 170ms, leaving zero relative offset. Yet input-to-sound time remains 170ms and the visual response is later.

Prerecorded video can adjust the presentation times of its picture and sound, but an interactive game cannot play a future user input in advance. Good video synchronization therefore does not establish good gaming responsiveness. We checked the simple model with code; these are not Bluetooth product measurements or recommended tolerances.



## A three-minute comparison before buying

1. On the same device, compare lip movement and sound in a familiar short video; do not convert this into a gaming-latency figure.
2. In a local game's practice mode, repeatedly press a button that causes an immediate effect sound. If available, compare built-in speakers, wired output and Bluetooth output with the same scene, app and volume conditions. This is a subjective responsiveness check.
3. If the game or device has a low-latency setting, change only one thing at a time and log the difference so you can restore the baseline. Consider connection stability and sound quality too. Recording relative picture-sound timing with a phone can include the recording device's own video and audio delays, so it is not a precise absolute-latency measurement.

Video viewing is about relative synchronization; interactive play is about response. Compare the connection path and app you actually use, not just product or codec names.
