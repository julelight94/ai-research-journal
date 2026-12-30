---
title: "처음 만드는 JavaScript: 변수로 한 달 구독료 계산하기"
description: "기초 문법 const, let, 숫자와 문자열을 배운 뒤 월 구독료·연간 비용을 계산하는 작은 예제를 직접 실행한다."
date: 2026-12-30 23:25:00 +0900
permalink: /columns/2026/12/30/javascript-monthly-subscription/
category: "코딩 입문"
section: life
life_topic: "가전·IT"
image: "/assets/images/javascript-monthly-subscription.svg"
image_alt: "가상 구독료 12,000원, 7,900원, 4,500원을 더해 월 24,400원으로 계산하고 12개월을 곱해 292,800원으로 환산하는 JavaScript 변수 예시 도표"
image_caption: "편집부 제작 · 실제 서비스 요금이나 구독 정보를 사용하지 않은 학습용 합성 계산 예제."
mid_article_ads: true
tags:
  - JavaScript
  - 코딩 입문
  - 생활비 절약
  - 구독료
sources:
  - title: "MDN — JavaScript Guide: Grammar and types"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types"
    note: "변수 선언, 초기화, 자료형에 관한 공개 기술 문서. 2026-12-30 확인."
  - title: "MDN — const"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const"
    note: "const로 선언한 식별자는 재할당할 수 없다는 문법의 설명."
  - title: "MDN — Addition (+)"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Addition"
    note: "숫자의 덧셈과 문자열 연결의 차이."
  - title: "MDN — Number"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number"
    note: "Number를 사용한 문자열의 숫자 변환 및 정수 관련 검사."
---
자바스크립트(JavaScript)를 처음 배운다면 화면에서 계산한 숫자가 어떻게 만들어지는지 직접 따라가는 것부터 시작해 보자. 복잡한 웹사이트를 만드는 대신 월 구독료와 일 년 비용을 계산하는 작은 프로그램을 만들면 변수, 덧셈, 곱셈을 연습할 수 있다.

이 글의 요금은 모두 학습용으로 만든 가상의 값이다. 실제 서비스 가격이나 개인의 결제 내역을 요구하지 않는다.

**바로 실행해 보고 싶다면 [실습용 구독료 계산기]({{ '/tools/subscription-calculator/' | relative_url }})를 열어 보자.** 입력값은 그 페이지를 띄운 브라우저 안에서 계산되며 외부로 보내거나 저장하지 않는다.

## 1. 값에 이름을 붙이는 것이 변수다

영상 구독료를 12,000원, 음악 서비스를 7,900원, 클라우드 서비스를 4,500원이라고 가정해 보자. 숫자만 나열하는 대신 이름을 정하면 어떤 값인지 구분하기 쉽다.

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

크롬, 엣지나 파이어폭스의 개발자 도구에서 Console(콘솔)을 열고, 위의 코드를 직접 입력하거나 한 줄씩 따라 해 볼 수 있다. 데스크톱 브라우저는 대체로 개발자 도구를 제공하며 기기와 브라우저에 따라 메뉴나 단축키는 다를 수 있다. 콘솔에서는 출처를 모르는 코드나 동작을 이해하지 못한 코드를 실행하지 말자.

- `const video = 12000;`는 `video`라는 이름에 숫자 12000을 넣는다.
- `+`는 두 숫자를 더한다.
- `*`는 곱한다.
- `console.log()`는 괄호 안의 값을 콘솔에 표시한다.
- `//` 뒤는 사람이 읽는 설명이며 실행하지 않는다.

여기서 `const`로 선언한 이름에 나중에 다른 값을 넣을 수 없다. 중괄호는 예제의 변수가 그 안에서만 동작하도록 묶어 여러 예제를 반복해서 실행할 때 이름이 충돌하는 문제도 줄여 준다. [1][2]

월 24,400원에 12개월을 곱하면 292,800원이다. 모든 구독이 같은 조건으로 12개월 유지되고 별도 할인·세금·인상 등이 없다는 단순 가정이다.

## 2. 바뀌는 값에는 let을 사용한다

