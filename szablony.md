---
lang: pl
ref: szablony
title: Szablony zadruku
description: "Szablony 1:1 do projektowania wkładek i nadruku UV na korpusie JayTag: linie cięcia, okno ramki i strefa nadruku dla S, M i L."
---

# Szablony zadruku

Szablony pokazują, gdzie zmieścić kod QR i nazwę. Każda strona to jeden rozmiar i kształt w skali 1:1, z trzema wariantami obok siebie:

1. **Wkładka do ramki.** Linia cięcia ma wymiar wkładki. Ramka zasłania 1,5 mm z każdej strony, więc QR i kod muszą się zmieścić w strefie nadruku: wkładka − 4.
2. **Wkładka bez ramki.** Widać całą wkładkę. Strefa nadruku ma 1,5 mm marginesu na niedokładne cięcie.
3. **Korpus pod nadruk UV.** Obrys korpusu z płaskim przodem. Strefa nadruku zaczyna się 2 mm od krawędzi, z dala od zaokrąglonych naroży. Kreski na krawędziach wyznaczają ich środki i pomagają ustawić korpus w drukarce.

Przy prostokącie 5:4 szablon proponuje kwadrat na QR u góry i pas na kod pod nim.

| Strefa nadruku | S | M | L |
|---|---|---|---|
| Kwadrat, wkładka do ramki | 36 × 36 | 56 × 56 | 76 × 76 |
| Kwadrat, wkładka bez ramki | 37 × 37 | 57 × 57 | 77 × 77 |
| Kwadrat, korpus UV | 41 × 41 | 61 × 61 | 81 × 81 |
| Prostokąt, wkładka do ramki | 36 × 46 | 56 × 71 | 76 × 96 |
| Prostokąt, wkładka bez ramki | 37 × 47 | 57 × 72 | 77 × 97 |
| Prostokąt, korpus UV | 41 × 51 | 61 × 76 | 81 × 101 |

## Pliki

- [Wszystkie szablony w jednym PDF](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-szablony-v0.4.pdf) (6 stron A4 poziomo). Drukuj w skali 100%, bez dopasowania do strony.
- SVG do programów graficznych, po jednym na rozmiar i kształt, w folderze [`pliki/szablony`](https://github.com/jaynest-app/tag/tree/main/pliki/szablony).

Opisy w szablonach są po polsku i po angielsku. Wymiary pochodzą ze [specyfikacji](../specyfikacja/), a szablony rysuje skrypt `narzedzia/szablony.py`.
