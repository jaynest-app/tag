// JayTag, otwarty standard plakietek QR: model parametryczny v0.4 (wersja robocza), kwadrat i prostokąt 5:4
// https://jaynest-app.github.io/tag/ · CC BY 4.0 · autorka: Marta Taszmowicz
//
// Działa w OpenSCAD 2021 i w konfiguratorze MakerWorld (Parametric Model Maker).
// Wymiary są te same co w specyfikacji i w narzedzia/params.py; z = 0 to tył korpusu,
// a wysokości, od których zależy pasowanie, leżą na granicach warstw 0,25 + n × 0,2.

/* [Size] */
// Insert width: S 40 mm, M 60 mm, L 80 mm. "custom" is not JayTag-compatible.
size = "M"; // [S, M, L, custom]
// square: insert as tall as wide; rectangle: portrait, 5:4 (S 40 × 50, M 60 × 75, L 80 × 100), room for the code under the QR
shape = "square"; // [square, rectangle]
// Insert width in mm, used only with size = custom
custom_insert = 60; // [30:1:150]
// Insert height in mm, used only with size = custom and shape = rectangle
custom_insert_height = 75; // [30:1:200]

/* [Part] */
// What to export. plate_PLA and plate_PETG line up: load both as one multi-part object and give the PETG part (supports under the ear tongues) the second material.
part = "plate_PLA"; // [plate_PLA, plate_PETG, body, frame, ear, ear_support_PETG, backing_plate, assembly]
// Ear type for part = ear (the plates always hold all three)
ear_type = "screw"; // [screw, nail, ribbon]

/* [Front] */
// pocket: insert, acrylic window and frame (standard); flat_for_UV: flat front for printing straight on the body with a UV printer, no frame on the plate
front = "pocket"; // [pocket, flat_for_UV]

/* [Magnets] */
// open: pressed in from the back with a drop of glue; hidden: enclosed during a print pause (untested)
magnets = "open"; // [open, hidden]

/* [Hidden] */
$fn = 64;

// --- standard v0.4 ---
WKLADKA = size == "S" ? 40 : size == "L" ? 80 : size == "custom" ? custom_insert : 60;   // szerokość (x)
WKLADKA_Y = shape == "square" ? WKLADKA : size == "custom" ? custom_insert_height : WKLADKA * 5 / 4;  // wysokość (y)
LUZ = 0.3;              // luz wkładki w kieszeni, na stronę
SCIANKA = 2.2;          // v0.3: 3,7
GRUBOSC = 5;
R_KORPUS = 2.5;         // v0.3: 4
GLEB_KIESZENI = 1.2;
KIESZEN = WKLADKA + 2 * LUZ;
KORPUS = KIESZEN + 2 * SCIANKA;
KIESZEN_Y = WKLADKA_Y + 2 * LUZ;
KORPUS_Y = KIESZEN_Y + 2 * SCIANKA;

GNIAZDO_D = 8.2;        // magnes 8 × 2
GNIAZDO_H = 2.1;
MAGNES_GORA = 9;        // środek górnych magnesów od górnej i bocznej krawędzi
MAGNES_DOL = 12;        // dolny, na środku
UKRYTY_SKORA = 0.45;    // wariant ukryty: przykrycie od tyłu (dwie warstwy)
UKRYTY_GORA = 2.65;     // górna ścianka gniazda; pauza przed warstwą 2,85

TUNEL_S = 8;            // gniazdo ucha: wejście
TUNEL_H = 1.4;
TUNEL_Z = 1.25;         // z = 1,25–2,65 (wysokość języka ucha)
// Korpus pod UV drukuje się przodem do stołu, więc gniazda uszu i rowki ramki muszą trafiać w warstwy liczone od przodu
// (0,25 + n × 0,2 od z = 5 w dół): gniazdo 1,15–2,55, rowek 0,95–2,15. Język ucha (1,25–2,45) mieści się w gnieździe tak samo,
// zaczep ramki (1,05–1,95) ma w rowku 0,2 luzu u góry zamiast 0,05, bo ramka na korpusie UV jest tylko ozdobą.
UV = front == "flat_for_UV";
GNIAZDO_UCHA_Z = UV ? 1.15 : TUNEL_Z;
TUNEL_GLEB = 6.8;
OKNO_OD = 3.9;          // od tej głębokości gniazdo jest szersze
OKNO_SZER = 9.6;

