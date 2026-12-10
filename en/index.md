---
lang: en
ref: index
title: JayTag, an open standard for QR tags on boxes and shelves
description: A 3D-printed tag with a swappable QR insert, a snap-on frame and sockets for magnets and ears. Every part of a given size fits every other.
---

# JayTag

An open standard for tags on boxes, drawers and shelves. A tag has a swappable insert with a QR code, a snap-on frame and sockets for every way of mounting it: magnets, ears for a screw, a small nail or a ribbon, and double-sided tape. Every part of a given size fits every other, no matter who designed or printed it.
{: .lead}

<figure>
  <picture>
    <source media="(max-width: 640px)" srcset="{{ '/assets/jaytag-exploded-numbers.svg' | relative_url }}" width="980" height="1801">
    <img src="{{ '/assets/jaytag-exploded-en.svg' | relative_url }}" alt="A JayTag tag taken apart, from the top: Frame, Window, Insert with a QR code, Ribbon ear, Body, Nail ear, Screw ear, Double-sided tape, Magnets 8 × 2 mm, Backing plate magnets, Backing plate" width="1680" height="1821">
  </picture>
  <figcaption>JayTag M taken apart. Magnets, ears, tape and the backing plate are optional.</figcaption>
</figure>

<ol class="parts">
  <li>Frame</li>
  <li>Window</li>
  <li>Insert with a QR code</li>
  <li>Ribbon ear</li>
  <li>Body</li>
  <li>Nail ear</li>
  <li>Screw ear</li>
  <li>Double-sided tape</li>
  <li>Magnets 8 × 2 mm</li>
  <li>Backing plate magnets</li>
  <li>Backing plate</li>
</ol>

## Three sizes

| | Insert | Body | Code and name area | Inserts per A4 or Letter sheet |
|---|---|---|---|---|
| **S** | 40 × 40 | 45 × 45 × 5 | 36 × 36 | 24 |
| **M** | 60 × 60 | 65 × 65 × 5 | 56 × 56 | 12 |
| **L** | 80 × 80 | 85 × 85 × 5 | 76 × 76 | 6 |

The insert has a round-number size, so it comes out the same on A4 and Letter. Every size also comes as a 5:4 rectangle (e.g. M 60 × 75) with a strip for the code under the QR. Ears, magnets and tape are the same in every size and shape.

<figure>
  <img src="{{ '/assets/jaytag-m-en.svg' | relative_url }}" alt="JayTag M body from the front and the back: insert pocket, three magnet sockets, four ear sockets and the flat back" width="844" height="422">
  <figcaption>The M body from the front and the back. Dimensions in millimetres.</figcaption>
</figure>

## How it works

1. Print the body and the frame in your size. The recipe is on the [Printing](printing/) page.
2. Put in a slip of paper with a QR code and, if you like, a 1 mm acrylic window on top. The frame snaps on and holds everything together.
3. Choose how to mount it: 8 × 2 mm magnets, an ear for a screw, a small nail or a ribbon, or 19 mm double-sided tape. Every body has sockets for all of them, so you can change your mind later.
4. Scan the code with your phone.

The insert is plain paper, so JayTag works with any QR code, or just a written label. The code can lead to a list of contents in any app, to a photo or to a note; the standard doesn't require any particular app or account.

## The rule: every socket, always

Every compatible body has all the sockets, and you only put in what you use. An empty socket costs nothing, and the same tag can get a different mount later. That's why an ear from one design fits a body from another. The details are in the [specification](specification/), and the rules for designers on the [For makers](compatibility/) page.

## Files

- [Specification with dimensions](specification/)
- [Print templates](templates/) for designers (SVG for A4 and Letter)
- Print files (STL for S, M and L, square and rectangle, PLA and PETG parts separately) and the parametric model are in the [`files`](https://github.com/jaynest-app/tag/tree/main/files) folder of the repository.
- The same files are also on [Printables](https://www.printables.com/model/1949585-jaytag-open-qr-tag-for-boxes-drawers-and-wardrobes) and [MakerWorld](https://makerworld.com/en/models/3790371-jaytag-open-qr-tag-for-boxes-drawers-wardrobes).
- The technical drawing (PDF and DXF) and the scripts that draw it are in the [`tools`](https://github.com/jaynest-app/tag/tree/main/tools) folder.

## Licence

You may use and change the specification, drawings and models, and sell prints, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Just credit the source, e.g. "JayTag, jaynest-app.github.io/tag". The scripts are under the MIT licence.

{% include author.html %}
