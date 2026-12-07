"""Rysunek wariantów JayTag na stronę „Warianty”: kształty i rozmiary w jednej skali oraz trzy rodzaje przodu.

Zapisuje assets/jaytag-variants-<język>.svg. Wymiary biorą się z params.py (standard v0.4).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from params import WKLADKA, PROSTOKAT, LUZ_KIESZENI, SCIANKA, R_KORPUS, RAMKA_ZACHODZI, NOGA_GRUBOSC, NOGA_LUZ  # noqa: E402

INK, SOFT, BLUE, PALE, LINE, PAPER = "#0f3647", "#4f6877", "#225db9", "#a5d4f1", "#dde6eb", "#ffffff"
SKALA = 3.0  # px na mm
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Hiragino Sans', sans-serif"

NAPISY = {
    "pl": dict(ksztalty="Kształty i rozmiary (w jednej skali)", kwadrat="kwadrat", prostokat="prostokąt 5:4",
               przody="Przód, rozmiar M", ramka="wkładka z ramką", bez="wkładka bez ramki", uv="nadruk UV na korpusie",
               korpus="korpus"),
    "en": dict(ksztalty="Shapes and sizes (to the same scale)", kwadrat="square", prostokat="5:4 rectangle",
               przody="Front, size M", ramka="insert with frame", bez="insert without frame", uv="UV print on the body",
               korpus="body"),
    "ja": dict(ksztalty="形とサイズ（同じ縮尺）", kwadrat="正方形", prostokat="5:4 長方形",
               przody="前面、M サイズ", ramka="フレーム付きインサート", bez="フレームなしインサート", uv="本体に UV 印刷",
               korpus="本体"),
    "de": dict(ksztalty="Formen und Größen (im selben Maßstab)", kwadrat="Quadrat", prostokat="Rechteck 5:4",
               przody="Vorderseite, Größe M", ramka="Einleger mit Rahmen", bez="Einleger ohne Rahmen",
               uv="UV-Druck auf dem Grundkörper", korpus="Grundkörper"),
}


def fmt(v, jezyk):
    s = f"{v:.1f}".rstrip("0").rstrip(".")
    return s.replace(".", ",") if jezyk in ("pl", "de") else s


def rrect(x, y, w, h, r, fill, stroke, sw=1.5, extra=""):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r:.1f}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{extra}/>')


def qr(x0, y0, q):
    """Umowny kod QR 21 × 21 modułów: trzy znaczniki i stały, „losowy” wzór."""
    n = 21
    m = q / n
    g = [f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{q:.1f}" height="{q:.1f}" fill="#fff"/>']
    for fx, fy in ((0, 0), (n - 7, 0), (0, n - 7)):
        g.append(f'<rect x="{x0 + fx * m:.1f}" y="{y0 + fy * m:.1f}" width="{7 * m:.1f}" height="{7 * m:.1f}" fill="{INK}"/>')
        g.append(f'<rect x="{x0 + (fx + 1) * m:.1f}" y="{y0 + (fy + 1) * m:.1f}" width="{5 * m:.1f}" height="{5 * m:.1f}" fill="#fff"/>')
        g.append(f'<rect x="{x0 + (fx + 2) * m:.1f}" y="{y0 + (fy + 2) * m:.1f}" width="{3 * m:.1f}" height="{3 * m:.1f}" fill="{INK}"/>')
    ziarno = 7
    for i in range(n):
        for j in range(n):
            if (i < 8 and j < 8) or (i >= n - 8 and j < 8) or (i < 8 and j >= n - 8):
                continue
            ziarno = (ziarno * 1103515245 + 12345) % 2147483648
            if ziarno % 100 < 45:
                g.append(f'<rect x="{x0 + i * m:.1f}" y="{y0 + j * m:.1f}" width="{m + 0.2:.1f}" height="{m + 0.2:.1f}" fill="{INK}"/>')
    return g


def svg(jezyk):
    t = NAPISY[jezyk]
    d = 2 * (LUZ_KIESZENI + SCIANKA)
    pad, gap = 30, 26
    rozm = [(r, WKLADKA[r]) for r in "SML"]
    # wiersz 1: S, M, L kwadrat, potem S, M, L prostokąt
    ksztalty = [(r, w + d, w + d, False) for r, w in rozm] + [(r, w + d, w * PROSTOKAT + d, True) for r, w in rozm]
    W = int(2 * pad + sum(k[1] for k in ksztalty) * SKALA + (len(ksztalty) - 1) * gap + 40)
    h1 = max(k[2] for k in ksztalty) * SKALA
    w_m, h_m = WKLADKA["M"] + d, WKLADKA["M"] * PROSTOKAT + d
    h2 = h_m * SKALA
    y1 = pad + 60
    y2 = y1 + h1 + 170
    H = int(y2 + h2 + 70)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">',
           f'<rect width="{W}" height="{H}" fill="#fff"/>',
           f'<text x="{pad}" y="{pad + 22}" font-size="32" font-weight="700" fill="{INK}">{t["ksztalty"]}</text>']
    x = pad
    dol = y1 + h1
    for i, (r, kw, kh, p) in enumerate(ksztalty):
        if i == 3:
            x += 40
        out.append(rrect(x, dol - kh * SKALA, kw * SKALA, kh * SKALA, R_KORPUS * SKALA, PALE, INK))
        out.append(f'<text x="{x + kw * SKALA / 2:.1f}" y="{dol - kh * SKALA / 2 + 6:.1f}" text-anchor="middle" '
                   f'font-size="32" font-weight="700" fill="{INK}">{r}</text>')
        out.append(f'<text x="{x + kw * SKALA / 2:.1f}" y="{dol + 32:.1f}" text-anchor="middle" font-size="24" '
                   f'fill="{SOFT}">{fmt(kw, jezyk)} × {fmt(kh, jezyk)}</text>')
        x += kw * SKALA + gap
    sz1 = sum(k[1] for k in ksztalty[:3]) * SKALA + 2 * gap
    out.append(f'<text x="{pad + sz1 / 2:.1f}" y="{dol + 72:.1f}" text-anchor="middle" font-size="26" fill="{INK}">'
               f'{t["kwadrat"]}</text>')
    out.append(f'<text x="{pad + sz1 + gap + 40 + sz1 / 2:.1f}" y="{dol + 72:.1f}" text-anchor="middle" font-size="26" '
               f'fill="{INK}">{t["prostokat"]}</text>')

    # wiersz 2: trzy przody w rozmiarze M (prostokąt, żeby był widoczny pas na kod)
    out.append(f'<text x="{pad}" y="{y2 - 30:.1f}" font-size="32" font-weight="700" fill="{INK}">{t["przody"]}</text>')
    wk, hk = WKLADKA["M"], WKLADKA["M"] * PROSTOKAT
    nogi = NOGA_GRUBOSC + NOGA_LUZ
    krok = 90
    start = (W - 3 * w_m * SKALA - 2 * krok) / 2
    for i, rodzaj in enumerate(("ramka", "bez", "uv")):
        x0 = start + i * (w_m * SKALA + krok)
        cx, cy = x0 + w_m * SKALA / 2, y2 + h_m * SKALA / 2
        out.append(rrect(x0, y2, w_m * SKALA, h_m * SKALA, R_KORPUS * SKALA, "#eef3f6", INK))
        if rodzaj == "ramka":
            rw, rh = w_m + 2 * nogi, h_m + 2 * nogi
            out.append(rrect(cx - rw * SKALA / 2, cy - rh * SKALA / 2, rw * SKALA, rh * SKALA,
                             (R_KORPUS + nogi) * SKALA, BLUE, INK))
            ow, oh = wk - 2 * RAMKA_ZACHODZI, hk - 2 * RAMKA_ZACHODZI
            out.append(rrect(cx - ow * SKALA / 2, cy - oh * SKALA / 2, ow * SKALA, oh * SKALA, 1.5 * SKALA, PAPER, INK, sw=1))
            pw, ph = ow - 1, oh - 1
        elif rodzaj == "bez":
            out.append(rrect(cx - wk * SKALA / 2, cy - hk * SKALA / 2, wk * SKALA, hk * SKALA, 0, PAPER, SOFT, sw=0.8))
            pw, ph = wk - 3, hk - 3
        else:
            pw, ph = w_m - 4, h_m - 4
        q = pw * 0.9
        top = cy - ph / 2 * SKALA + (pw - q) / 2 * SKALA
        out += qr(cx - q * SKALA / 2, top, q * SKALA)
        pas = ph - (pw - q) / 2 - q
        out.append(f'<text x="{cx:.1f}" y="{top + q * SKALA + pas * SKALA / 2 + 8:.1f}" text-anchor="middle" '
                   f'font-size="{min(pas * SKALA * 0.55, 30):.0f}" font-weight="700" letter-spacing="2" fill="{INK}">K7QXB</text>')
        out.append(f'<text x="{cx:.1f}" y="{y2 + h_m * SKALA + 44:.1f}" text-anchor="middle" font-size="26" '
                   f'fill="{INK}">{t[rodzaj]}</text>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    cel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
    for j in (sys.argv[1:] or ["pl"]):   # na razie strona jest tylko po polsku (decyzja Marty 6 grudnia)
        p = os.path.join(cel, f"jaytag-variants-{j}.svg")
        open(p, "w").write(svg(j) + "\n")
        print(p)
