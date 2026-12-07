---
lang: pl
ref: templates
title: Szablony zadruku
description: "Szablony SVG 1:1 dla grafików: arkusze wkładek JayTag na A4 i Letter oraz płaski przód pod nadruk UV, naklejkę albo grawer, ze strefą bezpieczną i pasem pod ramką."
---

# Szablony zadruku

Szablony pokazują, gdzie zmieścić kod QR i nazwę, a gdzie tylko tło. Wszystkie są w skali 1:1, w milimetrach.

- **Arkusz wkładek** na A4 albo Letter: drukujesz, tniesz po liniach i wkładasz do kieszeni.
- **Płaski przód**: jedna plakietka pod nadruk UV, naklejkę albo grawer prosto na korpusie.

## Dwie strefy

- **Strefa bezpieczna** (zielona linia): kod i nazwa. Widać ją zawsze, z ramką i bez.
- **Pas, który może zasłonić ramka** (żółty): tylko tło albo ozdoba. Bez ramki go widać, z ramką nie, więc nic ważnego nie może tam wejść.

Kod rób ciemny na jasnym tle, najlepiej czarny na białym, z pustym marginesem dookoła.

## Pliki

| Rozmiar | Arkusz A4 | Arkusz Letter | Płaski przód |
|---|---|---|---|
| S, kwadrat | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-flat-front.svg) |
| M, kwadrat | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-flat-front.svg) |
| L, kwadrat | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-flat-front.svg) |
| S, prostokąt 5:4 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-flat-front.svg) |
| M, prostokąt 5:4 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-flat-front.svg) |
| L, prostokąt 5:4 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-flat-front.svg) |

Wszystko naraz w PDF: arkusze [A4](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-sheets-A4.pdf), [Letter](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-sheets-Letter.pdf), [płaski przód](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-flat-front.pdf). Całość jest w folderze [`files/templates`](https://github.com/jaynest-app/tag/tree/main/files/templates).

## Jak używać

1. Otwórz SVG w programie graficznym (Inkscape, Illustrator, Affinity). Projektuj na warstwie „GRAFIKA”; w arkuszu zaprojektuj jedną wkładkę i powiel ją.
2. Przed drukiem ukryj warstwy ze strefami. Linie cięcia zostaw.
3. Drukuj w skali 100%, bez dopasowania do strony.

## Wymiary

| mm | S | M | L |
|---|---|---|---|
| Kwadrat: strefa bezpieczna | 36 × 36 | 56 × 56 | 76 × 76 |
| Kwadrat: pole zadruku na płaskim przodzie | 41 × 41 | 61 × 61 | 81 × 81 |
| Kwadrat: wkładek na arkuszu | 24 | 12 | 6 |
| Prostokąt: strefa bezpieczna | 36 × 46 | 56 × 71 | 76 × 96 |
| Prostokąt: pole zadruku na płaskim przodzie | 41 × 51 | 61 × 76 | 81 × 101 |
| Prostokąt: wkładek na arkuszu | 16 | 9 | 4 |

Przy prostokącie szablon proponuje kwadrat na QR u góry i pas na kod pod nim. Opisy w szablonach są po polsku i po angielsku. Wymiary pochodzą ze [specyfikacji](../specification/), a szablony rysuje skrypt `tools/templates.py`.
