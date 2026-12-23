// 3D printed case for the antenna switch and Wireless Remote.
// https://github.com/W5TSU/Remote-Antenna-Switch   License: CC BY-SA 4.0
//
// Open in OpenSCAD, choose the two settings below, press F6, then export.
// All sizes are in millimeters. Hole positions come from the KiCad boards.

antennas = 3;        // [3, 6]
part = "assembly";   // [base, cover, plate_dxf, assembly]

/* [Fit] */
insert_d = 4.0;      // hole for M3 heat-set inserts (check your inserts)
insert_depth = 7;
screw_d = 3.4;       // clearance for M3
jack_d = 16.4;       // hole for the SO-239 body
led_d = 5.3;         // hole for each antenna light
wifi_d = 6.5;        // hole for the RP-SMA bulkhead

/* [Size] */
spacer = 12;         // gap between the base and the boards. Metal spacers must match.
inside_h = 54;       // height inside the cover
wall = 3;
roof = 3;
base_t = 5;
rim_t = 6.5;         // straight part of the cover's rim. Must be deep enough for the inserts.
flange = 9;          // how far the rim sticks out past the wall
gasket_w = 3.4;      // groove for 3 mm round rubber cord
gasket_d = 2.2;

$fn = 48;
eps = 0.01;

// ---- Board positions. x is to the right, y is up, seen from inside the case. ----
two = antennas == 6;
boards = two ? [3, 0] : [0];                    // quarter turns of each switch board around TRX
remote = two ? [-57, -8] : [-30, -8];           // top left corner of the Wireless Remote
x1 = two ? -91 : -35;  x2 = 91;                 // inside walls
y1 = -99;  y2 = 88;
wifi = two ? [72, -50] : [79, -73];
drain = [x1 + 9, y1 + 9];

function turn(p, k) = k == 0 ? p : turn([p[1], -p[0]], k - 1);   // KiCad y points down
function sw(p, k) = let (q = turn([p[0], -p[1]], k)) [q[0], q[1]];
function rem(p) = [remote[0] + p[0], remote[1] - p[1]];

ANT = [[56.02, -15.01], [41.01, -41.01], [15.01, -56.02]];       // jack centers
ANT_SCREW = [[49.57, -3.84], [41.01, -28.11], [3.84, -49.57]];   // the jack screw that also holds the board
LED = [[79.21, -21.22], [57.98, -57.98], [21.22, -79.21]];
SW_POST = [[9.12, -9.12], [33.81, -72.5], [69.28, -40]];
COAX = [15, 14];
REM_POST = [[47.88, 4.88], [66.12, 4.88], [47.88, 23.12], [66.12, 23.12], [4.5, 75.4], [95.4, 75.4]];

posts = concat([for (k = boards) for (p = SW_POST) sw(p, k)], [for (p = REM_POST) rem(p)]);

// Rim screws, centered on the rim outside the gasket
o = 8.2;
rim_r = 4 + wall + flange;            // same center as the inside corners, so the rim slopes evenly
corner = 4 - (4 + o) / sqrt(2);

nx = two ? 4 : 3;  ny = 4;
bolts = concat(
    [for (x = [x1 + corner, x2 - corner]) for (y = [y1 + corner, y2 - corner]) [x, y]],
    [for (i = [1:nx - 1]) for (y = [y1 - o, y2 + o]) [x1 - o + i * (x2 - x1 + 2 * o) / nx, y]],
    [for (i = [1:ny - 1]) for (x = [x1 - o, x2 + o]) [x, y1 - o + i * (y2 - y1 + 2 * o) / ny]]);

// ---- Shapes ----
module rounded(grow, r) translate([x1 - grow + r, y1 - grow + r]) offset(r) square([x2 - x1 + 2 * (grow - r), y2 - y1 + 2 * (grow - r)]);
module ring(a, b, ra, rb) difference() { rounded(b, rb); rounded(a, ra); }

