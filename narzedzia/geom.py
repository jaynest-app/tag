"""Geometria wspólna dla PDF i DXF: kontury jako listy punktów (mm)."""
import math

import numpy as np

from params import *
from params import korpus_rys as korpus


def rrect(cx, cy, w, h, r, n=8):
    """Prostokąt z zaokrąglonymi narożami jako zamknięta lista punktów."""
    pts = []
    corners = [(cx + w / 2 - r, cy + h / 2 - r, 0), (cx - w / 2 + r, cy + h / 2 - r, 90),
               (cx - w / 2 + r, cy - h / 2 + r, 180), (cx + w / 2 - r, cy - h / 2 + r, 270)]
    for x, y, a0 in corners:
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    pts.append(pts[0])
    return pts


def rect(cx, cy, w, h):
    return [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2), (cx - w / 2, cy - h / 2)]


def circle(cx, cy, r, n=48):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


def tunel_lokalny():
    """Gniazdo ucha w układzie (x w poprzek, d w głąb od krawędzi): wejście 8,0, od 3,9 w głąb poszerzenie 9,6."""
    a, b = TUNEL_S / 2, OKNO_SZER / 2
    return [(-a, 0), (-a, OKNO_OD), (-b, OKNO_OD), (-b, TUNEL_GLEB), (b, TUNEL_GLEB), (b, OKNO_OD), (a, OKNO_OD), (a, 0), (-a, 0)]


def tunele(size):
    """Gniazda uszu w rzucie z góry, na środku każdej krawędzi."""
    ow, oh = korpus(size)["zew"]
    t = tunel_lokalny()
    return {
        "góra": [(x, oh / 2 - d) for x, d in t],
        "dół": [(x, -oh / 2 + d) for x, d in t],
        "lewa": [(-ow / 2 + d, x) for x, d in t],
        "prawa": [(ow / 2 - d, x) for x, d in t],
    }


def zatrzaski(size):
    """Rowki zatrzasków ramki: odcinki na ściankach przy narożach (rzut z góry, pas głębokości rowka)."""
    ow, oh = korpus(size)["zew"]
    a, l, d = ZATRZASK_OD_NAROZA, ZATRZASK_DL, ZATRZASK_GLEB
    out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            # wzdłuż krawędzi poziomej
            x0 = sx * (ow / 2 - a)
            x1 = sx * (ow / 2 - a - l)
            y = sy * oh / 2
            out.append([(x0, y), (x1, y), (x1, y - sy * d), (x0, y - sy * d), (x0, y)])
            # wzdłuż krawędzi pionowej
            y0 = sy * (oh / 2 - a)
            y1 = sy * (oh / 2 - a - l)
            x = sx * ow / 2
            out.append([(x, y0), (x, y1), (x - sx * d, y1), (x - sx * d, y0), (x, y0)])
    return out


def kontra_y(size, ramie=KONTRA_RAMIE):
    """Obrys kontry w kształcie Y: suma odcinków od piasty do magnesów, z promieniem ramie/2."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    m = korpus(size)["magnesy"]
    hub = (0.0, (m[0][1] + m[2][1]) / 2 * 0.35)
    segs = [(hub, p) for p in m]
    r = ramie / 2
    xs = np.linspace(min(p[0] for p in m) - r - 2, max(p[0] for p in m) + r + 2, 500)
    ys = np.linspace(min(p[1] for p in m) - r - 2, max(p[1] for p in m) + r + 2, 500)
    X, Y = np.meshgrid(xs, ys)
    D = np.full(X.shape, 1e9)
    for (ax_, ay), (bx, by) in segs:
        vx, vy = bx - ax_, by - ay
        t = np.clip(((X - ax_) * vx + (Y - ay) * vy) / (vx * vx + vy * vy), 0, 1)
        D = np.minimum(D, np.hypot(X - (ax_ + t * vx), Y - (ay + t * vy)))
    fig = plt.figure()
    cs = plt.contour(X, Y, D - r, levels=[0])
    path = max(cs.allsegs[0], key=len)
    plt.close(fig)
    pts = [tuple(p) for p in path[::4]]
    pts.append(pts[0])
    return pts, m


def jezyk_polowa():
    """Prawa połowa języka ucha od nasady (y = 0) do czubka (y = -JEZYK_DL), z żeberkami dociskowymi."""
    x0 = JEZYK_SZER / 2
    pts = [(x0, 0)]
    for srodek in ZEBERKA_OD:
        a = srodek - ZEBERKO_DL / 2
        sk = (ZEBERKO_DL - 0.4) / 2
        pts += [(x0, -a), (x0 + ZEBERKO, -(a + sk)), (x0 + ZEBERKO, -(a + sk + 0.4)), (x0, -(a + ZEBERKO_DL))]
    pts += [(x0, -(JEZYK_DL - JEZYK_SKOS)), (x0 - JEZYK_SKOS, -JEZYK_DL), (0, -JEZYK_DL)]
    return pts


def ucho(typ):
    """Ucho w rzucie z góry, język w kierunku -y (wchodzi w gniazdo). Zwraca (kontur, otwory)."""
    w, l = UCHO_SZER, UCHO_DL
    prawa = jezyk_polowa()
    kontur = [(w / 2, l - w / 2)]
    for i in range(1, 17):
        a = math.pi * i / 16
        kontur.append((w / 2 * math.cos(a), l - w / 2 + w / 2 * math.sin(a)))
    kontur.append((-w / 2, 0))
    kontur += [(-x, y) for x, y in prawa]
    kontur += [(x, y) for x, y in reversed(prawa[:-1])]
    kontur += [(w / 2, 0), (w / 2, l - w / 2)]
    c = (0, l - w / 2)
    if typ == "wkręt":
        otwory = [("otwór", circle(*c, OTWOR_WKRET / 2)), ("stożek", circle(*c, LEB_WKRETU / 2))]
    elif typ == "gwoździk":
        otwory = [("otwór", circle(*c, OTWOR_GWOZDZIK / 2))]
    else:
        sw, sh = WSTAZKA_SZCZELINA
        otwory = [("szczelina", rrect(c[0], c[1], sw, sh, sh / 2 - 0.01, 6))]
    return kontur, otwory
