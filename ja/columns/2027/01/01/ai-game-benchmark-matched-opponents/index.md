---
title: "AIゲームの順位は対戦相手で逆転する：共通相手による評価"
description: "AI-Esport BenchのBase-H補正を読み、異なる相手構成による比較の危険を架空の勝敗行列で確認する。"
date: 2027-01-01 03:41:00 +0900
permalink: "/ja/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
category: "研究解説"
section: "ai"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/01/ai-game-benchmark-matched-opponents/"
image: "/assets/images/ai-game-benchmark-matched-opponents-ja.svg"
image_alt: "仮想例：異なる相手ではA90%、B60%。易しい・強い相手を同数にするとA60%、B80%で逆転。"
image_caption: "編集部作成の架空勝率図。論文の順位点や実ゲーム測定ではない。"
sources:
  - title: "Chuyu Ma et al. — Return to the Rules: Black-Box LLMs Synthesizing Self-Evolving White-Box Decision Strategies on AI-Esport Bench"
    url: "https://arxiv.org/abs/2612.49047"
    note: "arXiv:2612.49047 v1、2026-12-30 18:29 UTC提出、プレプリント。"
  - title: "Ma et al. — Full text, §5.1, §6.1, §7 and Appendices D, F"
    url: "https://arxiv.org/html/2612.49047v1"
    note: "Base-H、方策不具合と評価限界。2027-01-01確認。"
---
ゲームAIの点数が高ければ必ず強い方策でしょうか。対戦相手の構成が違えば順位の意味も変わります。Chuyu Maらが2026年12月30日18:29 UTCに提出したAI-Esport Benchのプレプリントは、共通相手評価でこれを示しました。[1]

## 1. Base-Hで点数の条件を揃える

研究のLLMコーディングエージェントは開発時にルールコードを記述・練習・修正し、最終評価では固定方策がLLMを呼ばずにプレイします。Hearthstone Battlegroundsの2集団に属する固定方策16個を、同じヒューリスティックボット7席と対戦させるBase-Hで比較しました。8ヒーロー×未使用シード64個、方策当たり512試合です。[2, §6.1、付録F]

元の集団内の順位と比べ、集団内56組中55組は順序維持、集団間64組中12組は逆転しました。そのうち11組の報告された差の信頼区間は0を含みません。1～8点の順位点であり、一般的な勝率や絶対的な実力ではありません。[2] 基準ボットは開発中に使用可能で1種類、参加者ごとの開発は1回でした。固定方策と深層強化学習（DRL）相手の独立最終試験もありません。引用版はプレプリントで、普遍的順位の根拠にはしません。

## 2. 相手の違いだけで結果が逆転する

論文の再現や実ゲームではなく編集部独自の架空勝敗行列です。AとBを易しい相手・強い相手にそれぞれ同じシード番号0～9で評価したと仮定します。コード内の閾値で架空の10勝敗を作ります。

| 方策 | 易しい相手の勝利 | 強い相手の勝利 | 等重み統合 |
|---|---:|---:|---:|
| A | 9/10 | 3/10 | 12/20 = 60% |
| B | 10/10 | 6/10 | 16/20 = 80% |

Aは易しい相手のみ、Bは強い相手のみを公表すると90%対60%でAが上位。両方を10試合ずつ入れるとA60%、B80%でBが上位です。いずれの相手条件でもBが上回ります。相手構成だけで比較方向が逆転します。

```python
wins = {"A": {"easy": 9, "strong": 3},
        "B": {"easy": 10, "strong": 6}}

def rate(policy, opponents):
    trials = [int(seed < wins[policy][opponent])
              for opponent in opponents for seed in range(10)]
    return 100 * sum(trials) / len(trials)

raw = (rate("A", ["easy"]), rate("B", ["strong"]))
matched = (rate("A", ["easy", "strong"]),
           rate("B", ["easy", "strong"]))
assert raw == (90, 60)
assert matched == (60, 80)
assert raw[0] > raw[1] and matched[0] < matched[1]
assert all(rate("B", [o]) > rate("A", [o])
           for o in ["easy", "strong"])
print(raw, matched)
```

Pythonで実行し四つのassertが全て合格しました。架空の10例は実ゲーム性能や統計的信頼度を示す標本ではなく、相手の重みを説明する決定的計算です。共通相手だけで全プレイスタイルの順位も保証できません。

## 3. ゲーム評価表に追加したい項目

- 方策・基準相手の版、マップ、ヒーロー、初期条件を記録します。開発で使っていない評価シードを確保し、同じ相手とシードで比較します。
- 元の集団順位と共通相手得点を分けます。実ユーザー分布で重み付けする場合は根拠を明記し、差の不確実性と標本数を報告します。
- 終了やエラーログだけでなく意味のあるゲーム行動を確認します。論文では購入はするが配置を省略し、2集団80,640試合を空の盤面で終えても例外が発生しない方策を報告しています。[2, §5.1、付録D] 主要行動回数と合法行動の可能性を別々に監査します。
- 共通相手も一試験条件です。強さやスタイルの異なる固定相手、人間中心のプレイテストを追加します。

コードと図は数値比較例で、実ゲームのボットを実行・配布しません。得点だけでなく、誰とどの条件で戦ったかを先に揃えることが重要です。