module jack_holes(c, s) {
    translate(c) circle(d = jack_d);
    for (a = [0:3]) translate(c) rotate(a * 90) translate(s - c) circle(d = screw_d);
}
module holes() {
    for (k = boards) for (i = [0:2]) {
        jack_holes(sw(ANT[i], k), sw(ANT_SCREW[i], k));
        translate(sw(LED[i], k)) circle(d = led_d);
    }
    jack_holes(rem(COAX), rem(COAX + [9.12, 9.12]));
    translate(wifi) circle(d = wifi_d);
    translate(drain) circle(d = 3);
    for (b = bolts) translate(b) circle(d = screw_d);
}

// Labels are cut into the outside, so they are mirrored here
module label(p, t, size = 7) translate([p[0], p[1], -base_t - eps]) linear_extrude(0.6) mirror([1, 0]) text(t, size, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
module labels() {
    for (n = [0:len(boards) - 1]) for (i = [0:2]) { p = sw(ANT[i], boards[n]); label(p * 0.58, str(i + 1 + 3 * n), 9); }
    label(rem(COAX) + [0, -21], "COAX");
    label(rem(COAX) + [0, -31], "12V + RF", 5);
    label(wifi + [0, -12], "WIFI", 5);
}

module base() difference() {
    union() {
        translate([0, 0, -base_t]) linear_extrude(base_t) rounded(wall + flange, rim_r);
        linear_extrude(3) ring(-2.6, -0.6, 2, 3.4);          // lip that lines up the cover
        for (p = posts) translate([p[0], p[1], 0]) { cylinder(d = 8.5, h = spacer); cylinder(d1 = 13, d2 = 8.5, h = 3); }
    }
    translate([0, 0, -base_t - 1]) linear_extrude(base_t + 5) holes();
    for (p = posts) translate([p[0], p[1], spacer - insert_depth]) cylinder(d = insert_d, h = insert_depth + 1);
    translate([wifi[0], wifi[1], -base_t + 2.5]) cylinder(d = 16, h = 50);
    labels();
}

// Ridge on one side with a groove for the mast and slots for two hose clamps
mast_w = 46;  mast_y = (y1 + y2) / 2;
module mast_mount() translate([x1 - wall, mast_y, 0]) difference() {
    translate([-18, -mast_w / 2, 0]) cube([18 + eps, mast_w, inside_h + roof]);
    translate([-18, 0, -1]) linear_extrude(inside_h + roof + 2) polygon([[-1, -17], [8, 0], [-1, 17]]);
    for (z = [14, 36]) translate([-7, -mast_w / 2 - 1, z]) cube([4, mast_w + 2, 15]);
}

module cover() difference() {
    union() {
        linear_extrude(inside_h + roof) rounded(wall, 4 + wall);
        linear_extrude(rim_t) rounded(wall + flange, rim_r);
        hull() {                                            // 45 degree support under the rim
            translate([0, 0, rim_t - eps]) linear_extrude(eps) rounded(wall + flange, rim_r);
            translate([0, 0, rim_t + flange]) linear_extrude(eps) rounded(wall, 4 + wall);
        }
        mast_mount();
    }
    translate([0, 0, -1]) linear_extrude(inside_h + 1) rounded(0, 4);
    translate([0, 0, -1]) linear_extrude(1 + gasket_d) ring(1.1, 1.1 + gasket_w, 5, 5 + gasket_w);
    for (b = bolts) translate([b[0], b[1], -1]) cylinder(d = insert_d, h = insert_depth);
}

if (part == "base") translate([0, 0, base_t]) base();
if (part == "cover") translate([0, 0, inside_h + roof]) rotate([180, 0, 0]) cover();   // prints on its roof
if (part == "plate_dxf") difference() {                                                // for a metal base
    rounded(wall + flange, rim_r);
    holes();
    for (p = posts) translate(p) circle(d = screw_d);
}
if (part == "assembly") { color("silver") base(); color("lightblue", 0.35) cover(); }
