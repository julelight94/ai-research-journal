---
layout: localized-post
lang: ja
translation_of: /columns/2026/12/30/javascript-monthly-subscription/
permalink: /ja/columns/2026/12/30/javascript-monthly-subscription/
title: "初めてのJavaScript：変数で毎月のサブスク料金を計算しよう"
description: "const、let、数値と文字列を学び、月額・年額を計算する小さなコードを実行する。"
date: 2026-12-30 23:25:00 +0900
category: "プログラミング入門"
section: life
image: "/assets/images/javascript-monthly-subscription-ja.svg"
image_alt: "仮想料金12,000、7,900、4,500ウォンの合計24,400ウォン/月。12か月分292,800ウォンの計算。"
image_caption: "編集部の学習用合成例。実際のサービス料金や契約情報を使っていない。"
sources:
  - title: "MDN — JavaScript Guide: Grammar and types"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types"
    note: "変数宣言、初期化、型に関する公開技術資料。2026年12月30日確認。"
  - title: "MDN — const"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const"
    note: "constで宣言した識別子は再代入できない。"
  - title: "MDN — Addition (+)"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Addition"
    note: "数値加算と文字列連結の違い。"
  - title: "MDN — Number"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number"
    note: "Numberによる文字列の数値変換と整数の確認。"
---
JavaScriptを初めて学ぶなら、画面に出る数値がどう生成されるか追ってみよう。複雑なウェブサイトの代わりに月額と年額のサブスク料金を計算する小さなプログラムを作れば、変数、足し算、掛け算を練習できる。

料金はすべて韓国ウォン（KRW）の架空の学習用数値である。実際のサービス価格や個人の支払履歴は必要ない。

**すぐ試したい場合は[練習用サブスク計算機]({{ '/tools/subscription-calculator/' | relative_url }})（韓国語UI）を開こう。** 入力はブラウザー内で計算し、外部への送信や保存を行わない。

## 1. 変数は値に名前を付ける

動画12,000ウォン、音楽7,900ウォン、クラウド4,500ウォンと仮定する。名前を付けると各数値の意味を区別しやすい。

```js
{
  const video = 12000;
  const music = 7900;
  const cloud = 4500;

  const monthly = video + music + cloud;
  const yearly = monthly * 12;

  console.log(monthly); // 24400
  console.log(yearly);  // 292800
}
```

Chrome、Edge、Firefoxの開発者ツールでConsoleを開いて入力しよう。デスクトップ版は通常開発者ツールを提供するが機器・ブラウザーでメニューやショートカットは異なる。出所や動作の分からないコードをコンソールで実行しない。

- `const video = 12000;` は`video`という名前に数値12000を設定する。
- `+` は足し算。
- `*` は掛け算。
- `console.log()` は括弧内の値をコンソールに表示する。
- `//` 以降は人向けコメントで実行されない。

`const`で宣言した名前は再代入できない。中括弧は変数の範囲をブロック内に限定し、例を繰り返す際の名前の衝突を減らす。[1][2]

月24,400ウォン×12か月＝年292,800ウォン。同条件が12か月続き、割引・税・値上げがないという単純な仮定だ。

## 2. 変化する値にはlet

クラウドを解約する例を考えよう。サービス価格そのものではなく、どのサービスを含めるかを変える。

```js
{
  const video = 12000;
  const music = 7900;
  let cloud = 4500;

  console.log(video + music + cloud); // 24400

  cloud = 0;
  const monthly = video + music + cloud;

  console.log(monthly);       // 19900
  console.log(monthly * 12);  // 238800
}
```

`let`で宣言した`cloud`には後で0を代入できる。一方、ここで変更不要な`video`と`music`には`const`を使う。違いは名前の再代入可否であり、オブジェクトなど複合値が常に不変になるわけではない。[1][2]

## 3. 数字に見える文字列を区別

ウェブページの入力欄の値は文字列として読み取られることがあり、そのまま足すと予想外の結果になる。

```js
{
  const videoInput = "12000";
  const musicInput = "7900";

  console.log(videoInput + musicInput); 
  // "120007900" : 数値の加算ではなく文字列の連結。

  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 19900
}
```

引用符付きの`"12000"`は文字列、引用符なしの`12000`は数値だ。文字列を含む`+`は連結になる場合がある。`Number()`で数値として解釈できる文字列を数値に変える。[3][4]

注意点：`Number("")`は0、変換できない文字列は`NaN`になりうる。費用計算の入力は空欄、数字以外、許容範囲を確認する。この練習計算機は0〜9,999,999の整数だけを受け付ける。

## 4. 三つの練習

先に計算や実行をしてから答えを確認しよう。

### 練習1：サービスを追加

動画12,000、音楽7,900、クラウド4,500ウォンにニュース3,000ウォンを追加する。月額・年額を変数に入れて表示しよう。

### 練習2：変化する値

クラウド4,500ウォンを止め、動画・音楽・ニュースだけを残す。`let`でクラウドを0に変更し、月額差を計算する。

### 練習3：文字列変換

月額合計はいくらか。`Number()`で変換して加える。

```js
const videoInput = "10000";
const musicInput = "2500";
```

## 解答・解説

**練習1**

```js
{
  const video = 12000;
  const music = 7900;
  const cloud = 4500;
  const news = 3000;
  const monthly = video + music + cloud + news;
  console.log(monthly);      // 27400
  console.log(monthly * 12); // 328800
}
```

月27,400ウォン、年328,800ウォン。

**練習2**

```js
{
  const video = 12000;
  const music = 7900;
  const news = 3000;
  let cloud = 4500;
  const before = video + music + cloud + news;

  cloud = 0;
  const after = video + music + cloud + news;
  console.log(after);            // 22900
  console.log(before - after);   // 4500
}
```

月22,900ウォン、以前より月4,500ウォン少ない。

**練習3**

```js
{
  const videoInput = "10000";
  const musicInput = "2500";
  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 12500
}
```

連結した文字列`"100002500"`ではなく数値12,500が表示される。

## 次の練習

[サブスク計算機]({{ '/tools/subscription-calculator/' | relative_url }})（韓国語UI）で初期値を変え、月額・年額の結果を見よう。入力を数値に変換、合計、画面表示する基本構造は計算機の実際の動きでもある。

AIに説明を求めてもよいが、まず出力を予測し実行結果と比較したい。目的は長いコードを書くことではなく、どの値がいつ変わるか説明できるようになることだ。

*独立編集部の無料学習例。特定のサブスク料金・節約額は保証しない。*
