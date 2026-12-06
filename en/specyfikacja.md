---
lang: en
ref: specyfikacja
title: Specification
description: Dimensions of JayTag S, M and L, the magnet, ear and tape sockets, the frame grooves and the compatibility rules.
---

# Specification

All dimensions are in millimetres. Height _z_ is measured from the back of the body (z = 0 is the side against the box), and the front with the insert pocket is at z = 5. The "top" of the tag is the edge with two magnets.

## What must be there and what's optional

<span class="must">MUST</span> Every compatible body has: the insert pocket, 3 magnet sockets, 4 ear sockets, the tape area and 8 frame grooves, with the dimensions on this page.

<span class="may">MAY</span> The user chooses what to put in: magnets, ears, tape, an acrylic window, the frame, a backing plate.

<span class="free">FREE</span> A maker may add things of their own, but may not remove or change any socket on the MUST list.

## Sizes

| | S | M | L |
|---|---|---|---|
| Insert (paper) | 40 × 40 | 60 × 60 | 80 × 80 |
| Code and name area (insert − 8) | 32 × 32 | 52 × 52 | 72 × 72 |
| Pocket (insert + 2 × 0.3) | 40.6 × 40.6 | 60.6 × 60.6 | 80.6 × 80.6 |
| Body (pocket + 2 × 3.7) | 48 × 48 × 5 | 68 × 68 × 5 | 88 × 88 × 5 |
| Frame window (insert − 7) | 33 × 33 | 53 × 53 | 73 × 73 |
| Frame outside (body + 2 × 1.1) | 50.2 × 50.2 | 70.2 × 70.2 | 90.2 × 90.2 |
| Tape area | 20 × 28 | 20 × 48 | 20 × 68 |
| Inserts per sheet | 4 × 6 = 24 | 3 × 4 = 12 | 2 × 3 = 6 |

The grid of inserts takes at most 180 × 240 mm, so the same size prints on A4 and Letter with a margin of at least 15 mm.

## Body

- Thickness 5, corners R4.
- **Pocket** at the front: insert + 0.3 per side, 1.2 deep (a 1 mm acrylic window and the paper), with four Ø2 relief holes in the corners so rectangular paper goes all the way in.
- The frame covers 3.5 on each side of the insert, so the code and name must fit in the insert − 8 area.

## Magnet sockets

- 8 × 2 magnet (one size for every tag).
- Socket Ø8.2, 2.1 deep, from the back.
- Two at the top: centre 9 from the top edge and 9 from the side edge. One at the bottom: centred, 12 from the bottom edge.
- The two magnets at the top mark the top of the tag, so it can't end up upside down on a metal surface.
- A printed socket usually comes out 0.1–0.2 narrower. Press the magnet in with a drop of glue.
- Polarity (which side is north) will be fixed in version 1.0, so that tags also stick to each other.

### Variant: magnet hidden in the print

Same position and size, but the magnet is enclosed in the body and covered at the back by at most 0.6. You put it in during a pause in the print. This variant is compatible too. The drawbacks are on the [Printing](../druk/#magnes-ukryty-w-wydruku) page.

## Ear sockets

Four tunnels, one in the middle of each edge:

| Dimension | Value |
|---|---|
| Opening (width × height) | 8.0 × 1.4 |
| Vertical position | z = 1.25 to 2.65 |
| Depth from the edge | 6.8 |
| Widening from 3.9 in | to 9.6 wide |

The heights 1.25 and 2.65 sit on layer boundaries with 0.2 layers and a 0.25 first layer, so the printer doesn't round the tunnel down. This matters: a socket one layer lower won't take an ear.

## Ears

The shape of the ear and its hole are free. A compatible ear has a tongue that goes into the socket:

- Tongue 1.2 thick (z = 1.25 to 2.45 with the ear back-down on the bed), 7.4 wide (8.2 across the ribs) and 6.5 long, with a 0.5 chamfer at the tip.
- On each side of the tongue, two 0.4 crush ribs centred 1.0 and 2.8 from the root of the tongue, each 1.2 long (0.4 chamfer, 0.4 flat, 0.4 chamfer). The ribs crush as you press the ear in and hold it without a latch.
- The back of the ear is flush with the back of the body (a 3 thick plate, z = 0 to 3), so the tag sits flat.
- The ear doesn't need support from the same material: there's a PETG pad under the tongue (see [Printing](../druk/)).

Reference ears: for an ST2.9–3.0 screw (Ø3.6 hole, Ø6.4 countersink at 90°), for a small nail (Ø2.4 hole) and for a 5–6 mm ribbon (7.4 × 2.4 slot). The holes are larger than the screw and the nail because they print about 0.2–0.8 smaller. Plate 12 × 10 with a rounded end.

## Frame and snap grooves

- The side walls of the body have 8 grooves, two on each edge, just past the corner radius: 10 long, 0.6 deep, 1.0 high, at z = 1 to 2 (3 below the front face).
- Frame: plate 1.6 above the body, window insert − 7, legs 1.0 thick with 0.1 clearance to the wall, 0.4 hook with a 0.35 lead-in chamfer.
- Outside the snaps and the minimum window the frame is free: shape, decorations, text.

## Tape area

- At the back, a vertical strip 20 wide and 0.25 deep, starting 2 below the top edge, length body − 20. It clears the magnets.
- For 19 × 0.5 double-sided tape (e.g. tesa Powerbond 55744). The tape stands proud of the back, so it presses against the whole surface.

## Window and backing plate

- A 1 mm acrylic window the size of the insert, R1 corners. An A4 acrylic sheet gives L 6, M 12, S 35.
- Backing plate (optional) for mounting through fabric, e.g. a bag or a cardboard box: a Y-shaped plate, 3 thick, 12 arms, with three magnets matching the tag's sockets.

## Versions

Versions 0.x may change dimensions after testing. Version 1.0 will freeze everything on the MUST list, and later versions will only add things, so old prints fit new ones. Changes from 0.2: ear sockets on layer boundaries (1.25–2.65), crush ribs instead of a latch on the ear, ear flush with the back, frame grooves lower (z = 1–2), thinner frame legs and a 0.4 hook, a shallower tape area (0.25) with a PETG pad.
