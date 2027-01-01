---
title: "Warum eine 10.000-mAh-Powerbank nicht 10.000 mAh ans Handy liefert"
description: "Bezugsspannung, Wh, W und Nennausgangskapazität unterscheiden; eine fiktive Ladezahl berechnen."
permalink: "/de/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
category: "Alltagstechnik"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/power-bank-mah-wh-output-capacity/"
image: "/assets/images/power-bank-mah-wh-output-capacity-de.svg"
image_alt: "P15ZM: Angegebene Akkuenergie 37 Wh, 5V-Nennausgang in Wh 27,5 Wh; Verhältnis der Nennenergien 74,32%. NPB1055R: Umrechnung nach Spannung 5V 29Wh, 9V 28,8Wh, 20V 28Wh. Spitzen-W sind separat."
image_caption: "Redaktionsrechnung aus Spezifikationen, keine gemessene Effizienz"
date: 2027-01-01 13:35:00 +0900
sources:
  - title: "Xiaomi — P15ZM product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000mah-integrated-cable/specs/"
    note: "P15ZM-Spezifikationen, intern und Ausgang."
  - title: "Xiaomi — NPB1055R product specifications"
    url: "https://www.mi.com/global/product/xiaomi-power-bank-10000-55w-retractable-cable/specs/"
    note: "NPB1055R-Spezifikation, spannungsabhängige Ausgänge."
  - title: "USB-IF — USB Power Delivery"
    url: "https://usb.org/usb-charger-pd"
    note: "USB-PD-Leistungsaushandlung."
---

Lädt eine 10.000-mAh-Powerbank einen 5.000-mAh-Handyakku zweimal? Man braucht Bezugsspannungen und Verluste. mAh misst Ladung, Wh Energie und W Leistung; die Größen sind nicht austauschbar.

## 1. Spannung prüfen und in Wh umrechnen

Bei Nennspannung V gilt Wh=V×Ah, Ah=mAh÷1.000. W ist momentane Leistung V×A; Wh ist über Zeit übertragene Energie.

Als reales Etikettbeispiel nennt Xiaomi P15ZM intern 3,7V, 10.000mAh und 37Wh, getrennt von 5.500mAh Nennausgang bei 5V/3A. Vergleichbar sind 37Wh und 5V×5,5Ah=27,5Wh. Das Verhältnis beträgt etwa 74,32 %, ist aber das **Verhältnis angegebener Energien**, keine gemessene Effizienz. Bedingungen und Nutzung beeinflussen reale Werte. Der Unterschied zwischen 10.000mAh intern und 5.500mAh am Ausgang bedeutet nicht 45 % Energieverlust.

## 2. Verschiedene Spannungen in dieselbe Einheit umrechnen

NPB1055R nennt intern 38,32Wh Nennenergie (11,61V, 3.300mAh). Einige Ausgangskapazitäten lassen sich so umrechnen.

| Ausgang | Nennkapazität | Berechnete Wh |
|---|---:|---:|
| 5V | 5,8Ah | 29 |
| 9V | 3,2Ah | 28,8 |
| 20V | 1,4Ah | 28 |

Die Zeilen sind verschiedene Bedingungen, nicht addierbar. mAh bei 5V erscheinen deutlich größer als bei 20V, die Energie unterscheidet sich wenig. Beide Modelle sind Herstellerbeispiele, keine Empfehlung oder Messvergleich.

## 3. Spitzen-W und Ladezahl sind verschieden

P15ZM nennt bis 22,5W einzeln und 5V/3A bei mehreren Anschlüssen. NPB1055R nennt bis 55W einzeln, bis 15W bei zwei oder drei Anschlüssen. Bei USB PD müssen Leistungskonditionen von Quelle und Empfänger kompatibel sein. Kabel, Protokoll und Gerätezustand können die tatsächliche Leistung begrenzen. Spitzen-W sind weder dauerhaft garantiert noch gespeicherte Wh.

Ein fiktiver Handy-Akku speichere 15Wh und wir nutzen das Beispiel 27,5Wh Nennausgang. Bei einer angenommenen nachgelagerten Speicherquote von 85 % ergibt 27,5×0,85÷15≈1,56 Ladeäquivalente. 85 % sind nicht gemessen und das ist keine reale Ladezahl. Da wir von Ausgangs-Wh ausgehen, frühere Verluste nicht erneut verrechnen. Verbrauch während der Nutzung, Temperatur, Alterung und Ladezustand beeinflussen das Ergebnis.

## 4. Drei-Minuten-Etikettcheck

1. Akku-Wh und Bezugsspannung der mAh finden.
2. Nenn-Ah bei benötigter Spannung in Wh umrechnen; alternative Bedingungen nicht addieren.
3. Anschlusszahl, Geräte-/Kabelkompatibilität sowie Einzel- und Mehranschluss-W separat prüfen. Ladezahl nur mit Annahmen schätzen.

Sieben Python-3-Prüfungen bestätigen nur die Rechnung, ohne Geräte zu zerlegen oder zu laden.

```python
from decimal import Decimal as D
assert D("3.7") * D("10") == 37
assert D("5") * D("5.5") == D("27.5")
assert (D("27.5") / 37 * 100).quantize(D(".01")) == D("74.32")
assert D("5") * D("5.8") == 29
assert D("9") * D("3.2") == D("28.8")
assert D("20") * D("1.4") == 28
assert (D("27.5") * D(".85") / 15).quantize(D(".01")) == D("1.56")
print("7 checks passed")
```

Hersteller- und USB-IF-Quellen am 1. Januar 2027 geprüft. Keine Kauf-, Sicherheits- oder Lufttransportberatung und keine Garantie der Ladeleistung.