ZATRZASK_DL = 10;       // rowki ramki w ściankach korpusu
ZATRZASK_GLEB = 0.6;
ZATRZASK_WYS = 1;
ZATRZASK_POD_GORA = 3;  // rowek na z = 1–2

NOGA = 1;               // ramka
NOGA_LUZ = 0.1;
RAMKA_GR = 1.6;
RAMKA_ZEW = KORPUS + 2 * (NOGA + NOGA_LUZ);
RAMKA_ZEW_Y = KORPUS_Y + 2 * (NOGA + NOGA_LUZ);
OKNO_RAMKI = WKLADKA - 3;   // ramka zachodzi 1,5 na wkładkę (v0.3: 3,5)
OKNO_RAMKI_Y = WKLADKA_Y - 3;
R_OKNA = 1.5;
ZACZEP = 0.4;
ZACZEP_SKOS = 0.35;

UCHO_SZER = 12;         // ucho: płytka 12 × 10 × 3, język z żeberkami
UCHO_GR = 3;
JEZYK_GR = 1.2;
JEZYK_DL = 6.5;
PODPORA_SZER = 8.4;     // podpora z PETG pod językiem, z = 0–1,25

// --- kształty pomocnicze ---
module zaokraglony_prostokat(bx, by, r, h) {
    linear_extrude(h) offset(r = r) square([bx - 2 * r, by - 2 * r], center = true);
}

// --- korpus: środek w (0, 0), góra plakietki w +y, tył na z = 0 ---
module gniazdo_ucha(h) {  // przy krawędzi +y, h = odległość krawędzi od środka
    translate([-TUNEL_S / 2, h - OKNO_OD, GNIAZDO_UCHA_Z]) cube([TUNEL_S, OKNO_OD + 1, TUNEL_H]);
    translate([-OKNO_SZER / 2, h - TUNEL_GLEB, GNIAZDO_UCHA_Z]) cube([OKNO_SZER, TUNEL_GLEB - OKNO_OD, TUNEL_H]);
}

module rowki_sciany(hx, hy) {  // dwa rowki w ściance +x (hx od środka), ścianka ma długość 2 × hy
    z0 = UV ? 0.95 : GRUBOSC - ZATRZASK_POD_GORA - ZATRZASK_WYS;
    for (y0 = [hy - R_KORPUS - ZATRZASK_DL, -(hy - R_KORPUS)])
        translate([hx - ZATRZASK_GLEB, y0, z0]) cube([ZATRZASK_GLEB + 1, ZATRZASK_DL, UV ? 1.2 : ZATRZASK_WYS]);
}

// obrót o a i połowy wymiarów korpusu w kierunku, w który wtedy patrzy oś +x
function strony() = [[0, KORPUS / 2, KORPUS_Y / 2], [90, KORPUS_Y / 2, KORPUS / 2],
                     [180, KORPUS / 2, KORPUS_Y / 2], [270, KORPUS_Y / 2, KORPUS / 2]];

function magnesy() = [
    [-(KORPUS / 2 - MAGNES_GORA), KORPUS_Y / 2 - MAGNES_GORA],
    [KORPUS / 2 - MAGNES_GORA, KORPUS_Y / 2 - MAGNES_GORA],
    [0, -(KORPUS_Y / 2 - MAGNES_DOL)]
];

