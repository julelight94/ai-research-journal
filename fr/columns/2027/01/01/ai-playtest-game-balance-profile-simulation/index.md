---
title: "Le taux moyen de victoires reste stable : pourquoi un patch affecte-t-il différemment les styles de jeu ?"
description: "Lire le préprint de Costa et al. et tester un petit exemple à graines identiques séparant victoires et solde de monnaie."
date: 2027-01-01 00:42:00 +0900
permalink: "/fr/columns/2027/01/01/ai-playtest-game-balance-profile-simulation/"
category: "Analyse de recherche"
section: "ai"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/ai-playtest-game-balance-profile-simulation/"
image: "/assets/images/ai-playtest-game-balance-profile-simulation-fr.svg"
image_alt: "Exemple fictif : combat direct de 60 à 20 %, combat préparé de 60 à 100 %, moyenne à poids égaux toujours 60 %."
image_caption: "Expérience fictive originale de la rédaction, ni mesures ni figure de l'article."
sources:
  - title: "Costa et al. — AI Agents Replacing Human Players: Application in Game Balancing"
    url: "https://arxiv.org/abs/2612.48927"
    note: "arXiv:2612.48927 v1, soumis le 30/12/2026 à 17:30 UTC ; préprint."
  - title: "Costa et al. — Full paper, Sections III–VII and Tables I–VI"
    url: "https://arxiv.org/pdf/2612.48927"
    note: "PDF 5 pages : profils, validation des adaptateurs, protocole et résultats."
  - title: "arXiv — cs.AI recent submissions, December 31 2026"
    url: "https://arxiv.org/list/cs.AI/recent"
    note: "Inscription du 31/12/2026 vérifiée."
---
Si le taux moyen de victoires ne change pas après un patch d'équilibrage, tout va-t-il bien ? Le préprint de Costa et al., soumis le 30 décembre et listé sur arXiv le 31 décembre 2026, montre que le jugement de difficulté dépend de la politique de l'agent. [1–3]

## 1. Définir les actions exposées par chaque jeu

Pour deux jeux de navigateur, aventure de combat et commerce, les chercheurs ont créé des adaptateurs présentant actions autorisées et caractéristiques numériques dans un format commun. Ils ont comparé choix aléatoire, règles expertes écrites à la main et score pondéré des caractéristiques appris par méthode d'entropie croisée (CEM). Ces agents ne sont pas des LLM. Les déplacements sur la carte sont exclus du modèle de combat. Les auteurs rapportent des résultats identiques entre portages Python et originaux pour 20 000 tours de combat et 38 267 états comparés lors de 1 000 relectures complètes de commerce. [2, tableaux I–II, section IV]

## 2. Pourquoi les seules victoires ne suffisent pas

Dans Keys of Lisbon (tableaux IV–V), les politiques aléatoire, experte et apprise gagnaient toutes à 100 % au départ. En multipliant santé et attaque adverses par 1,5, l'aléatoire a gagné 92,5 % et l'expert fixe 0 %, chacun sur 3 000 évaluations. Les politiques entraînées séparément à force ×2 ont atteint 100 %. L'aléatoire renforçait son personnage par des combats répétés fortuits ; la séquence fixe de l'expert en profitait insuffisamment. Dans The Relic Road, les trois entraînements donnant chacun 10 000 parties avec événements de route actifs n'ont produit aucune victoire, mais la médiane de monnaie finale était 309–384, contre 29 pour l'expert fixe. [2, tableaux IV–VI]

Ce sont deux modèles particuliers, pas la preuve que l'aléatoire bat généralement les humains. Victoire, monnaie gagnée et défaites sont des mesures distinctes.

## 3. Reproduire une petite comparaison de patch

Exemple fictif indépendant, pas une reproduction de l'étude. Comparer combat direct et combat préparé avec les mêmes dix numéros de graines. Chaque graine fixe la difficulté de 1 à 10 ; une force au moins égale donne une victoire. Chaque victoire rapporte dix pièces et chaque tentative coûte le montant indiqué. Les valeurs fictives avant/après sont dans le code.

```python
def test(strength, cost):
    wins, coins = [], []
    for seed in range(10):
        difficulty = (7 * seed + 3) % 10 + 1
        win = int(strength >= difficulty)
        wins.append(win)
        coins.append(10 * win - cost)
    return sum(wins), sum(coins) / len(coins)

before = [test(6, 2), test(6, 2)]
after = [test(2, 1), test(10, 5)]
assert before == [(6, 4.0), (6, 4.0)]
assert after == [(2, 1.0), (10, 5.0)]
assert sum(w for w, _ in before) == 12
assert sum(w for w, _ in after) == 12
print(before, after)
```

Les quatre assertions ont été exécutées en Python avec succès. La monnaie est le solde net moyen par tentative (récompense moins coût).

| Profil | Avant : victoires / net | Après : victoires / net |
|---|---|---|
| Combat direct | 6/10, +4 | 2/10, +1 |
| Combat préparé | 6/10, +4 | 10/10, +5 |
| Moyenne à poids égaux | 12/20, +4 | 12/20, +3 |

Le taux global reste 60 %, mais le premier profil perd 40 points de pourcentage et le second en gagne 40. Le solde change aussi. Les petits chiffres fictifs ne prouvent aucune significativité statistique ; ils illustrent l'examen de mesures distinctes définies à l'avance.

## 4. Étendre dans un vrai projet

- Vérifier d'abord la fidélité des règles originales et de l'adaptateur. Chercher les états manquants d'équipement, buffs, probabilités et récompenses.
- Évaluer politiques aléatoires, fixes et apprises, et styles pertinents. Séparer graines d'entraînement et d'évaluation ; réutiliser celles d'évaluation avant/après patch.
- Consigner écarts appariés par graine, taux de victoire, temps d'achèvement, consommation et solde de monnaie par profil. Définir à l'avance les critères de sortie selon objectifs et incertitude d'échantillonnage.
- Recontrôler les cas extrêmes en playtests humains. Plaisir, apprentissage, fatigue, sensations de commande et compréhension de l'interface ne sont pas vérifiés par les victoires de ces agents.

Les deux jeux du préprint ne valident pas de prédictions de difficulté pour des populations réelles. L'automatisation peut signaler tôt les patchs risqués, sans remplacer l'évaluation de l'expérience humaine.
