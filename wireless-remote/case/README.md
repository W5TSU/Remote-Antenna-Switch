# 3D Printed Case

A case for the Wireless Remote with one switch board (3 antennas) or two (6 antennas). It has two printed parts: a base that holds everything, and a weather cover with a mast mount.

![The 3 antenna case with its cover lifted off](images/3-antenna-open.png)

> **This has not been printed yet.** The fit was checked against the board drawings on a computer. Before you print a full case, print just the first 6 mm of the base and try your jacks and boards on it.

## Files

| | 3 antennas | 6 antennas |
|---|---|---|
| Base | `3-antenna-base.stl` | `6-antenna-base.stl` |
| Cover | `3-antenna-cover.stl` | `6-antenna-cover.stl` |
| Metal base drawing, optional | `3-antenna-metal-base.dxf` | `6-antenna-metal-base.dxf` |
| Outside size | 159 x 211 x 62 mm | **215 x 211 x 62 mm** |

`case.scad` is the adjustable design, for [OpenSCAD](https://openscad.org).

## Print it

![How the two parts sit on the printer](images/print-layout.png)

- **Material:** PETG or ASA. **Do not use PLA.** It softens in the sun and near the warm regulator.
- **Color:** light, to stay cooler.
- **Supports:** none. Print the files the way they load: the base with its posts up, the cover on its roof.
- **Settings:** 0.2 mm layers, 4 walls, 5 top and bottom layers, 30% infill. Four walls help keep water out.
- **Filament:** have about 550 g for the 3 antenna case, or 700 g for the 6 antenna case.
- **The 6 antenna cover nearly fills a 220 mm bed.** Turn off the skirt or brim if it does not fit.

## Hardware

| Part | 3 antennas | 6 antennas |
|---|---:|---:|
| M3 heat-set inserts, up to 6 mm long, for a 4.0 mm hole | 23 | 28 |
| M3 x 10 mm screws (rim) | 14 | 16 |
| M3 x 8 mm screws (board posts) | 9 | 12 |
| M3 x 12 mm screws (jacks) | 9 | 18 |
| M3 x 25 mm screws (jacks and boards) | 7 | 10 |
| M3 nuts | 16 | 28 |
| **Metal** spacers, 12 mm long, for M3, no thread | 7 | 10 |
| SO-239 jacks | 4 | 7 |
| 3 mm round silicone or rubber cord | 0.7 m | 0.8 m |
| Stainless hose clamps to fit your mast | 2 | 2 |
| U.FL to RP-SMA bulkhead cable and WiFi antenna | 1 | 1 |

Use stainless screws outdoors.

## Put it together

1. **Press in the heat-set inserts** with a soldering iron: one in each post on the base, and one in each hole in the cover's rim.
2. **Fit the jacks** to the outside of the base. The labels show which is which. If two flanges touch, file their corners slightly.
   - Each **antenna** jack: three 12 mm screws with nuts, and one **25 mm** screw in the hole that lines up with the board.
   - The **COAX** jack: 25 mm screws in all four holes.
3. **Solder a heavy wire** to each jack's center pin.
4. **Slide a metal spacer** onto every 25 mm screw. These connect the jacks to the boards' ground, so they must be **metal**, not plastic.
5. **For 6 antennas,** join the two switch boards first, as shown in the [switch manual](../../MANUAL.md#more-than-three-antennas).
6. **Lower the boards on.** Put nuts on the 25 mm screws, and 8 mm screws in the printed posts.
7. **Solder the jack wires** to the boards. Then push the LEDs into their holes and solder them.
8. **Wire the two boards together** as shown in the [remote's manual](../MANUAL.md#connect-the-remote-to-the-switch-board). Put the coax shield's ring terminals under the post screws beside **RF OUT** and **TRX**.
9. **Fit the WiFi antenna** through its hole.
10. **Test everything** before you close it.
11. **Press the rubber cord** into the groove in the cover.
12. **Close it** with the 10 mm screws. Tighten them evenly until the cord is just squeezed.

![The 6 antenna base with the boards fitted](images/6-antenna-open.png)

## Put it on the mast

![The 3 antenna case on a mast, seen from below](images/3-antenna-on-mast.png)

![The 6 antenna case from below, with the COAX jack centered](images/6-antenna-on-mast.png)

Pass two hose clamps through the slots in the ridge and around the mast. **The jacks must point down.**

- Tape or tie the coax cables to the mast so the case does not carry their weight.
- Put clear sealant around the lights and jack flanges. Leave the small drain hole open.
- Wrap the outside coax connectors with self-sealing tape.

## Plastic does not shield

A printed case does not contain your radio's signal the way a metal box does. Stray RF could upset the WiFi board or cause interference. You can:

- **Use a metal base (best).** Have the DXF cut from 2 to 3 mm aluminum. It fits the same printed cover. It has no posts, so use a 12 mm metal spacer, a screw and a nut at every board hole.
- **Line the printed base** with aluminum or copper foil tape. The metal spacers must press on it. Keep it at least 5 mm from every jack's center pin.

Either way, start at 10 W and watch for the WiFi dropping out while you transmit. Work up in steps, and stay under 100 W.

**Ground it:** connect a wire from one of the jack screws to your station ground.

## Use a ready-made metal box instead

Two outdoor boxes fit these boards. Both are cast aluminum with a gasket and rated NEMA 4X. Prices are from December 2026.

| | 3 antennas | 6 antennas |
|---|---|---|
| Box | **Bud AN-1323-A** | **Hammond 1590Z231** |
| Outside size | 10.24 x 6.30 x 3.56 in | 9.06 x 7.87 x 4.39 in |
| About | $45 | $159 |
| Where | [DigiKey](https://www.digikey.com/en/products/detail/bud-industries/AN-1323-A/5804551), [TestEquity](https://www.testequity.com/product/10012354-AN-1323-A), [Newark](https://www.newark.com/bud-industries/an-1323-a/enclosure-wall-aluminium-natural/dp/72Y0573) | [DigiKey](https://www.digikey.com/en/products/detail/hammond-manufacturing/1590Z231/409876), [Mouser](https://www.mouser.com/ProductDetail/Hammond-Manufacturing/1590Z231?qs=efUn273yAhcRNNMR7t1Tkw%3D%3D) |
| Template to print | [`bud-an-1323-a-template.pdf`](bud-an-1323-a-template.pdf) | [`hammond-1590z231-template.pdf`](hammond-1590z231-template.pdf) |
| For a machine shop | `bud-an-1323-a-template.dxf` | `hammond-1590z231-template.dxf` |

Some store pages show a wrong, smaller size for the Bud box. Check the size before you order.

**3 antennas, Bud AN-1323-A**

![Drilling template for the lid of the Bud AN-1323-A](images/bud-template.png)

**6 antennas, Hammond 1590Z231**

![Drilling template for the lid of the Hammond 1590Z231](images/hammond-template.png)

**Everything mounts on the lid,** and the box hangs with the lid facing down.

1. Print page 1 at **100%** and measure both rulers on it. The 6 antenna template needs letter paper.
2. **Lay the boards in the real box before you drill.** The dashed line on the template is the space inside.
   - Hammond: from the maker's drawing. The corner posts are about 15 x 30 mm. The boards sit off center to leave about 9 mm for the control wires beside two of them.
   - Bud: the corners are not in its published sizes. The layout clears posts as large as the Hammond's.
3. **Hammond only:** turn the lid so the small ground post inside it is at the **lower left**, seen from outside.
4. Tape the template to the **outside** of the lid, and drill as described on page 2.
5. Assemble it like the printed case, with these differences:
   - There are no printed posts. Use an M3 x 25 mm screw from outside, a 12 mm **metal** spacer and a nut at every black hole.
   - Put sealant under every screw head, jack and light. Drilling ends the box's waterproof rating.
   - Use the two holes marked **ground** for the shields of the short coax.
   - Use thin, flexible control wire, about 22 AWG. It bends sharply where it leaves the terminals.

| Hardware | 3 antennas | 6 antennas |
|---|---:|---:|
| M3 x 12 mm screws | 9 | 18 |
| M3 x 25 mm screws | 12 | 17 |
| 12 mm metal spacers | 12 | 17 |
| M3 nuts | 21 | 35 |
| More of each long screw, spacer and nut for the optional supports | 4 | 5 |

**Mounting:** the Hammond box has holes in its corners, outside the seal, for screwing it to a bracket. The Bud box may need holes for its bracket, so seal those bolts.

## Change the design

Open `case.scad` in OpenSCAD and change the values at the top. Common ones:

| Setting | Change it when |
|---|---|
| `insert_d` | Your inserts need a different hole |
| `jack_d` | Your SO-239 jacks have a larger body |
| `spacer` | You can only get another spacer length |
| `wifi_d` | Your WiFi connector is a different size |
| `inside_h` | You need more room inside |

Press **F6**, then export the part. The case is made for this layout of boards, so more than two switch boards would need a new design.

Licensed under [CC BY-SA 4.0](../../LICENSE).
