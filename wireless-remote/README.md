# Wireless Remote

Controls the antenna switch over WiFi, with no control cable. Power for the switch and this board comes up the **same coax that carries your signal**.

![Top of the wireless remote board](images/board-top.png)

> **This is a new design. It has not been built or tested, and there is no firmware yet.** The circuit and board pass KiCad's checks. The radio figures below are calculated, not measured.

## You need two boards

The 12 V has to be put onto the coax in the shack and taken off at the switch. The same board does both jobs. OSH Park sends three, so one order covers both ends.

![How the two boards, radio, supply and switch connect](images/hookup.png)

| | Switch end | Shack end |
|---|---|---|
| Job | Takes 12 V off the coax and runs the switch | Puts 12 V onto the coax |
| Parts to fit | All of them | **Only** J1, J2, J3, C1 to C6, R1, L1, L2, F1, D2 |
| J1 (COAX) goes to | The coax from the shack | The coax to the switch |
| J2 (RF OUT) goes to | TRX on the switch board | Your radio |
| J3 (12V IN/OUT) | Leave empty | 12 V supply, through a 1 A fuse |

> **Do not swap J1 and J2.** J1 carries 12 V DC. J2 does not. At the shack end, connecting the radio to J1 puts 12 V into your radio.

> **Do not fit D1 on the shack-end board.**

## Connect it to the switch board

Wire **J5** to the switch board terminals, same mark to same mark: **+ 3 2 1 −**. The marks are in the same order on both boards. Join RF OUT to the switch's TRX with a short piece of RG-142 coax: center to center, shield to ground at both ends.

For six antennas, wire **J6** (+ 6 5 4 −) to the second switch board.

## Limits

| Item | Value |
|---|---|
| Transmit power | **100 W maximum** |
| Frequency | 1.8 to 54 MHz |
| Supply | 12 to 13.8 V DC |
| Current | About 0.18 A with one antenna selected, 0.42 A peak during WiFi transmit |
| SWR added, both ends together | 1.10 or less (calculated) |
| Loss, both ends together | About 0.1 dB (calculated) |

- **Nothing between the two boards may block or short DC.** That rules out most antenna tuners, many lightning arrestors, and some SWR meters. Put them on the radio side of the shack-end board, or use arrestors made to pass DC.
- **Turn off the 12 V before you connect or disconnect the coax,** and before connecting an antenna analyzer.
- All the safety rules in the [users manual](../MANUAL.md) still apply. No 12 V still means no antenna.

## Order it

**Boards:** upload `hardware/wireless-remote.kicad_pcb` to [OSH Park](https://oshpark.com). It is 100 x 80 mm, 2 layers, about **$62** for three. Use `orders/oshpark-gerbers.zip` if the upload fails.

**Parts:**

| Board | Mouser | DigiKey | About |
|---|---|---|---|
| Switch end | `orders/mouser-switch-end.csv` | `orders/digikey-switch-end.csv` | $53 |
| Shack end | `orders/mouser-shack-end.csv` | `orders/digikey-shack-end.csv` | $30 |

Prices are from Mouser in December 2026. The DigiKey files use manufacturer part numbers, and DigiKey stock has not been checked. Stock was low on the 10 nF 630 V capacitors (172), so check those first.

**Also needed:**

- About 2 feet of 24 AWG enameled magnet wire for each board, plus a nylon M3 screw, nut and washers to hold the core
- A U.FL to RP-SMA bulkhead cable and a 2.4 GHz antenna. **A metal box blocks WiFi, so the antenna must be outside.**
- M3 screws and spacers. The board mounts behind the panel on its jack screws, like the switch board.

## Building notes

**L1, the choke:** wind **16 turns** of 24 AWG enameled wire on the FT-82-43 core. Each pass through the hole is one turn. Spread the turns over about three quarters of the core so the two ends are apart. Scrape the enamel off the ends before soldering. Hold the core with the nylon screw, never a metal one.

**Parts with a direction:**

| Part | How it goes |
|---|---|
| D1, D2 | Band to the square pad marked **K** |
| D3, D4 (LEDs) | Long lead to the **round** pad. The square pad is the short lead. |
| C7, C9 | Long lead to **+**. The stripe on the can marks the other side. |
| U3 | Notch at the end with the notch mark, toward the LEDs |
| U2 | Metal tab toward the RF side of the board. Clip on the heat sink. |
| U1 | Antenna socket at the top right corner |

Solder **C1 to C4** and **U1** first. They are the only surface-mount parts. The pad under U1 does not need solder.

## Test before connecting a radio

1. **Shack end:** apply 12 V to J3. Measure 12 V on the center of J1 and **0 V on the center of J2**. If J2 has any steady voltage, stop.
2. **Switch end:** with no coax connected, apply 12 V to J3. The green light should come on. Measure 3.3 V between the right pin of U2 and ground.
3. Connect the two ends with the coax and check that the green light comes on.
4. Transmit 10 W into a dummy load for a minute, then turn everything off and feel L1. Work up to 100 W in steps. L1 should be warm at most.

## Programming

Connect a USB cable to J4. **USB does not power the board,** so apply 12 V to J3 as well, with the coax disconnected. If the computer does not find it, hold BOOT, tap RESET, then release BOOT.

| Function | ESP32-C3 pin | Notes |
|---|---|---|
| Antenna 1 | IO4 | High selects the antenna |
| Antenna 2 | IO5 | |
| Antenna 3 | IO6 | |
| Antenna 4 | IO7 | |
| Antenna 5 | IO10 | |
| Antenna 6 | IO3 | |
| WiFi light | IO1 | High turns it on |
| Supply voltage | IO0 | Reads supply x 0.153 |

Every relay stays off until the firmware turns it on. Firmware must turn all outputs off, wait 50 ms, then turn one on.

## Files

| File | Use |
|---|---|
| `hardware/wireless-remote.kicad_pro` | Open this in KiCad 9 or newer |
| `schematic.pdf` | The circuit |
| `hardware/wireless-remote.pretty/` | Custom part outlines |

Licensed under [CC BY-SA 4.0](../LICENSE).
