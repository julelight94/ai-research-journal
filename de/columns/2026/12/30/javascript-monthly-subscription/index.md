---
layout: localized-post
lang: de
translation_of: /columns/2026/12/30/javascript-monthly-subscription/
permalink: /de/columns/2026/12/30/javascript-monthly-subscription/
title: "Das erste JavaScript-Programm: monatliche Abonnements mit Variablen berechnen"
description: "Lernen Sie const, let, Zahlen und Zeichenketten und berechnen Sie monatliche sowie jährliche Kosten."
date: 2026-12-30 23:25:00 +0900
category: "Programmieren für Einsteiger"
section: life
image: "/assets/images/javascript-monthly-subscription-de.svg"
image_alt: "Fiktive Abos von 12.000, 7.900 und 4.500 KRW ergeben 24.400 KRW pro Monat; mal zwölf sind 292.800 KRW im Jahr."
image_caption: "Redaktionelles Übungsbeispiel mit fiktiven Preisen, keine echten Dienstpreise oder Vertragsdaten."
sources:
  - title: "MDN — JavaScript Guide: Grammar and types"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types"
    note: "Öffentliche Dokumentation über Variablendeklaration, Initialisierung und Datentypen; geprüft 30. Dezember 2026."
  - title: "MDN — const"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const"
    note: "Mit const deklarierte Bezeichner sind nicht neu zuweisbar."
  - title: "MDN — Addition (+)"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Addition"
    note: "Unterschied zwischen numerischer Addition und Zeichenkettenverkettung."
  - title: "MDN — Number"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number"
    note: "Umwandlung von Zeichenketten in Zahlen und Ganzzahlprüfungen mit Number."
---
Wer JavaScript neu lernt, kann damit beginnen, nachzuvollziehen, wie eine angezeigte Zahl entsteht. Statt einer großen Website genügt ein kleines Programm für monatliche und jährliche Abokosten. So üben Sie Variablen, Addition und Multiplikation.

Alle Preise sind fiktive Übungswerte in südkoreanischen Won (KRW). Tatsächliche Dienstpreise oder persönliche Zahlungsdaten sind nicht erforderlich.

**Zum direkten Ausprobieren öffnen Sie den [Abo-Übungsrechner]({{ '/tools/subscription-calculator/' | relative_url }}) (koreanische Benutzeroberfläche).** Die Eingaben werden im Browser berechnet, nicht übertragen oder gespeichert.

## 1. Variablen geben Werten Namen

Angenommen, Video kostet 12.000 KRW, Musik 7.900 und Cloudspeicher 4.500. Mit Namen lassen sich Werte unterscheiden.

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

Öffnen Sie die Entwicklerkonsole von Chrome, Edge oder Firefox und probieren Sie den Code aus. Desktopbrowser bieten meist Entwicklertools; Menüs und Tastenkürzel unterscheiden sich. Führen Sie in der Konsole niemals Code unbekannter Herkunft oder Wirkung aus.

- `const video = 12000;` weist dem Namen `video` die Zahl 12000 zu.
- `+` addiert Zahlen.
- `*` multipliziert.
- `console.log()` zeigt den Klammerinhalt in der Konsole an.
- Nach `//` steht ein Kommentar, der nicht ausgeführt wird.

Ein mit `const` deklarierter Bezeichner lässt sich nicht neu zuweisen. Geschweifte Klammern begrenzen den Gültigkeitsbereich und vermeiden Namenskonflikte bei wiederholten Beispielen. [1][2]

24.400 KRW monatlich × 12 Monate = 292.800 KRW jährlich. Dies setzt zwölf Monate gleichbleibender Abos ohne Rabatte, Steuern oder Preisänderungen voraus.

## 2. let für veränderliche Werte

Nehmen wir an, Sie kündigen den Cloudspeicher. Statt Dienstpreise zu ändern, ändern Sie, welche enthalten sind.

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

Der mit `let` deklarierte Name `cloud` kann später null erhalten. Für `video` und `music` verwenden wir `const`, weil sie hier nicht neu zugewiesen werden. Der Unterschied betrifft die Neuzuweisung des Namens; komplexe Werte wie Objekte werden dadurch nicht automatisch unveränderlich. [1][2]

## 3. Zeichenketten von Zahlen unterscheiden

Der Wert eines Eingabefelds kann als Text vorliegen. Das Addieren führt dann möglicherweise zu unerwarteten Ergebnissen.

```js
{
  const videoInput = "12000";
  const musicInput = "7900";

  console.log(videoInput + musicInput); 
  // "120007900" : Zeichenketten verkettet, nicht numerisch addiert.

  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 19900
}
```

`"12000"` in Anführungszeichen ist eine Zeichenkette, `12000` ohne ist eine Zahl. JavaScripts `+` mit einer Zeichenkette kann Zeichenketten verketten. `Number()` wandelt gültige Zahlenzeichenketten in Zahlen um. [3][4]

Achtung: `Number("")` ist null; nicht umwandelbare Texte können `NaN` ergeben. Kosten- und Zahlungseingaben auf Leerwerte, nichtnumerische Zeichen und zulässigen Bereich prüfen. Dieser Übungsrechner akzeptiert ausschließlich Ganzzahlen von 0 bis 9.999.999.

## 4. Drei kleine Übungen

Berechnen oder testen Sie die Ergebnisse zuerst selbst.

### Übung 1. Ein zusätzliches Abo

Addieren Sie ein Nachrichtenabo für 3.000 KRW zu Video (12.000), Musik (7.900) und Cloud (4.500). Geben Sie Monats- und Jahreskosten mithilfe von Variablen aus.

### Übung 2. Veränderlicher Wert

Kündigen Sie die Cloud für 4.500 KRW, behalten Sie Video, Musik und Nachrichten. Mit `let` soll Cloud null werden; wie groß ist die Differenz?

### Übung 3. Zeichenketten umwandeln

Was ist die monatliche Summe dieser Eingaben? Wandeln Sie mit `Number()` vor der Addition um.

```js
const videoInput = "10000";
const musicInput = "2500";
```

## Lösungen und Erläuterungen

**Übung 1**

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

27.400 KRW monatlich, 328.800 jährlich.

**Übung 2**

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

22.900 KRW monatlich, 4.500 weniger.

**Übung 3**

```js
{
  const videoInput = "10000";
  const musicInput = "2500";
  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 12500
}
```

Ausgegeben wird die Zahl 12.500 statt der verketteten Zeichenkette `"100002500"`.

## Weitere Übung

[Öffnen Sie den Abo-Rechner]({{ '/tools/subscription-calculator/' | relative_url }}) (koreanische Benutzeroberfläche). Ändern Sie die Standardwerte und beobachten Sie Monats- und Jahreskosten. Die Eingaben in Zahlen umzuwandeln, zu addieren und auszugeben entspricht der tatsächlichen Grundstruktur des Rechners.

KI kann Code erklären, doch sagen Sie zuerst das Ergebnis voraus und vergleichen Sie es mit dem beobachteten. Ziel ist nicht langer Code, sondern zu erklären, welche Werte sich wann ändern.

*Unabhängiges kostenloses Redaktionsbeispiel. Keine bestimmten Abopreise oder Einsparungen garantiert.*
