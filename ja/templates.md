---
lang: ja
ref: templates
title: 印刷テンプレート
description: "デザイナー向けの原寸 SVG テンプレート：A4 とレター用紙の JayTag インサートシート、UV 印刷・ステッカー・彫刻用の平らな前面。安全範囲とフレームに隠れる帯を表示。"
---

# 印刷テンプレート

テンプレートは、QR コードと名前を収める位置と、背景だけにする位置を示します。すべて原寸（1:1）、単位はミリメートルです。

- **インサートシート**（A4 またはレター用紙）：印刷して線に沿って切り、ポケットに入れます。
- **平らな前面**：本体に直接 UV 印刷、ステッカー、彫刻をするための 1 枚分です。

## 2 つの範囲

- **安全範囲**（緑の線）：コードと名前。フレームの有無にかかわらず必ず見えます。
- **フレームに隠れることがある帯**（黄色）：背景や飾りだけ。フレームなしでは見え、フレームを付けると隠れるので、大事なものは置かないでください。

コードは明るい背景に暗い色で、できれば白地に黒にし、まわりに余白を空けます。

## ファイル

| サイズ | シート A4 | シート Letter | 平らな前面 |
|---|---|---|---|
| S, 正方形 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-flat-front.svg) |
| M, 正方形 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-flat-front.svg) |
| L, 正方形 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-flat-front.svg) |
| S, 5:4 長方形 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-S-rectangle-flat-front.svg) |
| M, 5:4 長方形 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-M-rectangle-flat-front.svg) |
| L, 5:4 長方形 | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-sheet-A4.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-sheet-Letter.svg) | [SVG](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-L-rectangle-flat-front.svg) |

まとめて PDF で：シート [A4](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-sheets-A4.pdf), [Letter](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-sheets-Letter.pdf)、[平らな前面](https://github.com/jaynest-app/tag/blob/main/files/templates/JayTag-flat-front.pdf)。すべて [`files/templates`](https://github.com/jaynest-app/tag/tree/main/files/templates) フォルダにあります。

## 使い方

1. グラフィックソフト（Inkscape、Illustrator、Affinity）で SVG を開きます。「ARTWORK」レイヤーにデザインします。シートでは 1 枚分をデザインして複製します。
2. 印刷する前に範囲のレイヤーを非表示にします。切り取り線は残します。
3. 用紙に合わせず、100% で印刷します。

## 寸法

| mm | S | M | L |
|---|---|---|---|
| 正方形：安全範囲 | 36 × 36 | 56 × 56 | 76 × 76 |
| 正方形：平らな前面の印刷範囲 | 41 × 41 | 61 × 61 | 81 × 81 |
| 正方形：1 枚あたりのインサート数 | 24 | 12 | 6 |
| 長方形：安全範囲 | 36 × 46 | 56 × 71 | 76 × 96 |
| 長方形：平らな前面の印刷範囲 | 41 × 51 | 61 × 76 | 81 × 101 |
| 長方形：1 枚あたりのインサート数 | 16 | 9 | 4 |

長方形では、上に QR 用の正方形、その下にコード用の帯を置く配置を提案しています。テンプレート内の説明はポーランド語と英語です。寸法は[仕様](../specification/)に基づき、テンプレートはスクリプト `tools/templates.py` で描いています。
