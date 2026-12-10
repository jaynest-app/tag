---
lang: ja
ref: index
title: JayTag：箱や棚に付ける QR プレートのオープン規格
description: QR コードのインサートを差し替えられる 3D プリントのプレート。フレームはスナップ式で、磁石とタブの取付穴があります。同じサイズの部品はすべて互換です。
---

# JayTag

箱、引き出し、棚に付けるプレートのオープン規格です。プレートには差し替えできる QR コードのインサート、スナップ式のフレーム、そしてあらゆる取り付け方のための穴があります。磁石、ネジ・小さな釘・リボン用のタブ、両面テープです。同じサイズの部品は、誰が設計して誰が印刷したものでも、すべて組み合わせられます。
{: .lead}

<figure>
  <picture>
    <source media="(max-width: 640px)" srcset="{{ '/assets/jaytag-exploded-numbers.svg' | relative_url }}" width="980" height="1801">
    <img src="{{ '/assets/jaytag-exploded-ja.svg' | relative_url }}" alt="部品に分解した JayTag、上から順に：フレーム、窓、QR コードのインサート、リボン用タブ、本体、釘用タブ、ネジ用タブ、両面テープ、磁石 8 × 2 mm、裏当ての磁石、裏当て" width="1680" height="1821">
  </picture>
  <figcaption>部品に分解した JayTag M。磁石、タブ、テープ、裏当ては必要なものを選べます。</figcaption>
</figure>

<ol class="parts">
  <li>フレーム</li>
  <li>窓</li>
  <li>QR コードのインサート</li>
  <li>リボン用タブ</li>
  <li>本体</li>
  <li>釘用タブ</li>
  <li>ネジ用タブ</li>
  <li>両面テープ</li>
  <li>磁石 8 × 2 mm</li>
  <li>裏当ての磁石</li>
  <li>裏当て</li>
</ol>

## 3 つのサイズ

| | インサート | 本体 | コードと名前の領域 | A4・レター用紙 1 枚あたりの枚数 |
|---|---|---|---|---|
| **S** | 40 × 40 | 45 × 45 × 5 | 36 × 36 | 24 |
| **M** | 60 × 60 | 65 × 65 × 5 | 56 × 56 | 12 |
| **L** | 80 × 80 | 85 × 85 × 5 | 76 × 76 | 6 |

インサートは切りのよい寸法なので、A4 でもレター用紙でも同じ大きさで印刷できます。各サイズには QR の下にコード用の帯がある 5:4 の長方形もあります（例：M 60 × 75）。タブ、磁石、テープはすべてのサイズと形で共通です。

<figure>
  <img src="{{ '/assets/jaytag-m-ja.svg' | relative_url }}" alt="JayTag M の本体の前面と背面：インサートのポケット、3 つの磁石穴、4 つのタブ穴、平らな背面" width="844" height="422">
  <figcaption>M サイズの本体の前面と背面。寸法はミリメートルです。</figcaption>
</figure>

## 使い方

1. 使うサイズの本体とフレームを印刷します。手順は[印刷](printing/)のページにあります。
2. QR コードを印刷した紙を入れ、必要なら 1 mm のアクリル窓を重ねます。フレームをはめると全体が固定されます。
3. 取り付け方を選びます。8 × 2 mm の磁石、ネジ・小さな釘・リボン用のタブ、または 19 mm の両面テープです。どの本体にもすべての穴があるので、あとから変更できます。
4. スマートフォンでコードを読み取ります。

インサートはただの紙なので、JayTag はどんな QR コードでも、文字だけのラベルでも使えます。コードの行き先は、好きなアプリの中身リストでも、写真やメモでもかまいません。特定のアプリやアカウントは必要ありません。

## 原則：穴はいつも全部

互換性のある本体にはすべての穴があり、使うものだけを入れます。空いた穴は何のコストもかからず、同じプレートをあとから別の方法で取り付けられます。だから、ある設計のタブが別の設計の本体にも合います。詳しくは[仕様](specification/)、設計者向けのルールは[制作者向け](compatibility/)のページにあります。

## ファイル

- [寸法付きの仕様](specification/)
- デザイナー向けの[印刷テンプレート](templates/)（A4 とレター用紙の SVG）
- 印刷用ファイル（S・M・L の正方形と長方形の STL、PLA と PETG の部品は別ファイル）とパラメトリックモデルは、リポジトリの [`files`](https://github.com/jaynest-app/tag/tree/main/files) フォルダにあります。
- 同じファイルは [Printables](https://www.printables.com/model/1949585-jaytag-open-qr-tag-for-boxes-drawers-and-wardrobes) と [MakerWorld](https://makerworld.com/en/models/3790371-jaytag-open-qr-tag-for-boxes-drawers-wardrobes) にもあります。
- 技術図面（PDF と DXF）と、それを描くスクリプトは [`tools`](https://github.com/jaynest-app/tag/tree/main/tools) フォルダにあります。

## ライセンス

仕様、図面、モデルは [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja) で、使用・改変・印刷物の販売ができます。出典の表示だけお願いします（例：「JayTag, jaynest-app.github.io/tag」）。スクリプトは MIT ライセンスです。

{% include author.html %}
