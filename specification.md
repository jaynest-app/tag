---
lang: pl
ref: specification
title: Specyfikacja
description: Wymiary JayTag S, M i L w kwadracie i prostokącie, gniazda magnesów i uszu, rowki ramki i zasady zgodności.
---

# Specyfikacja

Wszystkie wymiary są w milimetrach. Wysokość _z_ liczy się od tyłu korpusu (z = 0 to strona, która przylega do pudła), a przód z kieszenią na wkładkę jest na z = 5. „Góra” plakietki to krawędź z dwoma magnesami.

## Co musi być, a co jest do wyboru

<span class="must">MUSI</span> Każdy zgodny korpus ma: jeden z dwóch [rodzajów przodu](#front), 3 gniazda magnesów, 4 gniazda uszu i 8 rowków ramki, w wymiarach z tej strony, w kształcie kwadratu albo prostokąta 5:4.

<span class="may">MOŻE</span> Użytkownik wybiera, co włoży: magnesy, uszy, taśmę, okienko z akrylu, ramkę, kontrę.

<span class="free">WOLNO</span> Twórca może coś dodać od siebie, ale nie może usunąć ani zmienić żadnego gniazda z listy MUSI.

## Rozmiary

Każdy rozmiar jest w dwóch kształtach: kwadrat i prostokąt pionowy 5:4. Prostokąt ma pod kodem QR pas na krótki kod i nazwę. Wszystko poza długością boków jest liczone od krawędzi tak samo, więc uszy, magnesy i ramki pasują w obu kształtach (ramka do swojego kształtu).

**Kwadrat**

| | S | M | L |
|---|---|---|---|
| Wkładka (papier) | 40 × 40 | 60 × 60 | 80 × 80 |
| Pole na kod i nazwę (wkładka − 4) | 36 × 36 | 56 × 56 | 76 × 76 |
| Kieszeń (wkładka + 2 × 0,3) | 40,6 × 40,6 | 60,6 × 60,6 | 80,6 × 80,6 |
| Korpus (kieszeń + 2 × 2,2) | 45 × 45 × 5 | 65 × 65 × 5 | 85 × 85 × 5 |
| Okno ramki (wkładka − 3) | 37 × 37 | 57 × 57 | 77 × 77 |
| Ramka z zewnątrz (korpus + 2 × 1,1) | 47,2 × 47,2 | 67,2 × 67,2 | 87,2 × 87,2 |
| Wkładek na arkuszu | 4 × 6 = 24 | 3 × 4 = 12 | 2 × 3 = 6 |

**Prostokąt 5:4**

| | S | M | L |
|---|---|---|---|
| Wkładka (papier) | 40 × 50 | 60 × 75 | 80 × 100 |
| Pole na kod i nazwę (wkładka − 4) | 36 × 46 | 56 × 71 | 76 × 96 |
| Kieszeń | 40,6 × 50,6 | 60,6 × 75,6 | 80,6 × 100,6 |
| Korpus | 45 × 55 × 5 | 65 × 80 × 5 | 85 × 105 × 5 |
| Okno ramki | 37 × 47 | 57 × 72 | 77 × 97 |
| Ramka z zewnątrz | 47,2 × 57,2 | 67,2 × 82,2 | 87,2 × 107,2 |
| Wkładek na arkuszu | 4 × 4 = 16 | 3 × 3 = 9 | 2 × 2 = 4 |

Siatka wkładek zajmuje najwyżej 180 × 240 mm, więc ten sam rozmiar drukuje się na A4 i Letter z marginesem co najmniej 15 mm. Szablony z liniami cięcia i strefą nadruku są na stronie [Szablony](../templates/).

## Korpus

- Grubość 5, naroża R2,5.
- **Kieszeń** z przodu: wkładka + 0,3 na stronę, głębokość 1,2 (okienko z akrylu 1 mm i papier), cztery otwory odciążające Ø2 w narożach, żeby prostokątny papier wszedł do końca.
- Ramka zasłania 1,5 z każdej strony wkładki, dlatego kod i nazwa muszą się zmieścić w polu wkładka − 4.
- Tył jest płaski.

## Rodzaje przodu {#front}

- **Z kieszenią.** Wkładka z kodem leży w kieszeni, na niej może leżeć okienko z akrylu. Trzyma je ramka.
- **Płaski.** Bez kieszeni, pod nadruk UV, naklejkę albo grawerowanie prosto na korpusie. Drukuje się przodem do stołu, żeby przód był gładki. Żeby przy takim ułożeniu gniazda trafiały w warstwy, gniazda uszu leżą na z = 1,15–2,55, a rowki ramki na z = 0,95–2,15 (liczone od tyłu); ucho i ramka pasują tak samo.

Ramkę można założyć na oba przody. Na płaskim jest ozdobą i zasłania 4 mm od krawędzi korpusu, dlatego kod i nazwa mieszczą się w tym samym polu co na wkładce (wkładka − 4), a poza nim może być tylko tło.

Kod musi być ciemny na jasnym tle, najlepiej czarny na białym. Na ciemnym korpusie najpierw wydrukuj białe pole. Grawerowany kod sprawdź telefonem, zanim zrobisz serię.

## Gniazda magnesów

- Magnes 8 × 2 (jeden rozmiar we wszystkich plakietkach).
- Gniazdo Ø8,2, głębokość 2,1, od tyłu.
- Dwa górne: środek 9 od górnej i 9 od bocznej krawędzi. Dolny: na środku, 12 od dolnej krawędzi.
- Dwa magnesy u góry wyznaczają górę plakietki, więc plakietka na blasze nie obróci się do góry nogami.
- Wydrukowane gniazdo wychodzi zwykle o 0,1–0,2 węższe. Magnes wciska się z kroplą kleju.
- Biegunowość (która strona to północ) ustalimy w wersji 1.0, żeby plakietki trzymały się też siebie nawzajem.

### Wariant: magnes ukryty w wydruku

To samo położenie i rozmiar, ale magnes jest zamknięty w korpusie i przykryty od tyłu warstwą najwyżej 0,6. Wkłada się go podczas pauzy w druku. Ten wariant też jest zgodny. Przeciwwskazania są na stronie [Druk](../printing/#magnes-ukryty-w-wydruku).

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
- Ucha nie trzeba drukować z podporą z tego samego materiału: pod językiem jest podkładka z PETG (strona [Druk](../printing/)).

Uszy wzorcowe: na wkręt ST2,9–3,0 (otwór Ø3,6, pogłębienie Ø6,4 pod kątem 90°), na mały gwoździk (otwór Ø2,4) i na wstążkę 5–6 mm (szczelina 7,4 × 2,4). Otwory są większe niż wkręt i gwoździk, bo w druku wychodzą o ok. 0,2–0,8 mniejsze. Płytka 12 × 10 z półokrągłym końcem.

## Ramka i rowki zatrzasku

- W bocznych ściankach korpusu jest 8 rowków, po dwa na każdej krawędzi, zaraz za promieniem naroża: długość 10, głębokość 0,6, wysokość 1,0, na z = 1 do 2 (3 pod przednią powierzchnią).
- Ramka: płyta 1,6 nad korpusem, okno wkładka − 3, nogi 1,0 grubości z luzem 0,1 do ścianki, zaczep 0,4 ze skosem 0,35 na wejściu.
- Poza zatrzaskami i najmniejszym oknem ramka jest wolna: kształt, ozdoby, napisy.

## Taśma

- Taśma dwustronna 19 × 0,5 (np. tesa Powerbond 55744) przykleja się na płaskim tyle, w dowolnym miejscu.

## Okienko i kontra

- Okienko z akrylu 1 mm w wymiarze wkładki, naroża R1. Z arkusza A4 wychodzi L 6, M 12, S 35 sztuk.
- Kontra (opcjonalna) do mocowania przez materiał, np. torbę albo pudło z tektury: płytka w kształcie T, 3 grubości: belka szerokości 12 przez dwa górne magnesy i noga szerokości 12 do dolnego, końce zaokrąglone R6. Trzy gniazda Ø8,2 × 2,1 w układzie gniazd plakietki, otwarte od strony, która przylega do materiału. Przy druku gniazda są u góry, więc nie potrzebują mostów. Do 0.3 kontra miała kształt Y; T ma ten sam układ magnesów, jest sztywniejsze i prostsze w modelu.

## Wersje

Wersje 0.x mogą zmieniać wymiary po testach. Wersja 1.0 zamrozi wszystko z listy MUSI, a następne wersje będą tylko dodawać, tak żeby stare wydruki pasowały do nowych.

### Historia zmian

**0.4.** Prostokąt 5:4 obok kwadratu. Węższa ramka: zachodzi na wkładkę 1,5 zamiast 3,5, ścianka korpusu 2,2 zamiast 3,7, naroża R2,5 zamiast R4, więc ramka z zewnątrz ma ok. 5 mm szerokości zamiast 8,6, korpus jest o 3 mm mniejszy, a pole na kod rośnie (M: 56 zamiast 52). Tył bez wgłębienia na taśmę. Kontra w kształcie T zamiast Y.

Dlaczego bez wgłębienia: w 0.2 i 0.3 z tyłu było płytkie pole na taśmę (0,3, potem 0,25 mm), które pokazywało, gdzie ją przykleić. Bez podpory jego dno opadało, więc w 0.3 drukowało się nad podkładką z PETG. To wymagało drugiego materiału, zmian głowic i wieży czyszczącej, a pierwsze wydruki nie udawały się właśnie na warstwie PLA nad PETG. Zysk był mały, bo taśma 0,5 mm i tak wystawała. Płaski tył drukuje się z jednego materiału na każdej drukarce.

**0.3.** Gniazda uszu na granicach warstw (1,25–2,65), żeberka zamiast zatrzasku w uchu, ucho równo z tyłem, rowki ramki niżej (z = 1–2), cieńsze nogi ramki i zaczep 0,4, płytsze pole na taśmę (0,25) z podkładką z PETG.
