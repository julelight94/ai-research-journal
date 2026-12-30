---
layout: localized-post
lang: fr
translation_of: /columns/2026/12/30/javascript-monthly-subscription/
permalink: /fr/columns/2026/12/30/javascript-monthly-subscription/
title: "Votre premier programme JavaScript : calculer les abonnements mensuels avec des variables"
description: "Apprenez const, let, les nombres et les chaînes, puis calculez les coûts mensuels et annuels."
date: 2026-12-30 23:25:00 +0900
category: "Initiation à la programmation"
section: life
image: "/assets/images/javascript-monthly-subscription-fr.svg"
image_alt: "Des abonnements fictifs à 12 000, 7 900 et 4 500 KRW totalisent 24 400 KRW/mois, soit 292 800 KRW/an."
image_caption: "Illustration pédagogique originale, prix fictifs sans données d’abonnements réelles."
sources:
  - title: "MDN — JavaScript Guide: Grammar and types"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types"
    note: "Documentation publique sur la déclaration, l’initialisation et les types des variables ; consultée le 30 décembre 2026."
  - title: "MDN — const"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const"
    note: "Un identifiant déclaré avec const ne peut pas être réaffecté."
  - title: "MDN — Addition (+)"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Addition"
    note: "Différence entre addition numérique et concaténation de chaînes."
  - title: "MDN — Number"
    url: "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number"
    note: "Conversion de chaînes en nombres et vérification d’entiers avec Number."
---
Si vous débutez en JavaScript, suivez la manière dont un nombre affiché à l’écran est produit. Plutôt que construire un site complexe, créez un petit programme de calcul des abonnements mensuels et annuels. Vous pratiquerez variables, addition et multiplication.

Tous les prix sont fictifs, en wons sud-coréens (KRW). Aucun prix réel ni historique personnel de paiement n’est nécessaire.

**Pour commencer directement, ouvrez le [calculateur d’abonnements d’exercice]({{ '/tools/subscription-calculator/' | relative_url }}) (interface en coréen).** Les saisies sont calculées dans le navigateur, sans envoi ni sauvegarde.

## 1. Une variable donne un nom à une valeur

Supposons une vidéo à 12 000 KRW, la musique à 7 900 et le cloud à 4 500. Donner un nom à chaque montant permet de les distinguer.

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

Ouvrez la console des outils de développement de Chrome, Edge ou Firefox et essayez le code. Les navigateurs de bureau disposent généralement de ces outils, mais menus et raccourcis varient. N’exécutez jamais dans la console un code d’origine ou de comportement inconnu.

- `const video = 12000;` associe le nombre 12000 au nom `video`.
- `+` additionne des nombres.
- `*` multiplie.
- `console.log()` affiche la valeur passée en argument.
- Le texte après `//` est un commentaire non exécuté.

Un nom déclaré avec `const` ne peut être réaffecté. Les accolades limitent la portée des variables au bloc et réduisent les collisions de noms lorsque l’on répète les exemples. [1][2]

24 400 KRW par mois × 12 mois = 292 800 KRW par an. Cela suppose des abonnements aux mêmes conditions pendant douze mois, sans remise, taxe ni hausse.

## 2. Utiliser let pour les valeurs qui changent

Supposons l’arrêt du cloud. Au lieu de modifier les prix, changeons quels services sont inclus.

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

`cloud`, déclaré avec `let`, peut recevoir zéro plus tard. Nous utilisons `const` pour `video` et `music` car ils ne changent pas ici. La distinction porte sur la réaffectation de l’identifiant ; les valeurs complexes comme les objets ne deviennent pas forcément immuables. [1][2]

## 3. Distinguer les chaînes qui ressemblent à des nombres

Un champ de saisie web peut fournir du texte. Une addition peut alors donner un résultat inattendu.

```js
{
  const videoInput = "12000";
  const musicInput = "7900";

  console.log(videoInput + musicInput); 
  // "120007900" : concaténation de chaînes, pas addition numérique.

  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 19900
}
```

`"12000"` entre guillemets est une chaîne, tandis que `12000` sans guillemets est un nombre. L’opérateur JavaScript `+` avec une chaîne peut effectuer une concaténation. `Number()` convertit une chaîne numérique valide en nombre. [3][4]

Attention : `Number("")` donne zéro, tandis que du texte non convertible peut donner `NaN`. Pour les montants, vérifiez les valeurs vides, caractères non numériques et limites autorisées. Ce calculateur d’exercice n’accepte que les entiers de 0 à 9 999 999.

## 4. Trois petits exercices

Calculez ou exécutez d’abord les exemples avant de regarder les réponses.

### Exercice 1. Ajouter un service

Ajoutez un abonnement d’actualité à 3 000 KRW aux vidéos (12 000), à la musique (7 900) et au cloud (4 500). Affichez le coût mensuel et annuel en utilisant des variables.

### Exercice 2. Une valeur modifiable

Supprimez le cloud à 4 500 KRW, conservez vidéo, musique et actualité. Utilisez `let` pour passer le cloud à zéro et calculez la différence mensuelle.

### Exercice 3. Convertir les chaînes

Quel est le total mensuel de ces entrées ? Convertissez-les avec `Number()` avant de les additionner.

```js
const videoInput = "10000";
const musicInput = "2500";
```

## Réponses et explications

**Exercice 1**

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

27 400 KRW par mois, 328 800 par an.

**Exercice 2**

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

22 900 KRW par mois, soit 4 500 de moins.

**Exercice 3**

```js
{
  const videoInput = "10000";
  const musicInput = "2500";
  const total = Number(videoInput) + Number(musicInput);
  console.log(total); // 12500
}
```

Le résultat est le nombre 12 500, et non la chaîne concaténée `"100002500"`.

## Prochain exercice

[Ouvrez le calculateur d’abonnements]({{ '/tools/subscription-calculator/' | relative_url }}) (interface en coréen). Modifiez les valeurs d’exemple pour observer les résultats mensuels et annuels. Convertir les entrées, calculer la somme et afficher le résultat constitue aussi la structure de base réelle du calculateur.

L’IA peut expliquer le code, mais commencez par prédire le résultat et comparez-le à l’exécution. Le but n’est pas d’écrire beaucoup de code, mais de pouvoir expliquer quelles valeurs changent et quand.

*Exemple pédagogique gratuit et indépendant. Aucun prix d’abonnement ni montant d’économie n’est garanti.*
