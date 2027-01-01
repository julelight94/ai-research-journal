---
title: "Why a 10,000mAh power bank does not deliver 10,000mAh to your phone"
description: "Distinguish reference voltage, Wh energy, W power and rated output capacity; calculate a hypothetical charge equivalent."
permalink: "/en/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
category: "Everyday technology"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
image: "/assets/images/power-bank-mah-wh-output-capacity-en.svg"
image_alt: "P15ZM: Rated battery energy 37 Wh, 5V rated output energy 27.5 Wh; Ratio of specified energy 74.32%. NPB1055R: Output at different voltages 5V 29Wh, 9V 28.8Wh, 20V 28Wh. Peak W is separate."
image_caption: "Editorial calculation from specifications, not measured efficiency"
date: 2027-01-01 13:35:00 +0900
sources:
  - title: "Xiaomi — P15ZM product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000mah-integrated-cable/specs/"
    note: "P15ZM official specs; internal and rated output."
  - title: "Xiaomi — NPB1055R product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000-55w-retractable-cable/specs/"
    note: "NPB1055R specs; voltage-dependent rated output."
  - title: "USB-IF — USB Power Delivery"
    url: "https://usb.org/usb-charger-pd"
    note: "USB PD power negotiation guidance."
---

Can a 10,000mAh power bank charge a 5,000mAh phone twice? You need reference voltages and losses. mAh measures charge, Wh energy and W power; they are not interchangeable.

## 1. Check voltage and convert to Wh

At rated voltage V, Wh = V × Ah, and Ah = mAh ÷ 1,000. W is instantaneous power, calculated as V × A; Wh is energy delivered over time.

For a real label example, Xiaomi's P15ZM lists an internal battery of 3.7V, 10,000mAh and 37Wh, separately from its rated output capacity of 5,500mAh under 5V/3A conditions. Compare 37Wh with 5V × 5.5Ah = 27.5Wh. The ratio is about 74.32%, but it is a **ratio of specified energies**, not measured efficiency. Conditions and use affect real values. The difference between 10,000mAh internally and 5,500mAh at the port does not mean 45% energy loss.

## 2. Convert different output voltages to the same unit

Another published specification, NPB1055R, lists 38.32Wh internal rated energy (11.61V, 3,300mAh). Some of its rated output capacities convert as follows.

| Output | Rated capacity | Calculated Wh |
|---|---:|---:|
| 5V | 5.8Ah | 29 |
| 9V | 3.2Ah | 28.8 |
| 20V | 1.4Ah | 28 |

Rows represent distinct conditions and cannot be added. The charge in mAh at 5V appears much greater than at 20V, but energy differs relatively little. Both models are manufacturer specification examples, not recommendations or measured comparisons.

## 3. Peak W and charge count are separate

P15ZM lists up to 22.5W single-output power and 5V/3A multi-port mode. NPB1055R lists up to 55W single-port and 15W with two or three ports. USB PD depends on compatible supply and receiver power conditions; cable, protocol and device state can also constrain actual power. Peak W is not necessarily sustained and is not stored Wh.

Suppose a fictional phone battery stores 15Wh and we use the 27.5Wh rated port-output example. Assuming a fictional downstream storage fraction of 85%, 27.5 × 0.85 ÷ 15 ≈ 1.56 full-charge equivalents of energy. The 85% is not measured, nor is this a predicted real charge count. Starting from rated output Wh means not applying upstream losses again. Active use, temperature, aging and charge state affect results.

## 4. A three-minute label checklist

1. Find battery Wh and the voltage associated with mAh.
2. Convert rated output Ah at the needed voltage to Wh; do not add alternative conditions.
3. Check required port count, compatible device and cable, and single/simultaneous W separately. Estimate charges only with explicit assumptions.

Seven Python 3 checks confirm the arithmetic only, without disassembling or charging any actual device.

```python
from decimal import Decimal as D
assert D("3.7") * D("10") == 37
assert D("5") * D("5.5") == D("27.5")
assert (D("27.5") / 37 * 100).quantize(D(".01")) == D("74.32")
assert D("5") * D("5.8") == 29
assert D("9") * D("3.2") == D("28.8")
assert D("20") * D("1.4") == 28
assert (D("27.5") * D(".85") / 15).quantize(D(".01")) == D("1.56")
print("7 checks passed")
```

Manufacturer and USB-IF sources were checked January 1, 2027. This is not purchase, safety or aviation guidance and does not guarantee charging performance.
