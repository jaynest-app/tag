# JayTag

**An open standard for 3D-printed QR tags on boxes, drawers and shelves.** A tag has a swappable paper insert with a QR code, a snap-on frame and sockets for every mount: 8 × 2 mm magnets, ears for a screw, a nail or a ribbon, and 19 mm double-sided tape. Every part of a given size fits every other, whoever designed or printed it.

**Website:** [tag.jaynest.app](https://tag.jaynest.app) · [Polski](https://tag.jaynest.app/) · [English](https://tag.jaynest.app/en/) · [日本語](https://tag.jaynest.app/ja/) · [Deutsch](https://tag.jaynest.app/de/)

> Draft 0.3. Dimensions may still change; version 1.0 follows the load tests.

| | Insert | Body | Code and name area | Inserts per A4/Letter sheet |
|---|---|---|---|---|
| **S** | 40 × 40 | 48 × 48 × 5 | 32 × 32 | 24 |
| **M** | 60 × 60 | 68 × 68 × 5 | 52 × 52 | 12 |
| **L** | 80 × 80 | 88 × 88 × 5 | 72 × 72 | 6 |

## What's here

| Folder | Contents |
|---|---|
| `/` (`*.md`) | The website in Polish; `en/`, `ja/` and `de/` are the translations. Polish is the reference version. |
| `pliki/` | Print files for S, M and L (PLA and PETG parts) and the parametric model. |
| `narzedzia/` | `params.py` with every dimension, and the scripts that draw the figures. |
| `assets/` | Styles, logo and figures for the website. |

The website is built by GitHub Pages straight from the Markdown files; there is nothing to run before pushing. To change a page, edit its `.md` file, and make the same change in all four languages.

## Contributing

Measurements from your printer, mistakes and ideas are welcome in [Issues](https://github.com/jaynest-app/tag/issues). Until 1.0, dimension changes go in after test prints; after 1.0 the list of required sockets is frozen.

## Licence

The specification, drawings and models are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); credit "JayTag, tag.jaynest.app". The scripts in `narzedzia/` are under the [MIT licence](narzedzia/LICENSE). See [LICENSE](LICENSE).

## Author and support

JayTag was created by [Marta Taszmowicz](https://www.linkedin.com/in/marta-taszmowicz/). The standard is free and will stay free; it works with any QR code and doesn't require any particular app. If it has been useful to you, you can show your appreciation through the links on [tag.jaynest.app](https://tag.jaynest.app/en/#wsparcie) or the Sponsor button of this repository.
