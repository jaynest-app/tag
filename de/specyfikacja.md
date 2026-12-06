---
lang: de
ref: specyfikacja
title: Spezifikation
description: Maße von JayTag S, M und L, Aufnahmen für Magnete, Laschen und Klebeband, Rahmennuten und Kompatibilitätsregeln.
---

# Spezifikation

Alle Maße in Millimetern. Die Höhe _z_ zählt von der Rückseite des Grundkörpers (z = 0 ist die Seite an der Kiste), die Vorderseite mit der Tasche für den Einleger liegt bei z = 5. „Oben“ ist die Kante mit zwei Magneten.

## Was sein muss und was wählbar ist

<span class="must">MUSS</span> Jeder kompatible Grundkörper hat: die Tasche für den Einleger, 3 Magnetaufnahmen, 4 Laschenfächer, das Feld für Klebeband und 8 Rahmennuten, mit den Maßen auf dieser Seite.

<span class="may">KANN</span> Der Nutzer wählt, was er einsetzt: Magnete, Laschen, Klebeband, Acrylfenster, Rahmen, Gegenplatte.

<span class="free">FREI</span> Maker dürfen Eigenes hinzufügen, aber keine Aufnahme von der MUSS-Liste entfernen oder ändern.

## Größen

| | S | M | L |
|---|---|---|---|
| Einleger (Papier) | 40 × 40 | 60 × 60 | 80 × 80 |
| Feld für Code und Name (Einleger − 8) | 32 × 32 | 52 × 52 | 72 × 72 |
| Tasche (Einleger + 2 × 0,3) | 40,6 × 40,6 | 60,6 × 60,6 | 80,6 × 80,6 |
| Grundkörper (Tasche + 2 × 3,7) | 48 × 48 × 5 | 68 × 68 × 5 | 88 × 88 × 5 |
| Rahmenfenster (Einleger − 7) | 33 × 33 | 53 × 53 | 73 × 73 |
| Rahmen außen (Grundkörper + 2 × 1,1) | 50,2 × 50,2 | 70,2 × 70,2 | 90,2 × 90,2 |
| Feld für Klebeband | 20 × 28 | 20 × 48 | 20 × 68 |
| Einleger pro Bogen | 4 × 6 = 24 | 3 × 4 = 12 | 2 × 3 = 6 |

Das Raster der Einleger belegt höchstens 180 × 240 mm, dieselbe Größe druckt sich also auf A4 und Letter mit mindestens 15 mm Rand.

## Grundkörper

- Dicke 5, Ecken R4.
- **Tasche** vorn: Einleger + 0,3 pro Seite, 1,2 tief (Acrylfenster 1 mm und Papier), vier Entlastungslöcher Ø2 in den Ecken, damit rechteckiges Papier ganz hineingeht.
- Der Rahmen verdeckt 3,5 auf jeder Seite des Einlegers, deshalb müssen Code und Name in das Feld Einleger − 8 passen.

## Magnetaufnahmen

- Magnet 8 × 2 (eine Größe für alle Plaketten).
- Aufnahme Ø8,2, 2,1 tief, von hinten.
- Zwei oben: Mitte 9 von der oberen und 9 von der seitlichen Kante. Eine unten: mittig, 12 von der unteren Kante.
- Die zwei Magnete oben markieren die Oberseite, damit die Plakette auf Blech nicht kopfüber hängt.
- Eine gedruckte Aufnahme fällt meist 0,1–0,2 enger aus. Den Magneten mit einem Tropfen Kleber einpressen.
- Die Polarität (welche Seite Nord ist) legen wir in Version 1.0 fest, damit Plaketten auch aneinander haften.

### Variante: Magnet im Druck versteckt

