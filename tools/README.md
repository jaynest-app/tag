# Narzędzia / Tools

- `params.py`: wszystkie wymiary standardu v0.4 w jednym miejscu (te same nazwy co parametry modelu w SolidCraft). / Every dimension of standard v0.4 in one place.
- `drawing.py` i `dxf.py`: rysunek techniczny `JayTag-drawing-v0.4.pdf` (2 arkusze A3, skala 1:1) i kontury `JayTag-drawing-v0.4.dxf` (S, M, L, każda część na osobnej warstwie; w nazwie warstwy głębokość albo wysokość). `geom.py` to wspólna geometria. / Technical drawing (PDF) and 2D outlines (DXF).
- `templates.py`: szablony zadruku 1:1 w `files/templates/` (arkusze wkładek na A4 i Letter, płaski przód; SVG z warstwami i PDF). Bez dodatkowych bibliotek; PDF robi `rsvg-convert`. / Print templates at 1:1 (layered SVG and PDF).
- `exploded.py`: rysunek rozstrzelony na stronę główną, z plików STL (`assets/jaytag-exploded-*.svg`). / Exploded view for the home page.
- `drawing_svg.py`: rysunek korpusu na stronę w czterech językach (`assets/jaytag-m-<język>.svg`). / Figure for the website.

```sh
cd tools
python3 drawing.py && python3 dxf.py   # matplotlib, numpy
python3 drawing_svg.py M
python3 templates.py
```

Licencja MIT (`LICENSE`); rysunki, które powstają, są na CC BY 4.0. / MIT licence; the drawings they produce are CC BY 4.0.
