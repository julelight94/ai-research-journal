---
title: "Pourquoi deux zones mortes de manette à 10 % peuvent réduire le contrôle fin"
description: "Distinguer filtrage de dérive et mouvement voulu avec un calcul fictif à deux couches."
permalink: "/fr/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
category: "Guide équipement de jeu"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/controller-deadzone-drift-two-layer-test/"
image: "/assets/images/controller-deadzone-drift-two-layer-test-fr.svg"
image_alt: "Zone morte fictive à deux couches: Amplitude d'entrée 0–1, Amplitude de sortie 0–1. Une couche 10 %; Deux couches de 10 %; Début à 0,10 contre 0,19."
image_caption: "Calcul éditorial sur un axe, sans mesure de matériel ou de jeu."
date: 2027-01-01 14:35:00 +0900
sources:
  - title: "Godot — Controllers, gamepads, and joysticks (Dead zone)"
    url: "https://docs.godotengine.org/en/stable/tutorials/inputs/controllers_gamepads_joysticks.html#dead-zone"
    note: "Entrée neutre, dérive et zone morte."
  - title: "Microsoft — Getting Started With XInput (Dead Zone)"
    url: "https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput#dead-zone"
    note: "Variations matérielles, filtre circulaire, échelle."
  - title: "Valve — Steamworks Input Source Modes"
    url: "https://partner.steamgames.com/doc/features/steam_controller/input_source_modes"
    note: "Zone morte du jeu, compensation, marge et courbe."
---

Si la caméra tourne sans toucher le stick ou qu'un petit mouvement ne répond pas, examinez la zone morte. Godot explique le compromis entre filtrer les valeurs analogiques involontaires près du centre et conserver les petites commandes voulues. Microsoft XInput décrit les variations entre manettes et un filtre circulaire avec remise à l'échelle facultative.

## 1. Distinguer zone morte et courbe de réponse

La zone morte ignore l'entrée près du neutre. La courbe convertit le reste en sortie. La documentation Steam Input décrit les zones mortes du jeu, l'anti-zone morte pour compenser, une marge neutre séparée et les courbes de réponse. Supprimer toute zone morte peut causer des mouvements indésirables. Les couches de jeu et de mappage varient : des noms ou pourcentages identiques ne garantissent pas un calcul identique.

## 2. Calcul fictif : deux fois 10 %

Soit une entrée normalisée x sur un axe entre -1 et 1, et d telle que 0≤d<1. Le modèle remet linéairement l'amplitude restante entre 0 et 1.

f_d(x) = sign(x) × max(0, (|x|−d)/(1−d))

Si la première couche vaut 10 % et la deuxième 10 % sur la sortie remise à l'échelle, la deuxième entrée doit dépasser 0,1. L'amplitude originale doit dépasser 0,1+0,9×0,1=0,19. La formule générale est 1−(1−d1)(1−d2), pas une somme de 20 %.

| Entrée x | Une couche 10 % | Deux couches 10 % |
|---:|---:|---:|
| 0,05 | 0,00000 | 0,00000 |
| 0,15 | 0,05556 | 0,00000 |
| 0,20 | 0,11111 | 0,01235 |
| 0,50 | 0,44444 | 0,38272 |
| 1,00 | 1,00000 | 1,00000 |

Le modèle fictif montre une perte supplémentaire de petites entrées. Une vraie implémentation peut être radiale, par axe, sans remise à l'échelle ou non linéaire. Ces chiffres ne sont pas les réglages réels d'un jeu.

## 3. Vérifier le calcul

L'exemple Python 3 en nombres rationnels compare les deux couches au seuil effectif et vérifie la symétrie négative. Aucun jeu ou matériel n'est contrôlé.

```python
from fractions import Fraction as F
def deadzone(x, d):
    sign = -1 if x < 0 else 1
    return sign * max(F(0), (abs(x) - d) / (1 - d))

d = F(1, 10)
effective = 1 - (1 - d) ** 2
assert effective == F(19, 100)
for x in map(F, ["0.05", "0.15", "0.20", "0.50", "1"]):
    a = deadzone(x, d)
    b = deadzone(a, d)
    assert b == deadzone(x, effective)
    assert deadzone(-x, d) == -a
    assert deadzone(deadzone(-x, d), d) == -b
    print(f"{float(x):.2f} {float(a):.5f} {float(b):.5f}")
assert deadzone(deadzone(F("0.19"), d), d) == 0
print("All assertions passed")
```

## 4. Trois minutes pour comparer le neutre et les petits mouvements

1. Dans un menu local ou espace d'entraînement, notez réglages du jeu et mappage. Si l'application affiche les entrées, observez les valeurs et la caméra sans toucher le stick.
2. Inclinez très lentement par petits pas ; observez seuil de réponse et fluidité. Comparez les directions opposées.
3. Modifiez légèrement un seul réglage pris en charge dans le jeu ou le mappage, puis répétez au même endroit ; gardez la possibilité de restaurer. N'augmentez pas l'anti-zone morte au hasard.

Trois minutes illustrent une démarche, pas un diagnostic ni une réparation de dérive. Si une variation matérielle est suspectée, consultez le fabricant. Comparez sans modification, démontage ni contournement des règles. Sources officielles vérifiées le 1er janvier 2027.
