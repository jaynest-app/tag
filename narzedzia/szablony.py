"""Szablony zadruku JayTag dla grafików, w skali 1:1 i w milimetrach. Tylko biblioteka standardowa.

Zapisuje w ../pliki/szablony/:
  JayTag-<R>[-prostokat]-arkusz-A4.svg i -arkusz-Letter.svg   arkusz wkładek do wydrukowania i pocięcia (12 plików)
  JayTag-<R>[-prostokat]-plaski-przod.svg                     płaski przód korpusu: nadruk UV, naklejka, grawer (6 plików)
Jeśli jest rsvg-convert, także JayTag-arkusze-A4.pdf, JayTag-arkusze-Letter.pdf i JayTag-plaski-przod.pdf.

Każdy SVG ma warstwy (Inkscape; w innych programach to grupy o tych samych nazwach):
  1 grafika (pusta, tu się projektuje), 2 pas, który może zasłonić ramka, 3 strefa bezpieczna, 4 linie, 5 opis.
Opisy są po polsku i po angielsku, bo szablony trafiają do programów graficznych w każdym języku.
"""
import os
import shutil
import subprocess

from params import (WKLADKA, SIATKA, SIATKA_P, R_KORPUS, STREFA_OD_KRAWEDZI, RAMKA_ZACHODZI, korpus, wkladka)

WERSJA = "v0.4"
ADRES = "jaynest-app.github.io/tag"
PAPIER = {"A4": (210.0, 297.0), "Letter": (215.9, 279.4)}
MARGINES_PLASKI = 2.0      # nadruk na płaskim przodzie: 2 mm od krawędzi korpusu, z daleka od zaokrągleń
R_OKNA = 1.5               # naroża okna ramki

CIECIE, PAS, STREFA, SUGESTIA, SZARY = "#111111", "#f2b234", "#2e8b4a", "#8a8a8a", "#555555"
WARSTWY = [("grafika", "1 GRAFIKA: tu projektuj / ARTWORK: design here"),
           ("pas", "2 Może zasłonić ramka / The frame may cover this (hide before printing)"),
           ("strefa", "3 Strefa bezpieczna: kod i nazwa / Safe area: code and name (hide before printing)"),
           ("linie", "4 Linie / Lines"),
           ("opis", "5 Opis / Notes")]


def n(v):
    return f"{v:.3f}".rstrip("0").rstrip(".")


def pl(v):
    return n(v).replace(".", ",")


def prost(x, y, w, h, r=0.0):
    """Ścieżka prostokąta z zaokrąglonymi narożami; (x, y) to lewy górny róg."""
    if r <= 0:
        return f"M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z"
    return (f"M{n(x + r)} {n(y)}h{n(w - 2 * r)}a{n(r)} {n(r)} 0 0 1 {n(r)} {n(r)}v{n(h - 2 * r)}"
            f"a{n(r)} {n(r)} 0 0 1 {n(-r)} {n(r)}h{n(2 * r - w)}a{n(r)} {n(r)} 0 0 1 {n(-r)} {n(-r)}v{n(2 * r - h)}"
            f"a{n(r)} {n(r)} 0 0 1 {n(r)} {n(-r)}z")


def tekst(x, y, t, size=2.6, kolor=SZARY, waga="normal", kotwica="start"):
    t = t.replace("&", "&amp;").replace("<", "&lt;")
    return (f'<text x="{n(x)}" y="{n(y)}" font-family="Helvetica, Arial, sans-serif" font-size="{n(size)}" '
            f'font-weight="{waga}" text-anchor="{kotwica}" fill="{kolor}">{t}</text>')


def svg(szer, wys, tytul, tresc):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
           f'width="{n(szer)}mm" height="{n(wys)}mm" viewBox="0 0 {n(szer)} {n(wys)}">',
           f"<title>{tytul}</title>",
           f"<desc>JayTag {WERSJA}, {ADRES}, CC BY 4.0, Marta Taszmowicz. 1 jednostka = 1 mm / 1 unit = 1 mm.</desc>"]
    for ident, nazwa in WARSTWY:
        out.append(f'<g id="{ident}" inkscape:groupmode="layer" inkscape:label="{nazwa}">')
        out += tresc.get(ident, [])
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out) + "\n"


