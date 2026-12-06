---
lang: pl
ref: specyfikacja
title: Specyfikacja
description: Wymiary JayTag S, M i L, gniazda magnesów, uszu i taśmy, rowki ramki i zasady zgodności.
---

# Specyfikacja

Wszystkie wymiary są w milimetrach. Wysokość _z_ liczy się od tyłu korpusu (z = 0 to strona, która przylega do pudła), a przód z kieszenią na wkładkę jest na z = 5. „Góra” plakietki to krawędź z dwoma magnesami.

## Co musi być, a co jest do wyboru

<span class="must">MUSI</span> Każdy zgodny korpus ma: kieszeń na wkładkę, 3 gniazda magnesów, 4 gniazda uszu, pole na taśmę i 8 rowków ramki, w wymiarach z tej strony.

<span class="may">MOŻE</span> Użytkownik wybiera, co włoży: magnesy, uszy, taśmę, okienko z akrylu, ramkę, kontrę.

<span class="free">WOLNO</span> Twórca może coś dodać od siebie, ale nie może usunąć ani zmienić żadnego gniazda z listy MUSI.

## Rozmiary

| | S | M | L |
|---|---|---|---|
| Wkładka (papier) | 40 × 40 | 60 × 60 | 80 × 80 |
| Pole na kod i nazwę (wkładka − 8) | 32 × 32 | 52 × 52 | 72 × 72 |
| Kieszeń (wkładka + 2 × 0,3) | 40,6 × 40,6 | 60,6 × 60,6 | 80,6 × 80,6 |
| Korpus (kieszeń + 2 × 3,7) | 48 × 48 × 5 | 68 × 68 × 5 | 88 × 88 × 5 |
| Okno ramki (wkładka − 7) | 33 × 33 | 53 × 53 | 73 × 73 |
| Ramka z zewnątrz (korpus + 2 × 1,1) | 50,2 × 50,2 | 70,2 × 70,2 | 90,2 × 90,2 |
| Pole na taśmę | 20 × 28 | 20 × 48 | 20 × 68 |
| Wkładek na arkuszu | 4 × 6 = 24 | 3 × 4 = 12 | 2 × 3 = 6 |

Siatka wkładek zajmuje najwyżej 180 × 240 mm, więc ten sam rozmiar drukuje się na A4 i Letter z marginesem co najmniej 15 mm.

## Korpus

- Grubość 5, naroża R4.
- **Kieszeń** z przodu: wkładka + 0,3 na stronę, głębokość 1,2 (okienko z akrylu 1 mm i papier), cztery otwory odciążające Ø2 w narożach, żeby prostokątny papier wszedł do końca.
- Ramka zasłania 3,5 z każdej strony wkładki, dlatego kod i nazwa muszą się zmieścić w polu wkładka − 8.

## Gniazda magnesów

- Magnes 8 × 2 (jeden rozmiar we wszystkich plakietkach).
- Gniazdo Ø8,2, głębokość 2,1, od tyłu.
- Dwa górne: środek 9 od górnej i 9 od bocznej krawędzi. Dolny: na środku, 12 od dolnej krawędzi.
- Dwa magnesy u góry wyznaczają górę plakietki, więc plakietka na blasze nie obróci się do góry nogami.
- Wydrukowane gniazdo wychodzi zwykle o 0,1–0,2 węższe. Magnes wciska się z kroplą kleju.
- Biegunowość (która strona to północ) ustalimy w wersji 1.0, żeby plakietki trzymały się też siebie nawzajem.

### Wariant: magnes ukryty w wydruku

