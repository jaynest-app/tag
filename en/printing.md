---
lang: en
ref: printing
title: Printing
description: How to print JayTag in PLA and PETG, slicer settings, the layer grid, magnets and the magnet hidden in the print.
---

# Printing

We tested this recipe on a Snapmaker U1 in Snapmaker Orca, with white PLA and PETG as the second material. Other printers work the same way, as long as you stick to the layer grid.

## Files

The files are in the repository, and also on [Printables](https://www.printables.com/model/1949585-jaytag-open-qr-tag-for-boxes-drawers-and-wardrobes) and [MakerWorld](https://makerworld.com/en/models/3790371-jaytag-open-qr-tag-for-boxes-drawers-wardrobes).

In the [`files`](https://github.com/jaynest-app/tag/tree/main/files) folder each size has its own folder, and the ears, shared by all sizes, are in `ears`:

| File | Material | What it is |
|---|---|---|
| `JayTag-M-1-body-PLA.stl` | PLA | body, back down on the bed |
| `JayTag-M-body-flat-PLA.stl` | PLA | body with a flat front for UV printing, a sticker or engraving, no pocket; lies front down, so the front comes out smooth |
| `JayTag-M-2-frame-PLA.stl` | PLA | frame, plate down on the bed |
| `ears/JayTag-3-ears-PLA.stl` | PLA | three ears: screw, nail, ribbon |
| `ears/JayTag-3-supports-PETG.stl` | PETG | supports under the ear tongues |
| `ears/JayTag-3-ear-…-PLA.stl` | PLA | a single ear: `screw`, `nail` or `ribbon` |
| `ears/JayTag-3-ear-support-PETG.stl` | PETG | support under the tongue, the same for every single ear |
| `JayTag-M-4-backing-plate-PLA.stl` | PLA | backing plate for mounting through material, magnet sockets facing up |

Load files with the same number together as one object made of several parts (in Orca: import both at once and confirm "one object"), then give the PETG parts the second material. That way the supports land exactly under the ear tongues. The ears are the same in every size and shape. Rectangle files have `rectangle` in the name, e.g. `JayTag-M-rectangle-1-body-PLA.stl`.

## Settings

- 0.20 layers, 0.25 first layer.
- No supports and no brim. PETG does the job of supports.
- PETG as the support material with zero gap: PLA doesn't stick to PETG, so the support peels off with a finger and the surface above it comes out smooth. You can ignore the slicer warning about two materials on one plate.
- Body back-down on the bed, frame plate-down, ears flat.
- Prime tower on (30 mm wide, 15 mm³ prime volume), Z-hop 0.4 mm on every toolhead.
- Ooze prevention (lowering the temperature of the waiting toolhead) by at most 15 °C. At −40 °C the PLA toolhead was too cold after the change, the first PLA layer over the PETG didn't hold and the nozzle dragged it across the plate.
- A textured PEI plate shows in measurements: the print comes out 0.15–0.2 thicker than the model.

## The layer grid

Every height that affects the fit must sit on a layer boundary: 0.25 + n × 0.2, so 1.25, 1.45, 1.65 … 2.45, 2.65. The slicer rounds heights to layers, so a tunnel designed at 1.2–2.4 came out one layer too low and the ear didn't go in. That's why the ear socket is at 1.25–2.65 and the ear tongue at 1.25–2.45.

If you print with a different layer height, check the ear sockets in the slicer preview before you start the print.

## What we measured on the first prints

- Holes come out smaller: Ø8.2 → 8.04, Ø3.4 → 3.18, Ø1.8 → about 1.0.
- Thin features next to the bed come out about 0.28 wider.
- Outer outlines come out about 0.15 smaller.
- Details in the bed plane smaller than about 0.4 disappear.

The dimensions in the specification already allow for this.

## After printing

Take the parts off and peel the PETG supports while the plate is still warm. Once PLA and PETG have cooled completely, they come off less easily.

## Assembly

1. Magnets: check the pole with a second magnet so all three face the same way. Press them in with a drop of glue.
2. Ears: press the tongue into the socket as far as it goes. The ribs hold the ear firmly enough that it doesn't fall out when you shake it; if the tag will hang by the ear, add a drop of glue.
3. Insert: put in the paper, with the acrylic window on top if you have one.
4. Frame: lay it on the body and press the corners until the hooks click into the grooves. Lift it off with a light pry.
5. Tape: stick a strip of 19 mm tape on the flat back.

## Magnet hidden in the print {#magnes-ukryty-w-wydruku}

You can enclose the magnet in the body: the printer stops halfway, you drop in three magnets and the print carries on. The back is smooth, the magnets can't fall out and no glue is needed. The cover at the back is at most 0.6, which with 0.2 layers and a 0.25 first layer means 0.45 (two layers). The socket then ends at 2.65, and you set the pause before the first layer that closes it (in the Orca preview: layer 2.85). This variant hasn't been tested yet.

Drawbacks:

- **Weaker hold.** The plastic between the magnet and the metal takes away some of the force, roughly a third by our estimate. The hidden variant must pass the same load test as the regular one.
- **Flipped magnet.** Once it's enclosed you can't fix it. Check the pole with a second magnet before you put it in.
- **Temperature.** Ordinary neodymium magnets (grade N) lose strength above about 80 °C. PLA with a 60 °C bed is fine, PETG only with a bed up to 70 °C or with grade H magnets, ABS and ASA no.
- **Nozzle.** The magnet must not stick out above the pause height, or the nozzle will hit it.
- **No replacing.** The magnets can't be replaced or recovered when the tag is thrown away.

## Without a second material

On a single-material printer the body and the frame print well, but the ear tongues need supports. A version of the files with supports in the same material is in the works.
