"""Rysunek korpusu JayTag (przód i tył) do strony, w czterech językach.

    python3 narzedzia/rysunek_svg.py [S|M|L]

Zapisuje assets/jaytag-<rozmiar>-<język>.svg. Wymiary biorą się z params.py (standard v0.3).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from params import (WKLADKA, LUZ_KIESZENI, SCIANKA, R_KORPUS, R_ODCIAZENIE, GNIAZDO_MAGNESU_D,  # noqa: E402
                    MAGNES_GORA_OD_BOKU, MAGNES_GORA_OD_GORY, MAGNES_DOL_OD_DOLU, TUNEL_S, TUNEL_GLEB,
                    OKNO_OD, OKNO_SZER, ZATRZASK_OD_NAROZA, ZATRZASK_DL, ZATRZASK_GLEB, TASMA_SZER,
                    TASMA_OD_GORY, RAMKA_ZACHODZI)

NAPISY = {
    "pl": dict(przod="Przód", tyl="Tył", wkladka="wkładka", pole="pole na kod", magnes="magnes", tasma="taśma",
               ucho="gniazdo ucha", ramka="rowek ramki"),
    "en": dict(przod="Front", tyl="Back", wkladka="insert", pole="code area", magnes="magnet", tasma="tape",
               ucho="ear socket", ramka="frame groove"),
    "ja": dict(przod="前面", tyl="背面", wkladka="インサート", pole="コード領域", magnes="磁石", tasma="テープ",
               ucho="タブ穴", ramka="フレーム溝"),
    "de": dict(przod="Vorderseite", tyl="Rückseite", wkladka="Einleger", pole="Codefeld", magnes="Magnet",
               tasma="Klebeband", ucho="Laschenfach", ramka="Rahmennut"),
}

INK, SOFT, BLUE, SKY, PALE, LINE = "#0f3647", "#4f6877", "#225db9", "#56aee0", "#a5d4f1", "#dde6eb"
SKALA = 4.0  # px na mm


PRZECINEK = False


def fmt(v):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return s.replace(".", ",") if PRZECINEK else s


def svg(rozmiar, jezyk):
    global PRZECINEK
    PRZECINEK = jezyk in ("pl", "de")
    t = NAPISY[jezyk]
    w = WKLADKA[rozmiar]
    k = w + 2 * LUZ_KIESZENI
    o = k + 2 * SCIANKA
    h = o / 2
    pad = 60
    szer_widoku = o * SKALA
    W = int(2 * szer_widoku + 3 * pad + 120)
    H = int(szer_widoku + 2 * pad + 30)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, \'Hiragino Sans\', sans-serif">',
           f'<rect width="{W}" height="{H}" fill="#fff"/>']

    def widok(cx, cy, tyl):
        X = lambda x: cx + x * SKALA  # noqa: E731
        Y = lambda y: cy - y * SKALA  # noqa: E731
        g = []
        g.append(f'<text x="{cx}" y="{cy - h * SKALA - 28}" text-anchor="middle" font-size="18" font-weight="700" '
                 f'fill="{INK}">{t["tyl"] if tyl else t["przod"]} · {rozmiar}</text>')
        # obrys korpusu
        g.append(f'<rect x="{X(-h)}" y="{Y(h)}" width="{o * SKALA}" height="{o * SKALA}" rx="{R_KORPUS * SKALA}" '
                 f'fill="#e8f1f7" stroke="{INK}" stroke-width="2"/>')
        # rowki ramki: po dwa na krawędzi, za promieniem naroża
        for s in (-1, 1):
            for a in (-1, 1):
                x0 = a * (h - ZATRZASK_OD_NAROZA) - (ZATRZASK_DL if a > 0 else 0)
                yr = Y(h) if s > 0 else Y(-h) - ZATRZASK_GLEB * SKALA
                g.append(f'<rect x="{X(x0)}" y="{yr}" width="{ZATRZASK_DL * SKALA}" '
                         f'height="{ZATRZASK_GLEB * SKALA}" fill="{SOFT}"/>')
                y0 = a * (h - ZATRZASK_OD_NAROZA) - (ZATRZASK_DL if a > 0 else 0)
                xs = X(h) - ZATRZASK_GLEB * SKALA if s > 0 else X(-h)
                g.append(f'<rect x="{xs}" y="{Y(y0 + ZATRZASK_DL)}" width="{ZATRZASK_GLEB * SKALA}" '
                         f'height="{ZATRZASK_DL * SKALA}" fill="{SOFT}"/>')
        if not tyl:
            # kieszeń, odciążenia, wkładka, strefa nadruku
            g.append(f'<rect x="{X(-k / 2)}" y="{Y(k / 2)}" width="{k * SKALA}" height="{k * SKALA}" fill="#fff" '
                     f'stroke="{INK}" stroke-width="1.4"/>')
            for sx in (-1, 1):
                for sy in (-1, 1):
                    g.append(f'<circle cx="{X(sx * k / 2)}" cy="{Y(sy * k / 2)}" r="{R_ODCIAZENIE * SKALA}" '
                             f'fill="#fff" stroke="{INK}" stroke-width="1.4"/>')
            okno = w - 2 * RAMKA_ZACHODZI
            g.append(f'<rect x="{X(-okno / 2)}" y="{Y(okno / 2)}" width="{okno * SKALA}" height="{okno * SKALA}" '
                     f'fill="none" stroke="{SKY}" stroke-width="1.4" stroke-dasharray="3 4"/>')
            pole = w - 8
            q = pole * 0.62
            # umowny kod QR: trzy znaczniki narożne
            for qx, qy in ((-1, 1), (1, 1), (-1, -1)):
                bx, by = qx * (q / 2 - q * 0.14) - q * 0.14, qy * (q / 2 - q * 0.14) + q * 0.14
                g.append(f'<rect x="{X(bx)}" y="{Y(by)}" width="{q * 0.28 * SKALA}" height="{q * 0.28 * SKALA}" '
                         f'fill="none" stroke="{INK}" stroke-width="{q * 0.05 * SKALA:.1f}"/>')
            g.append(f'<rect x="{X(q * 0.14)}" y="{Y(-q * 0.14)}" width="{q * 0.36 * SKALA * 0.6}" '
                     f'height="{q * 0.36 * SKALA * 0.6}" fill="{INK}"/>')
            g.append(f'<text x="{cx}" y="{Y(-pole / 2) - 6}" text-anchor="middle" font-size="13" fill="{SOFT}">'
                     f'{t["pole"]} {fmt(pole)} × {fmt(pole)}</text>')
            # wymiary
            g.append(wymiar(X(-h), X(h), Y(-h) + 26, f"{fmt(o)}"))
            g.append(wymiar(X(-w / 2), X(w / 2), Y(-h) + 50, f'{t["wkladka"]} {fmt(w)}'))
        else:
            # pole taśmy
            dl = o - 20
            g.append(f'<rect x="{X(-TASMA_SZER / 2)}" y="{Y(h - TASMA_OD_GORY)}" width="{TASMA_SZER * SKALA}" '
                     f'height="{dl * SKALA}" fill="#fff6d6" stroke="#b39a2b" stroke-width="1.4"/>')
            g.append(f'<text x="{cx}" y="{Y(h - TASMA_OD_GORY - dl / 2)}" text-anchor="middle" font-size="13" '
                     f'fill="#5c4a00" transform="rotate(-90 {cx} {Y(h - TASMA_OD_GORY - dl / 2)})" '
                     f'dy="4">{t["tasma"]} {fmt(TASMA_SZER)} × {fmt(dl)}</text>')
            mags = [(-(h - MAGNES_GORA_OD_BOKU), h - MAGNES_GORA_OD_GORY), (h - MAGNES_GORA_OD_BOKU, h - MAGNES_GORA_OD_GORY),
                    (0, -(h - MAGNES_DOL_OD_DOLU))]
            for mx, my in mags:
                g.append(f'<circle cx="{X(mx)}" cy="{Y(my)}" r="{GNIAZDO_MAGNESU_D / 2 * SKALA}" fill="{BLUE}"/>')
            g.append(f'<text x="{X(mags[2][0]) + GNIAZDO_MAGNESU_D * SKALA / 2 + 8}" y="{Y(mags[2][1]) + 5}" '
                     f'font-size="13" fill="{SOFT}">{t["magnes"]} Ø{fmt(GNIAZDO_MAGNESU_D)}</text>')
            g.append(wymiar(X(-h), X(mags[0][0]), Y(-h) + 26, fmt(MAGNES_GORA_OD_BOKU)))
            g.append(wymiar(X(-TASMA_SZER / 2), X(TASMA_SZER / 2), Y(-h) + 26, fmt(TASMA_SZER)))
            g.append(wymiar_pion(X(h) + 26, Y(h), Y(mags[1][1]), fmt(MAGNES_GORA_OD_GORY)))
            g.append(wymiar_pion(X(h) + 26, Y(mags[2][1]), Y(-h), fmt(MAGNES_DOL_OD_DOLU)))
            g.append(f'<text x="{X(h) + 10}" y="{cy + 5}" font-size="13" fill="{BLUE}">{t["ucho"]} '
                     f'{fmt(TUNEL_S)}</text>')
        # gniazda uszu (ukryte w środku ścianki, linią przerywaną)
        for kat in range(4):
            gl, ws, wo, od = TUNEL_GLEB, TUNEL_S / 2, OKNO_SZER / 2, OKNO_OD
            pts = [(-ws, h), (-ws, h - od), (-wo, h - od), (-wo, h - gl), (wo, h - gl), (wo, h - od), (ws, h - od), (ws, h)]
            rot = []
            for x, y in pts:
                for _ in range(kat):
                    x, y = -y, x
                rot.append(f"{X(x):.1f},{Y(y):.1f}")
            g.append(f'<polyline points="{" ".join(rot)}" fill="none" stroke="{BLUE}" stroke-width="1.6" '
                     f'stroke-dasharray="5 4"/>')
        return g

    cy = pad + 24 + h * SKALA
    out += widok(pad + 20 + szer_widoku / 2, cy, False)
    out += widok(2 * pad + 20 + szer_widoku * 1.5, cy, True)
    out.append("</svg>")
    return "\n".join(out)


def wymiar(x1, x2, y, tekst):
    return (f'<g stroke="{SOFT}" stroke-width="1"><line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}"/>'
            f'<line x1="{x1}" y1="{y - 6}" x2="{x1}" y2="{y + 6}"/><line x1="{x2}" y1="{y - 6}" x2="{x2}" y2="{y + 6}"/></g>'
            f'<text x="{(x1 + x2) / 2}" y="{y - 6}" text-anchor="middle" font-size="13" fill="{INK}">{tekst}</text>')


def wymiar_pion(x, y1, y2, tekst):
    return (f'<g stroke="{SOFT}" stroke-width="1"><line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}"/>'
            f'<line x1="{x - 6}" y1="{y1}" x2="{x + 6}" y2="{y1}"/><line x1="{x - 6}" y1="{y2}" x2="{x + 6}" y2="{y2}"/></g>'
            f'<text x="{x + 8}" y="{(y1 + y2) / 2 + 5}" font-size="13" fill="{INK}">{tekst}</text>')


if __name__ == "__main__":
    rozmiar = sys.argv[1] if len(sys.argv) > 1 else "M"
    cel = os.path.join(os.path.dirname(__file__), "..", "assets")
    for jezyk in NAPISY:
        p = os.path.join(cel, f"jaytag-{rozmiar.lower()}-{jezyk}.svg")
        with open(p, "w") as f:
            f.write(svg(rozmiar, jezyk))
        print(p)
