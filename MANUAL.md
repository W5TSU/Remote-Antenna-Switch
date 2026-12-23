# Remote Antenna Switch Users Manual

This switch lets one radio use any of three antennas. You choose the antenna from your operating position, and 12 V relays at the switch make the connection. You can join boards for up to 12 antennas, or stack them for a second radio.

This manual covers assembly, wiring, testing and use. To buy boards and parts, see the [ordering guide](ORDERING.md). There is also a [printable PDF](Users-Manual.pdf).

> **This version of the board has not been built and tested yet.** Do every check in [First test](#first-test) before you connect a radio.

## Safety rules

1. **Never change antennas while transmitting.** It can burn the relay contacts and damage your radio or amplifier.
2. **Power off means no antenna.** With no 12 V, or nothing selected, the radio is connected to nothing. Do not transmit.
3. **Unselected antennas are not grounded.** This switch is not lightning protection. Use a grounded arrestor on each antenna line, and disconnect the coax before storms.
4. **Select only one antenna at a time.** The board does not stop you from selecting two. Both would connect to the radio together.
5. **Keep the box closed when transmitting.** The bare copper inside carries high RF voltage and can burn you.

## Know the board

![Top of the board with each connection labeled](images/manual/board-map.png)

| Marking | What it is |
|---|---|
| ANT 1, ANT 2, ANT 3 | Your antennas |
| TRX | Your radio (transceiver) |
| OUT 1, OUT 2, OUT 3 | Pass unselected antennas to a second radio's board. Leave empty with one radio. |
| + + 3 2 1 − | Control terminals |
| K3, K4 | Link to a second board. Leave empty with one radio. |

The terminals are marked in reverse order, **3 2 1**. Go by the printed numbers, not by position.

### How it works

Connect a numbered terminal to **−** and that antenna's two relays switch on, along with its light. Remove the connection and they switch off.

![Path of the signal with the antenna selected and not selected](images/manual/signal-path.png)

## Assemble the board

The [build instructions](BUILD.md) show each step, with close-up pictures of the parts that have a direction. This is the short version.

Solder the parts in this order, shortest first. Everything goes on the relay side **except the LEDs**.

1. **R1 to R3**, resistors. Either way around.
2. **D4 to D9**, diodes. Match the band on the diode to the double line on the board. The band end goes in the **square** pad.
3. **C1 to C4**, capacitors, and **V1 to V4**, varistors. Either way around.
4. **K1 and K2**, screw terminals. The wire openings face the edge of the board.
5. **RL1 to RL6**, relays. They fit only one way.
6. **D1 to D3**, LEDs, on the **back**. The flat side of the LED matches the flat side of the outline. The long lead goes to **+**. Do not solder them until the board is mounted, so you can set their height.

Leave K3, K4 and the RJ12 position empty. The RJ12 jack uses the same space as K1 and K2.

### Mount it in the box

Use a **metal** box. The board sits behind the front panel, held by the jack screws.

![Side view of the board mounted behind the front panel](images/manual/mounting.png)

1. Fit the four SO-239 jacks to the panel. The drilling plan is `hardware/original/ant-sw-04-front-xl.dxf`.
2. One screw hole of each jack lines up with a hole in the board. Use a longer M3 screw, a metal spacer and a nut there. These four screws hold the board and ground it.
3. Solder heavy solid wire from each ANT jack's center pin to its hole in the board. Keep it short.
4. Solder a short, heavy wire from the TRX jack's center pin to the bare **TRX copper** at the corner of the board, on the relay side.
5. Push the LEDs into their panel holes and solder them. Check the long lead first.

Seen from the front of the box, the layout is a mirror image of the board picture above. Label the jacks before you close the box.

## Hook it up with a rotary switch

This is the simplest way to control the switch, and it needs no computer.

![Wiring diagram for a rotary switch, 12 volt supply, three antennas and a radio](images/manual/hookup-switch.png)

| From | To |
|---|---|
| Supply **+** | 1 A fuse, then either **+** terminal |
| Supply **−** | **−** terminal, and the center (common) contact of the switch |
| Switch position 1 | Terminal **1** |
| Switch position 2 | Terminal **2** |
| Switch position 3 | Terminal **3** |
| Switch OFF position | Nothing |

- **Supply:** 12 V DC, regulated. A 13.8 V station supply also works. Do not go above 15 V.
- **Switch:** 1 pole, 4 positions, **non-shorting** (also called break-before-make). It must handle 100 mA or more.
- **Fuse:** put it close to the supply. It protects the wiring if you connect the supply backwards.
- **Ground:** connect the metal box to your station ground.

### Control cable

You need five wires: **+**, **−**, **1**, **2** and **3**. Ordinary Cat 5 network cable works. Up to **250 feet** of its 24 AWG wire loses about 1 V, which leaves plenty for the relays. For longer runs, use thicker wire. Keep the control cable away from the antenna coax where you can.

## Hook it up to a controller

Use this to select antennas from an Arduino, ESP32 or similar.

> **Never connect a controller pin straight to terminals 1, 2 or 3.** An unselected terminal sits at 12 V and will destroy the pin. Use a driver chip such as the ULN2803A.

![Wiring diagram for a ULN2803A driver chip and a controller](images/manual/hookup-controller.png)

| Antenna | Controller drives chip pin | Chip pin to terminal |
|---|---|---|
| 1 | 1 | 18 to **1** |
| 2 | 2 | 17 to **2** |
| 3 | 3 | 16 to **3** |

Set an output **high** to select its antenna. In your program:

1. Stop transmitting.
2. Turn **all** outputs off.
3. Wait 50 milliseconds for the relays to release.
4. Turn on one output.
5. Wait 50 milliseconds before transmitting.

Add a 10 k resistor from each chip input to ground. It keeps the relays off while the controller starts.

A band decoder also works if its outputs **switch to ground** and can handle 12 V and 100 mA. Decoders that output +12 V will not work with the board built this way.

## Control it over WiFi

The [Wireless Remote](wireless-remote/MANUAL.md) is a second board that lets you choose antennas from a phone or computer. It also powers the switch through the coax. Remove any rotary switch before you connect it.

## First test

Do these checks before connecting a radio or any antenna.

### Power off

Use a multimeter set to ohms.

| Measure between | You should see |
|---|---|
| **+** and **−** | No short |
| **+** (red lead) and **1**, then **2**, then **3** | About 180 ohms each |
| TRX center pin and the metal box | Open |
| Each ANT center pin and the metal box | Open |
| Each ANT center pin and the TRX center pin | Open |

### Power on

Connect 12 V and leave the radio disconnected. Select each antenna in turn.

| Selected | Light | ANT center pin connected to TRX |
|---|---|---|
| Off | None | None |
| 1 | 1 | ANT 1 only |
| 2 | 2 | ANT 2 only |
| 3 | 3 | ANT 3 only |

You should hear the relays click each time. The supply current should be about **75 mA** with one antenna selected and zero when off.

### With a radio

1. Connect a **dummy load** to ANT 1 and the radio to TRX.
2. Select antenna 1 and transmit at **10 W or less**. The SWR should be close to 1:1 on the HF bands.
3. Repeat for ANT 2 and ANT 3.
4. Raise the power in steps. After each step, stop transmitting, turn the radio off and feel for warm relays, jacks or solder joints. Stop if anything is warm.

## Everyday use

1. Turn on the 12 V supply.
2. Stop transmitting, then select an antenna. Its light comes on.
3. Check the SWR at low power, then operate.
4. When you finish, set the switch to **OFF**. For storms, also disconnect the antenna coax.

## More than three antennas

Each added board gives three more antennas for the same radio. The boards share one TRX jack in the middle.

![How two or four boards join together](images/manual/joining-boards.png)

1. Place the boards edge to edge with their TRX corners together.
2. Bridge the bare **TRX** copper between neighboring boards with solder and copper strip or braid.
3. Bridge the bare **ground** copper the same way.
4. Make sure no solder joins TRX copper to ground copper.

Each board has its own control terminals. Join all the **+** terminals and all the **−** terminals. Give every antenna its own control wire. This is the wiring for six antennas:

![Wiring diagram for six antennas on two boards](images/manual/hookup-six.png)

| Antennas | Boards | Rotary switch | Control wires |
|---|---|---|---|
| 3 | 1 | 4 positions | 5 |
| 6 | 2 | 7 positions | 8 |
| 9 | 3 | 10 positions | 11 |
| 12 | 4 | 13 positions | 14 |

A 12-position switch is the common size. For 12 antennas, use a separate on/off switch in the **+** wire instead of an OFF position.

## Two radios

Use one board for each radio. An antenna that radio 1 is not using passes through board 1 to board 2.

![How to connect two boards for two radios](images/manual/two-radios.png)

- Connect each **OUT** on board 1 to the same-numbered **ANT** on board 2 with short RG-142 coax. Solder the center to the numbered hole and the shield to the ground copper at both ends.
- The slots in the board are for tying down the coax.
- Give each board its own rotary switch. Both can share one 12 V supply. Join the **−** terminals.
- Fit lightning arrestors on the antennas as before.

**Radio 1 has priority.** If both radios select the same antenna, radio 1 gets it and radio 2 is connected to nothing. Radio 2 must not transmit then.

To show board 2's selections on board 1's lights, connect K3 or K4 on board 1 to the same pins on board 2 with a 4-wire cable. This link also joins the **+** supplies. A light then means one of the radios has selected that antenna, but not which one.

> **Protect the other radio.** Two radios on nearby antennas can damage each other's receivers even with a perfect switch. Use band-pass filters and start at low power.

## If something is wrong

| Problem | Check |
|---|---|
| Nothing happens | Fuse, 12 V at **+** and **−**, and that the switch common goes to **−** |
| Fuse blows when you select an antenna | Supply connected backwards, or D4, D5 or D6 fitted backwards |
| Relays click but the light is off | LED fitted backwards, then D7 to D9 and R1 to R3 |
| Light is on but no relays click | Low voltage at the board. Relays need at least 8.4 V. |
| Wrong antenna is selected | Control wires swapped. The terminals read **3 2 1**. |
| Two lights are on | Two terminals connected to **−**, or a shorting-type switch |
| High SWR on one antenna only | Swap its coax to another ANT jack. If the problem moves, it is the antenna or coax. |
| High SWR on every antenna | TRX jack, TRX solder joint and radio coax |
| Antenna works, but signals are weak | Center pin wire or relay solder joints for that antenna |

## Specifications

| Item | Value |
|---|---|
| Supply | 12 V DC (12 to 13.8 V) |
| Current | About 75 mA for each selected antenna |
| Control | Connect the terminal to − to select |
| Relays | TE RT314012, 16 A, two for each antenna |
| Relay speed | About 7 ms on, 3 ms off (typical) |
| Impedance | 50 ohms |
| Board | 85 x 85 mm, 1.6 mm thick |

**Power rating:** not tested on this version. The designer rates the board copper at 8 A and the relays at 16 A. High SWR greatly raises the current and voltage, so allow a wide margin.

These are the **original designer's** measurements on a 12-antenna, 4-radio version, from TRX 1 to antenna 11. Yours will differ.

| Frequency | SWR | Loss |
|---|---|---|
| 1.8 MHz | 1.01 | 0.02 dB |
| 7.1 MHz | 1.05 | 0.03 dB |
| 14 MHz | 1.11 | 0.04 dB |
| 21 MHz | 1.17 | 0.07 dB |
| 28.4 MHz | 1.24 | 0.10 dB |
| 50.6 MHz | 1.50 | 0.27 dB |

See the [projected specifications](SPECIFICATIONS.md) for expected power, isolation and temperature.

The switch is best suited to **1.8 to 30 MHz**. It is not meant for VHF or UHF.

## Credit and license

Based on the Modular Antenna Switch by OK1HRA, [RemoteQTH.com](https://remoteqth.com/modular-antenna-switch.php). This manual and the board are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
