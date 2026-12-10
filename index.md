---
lang: pl
ref: index
title: JayTag, otwarty standard plakietek QR do pudeł i szaf
description: Drukowana plakietka z wymienną wkładką z kodem QR, ramką na zatrzaskach i gniazdami na magnesy i uszy. Każda część danego rozmiaru pasuje do każdej innej.
---

# JayTag

Otwarty standard plakietek do pudeł, szuflad i szaf. Plakietka ma wymienną wkładkę z kodem QR, ramkę na zatrzaskach i gniazda na każde mocowanie: magnesy, uszy na wkręt, gwoździk albo wstążkę i taśmę dwustronną. Każda część danego rozmiaru pasuje do każdej innej, niezależnie od tego, kto ją zaprojektował i wydrukował.
{: .lead}

<figure>
  <picture>
    <source media="(max-width: 640px)" srcset="{{ '/assets/jaytag-exploded-numbers.svg' | relative_url }}" width="980" height="1801">
    <img src="{{ '/assets/jaytag-exploded-pl.svg' | relative_url }}" alt="Plakietka JayTag rozłożona na części, od góry: Ramka, Okienko, Wkładka z kodem QR, Ucho na wstążkę, Korpus, Ucho na gwoździk, Ucho na wkręt, Taśma dwustronna, Magnesy 8 × 2 mm, Magnesy kontry, Kontra" width="1680" height="1821">
  </picture>
  <figcaption>JayTag M rozłożony na części. Magnesy, uszy, taśma i kontra są do wyboru.</figcaption>
</figure>

<ol class="parts">
  <li>Ramka</li>
  <li>Okienko</li>
  <li>Wkładka z kodem QR</li>
  <li>Ucho na wstążkę</li>
  <li>Korpus</li>
  <li>Ucho na gwoździk</li>
  <li>Ucho na wkręt</li>
  <li>Taśma dwustronna</li>
  <li>Magnesy 8 × 2 mm</li>
  <li>Magnesy kontry</li>
  <li>Kontra</li>
</ol>

## Trzy rozmiary

| | Wkładka | Korpus | Pole na kod i nazwę | Wkładek na arkuszu A4 lub Letter |
|---|---|---|---|---|
| **S** | 40 × 40 | 45 × 45 × 5 | 36 × 36 | 24 |
| **M** | 60 × 60 | 65 × 65 × 5 | 56 × 56 | 12 |
| **L** | 80 × 80 | 85 × 85 × 5 | 76 × 76 | 6 |

Wkładka ma okrągły wymiar, więc wychodzi tak samo na A4 i na Letter. Każdy rozmiar jest też jako prostokąt 5:4 (np. M 60 × 75) z pasem na kod pod QR. Uszy, magnesy i taśma są takie same we wszystkich rozmiarach i kształtach.

<figure>
  <img src="{{ '/assets/jaytag-m-pl.svg' | relative_url }}" alt="Plakietka JayTag M od przodu i od tyłu: kieszeń na wkładkę, trzy gniazda magnesów, cztery gniazda uszu oraz płaski tył" width="844" height="422">
  <figcaption>Korpus M od przodu i od tyłu. Wymiary w milimetrach.</figcaption>
</figure>

## Jak to działa

1. Drukujesz korpus i ramkę w swoim rozmiarze. Przepis jest na stronie [Druk](printing/).
2. Wkładasz kartkę z kodem QR, a na nią, jeśli chcesz, okienko z akrylu 1 mm. Ramka wskakuje na zatrzaski i trzyma wszystko razem.
3. Wybierasz mocowanie: magnesy 8 × 2 mm, ucho na wkręt, gwoździk albo wstążkę, albo taśmę dwustronną 19 mm. Gniazda na wszystkie są w każdym korpusie, więc możesz je później zmienić.
4. Skanujesz kod telefonem.

Wkładka to zwykła kartka, więc JayTag działa z każdym kodem QR, a nawet z samym napisem. Kod może prowadzić do listy zawartości w dowolnej aplikacji, do zdjęcia albo do notatki; standard nie wymaga żadnej konkretnej aplikacji ani konta.

## Zasada: wszystkie gniazda zawsze

Każdy zgodny korpus ma wszystkie gniazda, a Ty wkładasz tylko to, czego używasz. Puste gniazdo nic nie kosztuje, a ta sama plakietka może później dostać inne mocowanie. Dzięki temu ucho z jednego modelu pasuje do korpusu z innego. Szczegóły są w [specyfikacji](specification/), a zasady dla projektantów na stronie [Dla twórców](compatibility/).

## Pliki

- [Specyfikacja z wymiarami](specification/)
- [Szablony zadruku](templates/) dla grafików (SVG na A4 i Letter)
- Pliki do druku (STL dla S, M i L, kwadrat i prostokąt, osobno PLA i PETG) i model parametryczny są w folderze [`files`](https://github.com/jaynest-app/tag/tree/main/files) w repozytorium.
- Te same pliki są też na [Printables](https://www.printables.com/model/1949585-jaytag-open-qr-tag-for-boxes-drawers-and-wardrobes) i [MakerWorld](https://makerworld.com/en/models/3790371-jaytag-open-qr-tag-for-boxes-drawers-wardrobes).
- Rysunek techniczny (PDF i DXF) i skrypty, które go rysują, są w folderze [`tools`](https://github.com/jaynest-app/tag/tree/main/tools).

## Licencja

Specyfikację, rysunki i modele możesz używać, zmieniać i sprzedawać wydruki na licencji [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pl). Wystarczy podać źródło, np. „JayTag, jaynest-app.github.io/tag”. Skrypty są na licencji MIT.

{% include author.html %}
