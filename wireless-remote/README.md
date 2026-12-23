# Wireless Remote

Controls the antenna switch over WiFi, with no control cable. Power for the switch and this board comes up the **same coax that carries your signal**.

![Computer drawing of the finished Wireless Remote](images/3d-top.png)

*Computer drawing. See also the [jack side](images/3d-bottom.png) and the [board from above](images/board-top.png).*

**[Users manual](MANUAL.md)** ([PDF to print](Users-Manual.pdf))

**[Build instructions](BUILD.md)**, including how to program the processor

> **This is a new design. It has not been built or tested.** The circuit and board pass KiCad's checks. The firmware compiles and its logic passes tests on a PC, but it has never run on a real board. The radio figures below are calculated, not measured.

**This is revision 1.1.** The COAX and RF OUT jacks traded places, so COAX is centered under the antenna jacks in a six antenna case. C14 was added beside the ESP32. The number is printed on the back of the board. Do not mix files from revision 1.0 with these.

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

## Connect it to the switch board

Wire **J5** to the switch board terminals, same mark to same mark: **+ 3 2 1 −**. The marks are in the same order on both boards. Join RF OUT to the switch's TRX with a short piece of RG-142 coax: center to center, shield to ground at both ends.

See the [wiring diagram](MANUAL.md#connect-the-remote-to-the-switch-board), which also covers six antennas.

## Put it in a case

There is a [3D printed case](case/README.md) for 3 or 6 antennas, with a mast mount.

![The 3 antenna case](case/images/3-antenna-open.png)

## Limits

| Item | Value |
|---|---|
| Transmit power | **100 W maximum** |
| Frequency | 1.8 to 54 MHz |
| Supply | 12 to 13.8 V DC |
| Current | About 0.18 A with one antenna selected, 0.42 A peak during WiFi transmit |
| SWR added, both ends together | 1.10 or less (calculated) |
| Loss, both ends together | About 0.1 dB (calculated) |

See the [projected specifications](../SPECIFICATIONS.md) for more figures and the weak spots. **On 160 meters, start at 25 W.** A 13.8 V supply is better than 12 V.

- **Nothing between the two boards may block or short DC.** That rules out most antenna tuners, many lightning arrestors, and some SWR meters. Put them on the radio side of the shack-end board, or use arrestors made to pass DC.
- **Turn off the 12 V before you connect or disconnect the coax,** and before connecting an antenna analyzer.
- All the safety rules in the [users manual](../MANUAL.md) still apply. No 12 V still means no antenna.

## Order it

**Boards:** upload `orders/oshpark-gerbers.zip` from this folder to [OSH Park](https://oshpark.com), without unzipping it. It is 100 x 80 mm, 2 layers, about **$62** for three. Check that the white printing shows in the previews, on both sides.

**Parts:**

| Board | Mouser | DigiKey | About |
|---|---|---|---|
| Switch end | `orders/mouser-switch-end.csv` | `orders/digikey-switch-end.csv` | $54 |
| Shack end | `orders/mouser-shack-end.csv` | `orders/digikey-shack-end.csv` | $30 |

Prices are from Mouser in December 2026. The DigiKey files use manufacturer part numbers, and DigiKey stock has not been checked. Stock was low on the 10 nF 630 V capacitors (172), so check those first.

**Also needed:**

- About 2 feet of 24 AWG enameled magnet wire for each board, plus a nylon M3 screw, nut and washers to hold the core
- A U.FL to RP-SMA bulkhead cable and a 2.4 GHz antenna. **A metal box blocks WiFi, so the antenna must be outside.**
- M3 screws and spacers. The board mounts behind the panel on its jack screws, like the switch board.

## Control it over WiFi

After [setting up the WiFi](MANUAL.md#set-up-the-wifi), open **http://antenna-switch.local** in a web browser. There is one button for each antenna.

> **Stop transmitting before you change antennas.** The switch cannot tell when you are transmitting.

### From the command line

`cli/antenna.py` needs Python 3 and nothing else. It works on Linux, Mac and Windows.

```
python3 cli/antenna.py status      # show what is selected
python3 cli/antenna.py 2           # select antenna 2
python3 cli/antenna.py off         # disconnect every antenna
```

It asks for your control key. To save typing it each time:

```
export ANTENNA_KEY='your-control-key'
```

If the name does not work on your network, use the address your router gave the switch:

```
python3 cli/antenna.py --host 192.168.1.50 status
```

The same thing with `curl`, for your own scripts:

```
curl http://antenna-switch.local/api/status
curl -X POST -H "X-Key: your-control-key" "http://antenna-switch.local/api/select?antenna=2"
```

Use `antenna=0` for off. The reply looks like this:

```
{"antenna":2,"antennas":3,"volts":13.4,"wifi_dbm":-61,"uptime_s":3605,"version":"1.0"}
```

The [users manual](MANUAL.md) covers everyday use, what happens when power or WiFi fails, troubleshooting, and all the commands.

## Files

| File | Use |
|---|---|
| `hardware/wireless-remote.kicad_pro` | Open this in KiCad 9 or newer |
| `schematic.pdf` | The circuit |
| `firmware/bin/wireless-remote-full.bin` | Ready-made firmware for programming over USB |
| `firmware/bin/wireless-remote-update.bin` | The same firmware, for updating over WiFi |
| `firmware/wireless-remote/` | Firmware source, for the Arduino IDE |
| `firmware/test/` | Test of the relay logic, runs on a PC |
| `cli/antenna.py` | Command line control |
| `hardware/wireless-remote.pretty/` | Custom part outlines |
| `hardware/parts.pretty/`, `parts.3dshapes/` | KiCad footprints and 3D models of the parts |
| [`docs/datasheets/`](docs/datasheets/README.md) | Datasheets for the parts |

Licensed under [CC BY-SA 4.0](../LICENSE). The ready-made firmware also contains Espressif's [Arduino core](https://github.com/espressif/arduino-esp32) 4.0.0, under its own open-source licenses.
