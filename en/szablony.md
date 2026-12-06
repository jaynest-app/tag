---
lang: en
ref: szablony
title: Print templates
description: "1:1 templates for designing JayTag inserts and UV prints on the body: cut lines, frame window and print area for S, M and L."
---

# Print templates

The templates show where the QR code and the name fit. Each page is one size and shape at 1:1, with three variants side by side:

1. **Insert with frame.** The cut line is the size of the insert. The frame covers 1.5 mm on each side, so the QR and the code must fit in the print area: insert − 4.
2. **Insert without frame.** The whole insert is visible. The print area keeps a 1.5 mm margin for inaccurate cutting.
3. **Body for UV printing.** The outline of the body with a flat front. The print area starts 2 mm from the edge, away from the rounded corners. The ticks on the edges mark their centres and help you line the body up in the printer.

For the 5:4 rectangle the template suggests a square for the QR at the top and a strip for the code below it.

| Print area | S | M | L |
|---|---|---|---|
| Square, insert with frame | 36 × 36 | 56 × 56 | 76 × 76 |
| Square, insert without frame | 37 × 37 | 57 × 57 | 77 × 77 |
| Square, UV body | 41 × 41 | 61 × 61 | 81 × 81 |
| Rectangle, insert with frame | 36 × 46 | 56 × 71 | 76 × 96 |
| Rectangle, insert without frame | 37 × 47 | 57 × 72 | 77 × 97 |
| Rectangle, UV body | 41 × 51 | 61 × 76 | 81 × 101 |

## Files

- [All templates in one PDF](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-szablony-v0.4.pdf) (6 landscape A4 pages). Print at 100 %, without fitting to the page.
- SVG for graphics programs, one per size and shape, in the [`pliki/szablony`](https://github.com/jaynest-app/tag/tree/main/pliki/szablony) folder.

The labels in the templates are in Polish and English. The dimensions come from the [specification](../specyfikacja/), and the script `narzedzia/szablony.py` draws the templates.
