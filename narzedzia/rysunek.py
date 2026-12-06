"""Rysunek techniczny JayTag, standard v0.3. A3 poziomo, skala 1:1 (detale w podanej skali).

    python3 rysunek.py && python3 dxf.py   (potrzebny matplotlib i numpy)
"""
import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Polygon
from geom import tunel_lokalny

from geom import *

GRUBA, CIENKA = 1.4, 0.6


def n(v):
    """Liczba bez zbędnych zer: 60.0 -> 60, 60.6 -> 60.6."""
    return f"{v:.2f}".rstrip("0").rstrip(".")
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 7
plt.rcParams["hatch.linewidth"] = 0.4


def page():
    fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 420)
    ax.set_ylim(0, 297)
    ax.set_aspect("equal")
    ax.axis("off")
    # ramka arkusza
    line(ax, rect(210, 148.5, 400, 277), lw=GRUBA)
    return fig, ax


def line(ax, pts, lw=GRUBA, ls="-", color="black", ox=0, oy=0, s=1):
    xs = [ox + p[0] * s for p in pts]
    ys = [oy + p[1] * s for p in pts]
    ax.plot(xs, ys, lw=lw, ls=ls, color=color, solid_capstyle="round")


def hidden(ax, pts, **kw):
    line(ax, pts, lw=CIENKA, ls=(0, (3, 1.5)), **kw)


def center(ax, x1, y1, x2, y2):
    ax.plot([x1, x2], [y1, y2], lw=0.35, ls=(0, (8, 2, 1, 2)), color="black")


def fill(ax, pts, ox=0, oy=0, s=1, hatch="////", fc="none"):
    ax.add_patch(Polygon([(ox + x * s, oy + y * s) for x, y in pts], closed=True, fc=fc, ec="black", lw=CIENKA, hatch=hatch))


def text(ax, x, y, t, size=7, **kw):
    ax.text(x, y, t, fontsize=size, **kw)


def dim(ax, p1, p2, off, label, horizontal=True, size=6.5):
    """Wymiar liniowy: p1, p2 w mm arkusza, off = odsunięcie linii wymiarowej."""
    (x1, y1), (x2, y2) = p1, p2
    if horizontal:
        y = max(y1, y2) + off if off > 0 else min(y1, y2) + off
        ax.plot([x1, x1], [y1, y + (1.5 if off > 0 else -1.5)], lw=0.3, color="black")
        ax.plot([x2, x2], [y2, y + (1.5 if off > 0 else -1.5)], lw=0.3, color="black")
        ax.annotate("", (x1, y), (x2, y), arrowprops=dict(arrowstyle="<|-|>", lw=0.35, mutation_scale=5, shrinkA=0, shrinkB=0))
        ax.text((x1 + x2) / 2, y + 0.8, label, ha="center", va="bottom", fontsize=size)
    else:
        x = max(x1, x2) + off if off > 0 else min(x1, x2) + off
        ax.plot([x1, x + (1.5 if off > 0 else -1.5)], [y1, y1], lw=0.3, color="black")
        ax.plot([x2, x + (1.5 if off > 0 else -1.5)], [y2, y2], lw=0.3, color="black")
        ax.annotate("", (x, y1), (x, y2), arrowprops=dict(arrowstyle="<|-|>", lw=0.35, mutation_scale=5, shrinkA=0, shrinkB=0))
        ax.text(x - 0.8, (y1 + y2) / 2, label, ha="right" if off < 0 else "left", va="center", rotation=90, fontsize=size) if False else \
            ax.text(x + (0.8 if off > 0 else -0.8), (y1 + y2) / 2, label, ha="left" if off > 0 else "right", va="center", fontsize=size)


def title_block(ax, arkusz, tytul):
    x0, y0 = 280, 11
    line(ax, rect(x0 + 60, y0 + 17, 120, 34), lw=GRUBA)
    for yy in (y0 + 11, y0 + 22):
        ax.plot([x0, x0 + 120], [yy, yy], lw=CIENKA, color="black")
    text(ax, x0 + 2, y0 + 25, "JayTag · otwarty standard plakietek · v0.3 (wersja robocza) · tag.jaynest.app", 7.5, weight="bold")
    text(ax, x0 + 2, y0 + 14, tytul, 8, weight="bold")
    text(ax, x0 + 2, y0 + 3.5, f"Wymiary w mm · rzutowanie europejskie · {datetime.date.today():%Y-%m-%d} · arkusz {arkusz}/2 · CC BY 4.0", 6.5)


def note(ax, x, y, lines, size=6.8, width=None):
    for i, t in enumerate(lines):
        text(ax, x, y - i * 3.6, t, size)


