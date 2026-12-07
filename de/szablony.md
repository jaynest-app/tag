---
lang: de
ref: szablony
title: Druckvorlagen
description: "SVG-Vorlagen im Maßstab 1:1 für Grafiker: JayTag-Einlegerbögen für A4 und Letter und die flache Vorderseite für UV-Druck, Aufkleber oder Gravur, mit sicherem Bereich und dem Streifen unter dem Rahmen."
---

# Druckvorlagen

Die Vorlagen zeigen, wo QR-Code und Name hinpassen und wo nur Hintergrund sein darf. Alle sind im Maßstab 1:1, in Millimetern.

- **Einlegerbogen** für A4 oder Letter: drucken, an den Linien schneiden und in die Tasche legen.
- **Flache Vorderseite**: eine einzelne Plakette für UV-Druck, einen Aufkleber oder eine Gravur direkt auf dem Grundkörper.

## Zwei Zonen

- **Sicherer Bereich** (grüne Linie): Code und Name. Immer sichtbar, mit und ohne Rahmen.
- **Streifen, den der Rahmen verdecken kann** (gelb): nur Hintergrund oder Verzierung. Ohne Rahmen sichtbar, mit Rahmen nicht, deshalb darf dort nichts Wichtiges stehen.

Der Code sollte dunkel auf hellem Grund sein, am besten schwarz auf weiß, mit leerem Rand ringsum.

## Dateien

| Größe | Bogen A4 | Bogen Letter | Flache Vorderseite |
|---|---|---|---|
| S, Quadrat | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-S-arkusz-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-S-arkusz-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-S-plaski-przod.svg) |
| M, Quadrat | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-M-arkusz-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-M-arkusz-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-M-plaski-przod.svg) |
| L, Quadrat | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-L-arkusz-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-L-arkusz-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-L-plaski-przod.svg) |
| S, Rechteck 5:4 | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-S-prostokat-arkusz-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-S-prostokat-arkusz-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-S-prostokat-plaski-przod.svg) |
| M, Rechteck 5:4 | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-M-prostokat-arkusz-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-M-prostokat-arkusz-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-M-prostokat-plaski-przod.svg) |
| L, Rechteck 5:4 | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-L-prostokat-arkusz-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-L-prostokat-arkusz-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-L-prostokat-plaski-przod.svg) |

Alles auf einmal als PDF: Bögen [A4](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-arkusze-A4.pdf), [Letter](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-arkusze-Letter.pdf), [flache Vorderseite](https://github.com/jaynest-app/tag/blob/main/pliki/szablony/JayTag-plaski-przod.pdf). Alle Dateien liegen im Ordner [`pliki/szablony`](https://github.com/jaynest-app/tag/tree/main/pliki/szablony).

## So geht's

1. Öffne die SVG in einem Grafikprogramm (Inkscape, Illustrator, Affinity). Gestalte auf der Ebene „ARTWORK“; auf einem Bogen gestaltest du einen Einleger und vervielfältigst ihn.
2. Blende die Zonen-Ebenen vor dem Drucken aus. Die Schnittlinien bleiben.
3. Drucke in 100 %, ohne Anpassen an die Seite.

## Maße

| mm | S | M | L |
|---|---|---|---|
| Quadrat: sicherer Bereich | 36 × 36 | 56 × 56 | 76 × 76 |
| Quadrat: Druckfläche auf der flachen Vorderseite | 41 × 41 | 61 × 61 | 81 × 81 |
| Quadrat: Einleger pro Bogen | 24 | 12 | 6 |
| Rechteck: sicherer Bereich | 36 × 46 | 56 × 71 | 76 × 96 |
| Rechteck: Druckfläche auf der flachen Vorderseite | 41 × 51 | 61 × 76 | 81 × 101 |
| Rechteck: Einleger pro Bogen | 16 | 9 | 4 |

Beim Rechteck schlägt die Vorlage oben ein Quadrat für den QR-Code und darunter einen Streifen für den Code vor. Die Beschriftungen sind auf Polnisch und Englisch. Die Maße stammen aus der [Spezifikation](../specyfikacja/), und das Skript `narzedzia/szablony.py` zeichnet die Vorlagen.
