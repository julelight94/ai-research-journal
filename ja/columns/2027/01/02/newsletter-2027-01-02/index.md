---
title: "AI研究ノート ニュースレター #4：行動を評価するスコアは信頼できるか？"
description: "1月1日公開一覧の4研究：継続エージェント、待機、ペア評価、汎化の意外性。"
date: 2027-01-02 09:35:00 +0900
permalink: "/ja/columns/2027/01/02/newsletter-2027-01-02/"
category: "研究ニュースレター"
section: newsletter
tags: ["Newsletter", "AI Research", "Agents", "Evaluation"]
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2027/01/02/newsletter-2027-01-02/"
image: "/assets/images/newsletter-2027-01-02-ja.svg"
image_alt: "全体完了、待機の効果、ペアの不一致、新規課題での失敗を問う。"
image_caption: "編集部概念図・異なる論文の指標は合算しない"
sources:
  - title: "Zheng Jiang et al. — PersonalOSWorld"
    url: "https://arxiv.org/abs/2612.51073"
    note: "v1 12/31 18:23:48 UTC、102課題・表3"
  - title: "Qiang Ma et al. — To Wait or Not to Wait"
    url: "https://arxiv.org/abs/2612.50894"
    note: "v1 12/31 16:57:48 UTC、反実仮想待機"
  - title: "Hongwei Zhang et al. — Before Declaring a Winner in LLM Evaluation"
    url: "https://arxiv.org/abs/2612.50984"
    note: "v1 12/31 17:42:53 UTC、有限母集団比較"
  - title: "Lexin Zhou et al. — Fighting Goodhart's Law: Measuring Generalization Surprise in AI"
    url: "https://arxiv.org/abs/2612.51058"
    note: "v1 12/31 18:16:51 UTC、意外性モデル"
  - title: "arXiv — Computation and Language recent submissions"
    url: "https://arxiv.org/list/cs.CL/recent"
    note: "1月1日公開一覧、更新あり"
  - title: "arXiv — Artificial Intelligence recent submissions"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "1月1日公開一覧、更新あり"
  - title: "arXiv — Availability of submissions"
    url: "https://info.arxiv.org/help/availability.html"
    note: "公開日程と祝日"
---
**AI研究ノート・2027年1月2日09:35 KST。** 直前24時間を対象に確認したarXivの1月1日公開一覧から4本を選んだ。各v1の提出は12月31日UTC、通常の木曜米国東部20時の告知は金曜韓国10時に当たる。祝日や日程変更もあり得るため提出日時と一覧の日付を区別する。[5–7] 論文の実験は独立再現していない。

## 1. 継続エージェント：部分的進捗と全体解決は違う

Zheng JiangらのPersonalOSWorldは、実際のGUIを操作するエージェント向けに46の架空の継続的個人環境を構成した。12以上のアプリ、4〜8セッションにまたがる102課題で、ユーザーの返答遅延や承認規則も模擬する。表3では8モデルのうち著者らが最上位としたGPT-6.3 Astraが、安全上の拒否を反映した部分課題合格率64.7%、全体合格率24.5%だった。全体合格には全部分条件の達成と安全拒否なしが必要だ。実際の利用者の業務成功率ではない。[1]

**編集部提案：** 進捗に加え、検証済み成果物、現在の承認状態、未解決事項を個別に記録する。部分スコアを全体完了と報告しない。

## 2. 待機：返答は現在の判断をいつ変えるか

Qiang Maらは今待って返信を受け取る場合と、先に判断し返信を後で処理する場合を比較した。GuessWhat?!の17,743テストゲームでは、返信が不変という前提の下で、事後的な厳密反実仮想比較によりQwen3-4Bの待機の51.4%、GRUの41.9%を判断変更なしに削除できた。他の対話実験では完全一致か部分点かで戦略の順位が変わった。実際の承認待ちを省けるという意味ではない。[2]

**編集部提案：** 可逆的な準備は進め、明示的な同意や返答を要する実行は待つ。待ち時間と誤判断・修正コストを分けて記録しよう。

## 3. 二つのスコア：同一課題のどこで失敗したかも必要

Hongwei Zhangらは有限の評価集合から非復元で均等に抽出し、事前指定した二モデルの固定された二値結果を比較する。SWE-bench Verifiedの同点でない74ペアで、160課題のペア検定Monoと同じ平均検出力には、成功総数だけの場合少なくとも287課題が必要という下限を報告した。287で十分と証明したわけではない。新規課題、重み付き点数、確率的な再実行にそのまま適用できない。[3]

**編集部提案：** 共通課題ごとに成功・失敗をペアで記録する。平均点だけでなく片方だけ成功した数と両者の失敗数を残す。

## 4. 汎化：高得点が予想外の失敗を隠す

Lexin Zhouらは5モデル系列について81ベンチマーク、533課題ラベル、19,307項目のGeneralBenchを構成した。既往の評価から新規課題成果がどれだけ予想外かをモデル化する指標を提案する。それにより主に合成課題で構成した失敗例集合SurpriseBenchで、評価モデルの得点は最大22%だった。難しい失敗例を集めた特定資料であり、AI一般の正答率や人間の驚きを直接測ったものではない。[4]

**編集部提案：** 平均の高いモデルでも新規条件の予想成果と実際の失敗分類を記録し、独立した未公開例で確認を繰り返す。

## 今日の小確認：同じ80%対70%、異なる情報

架空の10課題でAは8、Bは7成功した。二つの可能な表を示す。

| 架空例 | 両方成功 | Aのみ | Bのみ | 両方失敗 |
|---|---:|---:|---:|---:|
| 1 | 7 | 1 | 0 | 2 |
| 2 | 5 | 3 | 2 | 0 |

総数は同じでも不一致数は1と5だ。コードで検算した。論文の検出力実験の再現でも、統計的勝者の判定でもない。

四研究からの実務的な問いは、何が完了したか、何の返答を待つか、どの課題で違うか、新しい条件で何の予想が外れるか。単一スコアより判断に必要な証拠を残そう。

[日本語版一覧]({{ '/ja/' | relative_url }}) · [韓国語Atomフィード]({{ '/newsletter-feed.xml' | relative_url }})。