module korpus() {
    difference() {
        zaokraglony_prostokat(KORPUS, KORPUS_Y, R_KORPUS, GRUBOSC);
        // kieszeń na wkładkę i okienko, z otworami odciążającymi w narożach (bez niej przód zostaje płaski pod nadruk UV)
        if (front == "pocket") {
            translate([0, 0, GRUBOSC - GLEB_KIESZENI]) linear_extrude(GLEB_KIESZENI + 1) square([KIESZEN, KIESZEN_Y], center = true);
            for (sx = [-1, 1], sy = [-1, 1])
                translate([sx * KIESZEN / 2, sy * KIESZEN_Y / 2, GRUBOSC - GLEB_KIESZENI]) cylinder(r = 1, h = GLEB_KIESZENI + 1);
        }
        // magnesy
        for (p = magnesy())
            if (magnets == "hidden")
                translate([p[0], p[1], UKRYTY_SKORA]) cylinder(d = GNIAZDO_D, h = UKRYTY_GORA - UKRYTY_SKORA);
            else
                translate([p[0], p[1], -1]) cylinder(d = GNIAZDO_D, h = GNIAZDO_H + 1);
        // gniazda uszu i rowki ramki na czterech krawędziach
        for (st = strony()) rotate([0, 0, st[0]]) { gniazdo_ucha(st[2]); rowki_sciany(st[1], st[2]); }
    }
}

// --- ramka, w położeniu na korpusie (płyta na z = 5–6,6) ---
module noga_z_zaczepem(yc, hx) {  // przy ściance +x, hx od środka
    h = RAMKA_GR / 2 + ZATRZASK_POD_GORA + ZATRZASK_WYS - 0.05;
    z0 = GRUBOSC + RAMKA_GR / 2 - h;           // 1,05
    x0 = hx + NOGA_LUZ;
    translate([x0, yc - ZATRZASK_DL / 2, z0]) cube([NOGA, ZATRZASK_DL, h]);
    zw = ZATRZASK_WYS - 0.1;
    translate([0, yc + ZATRZASK_DL / 2, 0]) rotate([90, 0, 0]) linear_extrude(ZATRZASK_DL)
        polygon([[x0, z0], [x0 - ZACZEP + ZACZEP_SKOS, z0], [x0 - ZACZEP, z0 + ZACZEP_SKOS],
                 [x0 - ZACZEP, z0 + zw], [x0, z0 + zw]]);
}

module ramka_na_korpusie() {
    rr = R_KORPUS + NOGA + NOGA_LUZ;
    difference() {
        union() {
            translate([0, 0, GRUBOSC]) zaokraglony_prostokat(RAMKA_ZEW, RAMKA_ZEW_Y, rr, RAMKA_GR);
            for (st = strony()) rotate([0, 0, st[0]]) for (s = [-1, 1])
                noga_z_zaczepem(s * (st[2] - R_KORPUS - ZATRZASK_DL / 2), st[1]);
        }
        translate([0, 0, GRUBOSC - 1]) zaokraglony_prostokat(OKNO_RAMKI, OKNO_RAMKI_Y, R_OKNA, RAMKA_GR + 2);
    }
}

module ramka() {  // do druku: płytą na stole
    translate([0, 0, GRUBOSC + RAMKA_GR]) rotate([180, 0, 0]) ramka_na_korpusie();
}

// --- ucho: nasada języka na y = 0, język w stronę -y, tył na z = 0 ---
module jezyk() {
    p = [[3.7, 1], [3.7, -0.4], [4.1, -0.8], [4.1, -1.2], [3.7, -1.6], [3.7, -2.2], [4.1, -2.6],
         [4.1, -3.0], [3.7, -3.4], [3.7, -6.0], [3.2, -JEZYK_DL]];
    translate([0, 0, TUNEL_Z]) linear_extrude(JEZYK_GR)
        polygon(concat(p, [for (i = [len(p) - 1:-1:0]) [-p[i][0], p[i][1]]]));
}

