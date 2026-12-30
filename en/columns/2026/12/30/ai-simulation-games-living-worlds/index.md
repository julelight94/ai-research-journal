---
layout: localized-post
lang: en
translation_of: /columns/2026/12/30/ai-simulation-games-living-worlds/
permalink: /en/columns/2026/12/30/ai-simulation-games-living-worlds/
title: "What if NPCs ran their own town? Four AI simulation games in 2026"
description: "Compare AI Society, Tryll Colony, Anywhere RPG and Life of an NPC, and explore the design and tests behind an autonomous game world."
date: 2026-12-30 23:11:00 +0900
category: "AI game lab"
section: ai
image: "/assets/images/ai-sim-world-loop-en.svg"
image_alt: "A concept loop of world events and state, NPC memory and intent, rule validation and actual action results."
image_caption: "Editorial proposal for an AI simulation architecture; not a reproduction of any game's internal implementation."
sources:
  - title: "Joon Sung Park et al. — Generative Agents: Interactive Simulacra of Human Behavior"
    url: "https://arxiv.org/abs/2304.03442"
    note: "ACM UIST 2023 paper, DOI 10.1145/3586183.3606763; social interactions of 25 agents."
  - title: "b8ve — AI Society"
    url: "https://store.steampowered.com/app/4468180/AI_Society/"
    note: "Released March 20, 2026; Steam official developer description, checked December 30, 2026."
  - title: "Tryll Engine Inc. — Tryll Colony"
    url: "https://store.steampowered.com/app/5486590/Tryll_Colony/"
    note: "Early Access since November 17, 2026; official description and AI disclosure checked December 30, 2026."
  - title: "Anywhere RPG — Steam"
    url: "https://store.steampowered.com/app/5103870/Anywhere_RPG/"
    note: "Early Access developer description, checked December 30, 2026."
  - title: "Max Loh — Life of an NPC"
    url: "https://store.steampowered.com/app/3489080/Life_of_an_NPC/"
    note: "Early Access; developer announcement October 21, 2026 describes maintenance mode, checked December 30, 2026."
---
What if a virtual village were a place where residents remember appointments, experience disputes and plan tomorrow, even while the player is away? Traditional simulation games already generate complex behavior using needs, traits and state machines. Generative AI offers the possibility of intervening in society with natural language instead of a few predetermined choices, and of responding to the context of individual events.

In the 2023 study by Park and colleagues, a virtual town with 25 agents exhibited a case in which giving one resident a party-planning task led others to exchange the news spontaneously and gather at the appointed time. [1] It is an interesting research result, not evidence that NPCs in every real game think like humans.

## 1. How far have actual games come?

The following is not a sales ranking. These four examples differ in **where AI participates**. Comparison is based on Steam developers' descriptions, not hands-on reviews or measured performance.

| Game | Main experiment | Execution and caveats |
|---|---|---|
| [AI Society](https://store.steampowered.com/app/4468180/AI_Society/) | Autonomous residents build economic activity and relationships; a separate mode uses an AI development team to make games | Local model execution; released March 2026 |
| [Tryll Colony](https://store.steampowered.com/app/5486590/Tryll_Colony/) | Persuading settlers, town-meeting votes and a newspaper reflecting events | Local AI; Early Access; official minimum graphics memory 8 GB |
| [Anywhere RPG](https://store.steampowered.com/app/5103870/Anywhere_RPG/) | Exploration sandbox where an AI game master builds outcomes and world changes from natural-language actions | Cloud AI; Early Access; processing limits may apply to heavy use |
| [Life of an NPC](https://store.steampowered.com/app/3489080/Life_of_an_NPC/) | Add objects to the world or edit residents' goals, then observe reactions | Cloud AI; developer describes maintenance mode without promised new features |

Tryll Colony seems particularly distinctive because obtaining residents' approval, rather than merely building more structures, becomes part of the game. AI Society experiments with two different meta-simulations in one title: a society of residents and a society of developers. [2, 3] These observations rely on developer descriptions; actual implementation quality was not verified.

## 2. Outcomes, not dialogue length, make a compelling simulation

If our editorial desk were designing a synthetic village experiment, we would approach it as follows:

- AI resident A stores food because of a poor harvest.
- Resident B discovers the stockpile, remembers lending food to A according to the records, and asks for repayment.
- The player speaks with one resident or proposes a village-wide ration policy.
- The engine checks actual resource quantities and ownership, executes only possible transfers, and records relationship values and events.

Even a splendid NPC speech loses its effect if it transfers food that does not exist or sells an item already gone. Tryll Colony's developer statement that only game code changes simulation state is particularly useful. [3] The model expresses intent; verifiable rules constrain the final effect.

## 3. Start with a small experiment

Not every game supports the same test. In a title where autonomous residents can be observed, try three 15-minute tests:

| Experiment | Observe |
|---|---|
| Watch without issuing commands | Do NPCs interact and generate events? |
| Intervene in one resident's goal or relationship | Does the intervention affect later steps, not just immediate behavior? |
| Request a nonexistent item or impossible action | Does the game preserve the rules of its world? |

Record the observed event, possible cause, player intervention and actual state change separately. If promises are only dialogue and world state never changes, that is not yet a robust simulation of action.

## 4. Not every one of 100 NPCs needs to speak

In a hypothetical implementation, if each of 100 NPCs calls a model once per minute, that is 6,000 calls per real-world hour. If calls are limited to NPCs with meaningful events, averaging once every ten minutes each, the example becomes 600 calls. Costs and experience vary with actual tokens, price and activity frequency; this is illustrative only.

Running models locally may reduce service-operator call costs but imposes hardware constraints. Cloud AI enables lower-spec devices but introduces latency, per-call costs and service interruption risks. Anywhere RPG's developer explains map-generation limits and optional additional paid capacity. [4]

The attraction of AI simulation is not unlimited stories in themselves. It is the moment yesterday's player decision comes back today as another character's action. When choosing the next game, look beyond flashy generated dialogue to whether **memory, relationships and world-state changes are connected**.

*Independent analysis based on public research and developer descriptions. The games described were not purchased, installed or played for this review.*