To samo położenie i rozmiar, ale magnes jest zamknięty w korpusie i przykryty od tyłu warstwą najwyżej 0,6. Wkłada się go podczas pauzy w druku. Ten wariant też jest zgodny. Przeciwwskazania są na stronie [Druk](../druk/#magnes-ukryty-w-wydruku).

## Gniazda uszu

Cztery tunele, po jednym na środku każdej krawędzi:

| Wymiar | Wartość |
|---|---|
| Wejście (szerokość × wysokość) | 8,0 × 1,4 |
| Położenie w pionie | z = 1,25 do 2,65 |
| Głębokość od krawędzi | 6,8 |
| Poszerzenie od 3,9 w głąb | do 9,6 szerokości |

Wysokości 1,25 i 2,65 leżą na granicach warstw przy warstwie 0,2 i pierwszej 0,25, więc drukarka nie zaokrągla tunelu w dół. To ważne: gniazdo o jedną warstwę niższe nie przyjmie ucha.

## Uszy

Kształt ucha i otwór są wolne. Zgodne ucho ma język, który wchodzi w gniazdo:

- Język 1,2 grubości (z = 1,25 do 2,45, gdy ucho leży tyłem na stole), 7,4 szerokości (8,2 na żeberkach) i 6,5 długości, ze skosem 0,5 na czubku.
- Na każdym boku języka dwa żeberka dociskowe 0,4 ze środkami 1,0 i 2,8 od nasady języka, każde 1,2 długości (skos 0,4, płaski 0,4, skos 0,4). Żeberka zgniatają się przy wciskaniu i trzymają ucho bez zatrzasku.
- Tył ucha jest równo z tyłem korpusu (płytka 3 grubości, z = 0 do 3), więc plakietka przylega płasko.
- Ucha nie trzeba drukować z podporą z tego samego materiału: pod językiem jest podkładka z PETG (strona [Druk](../druk/)).

Uszy wzorcowe: na wkręt ST2,9–3,0 (otwór Ø3,6, pogłębienie Ø6,4 pod kątem 90°), na mały gwoździk (otwór Ø2,4) i na wstążkę 5–6 mm (szczelina 7,4 × 2,4). Otwory są większe niż wkręt i gwoździk, bo w druku wychodzą o ok. 0,2–0,8 mniejsze. Płytka 12 × 10 z półokrągłym końcem.

## Ramka i rowki zatrzasku

- W bocznych ściankach korpusu jest 8 rowków, po dwa na każdej krawędzi, zaraz za promieniem naroża: długość 10, głębokość 0,6, wysokość 1,0, na z = 1 do 2 (3 pod przednią powierzchnią).
- Ramka: płyta 1,6 nad korpusem, okno wkładka − 7, nogi 1,0 grubości z luzem 0,1 do ścianki, zaczep 0,4 ze skosem 0,35 na wejściu.
- Poza zatrzaskami i najmniejszym oknem ramka jest wolna: kształt, ozdoby, napisy.

## Pole na taśmę

- Z tyłu, pionowy pas 20 szerokości i 0,25 głębokości, od 2 pod górną krawędzią, długość korpus − 20. Omija magnesy.
- Pod taśmę dwustronną 19 × 0,5 (np. tesa Powerbond 55744). Taśma wystaje ponad tył, więc dociska się do całej powierzchni.

## Okienko i kontra

- Okienko z akrylu 1 mm w wymiarze wkładki, naroża R1. Z arkusza A4 wychodzi L 6, M 12, S 35 sztuk.
- Kontra (opcjonalna) do mocowania przez materiał, np. torbę albo pudło z tektury: płytka w kształcie Y, 3 grubości, ramiona 12, z trzema magnesami w układzie gniazd plakietki.

## Wersje

Wersje 0.x mogą zmieniać wymiary po testach. Wersja 1.0 zamrozi wszystko z listy MUSI, a następne wersje będą tylko dodawać, tak żeby stare wydruki pasowały do nowych. Zmiany względem 0.2: gniazda uszu na granicach warstw (1,25–2,65), żeberka zamiast zatrzasku w uchu, ucho równo z tyłem, rowki ramki niżej (z = 1–2), cieńsze nogi ramki i zaczep 0,4, płytsze pole na taśmę (0,25) z podkładką z PETG.
