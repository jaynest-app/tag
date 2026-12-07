# Narzędzia / Tools

- `params.py`: wszystkie wymiary standardu v0.4 w jednym miejscu (te same nazwy co parametry modelu w SolidCraft). / Every dimension of standard v0.4 in one place.
- `rysunek.py` i `dxf.py`: rysunek techniczny `JayTag-rysunek-v0.4.pdf` (2 arkusze A3, skala 1:1) i kontury `JayTag-rysunek-v0.4.dxf` (S, M, L, każda część na osobnej warstwie; w nazwie warstwy głębokość albo wysokość). `geom.py` to wspólna geometria. / Technical drawing (PDF) and 2D outlines (DXF).
- `szablony.py`: szablony zadruku 1:1 w `pliki/szablony/` (arkusze wkładek na A4 i Letter, płaski przód; SVG z warstwami i PDF). Bez dodatkowych bibliotek; PDF robi `rsvg-convert`. / Print templates at 1:1 (layered SVG and PDF).
- `rozstrzelony.py`: rysunek rozstrzelony na stronę główną, z plików STL (`assets/jaytag-rozstrzelony-*.svg`). / Exploded view for the home page.
- `rysunek_svg.py`: rysunek korpusu na stronę w czterech językach (`assets/jaytag-m-<język>.svg`). / Figure for the website.

```sh
cd narzedzia
python3 rysunek.py && python3 dxf.py   # matplotlib, numpy
python3 rysunek_svg.py M
python3 szablony.py
```

Licencja MIT (`LICENSE`); rysunki, które powstają, są na CC BY 4.0. / MIT licence; the drawings they produce are CC BY 4.0.
