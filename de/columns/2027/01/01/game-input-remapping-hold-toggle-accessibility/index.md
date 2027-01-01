---
title: "Tastenbelegung und Alternativen zum Gedrückthalten sind verschiedene Funktionen"
description: "Eingabeort und Auslösung unterscheiden, mit Barrierefreiheits-Tags und sicherem Demo-Test."
permalink: "/de/columns/2027/01/01/game-input-remapping-hold-toggle-accessibility/"
category: "Spielgeräte-Ratgeber"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/game-input-remapping-hold-toggle-accessibility/"
image: "/assets/images/game-input-remapping-hold-toggle-accessibility-de.svg"
image_alt: "Gedrückthalten: Tastendrücke 8, Halteanforderung 32 s. Umschalten: Tastendrücke 16, Halteanforderung 0 s. Fiktive 8 Aktionen · nicht gemessen"
image_caption: "Fiktive 8 Aktionen · nicht gemessen"
date: 2027-01-01 18:35:00 +0900
sources:
  - title: "Accessible Games Initiative — Resources for Tag Implementation"
    url: "https://accessiblegames.com/resources-for-tag-implementation/"
    note: "AGI-Eingabe-Tags: Belegung, Halten, schnelle Eingaben."
  - title: "Microsoft — Xbox Accessibility Guideline 107: Input (archived)"
    url: "https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107"
    note: "Archivierte XAG 107: Ort, Dauer und Komplexität."
  - title: "Valve — Steamworks: Getting Started for Players"
    url: "https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_players"
    note: "Kontextbezogene Steam-Input-Aktionsgruppen."
---

Eine Spieltaste neu zu belegen und nicht lange halten zu müssen, sind unterschiedliche Funktionen. Ein bequem erreichbarer Knopf kann weiterhin dauerhaftes Drücken oder eine schnelle Folge erfordern. Bei Angaben zur Barrierefreiheit Ort, Dauer und Reihenfolge trennen.

## Tags vor dem Kauf

Die Accessible Games Initiative (AGI) unterscheidet Basic Input Remapping für digitale Eingaben und Full Input Remapping für aktionsbezogene digitale sowie analoge Steuerung. Beide haben Ausnahmen für Menüsteuerung und reservierte Systemeingaben. Voreinstellungen allein oder nur systemseitige Belegung erfüllen die grundlegenden Kriterien nicht.

Playable without Button Holds fordert Alternativen für notwendige digitale Halteeingaben, etwa Einzeldruck oder Umschalten; kontinuierliche analoge Eingaben sind ausgenommen. Playable without Rapid Button Presses betrifft schnelle Wiederholungen und zeitgebundene Folgen, nicht jede gleichzeitige Eingabe. [1]

Microsofts archivierte XAG 107 erklärt ebenfalls, warum neue Belegung allein Dauer und Komplexität nicht lösen muss. Steam Input unterstützt bei entsprechender Spielintegration kontextbezogene Aktionsgruppen, sodass Menü- und Spielbelegung abweichen können. [2][3]

## Fiktiver Vergleich

Eine Kartenanzeige achtmal je vier Sekunden einblenden. Beim Halten bleibt die Taste gedrückt; beim Umschalten bleibt die Karte nach Loslassen offen und schließt beim nächsten Druck. In beiden Fällen insgesamt 32 Sekunden Anzeige, andere Eingaben ausgenommen.

| Modus | Druckbeginn | Erforderliche Haltezeit |
|---|---:|---:|
| Halten | 8 | 32 s |
| Umschalten | 16 | 0 s |

Umschalten beseitigt die Halteanforderung, verdoppelt hier aber die Druckanzahl. Null Sekunden meint keine geforderte Haltezeit, nicht dass ein physischer Tastendruck keine Zeit beansprucht. Bequemlichkeit hängt von Person und Gerät ab. Fiktive Rechnung, keine Ermüdungs- oder Spielmessung.



## In einer Demo oder sicherem Übungsmenü prüfen

1. Tags für unterstützte Plattform und Eingabegerät prüfen. Kann man die gewünschte Aktion einer anderen Taste zuweisen? Stimmen Hinweis und tatsächliche Aktion?
2. Umschalten, Einzeldruck oder andere Haltealternativen suchen. Eine harmlose Aktion wie kurze Kartenanzeige starten und beenden. Nach Öffnen und Schließen des Menüs Zustand und Abbruch erneut prüfen.
3. Spieleinstellungen bevorzugen, Plattformbelegung nicht gleichzeitig ändern. Ausgangseinstellungen notieren und rückgängig machen können. Nur offiziell unterstützte, regelkonforme Möglichkeiten verwenden; keine Wiederholungsautomatisierung oder externen Makros.

Vor dem Kauf prüfen, ob die benötigte Funktion in Pflichtabschnitten gilt. Für in der Demo nicht zugängliche Stellen offiziellen Support oder Entwicklerinformationen heranziehen. Keine Zertifizierung des ganzen Spiels; unbequeme Aktionen nicht wiederholen müssen.
