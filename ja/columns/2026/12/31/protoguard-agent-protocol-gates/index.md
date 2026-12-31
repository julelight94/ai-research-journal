---
title: "AIエージェントはなぜ承認前に動くのか？ ProtoGuardと状態遷移の実験"
description: "ProtoGuardの形式的な通信規則を読み、承認前の公開試行を遮断する小さな状態機械を検算する。"
date: 2026-12-31 19:39:00 +0900
permalink: "/ja/columns/2026/12/31/protoguard-agent-protocol-gates/"
category: "研究解説"
section: "ai"
layout: "localized-post"
lang: "ja"
translation_of: "/columns/2026/12/31/protoguard-agent-protocol-gates/"
image: "/assets/images/protoguard-agent-protocol-gates-ja.svg"
image_alt: "下書き、検証、人の承認、公開可能、公開済みの順序。検証失敗・拒否・タイムアウトは停止になる。"
image_caption: "編集部独自の状態遷移概念図。原論文の図や実装ではない。"
sources:
  - title: "Tzu-Chun Chen et al. — ProtoGuard: Safe and Token-Efficient LLM Agent Interaction Through Formal Protocols"
    url: "https://arxiv.org/abs/2612.48936"
    note: "arXiv v1、2026-12-30 17:33 UTC提出。"
  - title: "Chen et al. — Full text, §§3–5 and 6"
    url: "https://arxiv.org/html/2612.48936v1"
    note: "形式通信、実行時制御、実験条件・制約、2026-12-31確認。"
---
個々のAIエージェントが役割を果たしても、チーム全体の実行順序が安全とは限りません。検証結果が遅れたり、別のエージェントが求められていない判断を完了と解釈したりします。Tzu-Chun Chenらが2026年12月30日17:33 UTCに提出したProtoGuard論文は、通信規則の形式化と実行時の強制によってこの問題を扱います。[1]

## 1. 役割の説明から通信契約へ

ProtoGuardは多者間セッション型（MPST）を用いて、複数の役割のメッセージと順序を全体プロトコルとして表現します。LLMが起草した仕様を形式的に検証し、役割ごとの契約に分解します。実行時にはその契約で配信前の許可可否を調べ、実行可能な操作を持つ役割をスケジュールします。待つよう指示することと、実際の制御経路で配信・実行を止めることは異なります。[2, §3–4]

四つのベンチマークと四つのモデルを等しく重み付けした目標完了率（GCR）は、役割ごとの指示だけのC1では4.1%、形式契約・配信制限・スケジュールを含むC5では98.9%でした。評価基準に基づく研究結果であり、全業務の正確性や本番サービスの成功率ではありません。実行時のトークンと時間の分析では一度作成して再利用したプロトコル構築工程を除いています。[2, §5.1–5.2] 別のデータやモデルには別途検証が必要です。

## 2. 架空の編集作業を状態で表す

これは研究の再現や本番サービスではなく、編集部独自の教育例です。調査役が下書きを提出し、検証役が合格か失敗を通知します。合格後に限り、権限を持つ人が承認または拒否します。承認後に限り公開役が公開済みへ遷移できます。終端以外の状態で時計がタイムアウトを通知すると停止します。

| イベント | 許可される状態 | 結果 |
|---|---|---|
| researcher / submit | draft | review |
| verifier / pass または fail | review | approval または stopped |
| human / approve または deny | approval | ready または stopped |
| publisher / publish | ready | published |

役割とイベントの両方を条件にするので、公開役からの承認メッセージは有効になりません。許可されないイベントは状態を変えません。以下は実際の公開や外部リクエストを行わず、文字列の状態だけ変更するPython模型です。

```python
T = {
    ("draft", "researcher", "submit"): "review",
    ("review", "verifier", "pass"): "approval",
    ("review", "verifier", "fail"): "stopped",
    ("approval", "human", "approve"): "ready",
    ("approval", "human", "deny"): "stopped",
    ("ready", "publisher", "publish"): "published",
}
def run(events):
    state = "draft"
    for actor, event in events:
        if state in ("stopped", "published"):
            break
        if (actor, event) == ("clock", "timeout"):
            state = "stopped"
        else:
            state = T.get((state, actor, event), state)
    return state

draft = [("researcher", "submit")]
passed = draft + [("verifier", "pass")]
publish = ("publisher", "publish")
assert run(draft + [publish]) == "review"
assert run(passed + [publish]) == "approval"
assert run(passed + [("human", "approve"), publish]) == "published"
assert run(draft + [("verifier", "fail"), publish]) == "stopped"
assert run(passed + [("clock", "timeout"),
                     ("human", "approve"), publish]) == "stopped"
assert run(passed + [("publisher", "approve"), publish]) == "approval"
assert run(passed + [("human", "deny"), publish]) == "stopped"
print("7 checks passed")
```

七つのassertを実際にPythonで実行し、すべて合格しました。例えば検証合格後に未承認のままpublishを試すとapprovalに留まり、タイムアウト後の遅い承認はstoppedのままです。七つの選定事例の結果であり、あらゆる分散実行の形式的証明ではありません。

## 3. 状態遷移と事実確認は別の問題

この表とコードはMPSTツールやProtoGuard実装ではありません。入力される役割名が信頼できることも仮定しています。本番では人の身元・権限、下書きIDとバージョン、承認範囲、タイムアウト、再試行・重複、永続化された状態を個別に検証する必要があります。公開APIには強制チェックを通った経路だけがアクセスできるようにし、副作用が発生したか記録します。外部ツールを迂回して呼べる悪意あるエージェントがいれば、この模型の仮定は崩れます。

研究も通信仕様への準拠と生成内容の意味的正確性を区別しています。[2] 検証役が誤った事実を合格にし、人が誤った範囲を承認すれば、順序が正しくても結果は誤ることがあります。形式規則は事実・権限の確認や復旧可能な実行記録を補完するもので、代替ではありません。

まず取り消しにくい操作を一つ選び、前提条件、拒否・タイムアウトの終了経路を定義しましょう。正常経路だけでなく早すぎる実行、誤った役割の承認、遅延応答から試せます。
