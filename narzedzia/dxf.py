"""JayTag v0.3: kontury 2D do CAD (DXF R12, mm): korpus L/M/S, kieszeń, magnesy, gniazda uszu, rowki zatrzasków, okno ramki,
okienko, kontra Y i trzy uszy. Każda część na własnej warstwie, rozmiary obok siebie."""
from geom import *

out = []


def e(*pairs):
    for code, val in pairs:
        out.append(f"{code}\n{val}")


def lines(pts, layer, ox=0, oy=0):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        e((0, "LINE"), (8, layer), (10, f"{ox + x1:.4f}"), (20, f"{oy + y1:.4f}"), (30, 0), (11, f"{ox + x2:.4f}"), (21, f"{oy + y2:.4f}"), (31, 0))


def circ(cx, cy, r, layer, ox=0, oy=0):
    e((0, "CIRCLE"), (8, layer), (10, f"{ox + cx:.4f}"), (20, f"{oy + cy:.4f}"), (30, 0), (40, f"{r:.4f}"))


def label(x, y, t, layer="OPIS", h=3):
    e((0, "TEXT"), (8, layer), (10, f"{x:.3f}"), (20, f"{y:.3f}"), (30, 0), (40, h), (1, t))


e((0, "SECTION"), (2, "HEADER"), (9, "$ACADVER"), (1, "AC1009"), (9, "$INSUNITS"), (70, 4), (0, "ENDSEC"))
e((0, "SECTION"), (2, "ENTITIES"))

x = 0
for size in "LMS":
    k = korpus(size)
    ow, oh = k["zew"]
    kw, kh = k["kieszen"]
    cw, ch = k["cell"]
    x += ow / 2 + 20
    ox, oy = x, 0
    lines(rrect(0, 0, ow, oh, R_KORPUS, 16), f"{size}_KORPUS_ZEW", ox, oy)
    lines(rect(0, 0, kw, kh), f"{size}_KIESZEN_gl{GLEB_KIESZENI}", ox, oy)
    for sx in (-1, 1):
        for sy in (-1, 1):
            circ(sx * kw / 2, sy * kh / 2, R_ODCIAZENIE, f"{size}_KIESZEN_gl{GLEB_KIESZENI}", ox, oy)
    for m in k["magnesy"]:
        circ(m[0], m[1], GNIAZDO_MAGNESU_D / 2, f"{size}_MAGNESY_od_tylu_gl{GNIAZDO_MAGNESU_H}", ox, oy)
    for t in tunele(size).values():
        lines(t, f"{size}_GNIAZDA_USZU_z{TUNEL_Z}-{TUNEL_Z + TUNEL_H}", ox, oy)
    for z in zatrzaski(size):
        lines(z, f"{size}_ROWKI_ZATRZASKU_z{GRUBOSC - ZATRZASK_POD_GORA - ZATRZASK_WYS}-{GRUBOSC - ZATRZASK_POD_GORA}", ox, oy)
    tw, tl, tyc = k["tasma"]
    lines(rect(0, tyc, tw, tl), f"{size}_POLE_TASMY_od_tylu_gl{TASMA_GLEB}", ox, oy)
    okw, okh = k["okno"]
    lines(rrect(0, 0, okw, okh, 1.5, 8), f"{size}_RAMKA_OKNO_MIN", ox, oy)
    label(ox - ow / 2, oy + oh / 2 + 6, f"{size}: korpus {ow:g} x {oh:g} x {GRUBOSC:g}, rzut z przodu (gora plakietki u gory)")
    # okienko pod korpusem
    lines(rrect(0, 0, cw, ch, R_OKIENKA, 8), f"{size}_OKIENKO_akryl1", ox, oy - oh / 2 - ch / 2 - 25)
    label(ox - cw / 2, oy - oh / 2 - 18, f"{size}: okienko akryl 1 mm {cw:g} x {ch:g} R1")
    # kontra pod okienkiem
    pts, mg = kontra_y(size)
    ky = oy - oh / 2 - ch - 50 - (max(p[1] for p in mg))
    lines(pts, f"{size}_KONTRA_Y_gr{KONTRA_GR:.0f}", ox, ky)
    for m in mg:
        circ(m[0], m[1], GNIAZDO_MAGNESU_D / 2, f"{size}_KONTRA_Y_gr{KONTRA_GR:.0f}", ox, ky)
    label(ox - ow / 2, ky + max(p[1] for p in pts) + 5, f"{size}: kontra Y, gniazda od strony scianki")
    x += ow / 2

for i, typ in enumerate(["wkręt", "gwoździk", "wstążka"]):
    kontur, otwory = ucho(typ)
    ux, uy = 30 + i * 30, 140
    lines(kontur, f"UCHO_{typ.replace('ę', 'e').replace('ź', 'z').replace('ż', 'z').replace('ą', 'a')}", ux, uy)
    for nazwa, o in otwory:
        if nazwa in ("otwór", "stożek"):
            c = (0, UCHO_DL - UCHO_SZER / 2)
            r = (OTWOR_WKRET if typ == "wkręt" else OTWOR_GWOZDZIK) / 2 if nazwa == "otwór" else LEB_WKRETU / 2
            circ(c[0], c[1], r, f"UCHO_{typ.replace('ę', 'e').replace('ź', 'z').replace('ż', 'z').replace('ą', 'a')}", ux, uy)
        else:
            lines(o, "UCHO_wstazka", ux, uy)
label(10, 160, "Uszy: wkret, gwozdzik, wstazka (jezyk z zeberkami w dol, wchodzi w gniazdo korpusu); plytka 3.0, jezyk z 1.25-2.45")
label(10, 175, "JayTag, otwarty standard plakietek v0.3, wersja robocza (tag.jaynest.app). Wymiary w mm. CC BY 4.0", h=4)

e((0, "ENDSEC"), (0, "EOF"))
open("JayTag-rysunek-v0.3.dxf", "w").write("\n".join(out) + "\n")
print(len(out), "par")
