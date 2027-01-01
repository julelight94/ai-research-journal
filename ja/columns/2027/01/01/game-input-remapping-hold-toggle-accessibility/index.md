---
title: "ゲームのボタン割り当て変更と長押し不要設定は別の機能"
description: "操作の位置と入力方法を分け、購入前のアクセシビリティタグと安全な体験版の確認に役立てる。"
permalink: "/ja/columns/2027/01/01/game-input-remapping-hold-toggle-accessibility/"
category: "ゲーム機器ガイド"
section: "life"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/game-input-remapping-hold-toggle-accessibility/"
image: "/assets/images/game-input-remapping-hold-toggle-accessibility-ja.svg"
image_alt: "長押し: 押し始め回数 8, 保持の要件 32 s. トグル: 押し始め回数 16, 保持の要件 0 s. 架空の8回操作・実測ではない"
image_caption: "架空の8回操作・実測ではない"
date: 2027-01-01 18:35:00 +0900
sources:
  - title: "Accessible Games Initiative — Resources for Tag Implementation"
    url: "https://accessiblegames.com/resources-for-tag-implementation/"
    note: "AGI公開基準、割り当て・長押し・連打。"
  - title: "Microsoft — Xbox Accessibility Guideline 107: Input (archived)"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107"
    note: "保存版XAG 107：位置、時間、複雑性。"
  - title: "Valve — Steamworks: Getting Started for Players"
    url: "https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_players"
    note: "Steam Inputの状況別アクションセット。"
---

ゲームのボタンを変更できることと、長押ししなくてよいことは別の機能だ。押しやすい場所へ移しても、保持や短時間に連続入力する条件が残ることがある。アクセシビリティ説明では位置・時間・入力順序を分けよう。

## 購入前に見るタグ

Accessible Games Initiative（AGI）の公開基準は、デジタル入力のBasic Input Remappingと、デジタル・アナログ操作を行動別に変更するFull Input Remappingを区別する。どちらもメニュー操作や予約済みシステム入力に例外がある。プリセットだけ、あるいはシステム側の変更だけでは基本基準を満たさない。

Playable without Button Holdsは進行に必要なデジタル長押しの代替を求め、単押しやトグルなどが例にある。連続アナログ操作は例外。Playable without Rapid Button Pressesは連打や時間制限付き連続入力を回避する機能で、同時入力すべてをなくす意味ではない。[1]

Microsoftの保存版XAG 107も位置変更だけでは保持時間や複雑さが解消されない場合を説明する。Steam Inputは対応ゲームで状況別アクションセットを利用でき、メニューとプレイで割り当てが異なることもある。[2][3]

## 架空の操作量を比較

地図表示を4秒ずつ8回行うとする。長押し方式は押している間表示、トグル方式は離しても表示が続き、再度押して閉じる。両方とも表示32秒、他の操作は除外する。

| 方式 | 押し始め回数 | 必要な保持時間 |
|---|---:|---:|
| 長押し | 8回 | 32秒 |
| トグル | 16回 | 0秒 |

トグルは保持不要だがこの例では押す回数が2倍。0秒とは指定された保持時間が不要という意味で、物理的なタップ時間がゼロということではない。使いやすさは個人や機器で異なる。架空の計算であり、疲労や実際のゲームの測定ではない。



## 体験版や安全な練習メニューで確認

1. 対応プラットフォームと機器のタグを確認。割り当て設定で必要な行動を別のボタンに移せるか、案内と実動作が一致するかを見る。
2. トグル、単押しなど長押し代替があるかを確認。短い地図表示のような安全な操作を開始・終了する。メニューを開閉した後も状態とキャンセル入力を確認する。
3. ゲーム内設定を優先し、プラットフォームの割り当てを同時に変更しない。元の設定を記録して戻せるようにする。公式対応かつ規則で許可された機能のみ利用し、反復自動化や外部マクロは避ける。

購入前に必要な機能が必須進行部分にも適用されるかを確認し、体験できない場面は公式サポートや開発者案内を参照しよう。ゲーム全体のアクセシビリティ認証ではなく、不快な操作を繰り返す必要はない。
