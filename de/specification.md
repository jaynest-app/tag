---
lang: de
ref: specification
title: Spezifikation
description: Maße von JayTag S, M und L als Quadrat und Rechteck, Aufnahmen für Magnete und Laschen, Rahmennuten und Kompatibilitätsregeln.
---

# Spezifikation

Alle Maße in Millimetern. Die Höhe _z_ zählt von der Rückseite des Grundkörpers (z = 0 ist die Seite an der Kiste), die Vorderseite mit der Tasche für den Einleger liegt bei z = 5. „Oben“ ist die Kante mit zwei Magneten.

## Was sein muss und was wählbar ist

<span class="must">MUSS</span> Jeder kompatible Grundkörper hat: eine der zwei [Vorderseiten](#front), 3 Magnetaufnahmen, 4 Laschenfächer und 8 Rahmennuten, mit den Maßen auf dieser Seite, als Quadrat oder als Rechteck 5:4.

<span class="may">KANN</span> Der Nutzer wählt, was er einsetzt: Magnete, Laschen, Klebeband, Acrylfenster, Rahmen, Gegenplatte.

<span class="free">FREI</span> Maker dürfen Eigenes hinzufügen, aber keine Aufnahme von der MUSS-Liste entfernen oder ändern.

## Größen

Jede Größe gibt es in zwei Formen: Quadrat und Rechteck hochkant 5:4. Das Rechteck hat unter dem QR-Code einen Streifen für den Kurzcode und den Namen. Bis auf die Seitenlängen wird alles gleich von den Kanten aus gemessen, deshalb passen Laschen, Magnete und Rahmen zu beiden Formen (jeder Rahmen zu seiner Form).

**Quadrat**

| | S | M | L |
|---|---|---|---|
| Einleger (Papier) | 40 × 40 | 60 × 60 | 80 × 80 |
| Feld für Code und Name (Einleger − 4) | 36 × 36 | 56 × 56 | 76 × 76 |
| Tasche (Einleger + 2 × 0,3) | 40,6 × 40,6 | 60,6 × 60,6 | 80,6 × 80,6 |
| Grundkörper (Tasche + 2 × 2,2) | 45 × 45 × 5 | 65 × 65 × 5 | 85 × 85 × 5 |
| Rahmenfenster (Einleger − 3) | 37 × 37 | 57 × 57 | 77 × 77 |
| Rahmen außen (Grundkörper + 2 × 1,1) | 47,2 × 47,2 | 67,2 × 67,2 | 87,2 × 87,2 |
| Einleger pro Bogen | 4 × 6 = 24 | 3 × 4 = 12 | 2 × 3 = 6 |

**Rechteck 5:4**

| | S | M | L |
|---|---|---|---|
| Einleger (Papier) | 40 × 50 | 60 × 75 | 80 × 100 |
| Feld für Code und Name (Einleger − 4) | 36 × 46 | 56 × 71 | 76 × 96 |
| Tasche | 40,6 × 50,6 | 60,6 × 75,6 | 80,6 × 100,6 |
| Grundkörper | 45 × 55 × 5 | 65 × 80 × 5 | 85 × 105 × 5 |
| Rahmenfenster | 37 × 47 | 57 × 72 | 77 × 97 |
| Rahmen außen | 47,2 × 57,2 | 67,2 × 82,2 | 87,2 × 107,2 |
| Einleger pro Bogen | 4 × 4 = 16 | 3 × 3 = 9 | 2 × 2 = 4 |

Das Raster der Einleger belegt höchstens 180 × 240 mm, dieselbe Größe druckt sich also auf A4 und Letter mit mindestens 15 mm Rand. Vorlagen mit Schnittlinien und Druckbereich stehen auf der Seite [Vorlagen](../templates/).

## Grundkörper

- Dicke 5, Ecken R2,5.
- **Tasche** vorn: Einleger + 0,3 pro Seite, 1,2 tief (Acrylfenster 1 mm und Papier), vier Entlastungslöcher Ø2 in den Ecken, damit rechteckiges Papier ganz hineingeht.
- Der Rahmen verdeckt 1,5 auf jeder Seite des Einlegers, deshalb müssen Code und Name in das Feld Einleger − 4 passen.
- Die Rückseite ist flach.

## Vorderseiten {#front}

- **Mit Tasche.** Der Einleger mit dem Code liegt in der Tasche, darauf auf Wunsch ein Acrylfenster. Der Rahmen hält beides.
- **Flach.** Ohne Tasche, für UV-Druck, einen Aufkleber oder eine Gravur direkt auf dem Grundkörper. Gedruckt wird mit der Vorderseite nach unten, damit sie glatt wird. Damit die Aufnahmen in dieser Lage auf Schichtgrenzen liegen, sitzen die Laschenfächer auf z = 1,15–2,55 und die Rahmennuten auf z = 0,95–2,15 (von hinten gemessen); Laschen und Rahmen passen genauso.

Der Rahmen passt auf beide Vorderseiten. Auf der flachen ist er Zierde und verdeckt 4 mm ab der Kante des Grundkörpers. Deshalb bleiben Code und Name im selben Bereich wie beim Einleger (Einleger − 4), außerhalb ist nur Hintergrund erlaubt.

Der Code muss dunkel auf hellem Grund sein, am besten schwarz auf weiß. Auf einem dunklen Grundkörper zuerst ein weißes Feld drucken. Einen gravierten Code vor der Serie mit dem Handy testen.

## Magnetaufnahmen

- Magnet 8 × 2 (eine Größe für alle Plaketten).
- Aufnahme Ø8,2, 2,1 tief, von hinten.
- Zwei oben: Mitte 9 von der oberen und 9 von der seitlichen Kante. Eine unten: mittig, 12 von der unteren Kante.
- Die zwei Magnete oben markieren die Oberseite, damit die Plakette auf Blech nicht kopfüber hängt.
- Eine gedruckte Aufnahme fällt meist 0,1–0,2 enger aus. Den Magneten mit einem Tropfen Kleber einpressen.
- Die Polarität (welche Seite Nord ist) legen wir in Version 1.0 fest, damit Plaketten auch aneinander haften.

### Variante: Magnet im Druck versteckt

Gleiche Position und Größe, aber der Magnet ist im Grundkörper eingeschlossen und hinten von höchstens 0,6 bedeckt. Er wird während einer Druckpause eingelegt. Auch diese Variante ist kompatibel. Die Nachteile stehen auf der Seite [Drucken](../printing/#magnes-ukryty-w-wydruku).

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
- Die Lasche braucht keine Stütze aus demselben Material: Unter der Zunge liegt ein PETG-Polster (siehe [Drucken](../printing/)).

Referenzlaschen: für eine Schraube ST2,9–3,0 (Loch Ø3,6, Senkung Ø6,4 mit 90°), für einen kleinen Nagel (Loch Ø2,4) und für ein Band 5–6 mm (Schlitz 7,4 × 2,4). Die Löcher sind größer als Schraube und Nagel, weil sie im Druck etwa 0,2–0,8 kleiner werden. Platte 12 × 10 mit runder Spitze.

## Rahmen und Rastnuten

- In den Seitenwänden des Grundkörpers sind 8 Nuten, zwei an jeder Kante, direkt hinter dem Eckradius: 10 lang, 0,6 tief, 1,0 hoch, bei z = 1 bis 2 (3 unter der Vorderseite).
- Rahmen: Platte 1,6 über dem Grundkörper, Fenster Einleger − 3, Beine 1,0 dick mit 0,1 Spiel zur Wand, Rasthaken 0,4 mit Einführschräge 0,35.
- Außer den Rastungen und dem Mindestfenster ist der Rahmen frei: Form, Verzierungen, Schrift.

## Klebeband

- Doppelseitiges Klebeband 19 × 0,5 (z. B. tesa Powerbond 55744) klebt an beliebiger Stelle auf der flachen Rückseite.

## Fenster und Gegenplatte

- Acrylfenster 1 mm in Einlegergröße, Ecken R1. Aus einem A4-Acrylbogen bekommt man L 6, M 12, S 35 Stück.
- Gegenplatte (optional) zur Befestigung durch Stoff, z. B. eine Tasche oder einen Karton: T-förmig, 3 dick: ein 12 breiter Balken durch die beiden oberen Magnete und ein 12 breites Bein zum unteren, Enden mit R6 gerundet. Drei Aufnahmen Ø8,2 × 2,1 im Raster der Plakette, offen zur Seite, die am Material anliegt. Beim Drucken zeigen die Aufnahmen nach oben und brauchen keine Brücken. Bis 0.3 war die Gegenplatte Y-förmig; das T hat dasselbe Magnetraster, ist steifer und einfacher zu modellieren.

## Versionen

Versionen 0.x können Maße nach Tests ändern. Version 1.0 friert alles auf der MUSS-Liste ein, und spätere Versionen fügen nur hinzu, damit alte Drucke zu neuen passen. 

### Änderungsverlauf

**0.4.** Ein Rechteck 5:4 neben dem Quadrat. Ein schmalerer Rahmen: Er überlappt den Einleger um 1,5 statt 3,5, die Wand des Grundkörpers ist 2,2 statt 3,7 dick und die Ecken haben R2,5 statt R4. Damit ist der Rahmenrand etwa 5 mm statt 8,6 breit, der Grundkörper 3 mm kleiner und das Codefeld größer (M: 56 statt 52). Keine Vertiefung für Klebeband mehr auf der Rückseite. Gegenplatte T-förmig statt Y-förmig.

Warum ohne Vertiefung: In 0.2 und 0.3 hatte die Rückseite ein flaches Klebebandfeld (0,3, dann 0,25 mm), das zeigte, wohin das Band gehört. Ohne Stütze sackte sein Boden durch, deshalb wurde es in 0.3 über einem PETG-Polster gedruckt. Das brauchte ein zweites Material, Werkzeugwechsel und einen Reinigungsturm, und die ersten Drucke scheiterten genau an der PLA-Schicht über dem PETG. Der Nutzen war gering, weil das 0,5-mm-Band ohnehin übersteht. Eine flache Rückseite druckt sich auf jedem Drucker aus einem Material.

**0.3.** Laschenfächer auf Schichtgrenzen (1,25–2,65), Quetschrippen statt Rastnase an der Lasche, Lasche bündig mit der Rückseite, Rahmennuten tiefer (z = 1–2), dünnere Rahmenbeine und Haken 0,4, flacheres Klebebandfeld (0,25) mit PETG-Polster.
