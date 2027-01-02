---
title: "Vor dem PDF-Teilen: Reicht ein schwarzes Rechteck?"
description: "Ein synthetischer PDF-Test unterscheidet Überdecken, echte Schwärzung und verborgene Dokumentdaten."
date: 2027-01-02 11:35:00 +0900
permalink: "/de/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
category: "Dokumentleitfaden"
section: life
life_topic: "가전·IT"
tags: ["PDF", "Redaction", "Privacy", "Metadata"]
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
image: "/assets/images/pdf-redaction-black-box-hidden-metadata-check-de.svg"
image_alt: "Synthetisches PDF: Überdecken lässt einen Treffer, Schwärzung keinen; Metadaten bleiben."
image_caption: "Eigener unabhängiger Test mit synthetischen Dokumenten"
sources:
  - title: "Adobe — Redact and sanitize PDFs in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redacting-sanitizing.html"
    note: "Schwärzung versus Bereinigung"
  - title: "PyMuPDF — Page: redaction"
    url: "https://pymupdf.readthedocs.io/en/latest/classes/page/redaction.html"
    note: "Offizielle Schwärzungs-API und Speichergrenzen"
---
Vor dem Versenden eines Dokuments Namen oder Nummern mit einem schwarzen Rechteck zu überdecken reicht möglicherweise nicht. Aussehen und gespeicherter Text eines PDF sind unterschiedliche Ebenen.

## Überdecken ist nicht Entfernen

Eine darüber gezeichnete Form kann Text unsichtbar machen, während der Originaltext gespeichert bleibt. Echte Schwärzung (Redaction) entfernt ausgewählte Inhalte. Die offizielle Adobe-Anleitung unterscheidet Schwärzung sichtbarer Inhalte von der Bereinigung verborgener Daten wie Metadaten oder eingebetteter Inhalte. [1]

Auch die PyMuPDF-Dokumentation erklärt die Schritte Markieren des Bereichs, Anwenden der Schwärzung und geeignetes Speichern. Bilder, Anmerkungen und anderswo wiederverwendete Daten müssen separat beachtet werden. [2]

## Zwei selbst erzeugte synthetische PDFs

Mit PyMuPDF 1.26.6 erstellten wir zwei einseitige PDFs im Speicher mit dem fiktiven Text DEMO-42 und der Dokumenteigenschaft subject DEMO-META. Eines erhielt eine schwarze Form, beim anderen wurde Schwärzung angewendet. Beide wurden als neue PDF-Bytes gespeichert und erneut geöffnet.

| Synthetisches PDF | Seitensuche DEMO-42 | Metadaten DEMO-META |
|---|---:|---|
| Form über Text | 1 Treffer | Bleiben |
| Schwärzung angewendet | 0 Treffer | Bleiben |

Das ist ein tatsächlich ausgeführter Test mit synthetischen Dokumenten. Zur eigenen Prüfung nur selbst erzeugte Testdateien statt sensibler Informationen verwenden.

```python
import fitz

word = "DEMO-42"
def make(mode):
    d = fitz.open()
    d.set_metadata({"subject": "DEMO-META"})
    p = d.new_page()
    p.insert_text((72, 72), word)
    r = p.search_for(word)[0]
    if mode == "cover":
        p.draw_rect(r, color=(0,0,0), fill=(0,0,0))
    else:
        p.add_redact_annot(r, fill=(0,0,0))
        p.apply_redactions()
    return fitz.open("pdf", d.tobytes(garbage=4))

cover = make("cover")
redacted = make("redact")
assert len(cover[0].search_for(word)) == 1
assert len(redacted[0].search_for(word)) == 0
assert redacted.metadata["subject"] == "DEMO-META"
print("cover=1; redacted=0; metadata remains")
```

Null Suchtreffer betrifft nur diese Zeichenfolge und dieses Beispiel. Es beweist nicht die Entfernung aller verborgenen Daten oder Dokumentensicherheit. Reale Dateien können Bilder, OCR-Ebenen, Kommentare, Anhänge, frühere Versionen und weitere Wege enthalten.



## Drei Prüfungen vor dem Teilen

1. Original sicher bewahren und auf einer separaten Verteilungskopie die echte Schwärzungsfunktion laut Hersteller nutzen. Entfernen kann irreversibel sein: Bereich und Kontext zuerst prüfen.
2. Nötige Bereinigung verborgener Daten an der Kopie durchführen. Eigenschaften, Anmerkungen, Anhänge und Links auf ungewollte Inhalte prüfen. Sensible Dokumente nicht in unzugelassene Onlinetools laden.
3. Gespeicherte Kopie erneut öffnen und jede Seite prüfen. Suche und Kopie für Inhalte, die man entfernen darf, und Testzeichenfolgen kontrollieren; OCR, Bilddarstellung und Barrierefreiheit prüfen. Eine ergebnislose Suche genügt nicht.

Bei sensiblen Dokumenten haben genehmigte Organisationsverfahren und unabhängige Prüfung Vorrang. Hier wurden nur synthetische Test-PDFs verwendet; keine echten personenbezogenen Informationen oder geschwärzten Fremddokumente gelesen oder rekonstruiert.
