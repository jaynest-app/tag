---
lang: pl
ref: printing
title: Druk
description: Jak wydrukować JayTag z PLA i PETG, ustawienia slicera, siatka warstw, magnesy i magnes ukryty w wydruku.
---

# Druk

Ten przepis sprawdziliśmy na drukarce Snapmaker U1 w Snapmaker Orca, z białym PLA i PETG jako drugim materiałem. Na innych drukarkach działa tak samo, jeśli trzymasz się siatki warstw.

## Pliki

Pliki są w repozytorium, a także na [Printables](https://www.printables.com/model/1949585-jaytag-open-qr-tag-for-boxes-drawers-and-wardrobes) i [MakerWorld](https://makerworld.com/en/models/3790371-jaytag-open-qr-tag-for-boxes-drawers-wardrobes).

W folderze [`files`](https://github.com/jaynest-app/tag/tree/main/files) każdy rozmiar ma osobny folder, a uszy, wspólne dla wszystkich, leżą w `ears`:

| Plik | Materiał | Co to jest |
|---|---|---|
| `JayTag-M-1-body-PLA.stl` | PLA | korpus, leży tyłem na stole |
| `JayTag-M-body-flat-PLA.stl` | PLA | korpus z płaskim przodem pod nadruk UV, naklejkę albo grawer, bez kieszeni; leży przodem na stole, przód wychodzi gładki |
| `JayTag-M-2-frame-PLA.stl` | PLA | ramka, leży płytą na stole |
| `ears/JayTag-3-ears-PLA.stl` | PLA | trzy uszy: wkręt, gwoździk, wstążka |
| `ears/JayTag-3-supports-PETG.stl` | PETG | podpory pod językami uszu |
| `ears/JayTag-3-ear-…-PLA.stl` | PLA | pojedyncze ucho: wkręt (`screw`), gwoździk (`nail`) albo wstążka (`ribbon`) |
| `ears/JayTag-3-ear-support-PETG.stl` | PETG | podpora pod język, do każdego pojedynczego ucha ta sama |
| `JayTag-M-4-backing-plate-PLA.stl` | PLA | kontra do mocowania przez materiał, gniazdami magnesów do góry |

Pliki z tym samym numerem wczytaj razem jako jeden obiekt z kilku części (w Orca: zaimportuj oba naraz i potwierdź „jeden obiekt”), a potem przypisz części PETG drugi materiał. Wtedy podpory trafiają dokładnie pod języki uszu. Uszy są takie same we wszystkich rozmiarach i kształtach. Pliki prostokąta mają w nazwie `rectangle`, np. `JayTag-M-rectangle-1-body-PLA.stl`.

## Ustawienia

- Warstwa 0,20, pierwsza warstwa 0,25.
- Bez podpór i bez brimu. Rolę podpór pełni PETG.
- PETG jako materiał podpór z odstępem 0: PLA nie klei się do PETG, więc podpora odchodzi palcem, a powierzchnia nad nią wychodzi gładka. Ostrzeżenie slicera o dwóch materiałach na jednej płycie możesz zignorować.
- Korpus leży tyłem na stole, ramka płytą na stole, uszy płasko.
- Wieża czyszcząca włączona (szerokość 30 mm, objętość czyszczenia 15 mm³), Z-hop 0,4 mm na każdej głowicy.
- Zapobieganie wyciekom (obniżanie temperatury czekającej głowicy) najwyżej o 15°C. Przy −40°C głowica PLA po zmianie była za zimna, pierwsza warstwa PLA nad PETG się nie trzymała i dysza rozwlekła ją po płycie.
- Płytę z teksturą PEI widać w pomiarach: wydruk wychodzi 0,15–0,2 grubszy, niż jest w modelu.

## Siatka warstw

Każda wysokość, od której zależy pasowanie, musi leżeć na granicy warstwy: 0,25 + n × 0,2, czyli 1,25, 1,45, 1,65 … 2,45, 2,65. Slicer zaokrągla wysokości do warstw, więc tunel zaprojektowany na 1,2–2,4 wyszedł o jedną warstwę za niski i ucho nie weszło. Dlatego gniazdo ucha ma 1,25–2,65, a język ucha 1,25–2,45.

Jeśli drukujesz z inną warstwą, sprawdź gniazda uszu w podglądzie slicera, zanim puścisz druk.

## Co zmierzyliśmy na pierwszych wydrukach

- Otwory wychodzą mniejsze: Ø8,2 → 8,04, Ø3,4 → 3,18, Ø1,8 → ok. 1,0.
- Cienkie elementy przy stole wychodzą ok. 0,28 szersze.
- Zewnętrzne obrysy wychodzą ok. 0,15 mniejsze.
- Szczegóły w płaszczyźnie stołu mniejsze niż ok. 0,4 znikają.

Wymiary w specyfikacji już to uwzględniają.

## Po druku

Zdejmuj części i odrywaj podpory z PETG, póki płyta jest jeszcze ciepła. Gdy PLA i PETG całkiem wystygną, schodzą gorzej.

## Składanie

1. Magnesy: sprawdź biegun drugim magnesem, żeby wszystkie trzy były skierowane tak samo. Wciśnij je z kroplą kleju.
2. Uszy: wciśnij język w gniazdo do oporu. Żeberka trzymają ucho na tyle mocno, że nie wypada przy potrząsaniu; jeśli plakietka ma wisieć na uchu, dodaj kroplę kleju.
3. Wkładka: włóż kartkę, na nią okienko z akrylu, jeśli je masz.
4. Ramka: połóż ją na korpusie i dociśnij naroża, aż zaczepy wskoczą w rowki. Zdejmuje się ją lekkim podważeniem.
5. Taśma: przyklej pasek taśmy 19 mm na płaskim tyle.

## Magnes ukryty w wydruku {#magnes-ukryty-w-wydruku}

Magnes można zamknąć w korpusie: drukarka staje w połowie druku, wkładasz trzy magnesy i druk idzie dalej. Tył jest gładki, magnesy nie wypadną i nie trzeba kleju. Przykrycie od tyłu ma najwyżej 0,6, czyli przy warstwie 0,2 i pierwszej 0,25 jest to 0,45 (dwie warstwy). Gniazdo kończy się wtedy na 2,65, a pauzę ustawiasz przed pierwszą warstwą, która je zamyka (w podglądzie Orca: warstwa 2,85). Ten wariant nie jest jeszcze przetestowany.

Przeciwwskazania:

- **Słabsze trzymanie.** Plastik między magnesem a blachą zabiera część siły, szacunkowo ok. 1/3. Wariant ukryty musi przejść ten sam test nośności co zwykły.
- **Odwrócony magnes.** Zamkniętego nie da się poprawić. Przed włożeniem sprawdź biegun drugim magnesem.
- **Temperatura.** Zwykłe magnesy neodymowe (klasa N) tracą siłę powyżej ok. 80 °C. PLA ze stołem 60 °C jest w porządku, PETG tylko ze stołem do 70 °C albo z magnesami klasy H, ABS i ASA nie.
- **Dysza.** Magnes nie może wystawać ponad wysokość pauzy, bo dysza o niego zahaczy.
- **Bez wymiany.** Magnesów nie da się wymienić ani odzyskać, gdy plakietka idzie do kosza.

## Bez drugiego materiału

Na drukarce z jednym materiałem korpus i ramka drukują się dobrze, ale języki uszu potrzebują podpór. Wersja plików z podporami z tego samego materiału jest w przygotowaniu.
