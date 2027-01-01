---
title: "Pourquoi les rapports quotidiens Excel et Sheets peuvent-ils différer d'un jour ?"
description: "Conserver les horodatages originaux avec décalage, convertir vers le fuseau du rapport, puis regrouper par date."
permalink: "/fr/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
category: "Guide d'automatisation"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/01/spreadsheet-timezone-daily-report-boundary/"
image: "/assets/images/spreadsheet-timezone-daily-report-boundary-fr.svg"
image_alt: "Rapport UTC: 31 déc. 3 événements, 1er janv. 0 événements. Rapport Séoul: 31 déc. 1 événements, 1er janv. 2 événements. Trois enregistrements fictifs · exemple vérifié"
image_caption: "Trois enregistrements fictifs · exemple vérifié"
date: 2027-01-01 19:35:00 +0900
sources:
  - title: "Google — Set a spreadsheet’s location & calculation settings"
    url: "https://support.google.com/docs/answer/58515?hl=en"
    note: "Paramètres régionaux et fuseau partagés."
  - title: "Microsoft — DateTimeZone.FromText"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-fromtext"
    note: "Analyse du texte avec décalage."
  - title: "Microsoft — DateTimeZone.SwitchZone"
    url: "https://learn.microsoft.com/en-us/powerquery-m/datetimezone-switchzone"
    note: "Conversion de décalage fixe."
  - title: "Python — zoneinfo: IANA time zone support"
    url: "https://docs.python.org/3/library/zoneinfo.html"
    note: "Règles IANA et données."
---

Lorsque deux rapports quotidiens issus des mêmes commandes ou journaux diffèrent, vérifier le fuseau qui définit la date avant de supposer des données manquantes. Minuit n'arrive pas partout au même moment.

## Afficher une date n'est pas définir le jour du rapport

Une date-heure d'origine munie d'un décalage UTC identifie un instant. La conserver, la convertir dans le fuseau de référence et extraire ensuite la date. Supposer qu'une chaîne sans décalage est UTC ou simplement découper les dix premiers caractères peut affecter les événements au mauvais jour.

L'aide officielle de Google Sheets explique que les paramètres régionaux et de fuseau s'appliquent à toute la feuille de calcul. Ne pas supposer que les modifier rétablira automatiquement le sens ou les décalages manquants des horodatages déjà importés. Tester sur une copie avant de modifier les réglages partagés. [1]

## La frontière du Nouvel An

Convertissons trois enregistrements fictifs en UTC et à Séoul (UTC+09:00). Chaque ligne a un identifiant d'événement distinct.

| ID | Heure d'origine | UTC | Séoul |
|---|---|---|---|
| A | 12/31 14:59 +00:00 | 12/31 14:59 | 12/31 23:59 |
| B | 12/31 15:00 +00:00 | 12/31 15:00 | 01/01 00:00 |
| C | 01/01 00:01 +09:00 | 12/31 15:01 | 01/01 00:01 |

Le 31 décembre est en 2026, le 1er janvier en 2027. UTC compte trois événements le 31 décembre; Séoul, un le 31 décembre et deux le 1er janvier. Les deux donnent trois. Aucune donnée n'est perdue; la définition du jour diffère.



## Vérifier le calcul et l'appliquer

Cet exemple Python 3.9+ convertit les horodatages ISO avec décalage et les compte par date. Les données de fuseaux IANA doivent être disponibles. [4]

```python
from collections import Counter
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

rows = [
    "2026-12-31T14:59:00+00:00",
    "2026-12-31T15:00:00+00:00",
    "2027-01-01T00:01:00+09:00",
]
def counts(zone):
    result = Counter()
    for raw in rows:
        t = datetime.fromisoformat(raw)
        if t.tzinfo is None:
            raise ValueError("Missing offset")
        result[t.astimezone(zone).date().isoformat()] += 1
    return dict(result)

assert counts(timezone.utc) == {"2026-12-31": 3}
assert counts(ZoneInfo("Asia/Seoul")) == {
    "2026-12-31": 1, "2027-01-01": 2
}
print(counts(timezone.utc), counts(ZoneInfo("Asia/Seoul")) )
```

DateTimeZone.FromText dans Power Query lit un texte avec décalage comme datetimezone; DateTimeZone.SwitchZone ajuste l'heure au décalage indiqué. Cela convient par exemple à +09:00 pour Séoul. Mais un décalage fixe ne fournit pas les règles régionales de changement d'heure. Pour d'autres régions ou des dates passées/futures, vérifier les règles du fuseau nommé et la version des données. [2][3][4]

Conserver dans des colonnes distinctes la chaîne brute, l'UTC converti, le fuseau du rapport et la date locale. Classer les lignes sans décalage en erreur au lieu de deviner. Tester des événements juste avant, à et après minuit pour vérifier les comptes par date et le total avant d'automatiser. Données éditoriales fictives, pas des résultats d'un véritable système de travail ou tableur.
