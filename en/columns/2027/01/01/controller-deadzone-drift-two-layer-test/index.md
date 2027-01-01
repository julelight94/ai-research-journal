---
title: "Why applying a 10% controller deadzone twice can dull fine control"
description: "Separate drift filtering from intended motion through a hypothetical two-layer deadzone calculation."
permalink: "/en/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
category: "Game equipment guide"
section: "life"
layout: "localized-post"
lang: "en"
translation_of: "/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
image: "/assets/images/controller-deadzone-drift-two-layer-test-en.svg"
image_alt: "Hypothetical two-layer deadzone: Input magnitude 0–1, Output magnitude 0–1. One layer 10%; Two layers 10% each; Onset 0.10 vs 0.19."
image_caption: "Editorial one-axis calculation, not hardware or game measurements."
date: 2027-01-01 14:35:00 +0900
sources:
  - title: "Godot — Controllers, gamepads, and joysticks (Dead zone)"
    url: "https://docs.godotengine.org/en/stable/tutorials/inputs/controllers_gamepads_joysticks.html#dead-zone"
    note: "Neutral input, drift and deadzone."
  - title: "Microsoft — Getting Started With XInput (Dead Zone)"
    url: "https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput#dead-zone"
    note: "Device variation, circular filtering, rescaling."
  - title: "Valve — Steamworks Input Source Modes"
    url: "https://partner.steamgames.com/doc/features/steam_controller/input_source_modes"
    note: "Game deadzones, anti-deadzone, buffer and curve."
---

If the camera turns while your hands are off a stick, or a slight movement produces nothing, examine the deadzone. Godot's documentation explains the trade-off between suppressing unintended near-neutral analog values and retaining intended small inputs. Microsoft's XInput guide covers controller variation and an example of circular filtering with optional rescaling.

## 1. Separate deadzone from response curve

A deadzone ignores input near neutral. A response curve maps remaining input to output. Steam Input's official documentation describes game-level deadzones, anti-deadzone compensation, a separate neutral buffer and response curves. Removing every deadzone may cause unwanted movement. Game and input-mapping layers differ, so matching names or percentages do not establish identical calculations.

## 2. A hypothetical calculation: two applications of 10%

Let normalized one-axis input x range from -1 to 1, and deadzone d satisfy 0≤d<1. In this model the remaining range is linearly rescaled to magnitude 0–1.

f_d(x) = sign(x) × max(0, (|x|−d)/(1−d))

If the first layer is 10% and the second 10% acts on its rescaled output, the second input must exceed 0.1. Original magnitude must exceed 0.1+0.9×0.1=0.19. Generally the combined threshold is 1−(1−d1)(1−d2), not a simple sum of 20%.

| Input x | One 10% layer | Two 10% layers |
|---:|---:|---:|
| 0.05 | 0.00000 | 0.00000 |
| 0.15 | 0.05556 | 0.00000 |
| 0.20 | 0.11111 | 0.01235 |
| 0.50 | 0.44444 | 0.38272 |
| 1.00 | 1.00000 | 1.00000 |

The fictional model shows how additional small inputs may be lost. Real implementations may be radial, per-axis, unscaled or nonlinear. These numbers do not describe any specific game's settings.

## 3. Verify the calculation

The Python 3 rational-arithmetic example checks original versus effective threshold outputs and negative symmetry. It does not operate a game or controller.

```python
from fractions import Fraction as F
def deadzone(x, d):
    sign = -1 if x < 0 else 1
    return sign * max(F(0), (abs(x) - d) / (1 - d))

d = F(1, 10)
effective = 1 - (1 - d) ** 2
assert effective == F(19, 100)
for x in map(F, ["0.05", "0.15", "0.20", "0.50", "1"]):
    a = deadzone(x, d)
    b = deadzone(a, d)
    assert b == deadzone(x, effective)
    assert deadzone(-x, d) == -a
    assert deadzone(deadzone(-x, d), d) == -b
    print(f"{float(x):.2f} {float(a):.5f} {float(b):.5f}")
assert deadzone(deadzone(F("0.19"), d), d) == 0
print("All assertions passed")
```

## 4. Compare neutral and tiny movement in three minutes

1. In a local menu or practice area, record existing game and mapping settings. If the app provides an input display, observe values and screen movement while the stick is untouched.
2. Slowly tilt the stick in tiny increments; look for the onset and smoothness of response. Compare opposite directions too.
3. Change only one supported setting in either the game or mapping layer slightly, then repeat in the same place, ensuring you can restore the baseline. Do not indiscriminately increase anti-deadzone.

Three minutes is an illustrative workflow, not a fault diagnosis or cure for drift. If hardware variation is suspected, consult the manufacturer's support. Try reversible comparisons without modification, disassembly or bypassing game rules. Official documents were checked January 1, 2027.