# ------------------------------------------------------------------ arkusz 1: korpus M
def arkusz1(pdf):
    fig, ax = page()
    k = korpus("M")
    ow, oh = k["zew"]
    kw, kh = k["kieszen"]
    text(ax, 16, 280, "1. KORPUS, rozmiar M (skala 1:1); L i S według tabeli", 10, weight="bold")

    # --- widok z przodu
    cx, cy = 65, 205
    text(ax, cx - 35, cy + oh / 2 + 14, "Widok z przodu", 8, weight="bold")
    line(ax, rrect(0, 0, ow, oh, R_KORPUS), ox=cx, oy=cy)
    line(ax, rect(0, 0, kw, kh), ox=cx, oy=cy, lw=1.0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            line(ax, circle(sx * kw / 2, sy * kh / 2, R_ODCIAZENIE, 24), ox=cx, oy=cy, lw=0.8)
    for t in tunele("M").values():
        hidden(ax, t, ox=cx, oy=cy)
    for m in k["magnesy"]:
        hidden(ax, circle(*m, GNIAZDO_MAGNESU_D / 2), ox=cx, oy=cy)
    for z in zatrzaski("M"):
        line(ax, z, lw=0.9, ox=cx, oy=cy)
    center(ax, cx - ow / 2 - 5, cy, cx + ow / 2 + 5, cy)
    center(ax, cx, cy - oh / 2 - 5, cx, cy + oh / 2 + 5)
    dim(ax, (cx - ow / 2, cy + oh / 2), (cx + ow / 2, cy + oh / 2), 9, f"{n(ow)}")
    dim(ax, (cx - kw / 2, cy + kh / 2), (cx + kw / 2, cy + kh / 2), 4.5, f"kieszeń {n(kw)}")
    dim(ax, (cx - ow / 2, cy - oh / 2), (cx - ow / 2, cy + oh / 2), -9, f"{n(oh)}", horizontal=False)
    dim(ax, (cx - kw / 2, cy - kh / 2), (cx - kw / 2, cy + kh / 2), -4, f"{n(kh)}", horizontal=False)
    text(ax, cx + ow / 2 + 2, cy + oh / 2 - 2, "R4", 6.5)
    text(ax, cx + kw / 2 - 9, cy - kh / 2 + 3, "4× Ø2 odciążenie", 5.5)
    text(ax, cx + ow / 2 + 3, cy + 12, "8× rowek\nzatrzasku\n(detal Z)", 6)
    text(ax, cx - 4, cy - oh / 2 - 13, "A", 9, weight="bold")
    ax.annotate("", (cx - 1, cy - oh / 2 - 2), (cx - 1, cy - oh / 2 - 9), arrowprops=dict(arrowstyle="-|>", lw=0.6))
    text(ax, cx - 4, cy + oh / 2 + 18.5, "", 9)

    # --- widok od tyłu (odbicie lustrzane w osi pionowej)
    bx = 165
    text(ax, bx - 35, cy + oh / 2 + 14, "Widok od tyłu", 8, weight="bold")
    line(ax, rrect(0, 0, ow, oh, R_KORPUS), ox=bx, oy=cy)
    for m in k["magnesy"]:
        line(ax, circle(-m[0], m[1], GNIAZDO_MAGNESU_D / 2), ox=bx, oy=cy, lw=1.0)
        center(ax, bx - m[0] - 6, cy + m[1], bx - m[0] + 6, cy + m[1])
        center(ax, bx - m[0], cy + m[1] - 6, bx - m[0], cy + m[1] + 6)
    for t in tunele("M").values():
        hidden(ax, t, ox=bx, oy=cy)
    m0, m1, m2 = k["magnesy"]
    dim(ax, (bx - ow / 2, cy + oh / 2), (bx + m0[0] * -1 - 0, cy + m0[1]), 0, "", horizontal=True) if False else None
    dim(ax, (bx - ow / 2, cy + oh / 2), (bx - m1[0], cy + oh / 2), 5, f"{MAGNES_GORA_OD_BOKU:.0f}")
    ax.plot([bx - m1[0]] * 2, [cy + m1[1], cy + oh / 2], lw=0.3, color="black")
    dim(ax, (bx + ow / 2, cy + oh / 2), (bx + ow / 2, cy + m1[1]), 8, f"{MAGNES_GORA_OD_GORY:.0f}", horizontal=False)
    dim(ax, (bx + ow / 2, cy - oh / 2), (bx + ow / 2, cy + m2[1]), 8, f"{MAGNES_DOL_OD_DOLU:.0f}", horizontal=False)
    dim(ax, (bx - m0[0] - 0, cy + m0[1]), (bx - m1[0], cy + m1[1]), oh / 2 - m1[1] + 12, f"{n(abs(m1[0] - m0[0]))}")
    text(ax, bx - 36, cy - oh / 2 - 7, f"3× Ø{GNIAZDO_MAGNESU_D:.1f} gł. {GNIAZDO_MAGNESU_H:.1f}\n(magnes {MAGNES_D:.0f}×{MAGNES_H:.0f})", 6.2)
    text(ax, bx - 33, cy + oh / 2 - 6, "GÓRA", 6.5, weight="bold")
    tw, tl, tyc = k["tasma"]
    line(ax, rect(0, tyc, tw, tl), ox=bx, oy=cy, lw=0.9)
    fill(ax, rect(0, tyc, tw, tl), ox=bx, oy=cy, hatch="....", fc="none")
    dim(ax, (bx - tw / 2, cy + tyc - tl / 2), (bx + tw / 2, cy + tyc - tl / 2), -(tyc - tl / 2 + oh / 2) - 13, f"pole taśmy {n(tw)}")
    dim(ax, (bx - ow / 2, cy + tyc - tl / 2), (bx - ow / 2, cy + tyc + tl / 2), -5, f"{n(tl)}", horizontal=False)
    note(ax, bx - 33, cy - oh / 2 - 20, [f"Pole taśmy gł. {n(TASMA_GLEB)}, {n(TASMA_OD_GORY)} pod górną krawędzią, długość = korpus − 20:", "taśma 19 × 0,5 (np. tesa Powerbond 55744) wystaje 0,25.", "W druku pole wypełnia podkładka z PETG.", "Magnesy wciskane od tyłu z kroplą kleju; nie leżą w polu taśmy.", "Biegunowość: ustalona w v1.0 (jedna dla wszystkich)."], 6.2)

    # --- przekrój A-A (pionowy przez środek), skala 2:1
    s = 2
    px, pz = 226, 222
    text(ax, px, pz + 30, "Przekrój A–A (skala 2:1), przez środek, w pionie", 8, weight="bold")
    # układ: oś pozioma = y korpusu (od dołu do góry plakietki), oś pionowa = z (tył = 0)
    y0 = -oh / 2
    tw, tl, tyc = k["tasma"]
    ta, tb = tyc - tl / 2 - y0, tyc + tl / 2 - y0
    profil = [(0, 0), (ta, 0), (ta, TASMA_GLEB), (tb, TASMA_GLEB), (tb, 0), (oh, 0), (oh, GRUBOSC), (oh - SCIANKA - LUZ_KIESZENI, GRUBOSC),
              (oh - SCIANKA - LUZ_KIESZENI, GRUBOSC - GLEB_KIESZENI), (SCIANKA + LUZ_KIESZENI, GRUBOSC - GLEB_KIESZENI),
              (SCIANKA + LUZ_KIESZENI, GRUBOSC), (0, GRUBOSC), (0, 0)]
    fill(ax, profil, ox=px, oy=pz, s=s)
    # tunele (puste)
    for a in (0, oh - TUNEL_GLEB):
        ax.add_patch(Polygon([(px + a * s, pz + TUNEL_Z * s), (px + (a + TUNEL_GLEB) * s, pz + TUNEL_Z * s),
                              (px + (a + TUNEL_GLEB) * s, pz + (TUNEL_Z + TUNEL_H) * s), (px + a * s, pz + (TUNEL_Z + TUNEL_H) * s)],
                             closed=True, fc="white", ec="black", lw=CIENKA))
    # dolny magnes
    yb = m2[1] - y0
    ax.add_patch(Polygon([(px + (yb - GNIAZDO_MAGNESU_D / 2) * s, pz), (px + (yb + GNIAZDO_MAGNESU_D / 2) * s, pz),
                          (px + (yb + GNIAZDO_MAGNESU_D / 2) * s, pz + GNIAZDO_MAGNESU_H * s), (px + (yb - GNIAZDO_MAGNESU_D / 2) * s, pz + GNIAZDO_MAGNESU_H * s)],
                         closed=True, fc="white", ec="black", lw=CIENKA))
    # wkładka i okienko (cienko, jako złożenie)
    ax.plot([px + (SCIANKA + LUZ_KIESZENI) * s, px + (oh - SCIANKA - LUZ_KIESZENI) * s], [pz + (GRUBOSC - GLEB_KIESZENI + PAPIER / 2) * s] * 2, lw=0.5, color="0.4")
    dim(ax, (px, pz), (px, pz + GRUBOSC * s), -4, f"{GRUBOSC:.1f}", horizontal=False)
    dim(ax, (px + oh * s, pz + (GRUBOSC - GLEB_KIESZENI) * s), (px + oh * s, pz + GRUBOSC * s), 4, f"{GLEB_KIESZENI:.1f} (akryl 1 + papier)", horizontal=False)
    dim(ax, (px, pz), (px + TUNEL_GLEB * s, pz), -4, f"{n(TUNEL_GLEB)}")
    dim(ax, (px + (yb - GNIAZDO_MAGNESU_D / 2) * s, pz), (px + (yb + GNIAZDO_MAGNESU_D / 2) * s, pz), -4, f"Ø{GNIAZDO_MAGNESU_D:.1f}")
    dim(ax, (px + ta * s, pz), (px + ta * s, pz + TASMA_GLEB * s), -3, "", horizontal=False) if False else None
    text(ax, px + (ta + tb) / 2 * s - 20, pz - 9, f"pole taśmy gł. {n(TASMA_GLEB)}", 5.8)
    text(ax, px + 2, pz + GRUBOSC * s + 10, "DÓŁ plakietki", 6.2)
    text(ax, px + oh * s - 22, pz + GRUBOSC * s + 10, "GÓRA plakietki", 6.2)
    text(ax, px + TUNEL_GLEB * s + 2, pz - 15, f"gniazdo ucha {n(TUNEL_S)}×{n(TUNEL_H)}, z = {n(TUNEL_Z)}–{n(TUNEL_Z + TUNEL_H)} (granice warstw)", 5.8)

    # --- detal Z: zatrzask ramki (skala 5:1), przekrój przez ściankę przy narożu
    s = 5
    zx, zz = 236, 128
    text(ax, zx - 6, zz + 46, "Detal Z: zatrzask ramki w narożniku (skala 5:1)", 8, weight="bold")
    wall = 6.0  # pokazany kawałek korpusu od ścianki do środka
    gz0 = GRUBOSC - ZATRZASK_POD_GORA - ZATRZASK_WYS
    korp = [(0, 0), (wall, 0), (wall, GRUBOSC - GLEB_KIESZENI), (SCIANKA + LUZ_KIESZENI, GRUBOSC - GLEB_KIESZENI),
            (SCIANKA + LUZ_KIESZENI, GRUBOSC), (0, GRUBOSC), (0, gz0 + ZATRZASK_WYS), (ZATRZASK_GLEB, gz0 + ZATRZASK_WYS),
            (ZATRZASK_GLEB, gz0), (0, gz0), (0, 0)]
    fill(ax, korp, ox=zx, oy=zz, s=s)
    # akryl i papier
    fill(ax, [(SCIANKA + LUZ_KIESZENI, GRUBOSC - GLEB_KIESZENI), (wall, GRUBOSC - GLEB_KIESZENI), (wall, GRUBOSC - GLEB_KIESZENI + PAPIER),
              (SCIANKA + LUZ_KIESZENI, GRUBOSC - GLEB_KIESZENI + PAPIER)], ox=zx, oy=zz, s=s, hatch="", fc="0.85")
    fill(ax, [(SCIANKA + LUZ_KIESZENI, GRUBOSC - OKIENKO), (wall, GRUBOSC - OKIENKO), (wall, GRUBOSC), (SCIANKA + LUZ_KIESZENI, GRUBOSC)],
         ox=zx, oy=zz, s=s, hatch="....", fc="none")
    # ramka z nogą i zaczepem (nad korpusem, noga na zewnątrz ścianki)
    nl = NOGA_LUZ
    ng = NOGA_GRUBOSC
    rama = [(-nl - ng, gz0), (-nl - ng, GRUBOSC + RAMKA_GRUBOSC), (SCIANKA + LUZ_KIESZENI + RAMKA_ZACHODZI - LUZ_KIESZENI, GRUBOSC + RAMKA_GRUBOSC),
            (SCIANKA + LUZ_KIESZENI + RAMKA_ZACHODZI - LUZ_KIESZENI, GRUBOSC), (-nl, GRUBOSC), (-nl, gz0 + ZATRZASK_WYS - 0.1),
            (-nl + ZACZEP + nl, gz0 + ZATRZASK_WYS - 0.1), (-nl + ZACZEP + nl, gz0 + 0.45), (-nl, gz0), (-nl - ng, gz0)]
    fill(ax, rama, ox=zx, oy=zz, s=s, hatch="\\\\\\\\")
    text(ax, zx + wall * s + 2, zz + (GRUBOSC + RAMKA_GRUBOSC / 2) * s - 1, f"ramka {RAMKA_GRUBOSC:.1f}", 6.2)
    text(ax, zx + wall * s + 2, zz + (GRUBOSC - OKIENKO / 2) * s - 1, "okienko akryl 1,0", 6.2)
    text(ax, zx + wall * s + 2, zz + (GRUBOSC - GLEB_KIESZENI + PAPIER / 2) * s - 2, "wydruk (papier)", 6.2)
    text(ax, zx + wall * s + 2, zz + 4, "korpus", 6.2)
    dim(ax, (zx, zz + gz0 * s), (zx, zz + (gz0 + ZATRZASK_WYS) * s), -14, f"rowek {ZATRZASK_WYS:.1f}", horizontal=False)
    dim(ax, (zx, zz + (gz0 + ZATRZASK_WYS) * s), (zx, zz + GRUBOSC * s), -14, f"{ZATRZASK_POD_GORA:.1f}", horizontal=False)
    dim(ax, (zx, zz + gz0 * s), (zx + ZATRZASK_GLEB * s, zz + gz0 * s), -6, f"gł. {ZATRZASK_GLEB:.1f}")
    dim(ax, (zx - (nl + ng) * s, zz + (GRUBOSC + RAMKA_GRUBOSC) * s), (zx - nl * s, zz + (GRUBOSC + RAMKA_GRUBOSC) * s), 4, f"noga {ng:.1f}")
    note(ax, zx - 6, zz - 10, [f"Rowek {ZATRZASK_DL:.0f} mm wzdłuż każdej krawędzi, zaczyna się za promieniem R4 naroża (8 rowków).",
                               f"Zaczep nogi ramki {ZACZEP:.1f} wchodzi w rowek {ZATRZASK_GLEB:.1f}; luz nogi {NOGA_LUZ:.1f}.",
                               "Ramka dociska okienko na pasie zachodzenia; reszta ramki to strefa artysty.",
                               f"Rowek na z = {n(GRUBOSC - ZATRZASK_POD_GORA - ZATRZASK_WYS)}–{n(GRUBOSC - ZATRZASK_POD_GORA)} od tyłu; zaczep ze skosem {n(ZACZEP_SKOS)} na wejściu."], 6.2)

    # --- detal U: gniazdo ucha z językiem ucha (skala 4:1), przekrój poprzeczny
    s = 4
    ux, uz = 340, 128
    text(ax, ux - 8, uz + 46, "Detal U: gniazdo ucha (skala 4:1)", 8, weight="bold")
    fill(ax, [(-TUNEL_S / 2 - 3, 0), (TUNEL_S / 2 + 3, 0), (TUNEL_S / 2 + 3, GRUBOSC - GLEB_KIESZENI), (-TUNEL_S / 2 - 3, GRUBOSC - GLEB_KIESZENI),
              (-TUNEL_S / 2 - 3, 0)], ox=ux, oy=uz, s=s)
    ax.add_patch(Polygon([(ux - TUNEL_S / 2 * s, uz + TUNEL_Z * s), (ux + TUNEL_S / 2 * s, uz + TUNEL_Z * s),
                          (ux + TUNEL_S / 2 * s, uz + (TUNEL_Z + TUNEL_H) * s), (ux - TUNEL_S / 2 * s, uz + (TUNEL_Z + TUNEL_H) * s)],
                         closed=True, fc="white", ec="black", lw=CIENKA))
    js, jh = JEZYK_SZER, JEZYK_GR
    ax.add_patch(Polygon([(ux - js / 2 * s, uz + TUNEL_Z * s), (ux + js / 2 * s, uz + TUNEL_Z * s),
                          (ux + js / 2 * s, uz + (TUNEL_Z + jh) * s), (ux - js / 2 * s, uz + (TUNEL_Z + jh) * s)],
                         closed=True, fc="0.8", ec="black", lw=CIENKA))
    for sx in (-1, 1):  # żeberka (w przekroju przez żeberko), zgniatane o 0,1 na stronę
        x1, x2 = sorted((ux + sx * js / 2 * s, ux + sx * (js / 2 + ZEBERKO) * s))
        ax.add_patch(Polygon([(x1, uz + TUNEL_Z * s), (x2, uz + TUNEL_Z * s), (x2, uz + (TUNEL_Z + jh) * s), (x1, uz + (TUNEL_Z + jh) * s)],
                             closed=True, fc="0.55", ec="black", lw=CIENKA * 0.7))
    dim(ax, (ux - TUNEL_S / 2 * s, uz + (TUNEL_Z + TUNEL_H) * s), (ux + TUNEL_S / 2 * s, uz + (TUNEL_Z + TUNEL_H) * s), 10, f"{TUNEL_S:.1f}")
    dim(ax, (ux + (TUNEL_S / 2 + 3) * s, uz + TUNEL_Z * s), (ux + (TUNEL_S / 2 + 3) * s, uz + (TUNEL_Z + TUNEL_H) * s), 4, f"{n(TUNEL_H)}", horizontal=False)
    dim(ax, (ux + (TUNEL_S / 2 + 3) * s, uz), (ux + (TUNEL_S / 2 + 3) * s, uz + TUNEL_Z * s), 14, f"{n(TUNEL_Z)}", horizontal=False)
    note(ax, ux - 2, uz - 10, [f"Język {n(js)} × {n(jh)} (z = {n(TUNEL_Z)}–{n(TUNEL_Z + jh)}),",
                               f"na żeberkach {n(js + 2 * ZEBERKO)}: wcisk 0,1/stronę.",
                               f"Gniazdo: wejście {n(TUNEL_S)}, od gł. {n(OKNO_OD)}",
                               f"poszerzenie {n(OKNO_SZER)}, gł. {n(TUNEL_GLEB)}.",
                               "Rzut z góry: arkusz 2, detal Z2."], 6.2)

    # --- tabela rozmiarów
    tx, ty = 16, 66
    text(ax, tx, ty + 8, "Rozmiary: wkładka kwadratowa 40 / 60 / 80, korpus = wkładka + 8, grubość 5", 8, weight="bold")
    kol = [tx, tx + 14, tx + 38, tx + 62, tx + 92, tx + 116, tx + 142, tx + 182, tx + 206, tx + 230]
    nag = ["", "wkładka", "strefa nadruku", "okienko (akryl 1)", "kieszeń", "korpus", "magnesy (od środka)", "okno ramki", "pole taśmy", "na arkusz"]
    for x, t in zip(kol, nag):
        text(ax, x, ty, t, 6.8, weight="bold")
    for i, sz in enumerate("LMS"):
        kk = korpus(sz)
        c, kp, z, mg, ok, ta = kk["cell"], kk["kieszen"], kk["zew"], kk["magnesy"], kk["okno"], kk["tasma"]
        st = kk["strefa"]
        row = [sz, f"{n(c[0])} × {n(c[1])}", f"{n(st)} × {n(st)}", f"{n(c[0])} × {n(c[1])} R1", f"{n(kp[0])} × {n(kp[1])}", f"{n(z[0])} × {n(z[1])} × {n(GRUBOSC)}",
               f"(±{n(mg[1][0])}; {n(mg[1][1])}), (0; {n(mg[2][1])})", f"{n(ok[0])} × {n(ok[1])}", f"{n(ta[0])} × {n(ta[1])}",
               f"{GRIDS[sz][0]}×{GRIDS[sz][1]} = {GRIDS[sz][0] * GRIDS[sz][1]}"]
        for x, t in zip(kol, row):
            text(ax, x, ty - 6 - i * 5, t, 6.8, weight="bold" if x == tx else "normal")
    note(ax, tx, ty - 24, ["Siatka wkładek zajmuje najwyżej 180 × 240 mm (L 160 × 240, M 180 × 240, S 160 × 240), więc ten sam rozmiar drukuje się na A4 i na Letter.",
                           "Strefa nadruku = wkładka − 8: QR i nazwa muszą się w niej zmieścić, bo ramka zasłania 3,5 mm z każdej strony.",
                           "Wysokości od których zależy pasowanie leżą na granicach warstw 0,25 + n × 0,2 (pierwsza warstwa 0,25). v0.3 po pierwszych wydrukach na U1; v1 po testach nośności."], 6.4)
    # --- przekrój B-B: wariant z ukrytym magnesem (5:1), przez górny magnes
    s = 5
    bx0, bz0 = 300, 66
    text(ax, 282, bz0 + 32, "Przekrój B–B: wariant z ukrytym magnesem (5:1)", 8, weight="bold")
    W = 14.0
    fill(ax, [(0, 0), (W, 0), (W, GRUBOSC - GLEB_KIESZENI), (0, GRUBOSC - GLEB_KIESZENI)], ox=bx0, oy=bz0, s=s)
    mx = W / 2
    gn = [(mx - GNIAZDO_MAGNESU_D / 2, UKRYTY_SKORA), (mx + GNIAZDO_MAGNESU_D / 2, UKRYTY_SKORA),
          (mx + GNIAZDO_MAGNESU_D / 2, UKRYTY_GORA), (mx - GNIAZDO_MAGNESU_D / 2, UKRYTY_GORA)]
    fill(ax, gn, ox=bx0, oy=bz0, s=s, hatch="", fc="white")
    fill(ax, [(mx - MAGNES_D / 2, UKRYTY_SKORA), (mx + MAGNES_D / 2, UKRYTY_SKORA), (mx + MAGNES_D / 2, UKRYTY_SKORA + MAGNES_H),
              (mx - MAGNES_D / 2, UKRYTY_SKORA + MAGNES_H)], ox=bx0, oy=bz0, s=s, hatch="xxxx", fc="0.75")
    ax.plot([bx0 - 4, bx0 + W * s + 4], [bz0 + UKRYTY_GORA * s] * 2, lw=0.6, ls=(0, (6, 2)), color="black")
    text(ax, bx0 + W * s + 5, bz0 + UKRYTY_GORA * s - 1, f"gniazdo do {n(UKRYTY_GORA)}: PAUZA", 6.4, weight="bold")
    text(ax, bx0 + W * s + 5, bz0 + 1, "tył (na stole)", 6)
    text(ax, bx0 + W * s + 5, bz0 + (GRUBOSC - GLEB_KIESZENI) * s - 2, "dno kieszeni", 6)
    dim(ax, (bx0, bz0), (bx0, bz0 + UKRYTY_SKORA * s), -4, f"maks. {n(UKRYTY_SKORA)}", horizontal=False)
    dim(ax, (bx0, bz0 + UKRYTY_SKORA * s), (bx0, bz0 + UKRYTY_GORA * s), -4, f"{n(UKRYTY_GORA - UKRYTY_SKORA)}", horizontal=False)
    dim(ax, (bx0 + (mx - GNIAZDO_MAGNESU_D / 2) * s, bz0 + (GRUBOSC - GLEB_KIESZENI) * s), (bx0 + (mx + GNIAZDO_MAGNESU_D / 2) * s, bz0 + (GRUBOSC - GLEB_KIESZENI) * s), 3, f"Ø{n(GNIAZDO_MAGNESU_D)}")
    note(ax, 16, 29.5, [f"Wariant ukryty (zgodny: to samo położenie, rozmiar i biegunowość magnesów): korpus tyłem na stole, przykrycie {n(UKRYTY_SKORA)} (2 warstwy), pauza przed warstwą 2,85, wrzucić 3 magnesy, wznowić. Nie testowany.",
                        "PRZECIWWSKAZANIA:  • słabsze trzymanie (szacunkowo ok. 1/3 mniej): musi przejść ten sam test obciążenia; przykrycie najwyżej 0,6",
                        "• biegun sprawdzić przed wrzuceniem, odwróconego magnesu nie da się poprawić   • magnes nie może wystawać ponad wysokość pauzy (dysza)",
                        "• magnesy N tracą siłę powyżej ok. 80 °C: PLA (stół 60 °C) tak, PETG tylko ze stołem do 70 °C albo z magnesami klasy H, ABS/ASA nie",
                        "• magnesów nie da się wymienić ani odzyskać przy wyrzucaniu plakietki"], 5.9)
    title_block(ax, 1, "Korpus: kieszeń, magnesy, gniazda uszu, rowki ramki, pole taśmy")
    pdf.savefig(fig)
    plt.close(fig)


# ------------------------------------------------------------------ arkusz 2: ramka, okienko, uszy, kontra
def arkusz2(pdf):
    fig, ax = page()
    k = korpus("M")
    ow, oh = k["zew"]
    cw, ch = k["cell"]
    okw, okh = k["okno"]
    text(ax, 16, 280, "2. RAMKA, OKIENKO, USZY, KONTRA (rozmiar M, skala 1:1; uszy 2:1)", 10, weight="bold")

    # ramka minimalna
    cx, cy = 65, 200
    text(ax, cx - 38, cy + oh / 2 + 14, "Ramka (najprostsza zgodna)", 8, weight="bold")
    rw, rh = ow + 2 * (NOGA_GRUBOSC + NOGA_LUZ), oh + 2 * (NOGA_GRUBOSC + NOGA_LUZ)
    line(ax, rrect(0, 0, rw, rh, R_KORPUS + NOGA_GRUBOSC), ox=cx, oy=cy)
    line(ax, rrect(0, 0, okw, okh, 1.5), ox=cx, oy=cy, lw=1.0)
    hidden(ax, rrect(0, 0, ow, oh, R_KORPUS), ox=cx, oy=cy)
    for z in zatrzaski("M"):
        fill(ax, z, ox=cx, oy=cy, hatch="", fc="black")
    center(ax, cx - rw / 2 - 5, cy, cx + rw / 2 + 5, cy)
    center(ax, cx, cy - rh / 2 - 5, cx, cy + rh / 2 + 5)
    dim(ax, (cx - okw / 2, cy + okh / 2), (cx + okw / 2, cy + okh / 2), (rh - okh) / 2 + 4, f"okno min. {n(okw)}")
    dim(ax, (cx - okw / 2, cy - okh / 2), (cx - okw / 2, cy + okh / 2), -(rw - okw) / 2 - 5, f"{n(okh)}", horizontal=False)
    note(ax, 16, cy - rh / 2 - 9, ["MUSI: 4 nogi z zaczepami w narożnikach (czarne: rowki korpusu, detal Z),",
                                    f"okno nie mniejsze niż podane (zachodzi {RAMKA_ZACHODZI:.1f} na okienko), płaski spód nad okienkiem.",
                                    "WOLNE: wszystko poza tym, np. kwiaty, ornament, sznurek z druku 3D, kolor.",
                                    "Ramka nie zasłania gniazd uszu (środki krawędzi)."], 6.2)

    # okienko
    ox_ = 160
    text(ax, ox_ - 32, cy + oh / 2 + 14, "Okienko", 8, weight="bold")
    line(ax, rrect(0, 0, cw, ch, R_OKIENKA), ox=ox_, oy=cy)
    dim(ax, (ox_ - cw / 2, cy + ch / 2), (ox_ + cw / 2, cy + ch / 2), 6, f"{n(cw)}")
    dim(ax, (ox_ + cw / 2, cy - ch / 2), (ox_ + cw / 2, cy + ch / 2), 6, f"{n(ch)}", horizontal=False)
    note(ax, ox_ - 32, cy - ch / 2 - 9, ["Akryl (PMMA) 1,0, przezroczysty, naroża R1.", "Cięcie laserem CO₂ z arkusza akrylu A4", "jak etykiety: z arkusza A4 L 6, M 12, S 35.", "Wydruk UV zamiast papieru: okienko opcjonalne."], 6.2)

    # kontra Y
    kx = 262
    text(ax, kx - 40, cy + oh / 2 + 14, "Kontra Y (od środka pojemnika)", 8, weight="bold")
    pts, mg = kontra_y("M")
    line(ax, pts, ox=kx, oy=cy)
    for m in mg:
        line(ax, circle(*m, GNIAZDO_MAGNESU_D / 2), ox=kx, oy=cy, lw=1.0)
    dim(ax, (kx + mg[0][0], cy + mg[0][1]), (kx + mg[1][0], cy + mg[1][1]), 12, f"{n(abs(mg[1][0] - mg[0][0]))}")
    dim(ax, (kx + mg[1][0] + 0, cy + mg[1][1]), (kx + mg[2][0] + 0, cy + mg[2][1]), 14 + mg[1][0], f"{n(mg[1][1] - mg[2][1])}", horizontal=False)
    note(ax, kx - 40, cy - oh / 2 - 9, [f"Ramię {KONTRA_RAMIE:.0f}, grubość {KONTRA_GR:.0f}; 3× gniazdo Ø{GNIAZDO_MAGNESU_D:.1f} gł. {GNIAZDO_MAGNESU_H:.1f}",
                                         "od strony ścianki. Układ jak magnesy plakietki, ramiona", "u góry, nóżka na dole: kształt sam pokazuje górę.",
                                         "Wariant: blaszka w tym samym obrysie albo większa."], 6.2)

    # uszy 2:1
    s = 2
    text(ax, 16, 112, "Uszy (skala 2:1), język wchodzi w gniazdo korpusu; płytka 3,0 (z = 0–3), język na z = 1,25–2,45", 8, weight="bold")
    for i, typ in enumerate(["wkręt", "gwoździk", "wstążka"]):
        ux, uy = 45 + i * 68, 55
        kontur, otwory = ucho(typ)
        line(ax, kontur, ox=ux, oy=uy, s=s)
        for nazwa, o in otwory:
            (hidden if nazwa == "stożek" else line)(ax, o, ox=ux, oy=uy, s=s) if nazwa == "stożek" else line(ax, o, ox=ux, oy=uy, s=s, lw=1.0)
        center(ax, ux, uy - 14, ux, uy + (UCHO_DL + 2) * s)
        opis = {"wkręt": f"na wkręt ST2,9–3,0: otwór Ø{OTWOR_WKRET}, stożek Ø{LEB_WKRETU} 90°",
                "gwoździk": f"na mały gwoździk: otwór Ø{OTWOR_GWOZDZIK}",
                "wstążka": f"na wstążkę 5–6 mm: szczelina {WSTAZKA_SZCZELINA[0]:.0f} × {WSTAZKA_SZCZELINA[1]:.0f}"}[typ]
        text(ax, ux - 28, uy - 30, opis, 6.2)
        if i == 0:
            dim(ax, (ux - UCHO_SZER / 2 * s, uy + 0), (ux + UCHO_SZER / 2 * s, uy), -21, f"{UCHO_SZER:.0f}")
            dim(ax, (ux + UCHO_SZER / 2 * s, uy), (ux + UCHO_SZER / 2 * s, uy + UCHO_DL * s), 5, f"{UCHO_DL:.0f}", horizontal=False)
            dim(ax, (ux + (JEZYK_SZER / 2 + ZEBERKO) * s, uy - JEZYK_DL * s), (ux + (JEZYK_SZER / 2 + ZEBERKO) * s, uy), 7, f"język {n(JEZYK_DL)}", horizontal=False)
    note(ax, 16, 104, [f"Język {n(JEZYK_SZER)} × {n(JEZYK_GR)} z żeberkami {n(ZEBERKO)} jest w standardzie; kształt ucha i otwór są wolne. Tył ucha równo z tyłem korpusu, pod językiem podpora z PETG {n(TUNEL_Z)}."], 6.2)

    # detal Z2: zatrzask ucha w gnieździe, rzut z góry, 4:1; ucho wchodzi od lewej, korpus po prawej
    s = 4
    X0, Y0 = 345, 78
    text(ax, 296, 112, "Detal Z2: ucho w gnieździe (rzut z góry, 4:1)", 8, weight="bold")
    rot = lambda pts: [(-y, x) for x, y in pts]          # język ucha z -y na +x
    tl = [(d, x) for x, d in tunel_lokalny()]              # gniazdo: d w prawo, x w pionie
    # korpus (fragment) z gniazdem
    fill(ax, [(0, -6.5), (TUNEL_GLEB + 2.5, -6.5), (TUNEL_GLEB + 2.5, 6.5), (0, 6.5), (0, OKNO_SZER / 2 + 0.01)] + tl[::-1][1:] + [(0, -6.5)],
         ox=X0, oy=Y0, s=s, hatch="////")
    kontur, _ = ucho("gwoździk")
    przyciete = [(x, min(y, 3.5)) for x, y in kontur]
    ax.add_patch(Polygon([(X0 + x * s, Y0 + y * s) for x, y in rot(przyciete)], closed=True, fc="0.85", ec="black", lw=GRUBA * 0.7))
    text(ax, X0 - 14, Y0 + 6.5 * s + 1.5, "ucho", 6.2)
    text(ax, X0 + 2, Y0 + 6.5 * s + 1.5, "korpus (fragment)", 6.2)
    dim(ax, (X0, Y0 - 6.5 * s), (X0 + OKNO_OD * s, Y0 - 6.5 * s), -3, f"{OKNO_OD}")
    dim(ax, (X0 + (TUNEL_GLEB + 2.5) * s, Y0 - OKNO_SZER / 2 * s), (X0 + (TUNEL_GLEB + 2.5) * s, Y0 + OKNO_SZER / 2 * s), 3, f"{OKNO_SZER}", horizontal=False)
    dim(ax, (X0 - 3.5 * s, Y0 - TUNEL_S / 2 * s), (X0 - 3.5 * s, Y0 + TUNEL_S / 2 * s), -3, f"{TUNEL_S:.1f}", horizontal=False)
    note(ax, 222, 98, [f"Żeberka {n(ZEBERKO)}/stronę, po dwa,",
                       f"środki {n(ZEBERKA_OD[0])} i {n(ZEBERKA_OD[1])} od nasady,",
                       f"długość {n(ZEBERKO_DL)} (skos, płaski, skos).",
                       "Wciskasz: żeberka się zgniatają",
                       "i trzymają ucho bez zatrzasku.",
                       "Test: nie wypada przy",
                       "potrząsaniu (0,3 za luźno,",
                       "0,5 za ciasno). Na stałe:",
                       "kropla kleju."], 6.0)
    title_block(ax, 2, "Ramka, okienko, uszy z żeberkami (wkręt, gwoździk, wstążka), kontra Y")
    pdf.savefig(fig)
    plt.close(fig)


if __name__ == "__main__":
    with PdfPages("JayTag-rysunek-v0.3.pdf") as pdf:
        arkusz1(pdf)
        arkusz2(pdf)
    print("ok")
