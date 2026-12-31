---
title: "Slow home Wi-Fi? Test three locations before replacing your router"
description: "Compare wired, near-router and problem-room speeds and latency to narrow down the bottleneck."
permalink: "/en/columns/2027/01/01/home-wifi-three-location-speed-test/"
category: "Everyday technology"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/home-wifi-three-location-speed-test/"
image: "/assets/images/home-wifi-three-location-speed-test-en.svg"
image_alt: "Illustrative medians: Wired 490 Mbps (12 ms), Near router 430 Mbps (15 ms), Problem room 80 Mbps (45 ms). Room speed is about 18.6% of nearby speed."
image_caption: "Fictional example, not measured data"
date: 2027-01-01 04:35:00 +0900
sources:
  - title: "Google — Test internet speed and improve your Nest or Google Wifi internet connection"
    url: "https://support.google.com/googlehome/answer/6246634"
    note: "Router-side measurement and time/device variables."
  - title: "Google — Mesh test guide: Improve your network performance"
    url: "https://support.google.com/googlehome/answer/7620337"
    note: "Mesh link and placement."
  - title: "Microsoft — Wi-Fi and your home layout"
    url: "https://support.microsoft.com/en-gb/windows/experience/connectivity-networking/wi-fi-and-your-home-layout"
    note: "Baseline and repeat by location; band differences."
  - title: "Apple — Recommended settings for Wi-Fi routers and access points"
    url: "https://support.apple.com/en-us/102766"
    note: "Published 2026-12-14; bands, channels and security."
---

A slow connection does not automatically justify buying an expensive router. Comparing the internet connection, router, client device and room layout can help narrow down the cause. This is a method for choosing the next test, not a definitive fault diagnosis.

## 1. Compare three locations under matching conditions

If possible, connect the same laptop by Ethernet to a LAN port on your router and switch off Wi-Fi (A). Then unplug Ethernet and connect by Wi-Fi near the router (B). Finally test in the room where you actually have trouble (C). If Ethernet is unavailable, leave A blank; if supported, record the router's built-in internet test separately. It may use another server or method, so do not treat it as equivalent to the laptop measurements. Google's official guidance distinguishes router-side speed measurements from device capabilities.

Using the same speed test and server within a short time window, take three readings at each location. Record download and upload in Mbps and latency in ms. Use a baseline without large transfers or backups running. Note VPN use, frequency band, connected mesh node and time. If problems occur only in the evening, repeat all three there. Lower latency is better, but server distance and load matter. Compare the same type of latency measurement.

## 2. Interpret a fictional example

| Location | Three downloads (Mbps) | Median | Example median latency |
|---|---:|---:|---:|
| A Wired | 480, 500, 490 | 490 | 12 ms |
| B Near | 420, 440, 430 | 430 | 15 ms |
| C Room | 70, 90, 80 | 80 | 45 ms |

These are editorially constructed numbers, not measurements. The middle value after sorting three readings is less sensitive to one unusually high result. C/B = 80/430 ≈ 18.6%. This marked drop makes the indoor wireless path worth investigating first. If all three are slow, examine the internet connection, router processing, test server, device and simultaneous traffic. If A is fast but B is also slow, compare Wi-Fi settings, client capability and congestion. None of these patterns proves the cause.

## 3. Change one thing and test again

2.4 GHz often reaches farther through walls but can be crowded; 5 GHz and 6 GHz can provide greater throughput at close range. Both ends must support 6 GHz, and local rules apply. First try changing placement, such as moving a router out of an enclosed cupboard, and repeat all three tests. In a mesh network, rather than placing a node deep in the weak room, Google's guidance suggests checking its link to existing nodes and trying a location in between.

Do not arbitrarily rename networks or change channels. For example, Apple recommends enabling supported bands, automatic channel selection, 20 MHz width on 2.4 GHz, and one unique network name across bands. Microsoft also suggests distinct names for comparing bands. Device-specific guidance differs; save existing settings first and follow the manufacturer's instructions. Do not weaken security or use prohibited channels.

## 4. Decide whether replacement is worthwhile

Compare the room's median speed and latency before and after, along with actual interruptions in a call or game. If multiple devices are consistently slow even over Ethernet, contact your ISP with times, results and plan details. If only one room is affected and placement helps, try that before buying equipment. If only one device is slow, compare another device in the same place. The criterion is reliable performance for your activities, not a single download number.

Official sources below were checked January 1, 2027. This is not a specific product recommendation or actual household diagnosis, nor a guarantee of plan speeds or upgrade results.
