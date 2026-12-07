---
lang: en
ref: templates
title: Print templates
description: "1:1 SVG templates for designers: JayTag insert sheets for A4 and Letter and the flat front for UV printing, stickers or engraving, with the safe area and the band under the frame."
---

# Print templates

The templates show where the QR code and the name fit, and where only background may go. All of them are 1:1, in millimetres.

- **Insert sheet** for A4 or Letter: print it, cut along the lines and put the inserts in the pockets.
- **Flat front**: a single tag for UV printing, a sticker or engraving straight on the body.

## Two zones

- **Safe area** (green line): the code and the name. Always visible, with or without a frame.
- **Band the frame may cover** (yellow): background or decoration only. Visible without a frame, hidden with one, so nothing important may go there.

Make the code dark on a light background, ideally black on white, with an empty margin around it.

## Files

| Size | Sheet A4 | Sheet Letter | Flat front |
|---|---|---|---|
| S, square | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-flat-front.svg) |
| M, square | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-flat-front.svg) |
| L, square | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-flat-front.svg) |
| S, 5:4 rectangle | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-flat-front.svg) |
| M, 5:4 rectangle | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-flat-front.svg) |
| L, 5:4 rectangle | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-flat-front.svg) |

All at once as PDF: sheets [A4](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-sheets-A4.pdf), [Letter](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-sheets-Letter.pdf), [flat front](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-flat-front.pdf). Everything is in the [`files/templates`](https://github.com/jaynest-app/tag/tree/main/files/templates) folder.

## How to use them

1. Open the SVG in a graphics program (Inkscape, Illustrator, Affinity). Design on the "ARTWORK" layer; on a sheet, design one insert and repeat it.
2. Hide the zone layers before printing. Keep the cut lines.
3. Print at 100 %, without fitting to the page.

## Dimensions

| mm | S | M | L |
|---|---|---|---|
| Square: safe area | 36 × 36 | 56 × 56 | 76 × 76 |
| Square: printable area on the flat front | 41 × 41 | 61 × 61 | 81 × 81 |
| Square: inserts per sheet | 24 | 12 | 6 |
| Rectangle: safe area | 36 × 46 | 56 × 71 | 76 × 96 |
| Rectangle: printable area on the flat front | 41 × 51 | 61 × 76 | 81 × 101 |
| Rectangle: inserts per sheet | 16 | 9 | 4 |

For the rectangle the template suggests a square for the QR at the top and a strip for the code below it. The labels in the templates are in Polish and English. The dimensions come from the [specification](../specification/), and the script `tools/templates.py` draws the templates.
