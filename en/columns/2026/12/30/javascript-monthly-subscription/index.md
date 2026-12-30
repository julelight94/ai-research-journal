---
layout: localized-post
lang: en
translation_of: /columns/2026/12/30/javascript-monthly-subscription/
permalink: /en/columns/2026/12/30/javascript-monthly-subscription/
title: "Your first JavaScript program: calculate monthly subscriptions with variables"
description: "Learn const, let, numbers and strings, then run a small example to calculate monthly and annual costs."
date: 2026-12-30 23:25:00 +0900
category: "Beginner coding"
section: life
image: "/assets/images/javascript-monthly-subscription-en.svg"
image_alt: "Add fictional subscription costs of KRW 12,000, 7,900 and 4,500 to get 24,400 per month; multiply by 12 for 292,800 per year."
image_caption: "Original editorial teaching illustration; synthetic prices, no real service prices or subscription records."
sources:
  - title: "MDN — JavaScript Guide: Grammar and types"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types"
    note: "Public technical documentation on declaring, initializing and typing variables; checked December 30, 2026."
  - title: "MDN — const"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const"
    note: "A const identifier cannot be reassigned."
  - title: "MDN — Addition (+)"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Addition"
    note: "Numeric addition versus string concatenation."
  - title: "MDN — Number"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number"
    note: "Using Number to convert strings to numbers and check integers."
---
If you are new to JavaScript, follow how a number appearing on screen is produced. Instead of building a complex website, make a small program that calculates monthly and annual subscription costs. You will practice variables, addition and multiplication.

All prices in this article are hypothetical teaching values in South Korean won (KRW). No real service prices or personal payment history are requested.

**Want to try it immediately? Open the [practice subscription calculator]({{ '/tools/subscription-calculator/' | relative_url }}) (Korean-language interface).** The page calculates inputs in your browser and does not send or save them.

## 1. A variable gives a value a name

Assume video costs KRW 12,000, music 7,900 and cloud storage 4,500. Naming the values helps distinguish them.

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

Open the developer Console in Chrome, Edge or Firefox and follow the code. Desktop browsers generally offer developer tools, but menus and shortcuts vary by browser/device. Never run console code of unknown origin or behavior.

- `const video = 12000;` assigns the numeric value 12000 to the name `video`.
- `+` adds two numbers.
- `*` multiplies.
- `console.log()` displays its argument in the console.
- Text after `//` is a comment for humans and is not executed.

A name declared with `const` cannot later be reassigned. Curly braces scope the example variables within the block and help avoid name collisions when repeating examples. [1][2]

KRW 24,400 per month × 12 months = KRW 292,800. This assumes all subscriptions continue under the same conditions for twelve months, without discounts, taxes or price changes.

## 2. Use let for values that change

Imagine canceling cloud storage. Instead of changing the prices themselves, change which services are included.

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

The `let` variable `cloud` can later be assigned zero. We use `const` for `video` and `music` because those numbers do not need to change here. The distinction is whether the name can be reassigned, not that complex values such as objects necessarily become immutable. [1][2]

## 3. Distinguish strings that look like numbers

An input field on a web page may provide text. Adding those values can produce unexpected results.

```js
{
  const videoInput = "12000";
  const musicInput = "7900";

  console.log(videoInput + musicInput); 
  // "120007900" : concatenated strings, not numeric addition.

  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 19900
}
```

The quoted `"12000"` is a string; unquoted `12000` is a number. In JavaScript, `+` involving a string may concatenate strings. Use `Number()` to convert valid numeric strings to numeric values. [3][4]

Be careful: `Number("")` produces zero, and text that cannot be converted may produce `NaN`. Payment/cost inputs need validation for empty values, nonnumeric characters and allowed ranges. This practice calculator accepts integers from 0 to 9,999,999 only.

## 4. Three small exercises

Calculate or run them before looking at the solutions.

### Exercise 1. Add a new service

Add a news subscription costing KRW 3,000 to video (12,000), music (7,900) and cloud (4,500). Print the monthly and annual costs using variables.

### Exercise 2. A changeable value

Cancel cloud storage (4,500), retain video, music and news. Use `let` to change cloud to zero and calculate the difference in monthly costs.

### Exercise 3. String conversion

What is the monthly sum of these inputs? Convert with `Number()` before adding.

```js
const videoInput = "10000";
const musicInput = "2500";
```

## Answers and explanations

**Exercise 1**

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

KRW 27,400 monthly, 328,800 annually.

**Exercise 2**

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

KRW 22,900 monthly, 4,500 less than before.

**Exercise 3**

```js
{
  const videoInput = "10000";
  const musicInput = "2500";
  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 12500
}
```

The output is the number 12,500, not the concatenated string `"100002500"`.

## Next practice

[Open the subscription calculator]({{ '/tools/subscription-calculator/' | relative_url }}) (Korean-language interface). Change the default sample values to see the monthly and annual results. Converting inputs into numbers, summing them and displaying results is also the calculator's actual basic structure.

You can ask AI to explain the code, but first predict the output and compare it with what you observe. The goal is not to write lengthy code; it is to explain which values change and when.

*Independent, free editorial learning example. No specific subscription prices or savings are guaranteed.*