Gleiche Position und Größe, aber der Magnet ist im Grundkörper eingeschlossen und hinten von höchstens 0,6 bedeckt. Er wird während einer Druckpause eingelegt. Auch diese Variante ist kompatibel. Die Nachteile stehen auf der Seite [Drucken](../druk/#magnes-ukryty-w-wydruku).

## Laschenfächer

Vier Tunnel, je einer in der Mitte jeder Kante:

| Maß | Wert |
|---|---|
| Öffnung (Breite × Höhe) | 8,0 × 1,4 |
| Höhenlage | z = 1,25 bis 2,65 |
| Tiefe ab Kante | 6,8 |
| Erweiterung ab 3,9 Tiefe | auf 9,6 Breite |

Die Höhen 1,25 und 2,65 liegen bei Schichten von 0,2 und erster Schicht 0,25 auf Schichtgrenzen, sodass der Drucker den Tunnel nicht nach unten rundet. Das ist wichtig: Ein Fach, das eine Schicht niedriger ist, nimmt keine Lasche auf.

## Laschen

Form und Loch der Lasche sind frei. Eine kompatible Lasche hat eine Zunge, die ins Fach passt:

- Zunge 1,2 dick (z = 1,25 bis 2,45, wenn die Lasche mit der Rückseite auf dem Bett liegt), 7,4 breit (8,2 über den Rippen) und 6,5 lang, mit 0,5 Fase an der Spitze.
- An jeder Seite der Zunge zwei Quetschrippen 0,4, mittig bei 1,0 und 2,8 vom Zungenansatz, je 1,2 lang (Schräge 0,4, flach 0,4, Schräge 0,4). Die Rippen werden beim Eindrücken gequetscht und halten die Lasche ohne Rastnase.
- Die Rückseite der Lasche liegt bündig mit der Rückseite des Grundkörpers (Platte 3 dick, z = 0 bis 3), damit die Plakette flach anliegt.
- Die Lasche braucht keine Stütze aus demselben Material: Unter der Zunge liegt ein PETG-Polster (siehe [Drucken](../druk/)).

Referenzlaschen: für eine Schraube ST2,9–3,0 (Loch Ø3,6, Senkung Ø6,4 mit 90°), für einen kleinen Nagel (Loch Ø2,4) und für ein Band 5–6 mm (Schlitz 7,4 × 2,4). Die Löcher sind größer als Schraube und Nagel, weil sie im Druck etwa 0,2–0,8 kleiner werden. Platte 12 × 10 mit runder Spitze.

## Rahmen und Rastnuten

- In den Seitenwänden des Grundkörpers sind 8 Nuten, zwei an jeder Kante, direkt hinter dem Eckradius: 10 lang, 0,6 tief, 1,0 hoch, bei z = 1 bis 2 (3 unter der Vorderseite).
- Rahmen: Platte 1,6 über dem Grundkörper, Fenster Einleger − 7, Beine 1,0 dick mit 0,1 Spiel zur Wand, Rasthaken 0,4 mit Einführschräge 0,35.
- Außer den Rastungen und dem Mindestfenster ist der Rahmen frei: Form, Verzierungen, Schrift.

## Feld für Klebeband

- Hinten ein senkrechter Streifen, 20 breit und 0,25 tief, ab 2 unter der oberen Kante, Länge Grundkörper − 20. Er lässt die Magnete frei.
- Für doppelseitiges Klebeband 19 × 0,5 (z. B. tesa Powerbond 55744). Das Band steht über die Rückseite hinaus und drückt so auf die ganze Fläche.

## Fenster und Gegenplatte

- Acrylfenster 1 mm in Einlegergröße, Ecken R1. Aus einem A4-Acrylbogen bekommt man L 6, M 12, S 35 Stück.
- Gegenplatte (optional) zur Befestigung durch Stoff, z. B. eine Tasche oder einen Karton: Y-förmig, 3 dick, Arme 12, mit drei Magneten im Raster der Plakette.

## Versionen

Versionen 0.x können Maße nach Tests ändern. Version 1.0 friert alles auf der MUSS-Liste ein, und spätere Versionen fügen nur hinzu, damit alte Drucke zu neuen passen. Änderungen gegenüber 0.2: Laschenfächer auf Schichtgrenzen (1,25–2,65), Quetschrippen statt Rastnase an der Lasche, Lasche bündig mit der Rückseite, Rahmennuten tiefer (z = 1–2), dünnere Rahmenbeine und Haken 0,4, flacheres Klebebandfeld (0,25) mit PETG-Polster.
