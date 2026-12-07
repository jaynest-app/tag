---
lang: pl
ref: variants
title: Warianty
description: "Wszystkie warianty JayTag w jednym miejscu: kwadrat albo prostokąt, rozmiar S, M albo L, wkładka z ramką, bez ramki albo płaski przód i sposoby mocowania."
---

# Warianty

JayTag to jeden standard, ale plakietkę składasz z kilku wyborów: kształtu, rozmiaru, przodu i mocowania. Każdy wariant ma te same gniazda magnesów i uszu, więc mocowania pasują do wszystkich, a plakietki z różnych wariantów wyglądają obok siebie jak jedna rodzina.
{: .lead}

<figure>
  <img src="{{ '/assets/jaytag-variants-pl.svg' | relative_url }}" alt="Sześć korpusów JayTag w jednej skali: kwadraty S, M, L i prostokąty S, M, L, a pod nimi trzy rodzaje przodu w rozmiarze M: wkładka z ramką, wkładka bez ramki i nadruk UV na korpusie" width="1400" height="885">
  <figcaption>Kształty i rozmiary w jednej skali oraz trzy rodzaje przodu. Wymiary korpusów w milimetrach.</figcaption>
</figure>

## 1. Kształt

- **Kwadrat.** Sam kod QR albo QR z krótkim podpisem. Najmniej zajmuje.
- **Prostokąt 5:4 (pionowy).** Pod kodem QR jest pas na krótki kod i nazwę, czytane poziomo, więc QR nie musi się zmniejszać.

## 2. Rozmiar

| | Kwadrat: wkładka / korpus | Prostokąt: wkładka / korpus |
|---|---|---|
| **S** | 40 × 40 / 45 × 45 | 40 × 50 / 45 × 55 |
| **M** | 60 × 60 / 65 × 65 | 60 × 75 / 65 × 80 |
| **L** | 80 × 80 / 85 × 85 | 80 × 100 / 85 × 105 |

Każdy korpus ma 5 mm grubości. S pasuje na szuflady i małe pudełka, M na pudła i półki, L na duże skrzynie i drzwi szaf. Im dalej od plakietki stoi telefon, tym większy kod się przydaje.

## 3. Przód

- **Wkładka z ramką.** Kartka z kodem i okienko z akrylu leżą w kieszeni, a ramka trzyma je na zatrzaskach. Kod zmieniasz, zdejmując ramkę. Strefa nadruku M: 56 × 56. Dobra do domu i warsztatu, gdzie zawartość pudeł się zmienia.
- **Wkładka bez ramki.** Kartka (i okienko) leży w kieszeni bez ramki, widać ją całą. Strefa nadruku M: 57 × 57. Najprostszy wydruk, jedna część mniej.
- **Płaski przód.** Kod jest wydrukowany prosto na korpusie drukarką UV, naklejony albo wygrawerowany. Kodu nie da się wymienić, ale plakietka jest najtrwalsza. Korpus drukuje się przodem do stołu, więc przód wychodzi gładki. Pole zadruku M: 61 × 61, a pod ramką kod musi się zmieścić w 56 × 56.

Ramka trzyma kartkę i okienko na zatrzaskach i ma ok. 5 mm szerokości. Płaski korpus nie ma kieszeni, ale ma te same rowki, więc ramkę można dołożyć jako ozdobę; zasłania wtedy brzeg nadruku. Gdzie zmieścić QR i kod w każdym wariancie, pokazują [szablony zadruku](../templates/).

## 4. Mocowanie

Gniazda na wszystkie mocowania są w każdym korpusie, więc wybierasz je przy montażu i możesz zmienić później.

- **Magnesy 8 × 2 mm,** trzy na plakietkę, do metalowych szaf, regałów i lodówek. Wciskane od tyłu z kroplą kleju albo [zamknięte w wydruku](../printing/#magnes-ukryty-w-wydruku).
- **Ucho na wkręt** (ST2,9–3,0), **na mały gwoździk** albo **na wstążkę** 5–6 mm. Ucho wciskasz w gniazdo na środku dowolnej krawędzi, więc plakietka może wisieć albo być przykręcona z boku.
- **Taśma dwustronna** 19 mm na płaskim tyle, do gładkich powierzchni.
- **Kontra T** z trzema magnesami, do mocowania przez materiał, np. na torbie albo kartonie: kontrę kładziesz od środka, plakietkę z zewnątrz, a magnesy trzymają je razem.

## Pliki do każdego wariantu

Pliki leżą w folderze [`files`](https://github.com/jaynest-app/tag/tree/main/files), w podfolderze rozmiaru (`S`, `M`, `L`), a uszy w `ears`. Przykład dla M:

| Wariant | Pliki |
|---|---|
| Kwadrat z ramką | `JayTag-M-1-body-PLA.stl`, `JayTag-M-2-frame-PLA.stl` |
| Kwadrat bez ramki | `JayTag-M-1-body-PLA.stl` |
| Kwadrat z płaskim przodem | `JayTag-M-body-flat-PLA.stl` |
| Prostokąt | to samo z `rectangle` w nazwie, np. `JayTag-M-rectangle-1-body-PLA.stl` |
| Kontra | `JayTag-M-4-backing-plate-PLA.stl` (prostokąt: `JayTag-M-rectangle-4-backing-plate-PLA.stl`) |
| Uszy (do wszystkich) | `ears/JayTag-3-ears-PLA.stl` z podporami `ears/JayTag-3-supports-PETG.stl` |

Jak je wydrukować, jest na stronie [Druk](../printing/). Własne warianty, np. ramkę z ozdobą albo inne ucho, możesz zaprojektować według zasad na stronie [Dla twórców](../compatibility/).