module ucho(typ) {
    c = [0, 4];  // środek otworu i łuku płytki
    difference() {
        union() {
            linear_extrude(UCHO_GR) {
                translate([-UCHO_SZER / 2, 0]) square([UCHO_SZER, c[1]]);
                translate(c) intersection() { circle(d = UCHO_SZER); translate([-UCHO_SZER / 2, 0]) square([UCHO_SZER, UCHO_SZER / 2]); }
            }
            jezyk();
        }
        if (typ == "screw") {
            translate([c[0], c[1], -1]) cylinder(d = 3.6, h = UCHO_GR + 2);
            translate([c[0], c[1], UCHO_GR - 1.4]) cylinder(d1 = 3.6, d2 = 6.4, h = 1.4);   // stożek 90°
            translate([c[0], c[1], UCHO_GR - 0.01]) cylinder(d = 6.4, h = 1);
        } else if (typ == "nail") {
            translate([c[0], c[1], -1]) cylinder(d = 2.4, h = UCHO_GR + 2);
        } else {
            translate([0, 0, -1]) linear_extrude(UCHO_GR + 2)
                hull() { translate([c[0] - 2.5, c[1]]) circle(r = 1.2); translate([c[0] + 2.5, c[1]]) circle(r = 1.2); }
        }
    }
}

// --- kontra T: od środka pojemnika, gniazdami magnesów do materiału (i do stołu przy druku) ---
KONTRA_GR = 3;
KONTRA_RAMIE = 12;

module kontra() {
    m = magnesy();
    difference() {
        linear_extrude(KONTRA_GR) union() {
            hull() { translate([m[0][0], m[0][1]]) circle(d = KONTRA_RAMIE); translate([m[1][0], m[1][1]]) circle(d = KONTRA_RAMIE); }
            hull() { translate([0, m[0][1]]) circle(d = KONTRA_RAMIE); translate([m[2][0], m[2][1]]) circle(d = KONTRA_RAMIE); }
        }
        for (p = m) translate([p[0], p[1], -1]) cylinder(d = GNIAZDO_D, h = GNIAZDO_H + 1);
    }
}

module podpora_ucha() {  // PETG pod językiem
    translate([-PODPORA_SZER / 2, -JEZYK_DL, 0]) cube([PODPORA_SZER, JEZYK_DL, TUNEL_Z]);
}

// --- układ na płycie: PLA i PETG w tych samych miejscach ---
X_RAMKI = KORPUS / 2 + 8 + RAMKA_ZEW / 2;
Y_USZU = -(KORPUS_Y / 2 + 8 + JEZYK_DL + 2);
USZY = [["screw", -16], ["nail", 0], ["ribbon", 16]];

// ułożenie do druku: korpus pod UV przodem do stołu (gładki przód, gniazda magnesów otwarte do góry),
// kontra gniazdami do góry (bez mostów nad gniazdami)
module korpus_do_druku() {
    if (UV) translate([0, 0, GRUBOSC]) rotate([180, 0, 0]) korpus();
    else korpus();
}

module kontra_do_druku() {
    translate([0, 0, KONTRA_GR]) rotate([180, 0, 0]) kontra();
}

module plyta_pla() {
    korpus_do_druku();
    if (front == "pocket") translate([X_RAMKI, 0, 0]) ramka();
    for (u = USZY) translate([u[1], Y_USZU, 0]) ucho(u[0]);
}

module plyta_petg() {
    for (u = USZY) translate([u[1], Y_USZU, 0]) podpora_ucha();
}

module zlozenie() {  // podgląd: plakietka z ramką i uchem w górnym gnieździe
    color("white") korpus();
    color("lightblue") ramka_na_korpusie();
    color("orange") translate([0, KORPUS_Y / 2, 0]) ucho(ear_type);
}

if (part == "plate_PLA") plyta_pla();
else if (part == "plate_PETG") plyta_petg();
else if (part == "body") korpus_do_druku();
else if (part == "frame") ramka();
else if (part == "ear") ucho(ear_type);
else if (part == "ear_support_PETG") podpora_ucha();
else if (part == "backing_plate") kontra_do_druku();
else zlozenie();
