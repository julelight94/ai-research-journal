---
title: "AIの質問を減らしてよい？答えの予測より先に確認すること"
description: "人と模擬ユーザーの回答研究を基に、質問効率と実際の承認を分けてテストする。"
permalink: "/ja/columns/2027/01/01/ai-clarifying-questions-approval-first/"
category: "研究解説"
section: "ai"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/ai-clarifying-questions-approval-first/"
image: "/assets/images/ai-clarifying-questions-approval-first-ja.svg"
image_alt: "仮想の依頼100件. 承認が必要20件; 効率化候補80件. 順位だけで削減: 下位25件を除外, 承認質問10件を欠落. 承認を先に分離: 下位25件を除外, 承認質問20件を維持."
image_caption: "独立した架空テスト・研究データではない"
date: 2027-01-01 08:35:00 +0900
sources:
  - title: "Zihan Chen et al. — Asking or Confirming? How People and Simulated Users Answer AI Agents' Clarifying Questions"
    url: "https://arxiv.org/abs/2612.49042"
    note: "2026-12-30 v1、working paper。"
  - title: "Zihan Chen et al. — Full paper (PDF), arXiv:2612.49042"
    url: "https://arxiv.org/pdf/2612.49042"
    note: "表1・2、本文、質問と呼び出しの区別。"
---

ユーザーが推薦された最初の選択肢をよく選ぶなら、AIの質問を減らしてよいだろうか。異なる回答の確率は質問の価値の一部を示すが、実行の承認を決めるものではない。二つを別に評価しよう。

## 1. 人は選択肢の外にも出る

Zihan Chen、Di Zhu、Zixuan Li、Lei Nico Zhengの2026年12月30日付working paperは公開ログSWE-chatとAgent Arenaの単一選択質問21,289件を分析した。表1では開発者側11,026問・443人、一般ユーザー側10,263問・2,838人。一部の開発者はリポジトリを個人の代理識別子にしたため、全員を特定した人数ではない。

| 結果 | 開発者 | 一般 |
|---|---:|---:|
| 最初の提案に同意 | 59% | 33% |
| 別の回答へ変更 | 31% | 46% |
| 未解決 | 10% | 21% |

クリックだけでなく入力内容も分類し、未解決には無回答も含む。別の標本では選択肢をクリックせず入力または無回答だった割合は開発者17%、一般34%だったが、ユーザー役のClaude三モデルは最大4%。標本は質問ツール呼び出し1,200回で、全体比率ではない。ログ間で人・作業・ツールが異なり、因果関係や普遍的傾向は断定できない。

## 2. 異なる回答と承認を分ける

論文のオフライン順位評価では、異なる回答の見込みが低い下位25%の呼び出しを除く仮定でも、方向を変える回答が含まれる呼び出しの91%（開発者）、85%（一般）が残った。これは**ツール呼び出し単位**の回答指標で、作業成功・権限・安全性の測定ではない。最初の選択肢がよく選ばれても、削除や外部送信の許可にはならない。

下書きの段落順は許可範囲内で変更しやすいが、外部公開や不可逆に近い変更は影響と承認条件を先に確認する。質問削減はその次だ。

## 3. 仮想の100件でテスト

100件中20件は架空の方針で明示承認が必要、80件は許可範囲内の可逆な低リスク作業とする。下位25呼び出しに承認対象10件を意図的に置く。研究データではなく編集部の反例だ。順位だけで削減すると承認質問10件を欠く。承認対象20件を先に保護して残り80件から25件を除けば、どちらも質問候補75件だが承認対象20件はすべて残る。

```python
# 100 synthetic requests: 20 approval-required cases
risk = set(range(20))
# Lowest score first: 10 high-stakes + 90 other/later cases
order = list(range(10)) + list(range(20, 100)) + list(range(10, 20))
naive_skip = set(order[:25])
safe_skip = set([i for i in order if i not in risk][:25])
assert len(naive_skip) == len(safe_skip) == 25
assert len(naive_skip & risk) == 10
assert not (safe_skip & risk)
assert len(risk - safe_skip) == 20
print("4 checks passed")
```

Python 3で四つの検査を実行した。集合の比較だけで、実際の操作や安全保証ではない。低リスクでも必要情報が不足し権限が不明なら質問する。

## 4. 評価チェック

- 最初の選択肢を選ぶ規則や固定回答率を基準にし、模擬ユーザーの自由入力、拒否・無回答、別選択を分けて評価。
- 影響、可逆性、承認要否を先に分類し、順位判断と承認を分離する。
- 低リスク質問の削減は複製環境で試し、結果精度、再作業、質問数を測る。
- 必須承認なしの実行、沈黙を承認扱い、自由回答の無視を失敗にする。呼び出し単位と質問単位を区別する。

質問は情報収集と許可範囲確認の手段でもある。承認と影響を先に判断し、その範囲で回答予測を利用しよう。原文は2027年1月1日に確認した。
