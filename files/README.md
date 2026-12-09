# Pliki do druku / Print files

Każdy rozmiar ma osobny folder, kwadrat i prostokąt 5:4; uszy, wspólne dla wszystkich, są w `ears`. Pliki z tym samym numerem wczytaj razem jako jeden obiekt z kilku części, a częściom PETG przypisz drugi materiał. Przepis: [jaynest-app.github.io/tag/printing](https://jaynest-app.github.io/tag/printing/).

Each size has its own folder, square and 5:4 rectangle; the ears, shared by all sizes, are in `ears`. Load files with the same number together as one multi-part object and give the PETG parts the second material. Recipe: [jaynest-app.github.io/tag/en/printing](https://jaynest-app.github.io/tag/en/printing/).

```
files/
  S/  M/  L/
    JayTag-<R>-1-body-PLA.stl                       korpus, płaski tył / body, flat back
    JayTag-<R>-body-flat-PLA.stl                    płaski przód (UV, naklejka, grawer), przodem do stołu / flat front, front down
    JayTag-<R>-2-frame-PLA.stl                      ramka / frame
    JayTag-<R>-rectangle-1-body-PLA.stl             to samo dla prostokąta 5:4 / the same for the 5:4 rectangle
    JayTag-<R>-rectangle-body-flat-PLA.stl
    JayTag-<R>-rectangle-2-frame-PLA.stl
    JayTag-<R>-4-backing-plate-PLA.stl              kontra T, gniazdami do góry / T backing plate, sockets up
    JayTag-<R>-rectangle-4-backing-plate-PLA.stl
  ears/
    JayTag-3-ears-PLA.stl                           uszy: wkręt, gwoździk, wstążka / ears: screw, nail, ribbon
    JayTag-3-supports-PETG.stl                      podpory pod językami uszu / supports under the ear tongues
    JayTag-3-ear-<screw|nail|ribbon>-PLA.stl        pojedyncze ucho / a single ear
    JayTag-3-ear-support-PETG.stl                   podpora do pojedynczego ucha / support for a single ear
  templates/                                        szablony zadruku SVG i PDF / print templates
  model/
    jaytag.scad                                     model parametryczny OpenSCAD: rozmiar, kształt, część, rodzaj ucha,
                                                    przód (kieszeń albo pod UV), magnes ukryty
                                                    (konfigurator MakerWorld / MakerWorld customizer, OpenSCAD 2021)
    jaytag-v0.4.sc                                  model parametryczny SolidCraft (konfiguracje S, M, L, S-P, M-P, L-P)
```

`jaytag.scad`: `part = plate_PLA` i `plate_PETG` dają płyty, które pasują do siebie: wczytaj obie jako jeden obiekt z kilku części. / `plate_PLA` and `plate_PETG` line up: load both as one multi-part object.

Uszy są takie same we wszystkich rozmiarach i kształtach. / The ears are the same in every size and shape.
