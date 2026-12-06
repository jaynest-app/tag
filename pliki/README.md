# Pliki do druku / Print files

Każdy rozmiar ma komplet w osobnym folderze. Pliki z tym samym numerem wczytaj razem jako jeden obiekt z kilku części, a częściom PETG przypisz drugi materiał. Przepis: [tag.jaynest.app/druk](https://tag.jaynest.app/druk/).

Each size has a full set in its own folder. Load files with the same number together as one multi-part object and give the PETG parts the second material. Recipe: [tag.jaynest.app/en/druk](https://tag.jaynest.app/en/druk/).

```
pliki/
  S/  M/  L/
    JayTag-<R>-1-korpus-PLA.stl       korpus / body
    JayTag-<R>-1-podkladka-PETG.stl   podkładka w polu na taśmę / pad in the tape area
    JayTag-<R>-2-ramka-PLA.stl        ramka / frame
    JayTag-<R>-3-uszy-PLA.stl         uszy: wkręt, gwoździk, wstążka / ears: screw, nail, ribbon
    JayTag-<R>-3-podpory-PETG.stl     podpory pod językami uszu / supports under the ear tongues
  model/
    jaytag.scad                       model parametryczny OpenSCAD: rozmiar, część, rodzaj ucha, magnes ukryty
                                      (konfigurator MakerWorld / MakerWorld customizer, OpenSCAD 2021)
    jaytag-v0.3.sc                    model parametryczny SolidCraft (tabela konfiguracji S, M, L)
```

`jaytag.scad`: `part = plate_PLA` i `plate_PETG` dają płyty, które pasują do siebie: wczytaj obie jako jeden obiekt z kilku części. / `plate_PLA` and `plate_PETG` line up: load both as one multi-part object.

Uszy są takie same we wszystkich rozmiarach. / The ears are the same in every size.
