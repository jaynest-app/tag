"""Parametry JayTag, standard v0.3 (wersja robocza). Wszystkie wymiary w mm.

z liczy się od tyłu korpusu (strona przy pudle, z = 0); przód z kieszenią jest na z = GRUBOSC.
Wysokości, od których zależy pasowanie, leżą na granicach warstw 0,25 + n × 0,2 (pierwsza warstwa 0,25, potem 0,2).
Te same nazwy mają parametry modelu w SolidCraft (tabela konfiguracji S, M, L).
"""
WKLADKA = {"S": 40.0, "M": 60.0, "L": 80.0}       # wkładka, kwadrat
SIATKA = {"S": (4, 6), "M": (3, 4), "L": (2, 3)}  # wkładek na arkuszu A4 i Letter (kolumny, wiersze)

# --- korpus ---
LUZ_KIESZENI = 0.3        # luz wkładki i okienka w kieszeni, na stronę
SCIANKA = 3.7             # ścianka korpusu wokół kieszeni
R_KORPUS = 4.0            # promień naroży korpusu
R_ODCIAZENIE = 1.0        # otwory odciążające Ø2 w narożach kieszeni
GRUBOSC = 5.0
GLEB_KIESZENI = 1.2       # akryl 1 mm i papier
STREFA_OD_KRAWEDZI = 4.0  # pole na kod i nazwę = wkładka − 2 × 4

# --- magnesy 8 × 2 ---
MAGNES_D, MAGNES_H = 8.0, 2.0
GNIAZDO_MAGNESU_D = 8.2
GNIAZDO_MAGNESU_H = 2.1
MAGNES_GORA_OD_BOKU = 9.0   # środek górnych magnesów od bocznej krawędzi
MAGNES_GORA_OD_GORY = 9.0   # i od górnej
MAGNES_DOL_OD_DOLU = 12.0   # dolny, na środku
UKRYTY_PRZYKRYCIE = 0.45    # wariant ukryty: przykrycie od tyłu (najwyżej 0,6), dwie warstwy
UKRYTY_GORA = 2.65          # górna ścianka gniazda; pauza przed warstwą, która ją zamyka

# --- gniazda uszu, na środku każdej krawędzi ---
TUNEL_S = 8.0             # szerokość wejścia
TUNEL_Z = 1.25            # dół gniazda
TUNEL_H = 1.4             # wysokość, góra na z = 2,65
TUNEL_GLEB = 6.8          # głębokość od krawędzi
OKNO_OD = 3.9             # od tej głębokości gniazdo jest szersze
OKNO_SZER = 9.6

# --- ucho wzorcowe ---
UCHO_SZER, UCHO_DL, UCHO_GR = 12.0, 10.0, 3.0   # płytka; tył równo z tyłem korpusu
JEZYK_SZER, JEZYK_DL, JEZYK_GR = 7.4, 6.5, 1.2  # język na z = 1,25–2,45, pod nim podpora z PETG
ZEBERKO = 0.4             # żeberko dociskowe na stronę
ZEBERKA_OD = (1.0, 2.8)   # środki żeberek od nasady języka
ZEBERKO_DL = 1.2          # długość żeberka: skos 0,4, płaski 0,4, skos 0,4
JEZYK_SKOS = 0.5          # skos na czubku języka
OTWOR_WKRET, LEB_WKRETU = 3.6, 6.4   # ST2,9–3,0, pogłębienie 90°; w druku wychodzi ok. 3,2
OTWOR_GWOZDZIK = 2.4                 # w druku ok. 1,0–1,6
WSTAZKA_SZCZELINA = (7.4, 2.4)       # wstążka 5–6 mm

# --- ramka i rowki ---
ZATRZASK_OD_NAROZA = R_KORPUS   # rowek zaczyna się za promieniem naroża
ZATRZASK_DL = 10.0
ZATRZASK_GLEB = 0.6
ZATRZASK_WYS = 1.0
ZATRZASK_POD_GORA = 3.0         # górna krawędź rowka pod przednią powierzchnią (rowek na z = 1–2)
RAMKA_GRUBOSC = 1.6             # płyta nad korpusem
RAMKA_ZACHODZI = 3.5            # okno ramki = wkładka − 7
NOGA_GRUBOSC = 1.0
NOGA_LUZ = 0.1
ZACZEP = 0.4
ZACZEP_SKOS = 0.35

# --- taśma ---
TASMA_SZER = 20.0         # pod taśmę 19 × 0,5
TASMA_GLEB = 0.25         # w druku wypełnia ją podkładka z PETG
TASMA_OD_GORY = 2.0
TASMA_KROTSZA = 20.0      # długość = korpus − 20

# --- kontra Y (opcjonalna) ---
KONTRA_RAMIE, KONTRA_GR = 12.0, 3.0


def korpus(rozmiar):
    w = WKLADKA[rozmiar]
    k = w + 2 * LUZ_KIESZENI
    o = k + 2 * SCIANKA
    return dict(wkladka=w, kieszen=k, korpus=o, pole=w - 2 * STREFA_OD_KRAWEDZI, okno_ramki=w - 2 * RAMKA_ZACHODZI,
                ramka=o + 2 * (NOGA_GRUBOSC + NOGA_LUZ), tasma=(TASMA_SZER, o - TASMA_KROTSZA))


if __name__ == "__main__":
    for r in "SML":
        print(r, korpus(r))


# --- nazwy używane przez rysunek techniczny (rysunek.py, dxf.py, geom.py) ---
GRIDS = SIATKA
OKIENKO, PAPIER, R_OKIENKA = 1.0, 0.2, 1.0
UKRYTY_SKORA = UKRYTY_PRZYKRYCIE


def korpus_rys(rozmiar):
    """Wymiary w układzie rysunku: środek korpusu w (0, 0), góra plakietki w +y, widok z przodu."""
    w = WKLADKA[rozmiar]
    k = w + 2 * LUZ_KIESZENI
    o = k + 2 * SCIANKA
    magnesy = [(-(o / 2 - MAGNES_GORA_OD_BOKU), o / 2 - MAGNES_GORA_OD_GORY),
               (o / 2 - MAGNES_GORA_OD_BOKU, o / 2 - MAGNES_GORA_OD_GORY),
               (0.0, -(o / 2 - MAGNES_DOL_OD_DOLU))]
    tl = o - TASMA_KROTSZA
    return dict(cell=(w, w), kieszen=(k, k), zew=(o, o), magnesy=magnesy,
                okno=(w - 2 * RAMKA_ZACHODZI,) * 2, tasma=(TASMA_SZER, tl, o / 2 - TASMA_OD_GORY - tl / 2),
                strefa=w - 2 * STREFA_OD_KRAWEDZI)
