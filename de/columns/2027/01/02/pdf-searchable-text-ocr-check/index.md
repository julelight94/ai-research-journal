---
title: "PDF-Text sichtbar, aber nicht suchbar? Drei OCR-Prüfungen"
description: "Ein synthetischer PDF-Test trennt Text von Scanbildern, danach Zeichen und Lesereihenfolge prüfen."
permalink: "/de/columns/2027/01/02/pdf-searchable-text-ocr-check/"
category: "Dokumenten-Ratgeber"
section: "life"
layout: "localized-post"
lang: "de"
translation_of: "/columns/2027/01/02/pdf-searchable-text-ocr-check/"
image: "/assets/images/pdf-searchable-text-ocr-check-de.svg"
image_alt: "Text-PDF 1 Suchtreffer; Reines Bild-PDF 0 Suchtreffer; Fiktiver OCR-Fehler: Original ID-010 ≠ ID-O10. Eigener Test · OCR-Fehler fiktiv"
image_caption: "Eigener Test · OCR-Fehler fiktiv"
date: 2027-01-02 01:35:00 +0900
sources:
  - title: "W3C WAI — PDF7: Performing OCR on a scanned PDF document to provide actual text"
    url: "https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF7.html"
    note: "PDF7: OCR, Zeichen und Lesereihenfolge prüfen."
  - title: "Adobe Acrobat — Recognize text in scanned PDFs with Acrobat"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
    note: "Original bewahren und OCR prüfen."
  - title: "Google Drive Help — Convert PDF and photo files to text"
    url: "https://support.google.com/drive/answer/176692?hl=en"
    note: "Bild/PDF-Konvertierung und Formatgrenzen."
---

Sichtbare Wörter in einer PDF bedeuten nicht, dass die Datei durchsuchbaren und auswählbaren Text enthält. Ein Scan kann nur ein Bild sein. Optische Zeichenerkennung (OCR) erkennt Zeichen im Bild, garantiert aber keine Richtigkeit.

## Suchbarkeit und Barrierefreiheit sind verschieden

W3Cs WCAG-Technik PDF7 beschreibt OCR bei fehlender Quelldatei. Nach Umwandlung jede Seite auf korrekte Zeichen und Lesereihenfolge prüfen. Suchbarkeit garantiert nicht automatisch richtige Überschriften, Tabellenbeziehungen oder Alternativtexte. [1]

Adobe Acrobat empfiehlt zudem, eine Kopie des Originalscans zu bewahren und OCR-Ergebnisse zu prüfen und korrigieren. Google Drive weist bei Bild-/PDF-Textkonvertierung darauf hin, dass Tabellen, Spalten und Fußnoten nicht zuverlässig übernommen werden. [2][3]

## Lokaler Test mit fiktiven Dokumenten

Die Redaktion erzeugte mit PyMuPDF 1.26.6 eine PDF mit dem fiktiven Text ID-010 und eine zweite PDF mit derselben gerenderten Seite als Bild ausschließlich im Speicher. Suche im eingebetteten Text ohne OCR ergab beim ersten Dokument einen Treffer, beim Bild null. Die Textextraktion des Bilddokuments war leer.

```python
import fitz  # PyMuPDF
word = "ID-010"
text_doc = fitz.open()
page = text_doc.new_page()
page.insert_text((72, 72), word)
image = page.get_pixmap()

scan_doc = fitz.open()
scan_page = scan_doc.new_page(width=page.rect.width,
                              height=page.rect.height)
scan_page.insert_image(scan_page.rect, pixmap=image)

assert len(page.search_for(word)) == 1
assert len(scan_page.search_for(word)) == 0
assert scan_page.get_text().strip() == ""
assert word != "ID-O10"
print("Text: 1 hit; image-only: 0 hits")
```

Das ist ein ausgeführter synthetischer Dokumententest, keine Genauigkeitsmessung kommerzieller OCR. Apps mit automatischer OCR können auch Bild-PDFs durchsuchen; fehlende Treffer allein beweisen kein reines Bild.

Angenommen, OCR erkennt die Null als Buchstabe O und liefert ID-O10. Das ist ein fiktiver Fehler, kein beobachtetes OCR-Ergebnis. Ein Zeichen unterscheidet sich von ID-010, kann aber eine andere Kennung bedeuten. Kopierte Werte mit dem Original vergleichen, nicht nur das Aussehen.



## Drei Prüfungen an einer Kopie

1. **Suchen:** sichtbare Überschrift oder eindeutige Nummer suchen. Alle benötigten Seiten prüfen.
2. **Kopieren:** harmlosen Testtext in einen lokalen Editor einfügen. 0/O, 1/I, Daten, Vorzeichen und Einheiten prüfen; Tabellenzeilen, Spalten und Summen mit Original vergleichen.
3. **Reihenfolge:** mit Screenreader oder extrahiertem Text Spalten, Tabellen und Fußnoten prüfen. Für vollständige Barrierefreiheit auch Struktur und Tags prüfen.

Original behalten, an der OCR-Kopie arbeiten. Vertrauliche Verträge oder persönliche Daten nicht auf unautorisierte Konverter laden. Genehmigte lokale oder autorisierte Verarbeitung nutzen und Kopierbeschränkungen nicht umgehen. Keine echten Arbeitsdokumente oder persönlichen Daten im Test.
