---
title: "Avant de partager un PDF : un rectangle noir suffit-il ?"
description: "Un essai sur PDF synthétiques distingue recouvrement, véritable caviardage et données cachées."
date: 2027-01-02 11:35:00 +0900
permalink: "/fr/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
category: "Guide documentaire"
section: life
life_topic: "가전·IT"
tags: ["PDF", "Redaction", "Privacy", "Metadata"]
layout: "localized-post"
lang: "fr"
translation_of: "/columns/2027/01/02/pdf-redaction-black-box-hidden-metadata-check/"
image: "/assets/images/pdf-redaction-black-box-hidden-metadata-check-fr.svg"
image_alt: "PDF synthétique : un résultat après recouvrement, zéro après caviardage, métadonnées conservées."
image_caption: "Essai original indépendant sur documents fictifs"
sources:
  - title: "Adobe — Redact and sanitize PDFs in Acrobat Pro"
    url: "https://helpx.adobe.com/acrobat/desktop/protect-documents/redact-pdfs/redacting-sanitizing.html"
    note: "Caviardage et nettoyage distincts"
  - title: "PyMuPDF — Page: redaction"
    url: "https://pymupdf.readthedocs.io/en/latest/classes/page/redaction.html"
    note: "API officielle de caviardage et limites d'enregistrement"
---
Recouvrir un nom ou un numéro d'un rectangle noir avant d'envoyer un document peut être insuffisant. L'apparence du PDF et le texte enregistré sont deux couches différentes.

## Recouvrir ou supprimer

Dessiner une forme par-dessus peut masquer visuellement le texte tout en laissant le texte d'origine dans le fichier. Le véritable caviardage (redaction) supprime le contenu sélectionné. Adobe distingue officiellement caviardage du contenu visible et nettoyage des données cachées telles que métadonnées et contenu incorporé. [1]

La documentation PyMuPDF décrit également le marquage de la zone, l'application du caviardage puis l'enregistrement approprié. Images, annotations et données réutilisées ailleurs demandent une vérification séparée. [2]

## Essai sur deux PDF synthétiques créés pour l'occasion

Avec PyMuPDF 1.26.6, nous avons créé en mémoire deux PDF d'une page contenant DEMO-42, chaîne fictive, et la propriété subject DEMO-META. L'un est couvert par une forme noire, l'autre caviardé. Les deux ont été enregistrés en nouveaux octets PDF puis rouverts.

| PDF synthétique | Recherche DEMO-42 sur la page | Métadonnée DEMO-META |
|---|---:|---|
| Forme superposée | 1 résultat | Subsiste |
| Caviardage appliqué | 0 résultat | Subsiste |

C'est un essai réellement exécuté sur des documents synthétiques. Pour vérifier le principe soi-même, n'utiliser que ses propres documents de test, pas de données sensibles.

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

Zéro résultat ne concerne que cette chaîne et cet exemple. Cela ne démontre pas la suppression de toutes les données cachées ni la sécurité du document. Les fichiers réels peuvent comporter images, couches OCR, annotations, pièces jointes, versions antérieures et autres voies.



## Trois vérifications avant partage

1. Conserver l'original en sécurité et utiliser la véritable fonction de caviardage du fabricant sur une copie de diffusion distincte. La suppression peut être irréversible : vérifier la zone et le contexte d'abord.
2. Nettoyer aussi les données cachées nécessaires dans la copie de diffusion. Examiner propriétés, annotations, pièces jointes et liens. Ne pas téléverser de documents sensibles dans des outils en ligne non autorisés.
3. Rouvrir le fichier enregistré et examiner chaque page. Vérifier recherche et copie des contenus que l'on est autorisé à supprimer et des chaînes de test, affichage OCR/images et accessibilité. Une recherche infructueuse seule ne suffit pas.

Pour des documents sensibles, privilégier la procédure approuvée de l'organisation et une vérification indépendante. Seuls des PDF synthétiques ont été utilisés ici, sans lire ni restaurer de véritables données personnelles ou de documents caviardés d'autrui.
