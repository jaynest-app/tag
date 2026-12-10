---
lang: de
ref: printing
title: Drucken
description: So druckst du JayTag aus PLA und PETG, Slicer-Einstellungen, das Schichtraster, Magnete und der im Druck versteckte Magnet.
---

# Drucken

Diese Anleitung haben wir auf einem Snapmaker U1 in Snapmaker Orca getestet, mit weißem PLA und PETG als zweitem Material. Auf anderen Druckern funktioniert es genauso, solange du dich an das Schichtraster hältst.

## Dateien

Die Dateien liegen im Repository und auch auf [Printables](https://www.printables.com/model/1949585-jaytag-open-qr-tag-for-boxes-drawers-and-wardrobes) und [MakerWorld](https://makerworld.com/en/models/3790371-jaytag-open-qr-tag-for-boxes-drawers-wardrobes).

Im Ordner [`files`](https://github.com/jaynest-app/tag/tree/main/files) hat jede Größe einen eigenen Ordner; die Laschen, für alle Größen gleich, liegen in `ears`:

| Datei | Material | Was es ist |
|---|---|---|
| `JayTag-M-1-body-PLA.stl` | PLA | Grundkörper, mit der Rückseite auf dem Bett |
| `JayTag-M-body-flat-PLA.stl` | PLA | Grundkörper mit flacher Vorderseite für UV-Druck, Aufkleber oder Gravur, ohne Tasche; liegt mit der Vorderseite auf dem Bett, die Vorderseite wird glatt |
| `JayTag-M-2-frame-PLA.stl` | PLA | Rahmen, Platte nach unten |
| `ears/JayTag-3-ears-PLA.stl` | PLA | drei Laschen: Schraube, Nagel, Band |
| `ears/JayTag-3-supports-PETG.stl` | PETG | Stützen unter den Laschenzungen |
| `ears/JayTag-3-ear-…-PLA.stl` | PLA | eine einzelne Lasche: Schraube (`screw`), Nagel (`nail`) oder Band (`ribbon`) |
| `ears/JayTag-3-ear-support-PETG.stl` | PETG | Stütze unter der Zunge, für jede einzelne Lasche gleich |
| `JayTag-M-4-backing-plate-PLA.stl` | PLA | Gegenplatte zur Befestigung durch Material, Magnetaufnahmen nach oben |

Lade Dateien mit derselben Nummer zusammen als ein Objekt aus mehreren Teilen (in Orca: beide gleichzeitig importieren und „ein Objekt“ bestätigen) und weise den PETG-Teilen das zweite Material zu. So landen die Stützen genau unter den Laschenzungen. Die Laschen sind in allen Größen und Formen gleich. Dateien für das Rechteck haben `rectangle` im Namen, z. B. `JayTag-M-rectangle-1-body-PLA.stl`.

## Einstellungen

- Schicht 0,20, erste Schicht 0,25.
- Ohne Stützen und ohne Brim. Das PETG übernimmt die Rolle der Stützen.
- PETG als Stützmaterial mit Abstand 0: PLA haftet nicht an PETG, die Stütze lässt sich mit dem Finger ablösen und die Fläche darüber wird glatt. Die Slicer-Warnung wegen zwei Materialien auf einer Platte kannst du ignorieren.
- Grundkörper mit der Rückseite aufs Bett, Rahmen mit der Platte aufs Bett, Laschen flach.
- Prime Tower an (30 mm breit, 15 mm³ Spülvolumen), Z-Hop 0,4 mm an jedem Druckkopf.
- Ooze Prevention (Absenken der Temperatur des wartenden Druckkopfs) höchstens um 15 °C. Bei −40 °C war der PLA-Druckkopf nach dem Wechsel zu kalt, die erste PLA-Schicht über dem PETG hielt nicht und die Düse zog sie über die Platte.
- Eine texturierte PEI-Platte sieht man beim Messen: Der Druck wird 0,15–0,2 dicker als das Modell.

## Das Schichtraster

Jede Höhe, von der die Passung abhängt, muss auf einer Schichtgrenze liegen: 0,25 + n × 0,2, also 1,25, 1,45, 1,65 … 2,45, 2,65. Der Slicer rundet Höhen auf Schichten, deshalb kam ein Tunnel, der auf 1,2–2,4 entworfen war, eine Schicht zu niedrig heraus, und die Lasche passte nicht hinein. Darum liegt das Laschenfach bei 1,25–2,65 und die Zunge bei 1,25–2,45.

Wenn du mit einer anderen Schichthöhe druckst, prüf die Laschenfächer in der Slicer-Vorschau, bevor du den Druck startest.

## Was wir an den ersten Drucken gemessen haben

- Löcher werden kleiner: Ø8,2 → 8,04, Ø3,4 → 3,18, Ø1,8 → etwa 1,0.
- Dünne Teile am Bett werden etwa 0,28 breiter.
- Außenkonturen werden etwa 0,15 kleiner.
- Details in der Bettebene unter etwa 0,4 verschwinden.

Die Maße in der Spezifikation berücksichtigen das bereits.

## Nach dem Druck

Nimm die Teile ab und löse die PETG-Stützen, solange die Platte noch warm ist. Wenn PLA und PETG ganz abgekühlt sind, lösen sie sich schlechter.

## Zusammenbau

1. Magnete: Prüf den Pol mit einem zweiten Magneten, damit alle drei gleich ausgerichtet sind. Mit einem Tropfen Kleber einpressen.
2. Laschen: Die Zunge bis zum Anschlag ins Fach drücken. Die Rippen halten die Lasche so fest, dass sie beim Schütteln nicht herausfällt; wenn die Plakette an der Lasche hängen soll, gib einen Tropfen Kleber dazu.
3. Einleger: Papier einlegen, darauf das Acrylfenster, falls vorhanden.
4. Rahmen: Auf den Grundkörper legen und die Ecken andrücken, bis die Haken in die Nuten einrasten. Abnehmen mit leichtem Hebeln.
5. Klebeband: Einen Streifen 19-mm-Band auf die flache Rückseite kleben.

## Magnet im Druck versteckt {#magnes-ukryty-w-wydruku}

Der Magnet lässt sich im Grundkörper einschließen: Der Drucker hält in der Mitte an, du legst drei Magnete ein und der Druck geht weiter. Die Rückseite ist glatt, die Magnete fallen nicht heraus und Kleber ist unnötig. Die Abdeckung hinten ist höchstens 0,6, bei Schichten von 0,2 und erster Schicht 0,25 also 0,45 (zwei Schichten). Die Aufnahme endet dann bei 2,65, und die Pause setzt du vor die erste Schicht, die sie schließt (in der Orca-Vorschau: Schicht 2,85). Diese Variante ist noch nicht getestet.

Nachteile:

- **Schwächerer Halt.** Der Kunststoff zwischen Magnet und Blech kostet Kraft, nach unserer Schätzung etwa ein Drittel. Die versteckte Variante muss denselben Belastungstest bestehen wie die normale.
- **Verdrehter Magnet.** Eingeschlossen lässt er sich nicht korrigieren. Prüf den Pol vor dem Einlegen mit einem zweiten Magneten.
- **Temperatur.** Normale Neodym-Magnete (Klasse N) verlieren über etwa 80 °C an Kraft. PLA mit 60 °C Bett ist in Ordnung, PETG nur mit Bett bis 70 °C oder mit Magneten der Klasse H, ABS und ASA nicht.
- **Düse.** Der Magnet darf nicht über die Pausenhöhe hinausragen, sonst stößt die Düse daran.
- **Kein Austausch.** Die Magnete lassen sich nicht austauschen oder zurückgewinnen, wenn die Plakette entsorgt wird.

## Ohne zweites Material

Auf einem Drucker mit einem Material drucken sich Grundkörper und Rahmen gut, aber die Laschenzungen brauchen Stützen. Eine Version der Dateien mit Stützen aus demselben Material ist in Arbeit.
