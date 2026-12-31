---
title: "Pourquoi mémoriser seulement les nombres ne suffit pas pour annuler des modifications de tableur par IA"
description: "Annulation sélective : une formule et une valeur fixe peuvent afficher le même nombre puis diverger après une annulation antérieure."
permalink: "/fr/columns/2027/01/01/ai-spreadsheet-selective-undo-audit/"
category: "Analyse de recherche"
section: "ai"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/ai-spreadsheet-selective-undo-audit/"
image: "/assets/images/ai-spreadsheet-selective-undo-audit-fr.svg"
image_alt: "Annulation fictive: A1=15, B1=30. Annuler la modification de A1: A1=10; Formule conservée B1=20; Valeur fixe conservée B1=30. Une affectation fixe B1=40 fait converger."
image_caption: "Illustration fictive originale, ni test Excel ni réplication."
date: 2027-01-01 06:35:00 +0900
sources:
  - title: "Tianyi Huang et al. — What Must an Agent Remember to Undo Its Work?"
    url: "https://arxiv.org/abs/2612.48887"
    note: "v1, 30-12-2026, acceptation à l'atelier AAAI 2027."
  - title: "Tianyi Huang et al. — Full text, arXiv:2612.48887v1"
    url: "https://arxiv.org/html/2612.48887v1"
    note: "Texte complet, tableau 1, candidats, rejeu et limites."
---

Après plusieurs modifications d'un tableur par une IA, on peut vouloir en retirer une seule. Restaurer une ancienne version supprime aussi les travaux suivants. Rétablir seulement une cellule peut contredire l'intention des changements ultérieurs. Quelles traces conserver pour annuler sélectivement ?

## 1. Des nombres identiques, des intentions différentes

Une feuille fictive commence avec A1=10 et B1=20 (valeur fixe). La première modification fixe A1=15, la suivante fait afficher 30 à B1. Si seuls les nombres affichés sont consignés, deux explications restent possibles.

- Si la formule `=A1*2` a été inscrite en B1, rétablir A1 à 10 donne B1=20.
- Si la valeur fixe 30 a été inscrite en B1, celle-ci reste 30 après rétablissement de A1.

Les affichages concordent à 30, mais les annulations diffèrent. Conserver les formules et les types de valeurs réels du fichier permettrait de distinguer ce cas. C'est un exemple fictif de l'intention, pas un test de l'annulation d'Excel.

## 2. L'article étudie l'accord sur le résultat final

Le préprint de Tianyi Huang et ses collègues du 30 décembre 2026 propose de garder les demandes, états avant/après, opérations compatibles avec les observations et exemples supplémentaires, puis de rejouer les interprétations possibles des modifications restantes après retrait. Il renvoie une réparation lorsque tous les candidats produisent le même classeur final défini. La notice indique une acceptation à l'atelier AAAI 2027 Neuro-Symbolic AI in Large Foundation Models, et non une revue complète de la conférence principale.

Dans le tableau 1, les écritures originales confirmées sont fournies pour isoler la récupération de l'exécution initiale. Sur 32 historiques LLM réservés au test (16 familles de workflows), 26 cibles étaient uniques, deux avaient des résultats différents et quatre des opérations nécessaires non définies. Avec les mêmes candidats et réponses simulées, exiger une opération unique à chaque modification a donné cinq réparations exactes ; exiger l'accord final en a donné 19. Les autres cas ont été différés. Il s'agit d'un petit test généré, pas d'un taux de réussite en entreprise. L'absence de candidats plausibles peut créer un faux accord.

## 3. Un petit modèle reproductible

Si une modification ultérieure affecte explicitement la valeur fixe 40 à B1 et reste en vigueur, les deux interprétations convergent. Ce modèle Python original distingue types (formule/valeur fixe) et valeurs ; il ne reproduit ni le code de l'article ni Excel. Quatre assertions ont été exécutées dans Python 3.

```python
def replay(a, mode, overwrite=False):
    b = ("formula", "=A1*2", a * 2) if mode == "formula" else ("literal", 30)
    if overwrite:
        b = ("literal", 40)
    return (a, b)

assert replay(15, "formula")[1][-1] == replay(15, "literal")[1][-1] == 30
assert replay(10, "formula")[1][-1] == 20
assert replay(10, "literal")[1][-1] == 30
assert replay(10, "formula", True) == replay(10, "literal", True)
print("4 checks passed")
```

Une modification ultérieure peut effacer une divergence intermédiaire. Mais une modification obligatoire non définie ne doit pas être comptée comme réussie simplement parce que son résultat serait écrasé ensuite. L'énumération de l'article conserve les résultats possibles et diffère au-delà de 2 048 états. En pratique, il faut aussi préserver ou vérifier les entrées externes et l'environnement de calcul.

## 4. Une courte liste de contrôle pour les outils collaboratifs

- Consigner : demande originale, identifiant et ordre, cellules/plages, valeurs et formules réelles avant/après, références, version du fichier, entrées externes et heure.
- Rejouer : sur une copie, exclure la modification choisie et réexécuter les changements autorisés restants. Identifier les interprétations plausibles et les chemins d'échec.
- Vérifier : comparer les valeurs affichées mais aussi les formules, références, types et ordre des lignes pertinents. Si les résultats diffèrent ou la couverture est incertaine, poser une question concrète.
- Appliquer : l'accord ne vaut pas autorisation. Vérifier séparément droits, effets externes et approbations ; minimiser les données sensibles du journal et limiter l'accès.

Il ne s'agit pas de tout mémoriser, mais de garder les preuves qui permettront de distinguer les résultats des futures annulations. Les sources originales ont été vérifiées le 1er janvier 2027.