클라우드 서비스를 중단하는 상황을 가정하자. 기존 구독 가격 자체는 바꾸지 않고, 어떤 서비스를 포함할지 바뀌게 만들 수 있다.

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

`let`으로 선언한 `cloud`는 이후 0을 다시 대입할 수 있다. 반면 한 번 정한 숫자를 이 예제 안에서 바꿀 필요가 없는 `video`와 `music`에는 `const`를 사용했다. 다만 `const`와 `let`의 차이는 이름의 재할당 여부에 관한 것이다. 객체 같은 복합 자료까지 무조건 변경 불가능해지는 것은 아니다. [1][2]

## 3. 숫자처럼 보이는 문자열을 구별한다

사용자가 웹페이지의 입력 상자에 적는 값은 문자의 형태로 읽을 때가 있다. 이 경우에는 덧셈의 결과가 우리가 기대하는 것과 다를 수 있다.

```js
{
  const videoInput = "12000";
  const musicInput = "7900";

  console.log(videoInput + musicInput); 
  // "120007900" : 숫자를 더한 것이 아니라 문자를 연결했다.

  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 19900
}
```

따옴표가 있는 `"12000"`은 문자열이고 따옴표 없는 `12000`은 숫자다. 자바스크립트에서 문자열을 포함한 `+` 연산은 문자열 연결로 동작할 수 있다. `Number()`에 숫자로 해석 가능한 문자열을 넣으면 숫자 값으로 바꿀 수 있다. [3][4]

주의하자. `Number("")`는 0이며 숫자로 변환할 수 없는 문자열은 `NaN` 값을 만들 수 있다. 그러므로 결제나 비용 계산에 쓰는 입력에서는 빈 값, 숫자가 아닌 글자, 허용 범위를 먼저 확인해야 한다. 이번 실습 계산기는 입력값을 0~9,999,999의 정수로만 제한해 다른 형태를 받지 않는다.

{% include mid-ad.html %}

## 4. 직접 해보는 작은 연습 세 가지

먼저 계산하거나 콘솔에서 실행해 본 뒤 답을 확인하자.

### 연습 1. 새로운 서비스 추가

영상 12,000원, 음악 7,900원, 클라우드 4,500원에 뉴스 구독 3,000원을 추가한다. 월 구독료와 연간 구독료를 변수에 넣어 출력해 보자.

### 연습 2. 변경 가능한 값

클라우드 4,500원을 끊고 영상·음악·뉴스만 유지한다. 클라우드 값을 0으로 바꿀 수 있도록 `let`을 사용하고, 월 비용 차이는 얼마인지 생각해 보자.

### 연습 3. 문자열 변환

다음 입력값의 월 합계는 얼마일까? `Number()`을 사용해 숫자로 바꾼 뒤 더해 보자.

```js
const videoInput = "10000";
const musicInput = "2500";
```

## 답과 해설

**연습 1**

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

월 27,400원, 연 328,800원이다.

**연습 2**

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

월 22,900원이고 기존에 비해 월 4,500원을 덜 지출한다.

**연습 3**

```js
{
  const videoInput = "10000";
  const musicInput = "2500";
  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 12500
}
```

문자열을 연결한 `"100002500"`이 아니라 숫자로 더한 12,500이 출력된다.

## 다음 실습

[구독료 계산기 열기]({{ '/tools/subscription-calculator/' | relative_url }}). 기본 예시 값을 바꾸어 월간·연간 결과가 어떻게 달라지는지 확인할 수 있다. 값을 숫자로 변환하고 합계를 계산한 뒤 결과를 화면에 표시하는 기본 구조가 이 계산기의 실제 동작이기도 하다.

AI에 코드를 설명해 달라고 요청해도 좋지만, 먼저 결과를 예상하고 실행 결과와 비교해 보는 것이 중요하다. 배우는 목적은 코드를 길게 쓰는 것이 아니라 어떤 값이 언제 바뀌는지 설명할 수 있게 되는 것이다.

*독립 편집부가 작성한 무료 학습용 예제입니다. 특정 구독료 또는 절약액을 보장하지 않습니다.*
