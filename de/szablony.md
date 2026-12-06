---
lang: de
ref: szablony
title: Druckvorlagen
description: "Vorlagen im Maßstab 1:1 für JayTag-Einleger und UV-Druck auf dem Grundkörper: Schnittlinien, Rahmenfenster und Druckbereich für S, M und L."
---

# Druckvorlagen

Die Vorlagen zeigen, wo QR-Code und Name hinpassen. Jede Seite ist eine Größe und Form im Maßstab 1:1, mit drei Varianten nebeneinander:

1. **Einleger mit Rahmen.** Die Schnittlinie hat die Größe des Einlegers. Der Rahmen verdeckt 1,5 mm auf jeder Seite, deshalb müssen QR und Code in den Druckbereich passen: Einleger − 4.
2. **Einleger ohne Rahmen.** Der ganze Einleger ist sichtbar. Der Druckbereich hat 1,5 mm Rand für ungenaues Schneiden.
3. **Grundkörper für UV-Druck.** Der Umriss des Grundkörpers mit flacher Vorderseite. Der Druckbereich beginnt 2 mm von der Kante, fern von den runden Ecken. Die Striche an den Kanten markieren ihre Mitten und helfen, den Grundkörper im Drucker auszurichten.

Beim Rechteck 5:4 schlägt die Vorlage oben ein Quadrat für den QR-Code und darunter einen Streifen für den Code vor.

| Druckbereich | S | M | L |
|---|---|---|---|
| Quadrat, Einleger mit Rahmen | 36 × 36 | 56 × 56 | 76 × 76 |
| Quadrat, Einleger ohne Rahmen | 37 × 37 | 57 × 57 | 77 × 77 |
| Quadrat, UV-Grundkörper | 41 × 41 | 61 × 61 | 81 × 81 |
| Rechteck, Einleger mit Rahmen | 36 × 46 | 56 × 71 | 76 × 96 |
| Rechteck, Einleger ohne Rahmen | 37 × 47 | 57 × 72 | 77 × 97 |
| Rechteck, UV-Grundkörper | 41 × 51 | 61 × 76 | 81 × 101 |

## Dateien

- [Alle Vorlagen in einem PDF](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-szablony-v0.4.pdf) (6 Seiten A4 quer). In 100 % drucken, ohne Anpassen an die Seite.
- SVG für Grafikprogramme, eine pro Größe und Form, im Ordner [`pliki/szablony`](https://github.com/jaynest-app/tag/tree/main/pliki/szablony).

Die Beschriftungen in den Vorlagen sind auf Polnisch und Englisch. Die Maße stammen aus der [Spezifikation](../specyfikacja/), und das Skript `narzedzia/szablony.py` zeichnet die Vorlagen.
