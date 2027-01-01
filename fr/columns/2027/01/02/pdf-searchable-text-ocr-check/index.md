---
title: "Texte PDF visible mais introuvable ? Trois vérifications OCR"
description: "Un test PDF synthétique distingue texte et images, puis vérifie caractères et ordre de lecture."
permalink: "/fr/columns/2027/01/02/pdf-searchable-text-ocr-check/"
category: "Guide documentaire"
section: "life"
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/pdf-searchable-text-ocr-check/"
image: "/assets/images/pdf-searchable-text-ocr-check-fr.svg"
image_alt: "PDF texte 1 résultat; PDF image seule 0 résultat; Erreur OCR fictive: Original ID-010 ≠ ID-O10. Test indépendant · erreur OCR fictive"
image_caption: "Test indépendant · erreur OCR fictive"
date: 2027-01-02 01:35:00 +0900
sources:
  - title: "W3C WAI — PDF7: Performing OCR on a scanned PDF document to provide actual text"
    url: "https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF7.html"
    note: "PDF7 : OCR, vérification des caractères et ordre."
  - title: "Adobe Acrobat — Recognize text in scanned PDFs with Acrobat"
    url: "https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html"
    note: "Conserver l'original et vérifier l'OCR."
  - title: "Google Drive Help — Convert PDF and photo files to text"
    url: "https://support.google.com/drive/answer/176692?hl=en"
    note: "Conversion image/PDF et limites de format."
---

Voir des mots dans un PDF ne signifie pas qu'il contient du texte sélectionnable et interrogeable. Un document numérisé peut n'être qu'une image. La reconnaissance optique de caractères (OCR) identifie le texte correspondant à l'image sans garantir son exactitude.

## Recherche et accessibilité ne sont pas identiques

La technique WCAG PDF7 du W3C décrit l'OCR lorsque le fichier source n'est plus disponible. Après conversion, vérifier chaque page, les caractères et l'ordre de lecture. Un texte interrogeable ne garantit pas automatiquement les titres structurés, les relations du tableau et les textes alternatifs. [1]

La documentation Adobe Acrobat conseille de garder une copie de la numérisation d'origine et de vérifier ou corriger l'OCR. Google Drive indique que la conversion image/PDF vers texte peut mal transférer les tableaux, colonnes et notes de bas de page. [2][3]

## Test local avec documents fictifs

La rédaction a utilisé PyMuPDF 1.26.6 pour créer en mémoire un PDF avec ID-010 fictif et un autre PDF contenant la page rendue sous forme d'image. Sans OCR, la recherche de texte intégré a donné un résultat dans le premier, zéro dans l'image seule. L'extraction du texte de cette dernière était vide.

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

C'est un test synthétique exécuté, pas une évaluation de précision d'un OCR commercial. Une application à OCR automatique peut trouver du texte dans une image; l'échec d'une recherche ne suffit pas à prouver qu'il s'agit uniquement d'une image.

Supposons que l'OCR lise zéro comme la lettre O et produise ID-O10. C'est une erreur fictive, pas un résultat observé. Une seule différence avec ID-010 peut désigner un autre identifiant dans un processus. Comparer la valeur copiée à l'original, pas seulement l'aspect.



## Trois contrôles sur une copie

1. **Recherche :** rechercher un titre ou identifiant visible. Vérifier toutes les pages nécessaires.
2. **Copie :** coller du texte de test sans risque dans un éditeur local. Vérifier 0/O, 1/I, dates, signes et unités; comparer lignes, colonnes et totaux à l'original.
3. **Ordre :** utiliser un lecteur d'écran ou le texte extrait pour vérifier colonnes, tableaux et notes. Pour l'accessibilité complète, vérifier structure et balises.

Conserver l'original et travailler sur une copie OCR. Ne pas envoyer contrats confidentiels ou données personnelles à des sites de conversion non autorisés. Utiliser un traitement local approuvé ou autorisé sans contourner les restrictions de copie. Aucun document professionnel réel ou donnée personnelle dans ce test.
