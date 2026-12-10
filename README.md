# JayTag

**An open standard for 3D-printed QR tags on boxes, drawers and shelves.** A tag has a swappable paper insert with a QR code, a snap-on frame and sockets for every mount: 8 × 2 mm magnets, ears for a screw, a nail or a ribbon, and 19 mm double-sided tape. Every part of a given size fits every other, whoever designed or printed it.

![JayTag M taken apart: frame, window, insert, body, ears, tape, magnets and backing plate](assets/jaytag-exploded-en.png)

**Website:** [jaynest-app.github.io/tag](https://jaynest-app.github.io/tag/) · [Polski](https://jaynest-app.github.io/tag/) · [English](https://jaynest-app.github.io/tag/en/) · [日本語](https://jaynest-app.github.io/tag/ja/) · [Deutsch](https://jaynest-app.github.io/tag/de/)

> Draft 0.4. Dimensions may still change; version 1.0 follows the load tests.

**Square**

| | Insert | Body | Code and name area | Inserts per A4/Letter sheet |
|---|---|---|---|---|
| **S** | 40 × 40 | 45 × 45 × 5 | 36 × 36 | 24 |
| **M** | 60 × 60 | 65 × 65 × 5 | 56 × 56 | 12 |
| **L** | 80 × 80 | 85 × 85 × 5 | 76 × 76 | 6 |

**5:4 rectangle**

| | Insert | Body | Code and name area | Inserts per A4/Letter sheet |
|---|---|---|---|---|
| **S** | 40 × 50 | 45 × 55 × 5 | 36 × 46 | 16 |
| **M** | 60 × 75 | 65 × 80 × 5 | 56 × 71 | 9 |
| **L** | 80 × 100 | 85 × 105 × 5 | 76 × 96 | 4 |

Two front types: a pocket for a paper insert, or a flat front for UV printing, a sticker or engraving. The frame fits both.

## What's here

| Folder | Contents |
|---|---|
| `/` (`*.md`) | The website in Polish; `en/`, `ja/` and `de/` are the translations. Polish is the reference version. |
| `files/` | Print files for S, M and L (STL), print templates for designers (SVG and PDF, A4 and Letter) and the parametric model. The same files are on [Printables](https://www.printables.com/model/1949585-jaytag-open-qr-tag-for-boxes-drawers-and-wardrobes) and [MakerWorld](https://makerworld.com/en/models/3790371-jaytag-open-qr-tag-for-boxes-drawers-wardrobes). |
| `tools/` | `params.py` with every dimension, and the scripts that draw the figures. |
| `assets/` | Styles, logo and figures for the website. |

The website is built by GitHub Pages straight from the Markdown files; there is nothing to run before pushing. To change a page, edit its `.md` file, and make the same change in all four languages.

## Contributing

Measurements from your printer, mistakes and ideas are welcome in [Issues](https://github.com/jaynest-app/tag/issues). Until 1.0, dimension changes go in after test prints; after 1.0 the list of required sockets is frozen.

## Licence

The specification, drawings and models are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "JayTag, jaynest-app.github.io/tag". The scripts in `tools/` are under the [MIT licence](tools/LICENSE). See [LICENSE](LICENSE).

## Author and support

JayTag was created by [Marta Taszmowicz](https://www.linkedin.com/in/marta-taszmowicz/). The standard is free and will stay free; it works with any QR code and doesn't require any particular app. If it has been useful to you, you can show your appreciation through the links on [jaynest-app.github.io/tag](https://jaynest-app.github.io/tag/en/#support) or the Sponsor button of this repository, for example on [Ko-fi](https://ko-fi.com/jaytag).
