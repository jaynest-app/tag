---
lang: de
ref: index
title: JayTag, ein offener Standard für QR-Plaketten an Kisten und Schränken
description: Eine 3D-gedruckte Plakette mit austauschbarem QR-Einleger, aufrastendem Rahmen und Aufnahmen für Magnete und Laschen. Jedes Teil einer Größe passt zu jedem anderen.
---

# JayTag

Ein offener Standard für Plaketten an Kisten, Schubladen und Schränken. Die Plakette hat einen austauschbaren Einleger mit QR-Code, einen aufrastenden Rahmen und Aufnahmen für jede Art der Befestigung: Magnete, Laschen für eine Schraube, einen kleinen Nagel oder ein Band und doppelseitiges Klebeband. Jedes Teil einer Größe passt zu jedem anderen, egal wer es entworfen und gedruckt hat.
{: .lead}

<figure>
  <picture>
    <source media="(max-width: 640px)" srcset="{{ '/assets/jaytag-exploded-numbers.svg' | relative_url }}" width="980" height="1801">
    <img src="{{ '/assets/jaytag-exploded-de.svg' | relative_url }}" alt="Eine JayTag-Plakette in Einzelteilen, von oben: Rahmen, Fenster, Einleger mit QR-Code, Lasche für Band, Grundkörper, Lasche für Nagel, Lasche für Schraube, Doppelklebeband, Magnete 8 × 2 mm, Gegenplatten-Magnete, Gegenplatte" width="1680" height="1821">
  </picture>
  <figcaption>JayTag M in Einzelteilen. Magnete, Laschen, Klebeband und Gegenplatte sind wählbar.</figcaption>
</figure>

<ol class="parts">
  <li>Rahmen</li>
  <li>Fenster</li>
  <li>Einleger mit QR-Code</li>
  <li>Lasche für Band</li>
  <li>Grundkörper</li>
  <li>Lasche für Nagel</li>
  <li>Lasche für Schraube</li>
  <li>Doppelklebeband</li>
  <li>Magnete 8 × 2 mm</li>
  <li>Gegenplatten-Magnete</li>
  <li>Gegenplatte</li>
</ol>

## Drei Größen

| | Einleger | Grundkörper | Feld für Code und Name | Einleger pro A4- oder Letter-Bogen |
|---|---|---|---|---|
| **S** | 40 × 40 | 45 × 45 × 5 | 36 × 36 | 24 |
| **M** | 60 × 60 | 65 × 65 × 5 | 56 × 56 | 12 |
| **L** | 80 × 80 | 85 × 85 × 5 | 76 × 76 | 6 |

Der Einleger hat ein rundes Maß und kommt deshalb auf A4 und Letter gleich heraus. Jede Größe gibt es auch als Rechteck 5:4 (z. B. M 60 × 75) mit einem Streifen für den Code unter dem QR. Laschen, Magnete und Klebeband sind in allen Größen und Formen gleich.

<figure>
  <img src="{{ '/assets/jaytag-m-de.svg' | relative_url }}" alt="Grundkörper JayTag M von vorn und von hinten: Tasche für den Einleger, drei Magnetaufnahmen, vier Laschenfächer und die flache Rückseite" width="844" height="422">
  <figcaption>Der Grundkörper M von vorn und von hinten. Maße in Millimetern.</figcaption>
</figure>

## So funktioniert es

1. Druck den Grundkörper und den Rahmen in deiner Größe. Die Anleitung steht auf der Seite [Drucken](printing/).
2. Leg ein Papier mit QR-Code ein und darauf, wenn du willst, ein Acrylfenster von 1 mm. Der Rahmen rastet auf und hält alles zusammen.
3. Wähl die Befestigung: Magnete 8 × 2 mm, eine Lasche für Schraube, kleinen Nagel oder Band, oder doppelseitiges Klebeband 19 mm. Jeder Grundkörper hat Aufnahmen für alles, du kannst es also später ändern.
4. Scann den Code mit dem Handy.

Der Einleger ist normales Papier, deshalb funktioniert JayTag mit jedem QR-Code oder auch nur mit einer Beschriftung. Der Code kann zu einer Inhaltsliste in einer beliebigen App führen, zu einem Foto oder zu einer Notiz; der Standard setzt keine bestimmte App und kein Konto voraus.

## Die Regel: immer alle Aufnahmen

Jeder kompatible Grundkörper hat alle Aufnahmen, und du setzt nur ein, was du brauchst. Eine leere Aufnahme kostet nichts, und dieselbe Plakette kann später anders befestigt werden. Deshalb passt eine Lasche aus einem Modell an den Grundkörper aus einem anderen. Die Details stehen in der [Spezifikation](specification/), die Regeln für Designer auf der Seite [Für Maker](compatibility/).

## Dateien

- [Spezifikation mit Maßen](specification/)
- [Druckvorlagen](templates/) für Grafiker (SVG für A4 und Letter)
- Druckdateien (STL für S, M und L, Quadrat und Rechteck, PLA- und PETG-Teile getrennt) und das parametrische Modell liegen im Ordner [`files`](https://github.com/jaynest-app/tag/tree/main/files) im Repository.
- Dieselben Dateien gibt es auch auf [Printables](https://www.printables.com/model/1949585-jaytag-open-qr-tag-for-boxes-drawers-and-wardrobes) und [MakerWorld](https://makerworld.com/en/models/3790371-jaytag-open-qr-tag-for-boxes-drawers-wardrobes).
- Die technische Zeichnung (PDF und DXF) und die Skripte, die sie zeichnen, liegen im Ordner [`tools`](https://github.com/jaynest-app/tag/tree/main/tools).

## Lizenz

Spezifikation, Zeichnungen und Modelle darfst du unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de) nutzen, ändern und Drucke verkaufen. Nenn nur die Quelle, z. B. „JayTag, jaynest-app.github.io/tag“. Die Skripte stehen unter der MIT-Lizenz.

{% include author.html %}
