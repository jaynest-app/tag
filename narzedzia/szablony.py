"""Szablony zadruku JayTag v0.4 w skali 1:1: wkładka do ramki, wkładka bez ramki i korpus pod nadruk UV.

Jedna strona A4 poziomo na rozmiar i kształt (S, M, L × kwadrat, prostokąt 5:4).
Zapisuje ../pliki/szablony/JayTag-szablony-v0.4.pdf (wszystkie strony) i po jednym SVG na stronę.
Opisy są po polsku i po angielsku, bo szablony trafiają do programów graficznych w każdym języku.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402
from matplotlib.patches import Polygon  # noqa: E402

from params import (WKLADKA, PROSTOKAT, LUZ_KIESZENI, SCIANKA, R_KORPUS, RAMKA_ZACHODZI,  # noqa: E402
                    STREFA_OD_KRAWEDZI)
from geom import rrect  # noqa: E402

A4 = (297.0, 210.0)
MARGINES_BEZ_RAMKI = 1.5   # wkładka bez ramki: margines na niedokładne cięcie
MARGINES_UV = 2.0          # korpus pod UV: nadruk 2 mm od krawędzi, z daleka od zaokrągleń
R_OKNA = 1.5

CIECIE = "#111111"
WIDOCZNE = "#2f6db5"
STREFA = "#d8efdc"
STREFA_LINIA = "#3d8b4f"
SUGESTIA = "#9a9a9a"
SZARY = "#555555"
WERSJA = "v0.4"


def fmt(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def kontur(ax, cx, cy, w, h, r, **kw):
    pts = rrect(cx, cy, w, h, r, 16) if r > 0 else [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2),
                                                     (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]
    ax.add_patch(Polygon(pts, closed=True, **kw))


def tekst(ax, x, y, t, size=6.5, **kw):
    ax.text(x, y, t, fontsize=size, va="center", **kw)


def uklad_kodu(ax, cx, cy, sw, sh):
    """Propozycja: kwadrat na QR u góry strefy i pas na kod pod nim (przy prostokącie)."""
    if sh - sw < 6:
        return
    q = sw
    pas = sh - sw
    top = cy + sh / 2
    kontur(ax, cx, top - q / 2, q, q, 0, fill=False, ec=SUGESTIA, lw=0.4, ls=(0, (2, 1.5)))
    tekst(ax, cx, top - q / 2, f"QR ≤ {fmt(q)}", 6, ha="center", color=SUGESTIA)
    kontur(ax, cx, top - q - pas / 2, sw, pas, 0, fill=False, ec=SUGESTIA, lw=0.4, ls=(0, (2, 1.5)))
    tekst(ax, cx, top - q - pas / 2, f"kod / code {fmt(sw)} × {fmt(pas)}", 5.5, ha="center", color=SUGESTIA)


def panel(ax, cx, cy, rodzaj, w, h):
    """Rysuje jeden szablon ze środkiem w (cx, cy) i zwraca wysokość obrysu."""
    if rodzaj == "ramka":
        sw, sh = w - 2 * STREFA_OD_KRAWEDZI, h - 2 * STREFA_OD_KRAWEDZI
        kontur(ax, cx, cy, sw, sh, 0, fc=STREFA, ec=STREFA_LINIA, lw=0.4)
        kontur(ax, cx, cy, w - 2 * RAMKA_ZACHODZI, h - 2 * RAMKA_ZACHODZI, R_OKNA, fill=False, ec=WIDOCZNE, lw=0.6,
               ls=(0, (3, 1.5)))
        kontur(ax, cx, cy, w, h, 0, fill=False, ec=CIECIE, lw=0.5)
        uklad_kodu(ax, cx, cy, sw, sh)
        opis = [f"wkładka / insert {fmt(w)} × {fmt(h)}  (linia cięcia / cut line)",
                f"okno ramki / frame window {fmt(w - 2 * RAMKA_ZACHODZI)} × {fmt(h - 2 * RAMKA_ZACHODZI)}",
                f"strefa nadruku / print area {fmt(sw)} × {fmt(sh)}"]
        return h, "1. Wkładka do ramki / Insert with frame", opis
    if rodzaj == "bez_ramki":
        sw, sh = w - 2 * MARGINES_BEZ_RAMKI, h - 2 * MARGINES_BEZ_RAMKI
        kontur(ax, cx, cy, sw, sh, 0, fc=STREFA, ec=STREFA_LINIA, lw=0.4)
        kontur(ax, cx, cy, w, h, 0, fill=False, ec=CIECIE, lw=0.5)
        uklad_kodu(ax, cx, cy, sw, sh)
        opis = [f"wkładka / insert {fmt(w)} × {fmt(h)}  (linia cięcia / cut line)",
                "cała wkładka widoczna / whole insert visible",
                f"strefa nadruku / print area {fmt(sw)} × {fmt(sh)}"]
        return h, "2. Wkładka bez ramki / Insert without frame", opis
    # korpus pod UV
    d = 2 * (LUZ_KIESZENI + SCIANKA)
    kw_, kh = w + d, h + d
    sw, sh = kw_ - 2 * MARGINES_UV, kh - 2 * MARGINES_UV
    kontur(ax, cx, cy, kw_, kh, R_KORPUS, fc="#f4f4f4", ec=CIECIE, lw=0.5)
    kontur(ax, cx, cy, sw, sh, max(R_KORPUS - MARGINES_UV, 0.5), fc=STREFA, ec=STREFA_LINIA, lw=0.4)
    uklad_kodu(ax, cx, cy, sw, sh)
    for dx, dy in ((0, kh / 2), (0, -kh / 2), (kw_ / 2, 0), (-kw_ / 2, 0)):   # znaczniki środka krawędzi do ustawienia w drukarce
        ax.plot([cx + dx * 1.0, cx + dx * 1.0 + (0 if dx == 0 else 2.5 * (1 if dx > 0 else -1))],
                [cy + dy, cy + dy + (0 if dy == 0 else 2.5 * (1 if dy > 0 else -1))], color=CIECIE, lw=0.4)
    opis = [f"korpus / body {fmt(kw_)} × {fmt(kh)}, R{fmt(R_KORPUS)}  (obrys, nie cięcie / outline, not a cut)",
            f"strefa nadruku UV / UV print area {fmt(sw)} × {fmt(sh)}",
            "kreski: środki krawędzi / ticks: edge centres"]
    return kh, "3. Korpus pod nadruk UV / Body for UV printing", opis


def strona(rozmiar, prostokat):
    w = WKLADKA[rozmiar]
    h = w * PROSTOKAT if prostokat else w
    fig = plt.figure(figsize=(A4[0] / 25.4, A4[1] / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, A4[0])
    ax.set_ylim(0, A4[1])
    ax.set_aspect("equal")
    ax.axis("off")
    ksztalt = "prostokąt 5:4 / 5:4 rectangle" if prostokat else "kwadrat / square"
    tekst(ax, 12, A4[1] - 12, f"JayTag {rozmiar} · {ksztalt} · szablony zadruku / print templates · {WERSJA}", 10,
          weight="bold")
    tekst(ax, 12, A4[1] - 18.5, "Skala 1:1: drukuj bez dopasowania do strony / Scale 1:1: print at 100 %, no fit to page. "
          "Wymiary w mm / dimensions in mm.", 7, color=SZARY)
    # legenda
    lx, ly = 12, 18
    for i, (kol, styl, opis) in enumerate([(CIECIE, "-", "linia cięcia albo obrys / cut line or outline"),
                                           (WIDOCZNE, (0, (3, 1.5)), "okno ramki / frame window"),
                                           (STREFA_LINIA, "-", "strefa nadruku: tu QR i kod / print area: QR and code go here"),
                                           (SUGESTIA, (0, (2, 1.5)), "propozycja układu / suggested layout")]):
        x, y = lx + (i % 2) * 130, ly - (i // 2) * 5
        ax.plot([x, x + 8], [y, y], color=kol, lw=0.8, ls=styl)
        tekst(ax, x + 10, y, opis, 6)
    tekst(ax, 12, 7.5, "tag.jaynest.app · CC BY 4.0 · Marta Taszmowicz", 6, color=SZARY)
    # trzy panele w równych odstępach
    d = 2 * (LUZ_KIESZENI + SCIANKA)
    szer = [w, w, w + d]
    przerwa = (A4[0] - 24 - sum(szer)) / 2
    x = 12
    cy = A4[1] / 2 + 4
    for rodzaj, sz in zip(("ramka", "bez_ramki", "uv"), szer):
        cx = x + sz / 2
        hh, tytul, opis = panel(ax, cx, cy, rodzaj, w, h)
        tekst(ax, x, cy + hh / 2 + 7, tytul, 7.5, weight="bold")
        for j, t in enumerate(opis):
            tekst(ax, x, cy - hh / 2 - 6 - j * 4.2, t, 6)
        x += sz + przerwa
    return fig


def main():
    cel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pliki", "szablony")
    os.makedirs(cel, exist_ok=True)
    with PdfPages(os.path.join(cel, f"JayTag-szablony-{WERSJA}.pdf")) as pdf:
        for prostokat in (False, True):
            for r in "SML":
                fig = strona(r, prostokat)
                pdf.savefig(fig)
                nazwa = f"JayTag-{r}{'-prostokat' if prostokat else ''}-szablony.svg"
                fig.savefig(os.path.join(cel, nazwa))
                plt.close(fig)
    print("ok", cel)


if __name__ == "__main__":
    main()