def strefy(tresc, cx, cy, w, h, zewn, r_zewn):
    """Pas pod ramką i strefa bezpieczna plakietki z wkładką w × h i środkiem (cx, cy).

    zewn: zewnętrzny obrys zadruku (wkładka albo pole nadruku na płaskim przodzie).
    """
    zw, zh = zewn
    ow, oh = w - 2 * RAMKA_ZACHODZI, h - 2 * RAMKA_ZACHODZI
    sw, sh = w - 2 * STREFA_OD_KRAWEDZI, h - 2 * STREFA_OD_KRAWEDZI
    tresc["pas"].append(f'<path d="{prost(cx - zw / 2, cy - zh / 2, zw, zh, r_zewn)}'
                        f'{prost(cx - ow / 2, cy - oh / 2, ow, oh, R_OKNA)}" fill="{PAS}" fill-opacity="0.4" '
                        f'fill-rule="evenodd"/>')
    x, y = cx - sw / 2, cy - sh / 2
    tresc["strefa"].append(f'<path d="{prost(x, y, sw, sh)}" fill="none" stroke="{STREFA}" stroke-width="0.2"/>')
    if sh - sw > 6:   # prostokąt: propozycja kwadratu na QR i pasa na kod pod nim
        tresc["strefa"].append(f'<path d="M{n(x)} {n(y + sw)}h{n(sw)}" fill="none" stroke="{SUGESTIA}" '
                               f'stroke-width="0.15" stroke-dasharray="1 0.8"/>')
        tresc["strefa"].append(tekst(cx, y + sw / 2 + 1, "QR", 3, SUGESTIA, kotwica="middle"))
        tresc["strefa"].append(tekst(cx, y + sw + (sh - sw) / 2 + 0.9, "kod / code", 2.4, SUGESTIA, kotwica="middle"))
    else:
        tresc["strefa"].append(tekst(cx, cy + 1, "QR + kod / code", 2.4, SUGESTIA, kotwica="middle"))
    return (ow, oh), (sw, sh)


