---
title: "Warum lässt sich eine Cloud-Datei nach Entfernen des Freigabelinks noch öffnen?"
description: "Drei-Minuten-Zugriffsprüfung: Linkzielgruppe, Lese-/Bearbeitungsrechte sowie direkte und geerbte Rechte."
permalink: "/de/columns/2027/01/01/cloud-sharing-link-access-audit/"
category: "Alltagstechnik"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/01/cloud-sharing-link-access-audit/"
image: "/assets/images/cloud-sharing-link-access-audit-de.svg"
image_alt: "Fiktive Zugriffsmatrix: Öffentlich lesen + direkt bearbeiten Linkinhaber Lesen / Eingeladener Bearbeiter Bearbeiten; Nur Linkzugriff entfernen Kein Zugriff / Bearbeiten; Nur direktes Editierrecht entfernen Lesen / Lesen; Beides entfernen, keine Vererbung Kein Zugriff / Kein Zugriff."
image_caption: "Redaktionelles Modell, kein Test eines realen Kontos."
date: 2027-01-01 11:35:00 +0900
sources:
  - title: "Google Drive — Share and manage access to files and folders"
    url: "https://support.google.com/drive/answer/7166529?co=GENIE.Platform%3Ddesktop&hl=en"
    note: "Zielgruppen, Rollen, Vererbung und Download."
  - title: "Microsoft — Share files and folders in Microsoft OneDrive"
    url: "https://support.microsoft.com/en-us/onedrive/share-files-and-folders-in-microsoft-onedrive"
    note: "OneDrive-Zielgruppen, Rechte und Kontounterschiede."
  - title: "Microsoft — Manage sharing and permissions in OneDrive and SharePoint"
    url: "https://support.microsoft.com/en-us/onedrive/sharepoint/manage-sharing-and-permissions-in-onedrive-and-sharepoint"
    note: "Mehrere Zugriffswege bei Arbeit/Schule."
  - title: "Apple — Share files and folders in iCloud Drive on iPhone"
    url: "https://support.apple.com/guide/iphone/share-files-and-folders-in-icloud-drive-iph17f9f92a6/27/ios/27"
    note: "iOS-27-Handbuch, Linkänderung und erneute Freigabe."
---

Wenn jemand eine Cloud-Datei nach Entfernen eines Links weiterhin öffnen kann, was ist zu prüfen? Zielgruppe, erlaubte Handlung und Quelle des Zugriffs sind unterschiedliche Fragen.

## 1. Drei Punkte vor dem Versenden

- **Zielgruppe:** Prüfe ausgewählte Personen, die Organisation oder alle mit Link. Google Drives eingeschränkter bzw. allgemeiner Zugriff, OneDrives Zielgruppen und iCloud Drives ausgewählte Personen bzw. Linkinhaber unterscheiden sich in Namen und Bedingungen. Weitergeleitete allgemeine Links können weiteren Personen Zugriff geben.
- **Fähigkeit:** Prüfe Lesen, Kommentieren/Überprüfen und Bearbeiten. Nur Lesen bedeutet nicht privat; Downloadbeschränkungen sind ein eigener Punkt.
- **Zugriffsweg:** Prüfe direkte Einladungen, Links, Gruppen und geerbte Rechte eines übergeordneten Ordners oder Standorts. Google Drive beschreibt Vererbung aus freigegebenen Ordnern; Microsoft erklärt, dass das höchste Recht aus allen Quellen gilt. Ein reduziertes Dateirecht kann einen anderen Weg offenlassen.

## 2. Fiktive Berechtigungsmatrix

Ein Test-PDF ohne persönliche Informationen hat einen öffentlichen Leselink und eine direkte Bearbeitungsberechtigung für eingeladenes Konto B. Das vereinfachte Modell ohne weitere Zugriffswege und Dienst-Ausnahmen zeigt Rollen; es garantiert keine PDF-Bearbeitungsfunktion.

| Einstellung | Nicht eingeladener Linkinhaber | B mit demselben Link |
|---|---|---|
| Öffentlich lesen + direkt bearbeiten | Lesen | Bearbeitungsrecht |
| Nur öffentlichen Linkzugriff entfernen | Kein Zugriff | Bearbeitungsrecht |
| Nur direktes Editierrecht entfernen | Lesen | Lesen |
| Beides entfernen; keine Vererbung | Kein Zugriff | Kein Zugriff |

Jede Zeile ist eine unabhängige Änderung vom Anfangszustand. Hat B zusätzlich Leserecht über Gruppe oder Ordner, kann B auch nach beiden Entfernungen lesen. Wird eine URL ungültig, kann ein anderer erlaubter Weg bestehen. Berechtigung und Gültigkeit einer bestimmten URL sind verschieden.

## 3. Freigabeentzug holt keine Kopie zurück

Die OneDrive-Dokumentation für Arbeit und Schule unterscheidet Haupt- und Zusatzlinks, direkte Zugriffe, Gruppen und Ordner. Private Konten können anders aussehen. Apple erklärt, dass der Wechsel von allen Linkinhabern zu ausgewählten Personen in iCloud Drive den alten Link ungültig macht und neue Einladungen erfordert. Bei erneuter Freigabe kann der alte Link wieder gültig werden.

Google Drive bietet Beschränkungen für Download, Kopieren und Drucken. Ein Freigabeentzug allein garantiert aber nicht, dass eine bereits separat gespeicherte Kopie zurückgeholt wird. Sichtbare Inhalte können auch auf anderem Weg übertragen werden. Sensible Daten nur im notwendigen Umfang teilen und Organisationsregeln beachten.

## 4. Drei-Minuten-Prüfung

1. Erstelle eine separate Testdatei ohne persönliche Daten. Teste nur in einer genehmigten Umgebung. Keine sensiblen Originale veröffentlichen oder reale Arbeitsrechte willkürlich verändern.
2. Notiere in der Zugriffsverwaltung Zielgruppe, Lesen/Bearbeiten, direkte Rechte, Gruppen und Ordner. Wenn das vorgesehene Empfängerkonto an einem genehmigten Test teilnehmen kann, prüfe dort; teste öffentlichen Zugriff auch in einem separaten abgemeldeten Browserfenster. Verlasse dich nicht allein auf die Ansicht des Eigentümers.
3. Beende die Testfreigabe und wiederhole beide Perspektiven. Nötige Rechte beibehalten und unnötige Testwege beseitigen. Ein gesperrtes abgemeldetes Fenster beweist keine Sperre für Organisationsmitglieder oder andere angemeldete Konten.

Drei Minuten sind ein Beispielablauf. Administrativ gesperrte Einstellungen nicht ändern und zuständige Anweisungen beachten. Offizielle Quellen am 1. Januar 2027 geprüft. Keine realen Datei- oder Kontorechte wurden getestet oder verändert.
