<img src="assets/icon.svg" width="64" height="64" alt="">

# Remote Antenna Switch

A 12 V relay board that connects one of three antennas to a radio. Boards can be combined for up to 12 antennas.

**[How to order the boards and parts](ORDERING.md)**

**[Build instructions](BUILD.md)**

**[Users manual with wiring diagrams](MANUAL.md)** ([PDF to print](Users-Manual.pdf))

![Computer drawing of the finished antenna switch and Wireless Remote boards](images/3d-boards.png)

*Computer drawing of both boards. Neither has been built yet. Larger pictures of the switch: [relay side](images/3d-top.png), [jack side](images/3d-bottom.png), [bare board](images/board-top.png).*

**[Projected specifications](SPECIFICATIONS.md)** and **[roadmap](ROADMAP.md)**. Nothing has been measured yet.

**[Wireless Remote](wireless-remote/README.md)**: a second board for WiFi control, powered over the coax, with firmware, build instructions and a [users manual](wireless-remote/MANUAL.md). New design, not built yet.

**Status:** the first boards and parts were ordered in December 2026. Next: build and test.

**[Six antenna box](wireless-remote/case/README.md)**: a 3D printed case that holds two switch boards and the Wireless Remote, and clamps to a mast. This is a computer drawing. The case has not been printed yet.

![Six antenna box on a mast, seen from below, with the six antenna jacks, the COAX jack and the WiFi antenna labeled](wireless-remote/case/images/6-antenna-on-mast.png)

## Files

| File | Use |
|---|---|
| `orders/oshpark-gerbers.zip` | **The board. Upload this to OSH Park.** |
| `hardware/ant-sw.kicad_pcb` | The board design, for KiCad 9 |
| `orders/mouser-bom.csv` | Parts to upload to Mouser |
| `orders/digikey-bom.csv` | Parts to upload to DigiKey |
| [`docs/datasheets/`](docs/datasheets/README.md) | Datasheets for the parts |
| `hardware/parts.pretty/`, `parts.3dshapes/` | KiCad footprints and 3D models of the parts |
| `tools/` | Draws the missing 3D models, puts them on the boards, and makes the 3D pictures |
| [`AI-Prompts.md`](AI-Prompts.md) | The prompts to make this whole project again with an AI assistant |
| `docs/build_manual.py` | Redraws the diagrams and rebuilds the PDF |
| `docs/projected_specs.py` | The calculations behind the projected specifications |
| `assets/w5tsu-logo-black.svg`, `-white.svg` | The W5TSU logo in black and white, any size |
| `assets/make_logo.py`, `add_logo.py` | Draws the logo, and puts it on both boards |
| `kicad/` | The designer's original KiCad files, for reference. **Do not order this board.** It has the hole problems listed below. |
| `hardware/original/` | The designer's unmodified files, including the schematic PDF |

## Changes from the original

This is based on rev 0.5 of the Modular Antenna Switch by OK1HRA. The circuit is the same. These changes make the board suit OSH Park:

- 275 small ground and jack holes went from 0.5 mm to 0.3 mm, to leave the copper ring OSH Park requires.
- Four of those holes were drilled twice in the same place. The duplicates are gone.
- Four control terminal pads were trimmed back from the two RJ12 mounting holes. Before, each hole cut through two different signals and could have shorted them.
- The ground copper was refilled with KiCad 9.
- A license note that sat outside the board edge is no longer on the printing layer. The CC BY-SA mark is still on the board.
- The W5TSU call sign and logo are printed on both sides. To make room, the open hardware mark on the top side is smaller and moved left. The RemoteQTH marks are still there.

This version has not been built and tested yet.

## Credit and license

Original design by **OK1HRA**, [RemoteQTH.com](https://remoteqth.com/modular-antenna-switch.php). The original and this version are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). See [LICENSE](LICENSE).

Most footprints and 3D models are from the [KiCad libraries](https://www.kicad.org/libraries/license/), also CC BY-SA 4.0. Datasheets belong to their makers.

Created in [T3 Code](https://t3.codes).