def legenda(x, y, linia, kolumna, obrys):
    """Legenda: kwadrat koloru i opis, w dwóch wierszach."""
    out = []
    for i, (kolor, wypel, t) in enumerate([(CIECIE, False, obrys),
                                           (STREFA, False, "strefa bezpieczna: kod i nazwa / safe area: code and name"),
                                           (PAS, True, "tu może być tło; ramka może to zasłonić / background only; the frame may cover it")]):
        xx, yy = x + (i % kolumna) * 88, y + (i // kolumna) * linia
        out.append(f'<rect x="{n(xx)}" y="{n(yy - 2)}" width="4" height="2.2" fill="{kolor if wypel else "none"}" '
                   f'fill-opacity="0.4" stroke="{kolor}" stroke-width="0.2"/>')
        out.append(tekst(xx + 5.5, yy, t, 2.3))
    return out


def nazwa_ksztaltu(p):
    return "prostokąt 5:4 / 5:4 rectangle" if p else "kwadrat / square"


def arkusz(r, p, papier):
    W, H = PAPIER[papier]
    w, h = wkladka(r, p)
    kol, wier = (SIATKA_P if p else SIATKA)[r]
    x0, y0 = (W - kol * w) / 2, (H - wier * h) / 2
    t = {k: [] for k, _ in WARSTWY}
    for i in range(kol):
        for j in range(wier):
            okno, strefa = strefy(t, x0 + (i + 0.5) * w, y0 + (j + 0.5) * h, w, h, (w, h), 0)
    # linie cięcia przez cały arkusz, 4 mm poza siatkę, żeby dało się przyłożyć linijkę
    d = []
    for i in range(kol + 1):
        d.append(f"M{n(x0 + i * w)} {n(y0 - 4)}v{n(wier * h + 8)}")
    for j in range(wier + 1):
        d.append(f"M{n(x0 - 4)} {n(y0 + j * h)}h{n(kol * w + 8)}")
    t["linie"].append(f'<path d="{"".join(d)}" fill="none" stroke="{CIECIE}" stroke-width="0.15"/>')
    tytul = f"JayTag {r} · {nazwa_ksztaltu(p)} · {papier} · {kol * wier} × {pl(w)} × {pl(h)} mm"
    t["opis"].append(tekst(15, 9, tytul, 3.4, CIECIE, "bold"))
    t["opis"].append(tekst(15, 13, f"Drukuj w skali 100%, bez dopasowania do strony / Print at 100 %, no fit to page. "
                                   f"Strefa bezpieczna / safe area {pl(strefa[0])} × {pl(strefa[1])} mm.", 2.3))
    t["opis"] += legenda(15, H - 10.5, 3.8, 2, "linia cięcia / cut line")
    t["opis"].append(tekst(15, H - 3, f"{ADRES} · {WERSJA} · CC BY 4.0 · Marta Taszmowicz", 2))
    return svg(W, H, tytul, t)


def plaski(r, p):
    k = korpus(r, p)
    w, h = k["wkladka"]
    kw, kh = k["korpus"]
    W, H = max(kw + 30, 100), kh + 46
    cx, cy = W / 2, 20 + kh / 2
    t = {x: [] for x, _ in WARSTWY}
    pole = (kw - 2 * MARGINES_PLASKI, kh - 2 * MARGINES_PLASKI)
    okno, strefa = strefy(t, cx, cy, w, h, pole, max(R_KORPUS - MARGINES_PLASKI, 0.5))
    t["linie"].append(f'<path d="{prost(cx - kw / 2, cy - kh / 2, kw, kh, R_KORPUS)}" fill="none" stroke="{CIECIE}" '
                      f'stroke-width="0.2"/>')
    t["linie"].append(f'<path d="M{n(cx)} {n(cy - kh / 2 - 4)}v3M{n(cx)} {n(cy + kh / 2 + 1)}v3'
                      f'M{n(cx - kw / 2 - 4)} {n(cy)}h3M{n(cx + kw / 2 + 1)} {n(cy)}h3" fill="none" stroke="{CIECIE}" '
                      f'stroke-width="0.2"/>')
    tytul = f"JayTag {r} · {nazwa_ksztaltu(p)} · płaski przód / flat front"
    t["opis"].append(tekst(6, 7, tytul, 3, CIECIE, "bold"))
    t["opis"].append(tekst(6, 11, "nadruk UV, naklejka albo grawer / UV print, sticker or engraving", 2.3))
    y = cy + kh / 2 + 9
    for wiersz in (f"obrys korpusu / body outline {pl(kw)} × {pl(kh)} mm, R{pl(R_KORPUS)} (nie ciąć / do not cut)",
                   f"pole zadruku / printable {pl(pole[0])} × {pl(pole[1])} mm (żółty pas / yellow band: ramka może zasłonić / frame may cover)",
                   f"strefa bezpieczna / safe area {pl(strefa[0])} × {pl(strefa[1])} mm (zielona / green: kod i nazwa / code and name)"):
        t["opis"].append(tekst(6, y, wiersz, 1.9))
        y += 3.2
    t["opis"].append(tekst(6, y + 1, f"{ADRES} · {WERSJA} · CC BY 4.0 · Marta Taszmowicz", 1.8))
    return svg(W, H, tytul, t)


def main():
    cel = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pliki", "szablony"))
    os.makedirs(cel, exist_ok=True)
    zestawy = {"JayTag-arkusze-A4.pdf": [], "JayTag-arkusze-Letter.pdf": [], "JayTag-plaski-przod.pdf": []}
    for p in (False, True):
        for r in "SML":
            baza = f"JayTag-{r}{'-prostokat' if p else ''}"
            for papier in PAPIER:
                plik = os.path.join(cel, f"{baza}-arkusz-{papier}.svg")
                open(plik, "w", encoding="utf-8").write(arkusz(r, p, papier))
                zestawy[f"JayTag-arkusze-{papier}.pdf"].append(plik)
            plik = os.path.join(cel, f"{baza}-plaski-przod.svg")
            open(plik, "w", encoding="utf-8").write(plaski(r, p))
            zestawy["JayTag-plaski-przod.pdf"].append(plik)
    if shutil.which("rsvg-convert"):
        for pdf, pliki in zestawy.items():
            subprocess.run(["rsvg-convert", "-f", "pdf", "-o", os.path.join(cel, pdf), *pliki], check=True)
    print("ok", cel)


if __name__ == "__main__":
    main()
