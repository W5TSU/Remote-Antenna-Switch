# Wireless Remote Build Instructions

You build two boards from the same bare board:

- **Switch end:** every part. It goes in the box with the antenna switch.
- **Shack end:** 12 parts and two jacks. It puts 12 V onto the coax.

Build the shack end first. It is quick, and good practice. To buy the parts, see [Order it](README.md#order-it).

> **Nobody has built this design yet.** Do each test before going on to the next step.

## What you need

- Soldering iron with a fine tip for U1, and a wide tip for the large copper areas
- Thin solder (0.5 to 0.8 mm), flux and tweezers
- Multimeter
- 12 V DC supply with a 1 A fuse
- USB-A to USB-B cable (the square "printer" type) that carries data
- 24 AWG enameled magnet wire, about 2 feet for each board
- A nylon M3 screw, nut and two washers for each board
- A metal M3 x 8 mm screw, nut and a little thermal paste for the heat sink

## Parts with a direction

Check these before you solder them.

![Direction of the diodes, LEDs, big capacitors, driver chip, regulator and WiFi module](images/polarity.png)

| Part | Which way |
|---|---|
| D1, D2 | Band to the square pad marked **K** |
| D3 (green), D4 (red) | Long lead to the **round** pad |
| C7, C9, C14 | Long lead to the **+** mark. The stripe is the minus side. |
| U3 | Notch toward the LEDs |
| U2 | Metal tab toward the coax jacks |
| U1 | Antenna socket at the top right |

All other parts go either way around, except connectors, where the wire openings face the board edge.

## Wind the choke (L1)

Make one for each board.

![Winding the choke: 16 turns, starting at the top pad and ending at the left pad](images/choke.png)

1. Cut 24 inches of 24 AWG enameled wire.
2. Leave 2 inches free, then wind **16 turns** on the FT-82-43 core. Each time the wire passes through the hole counts as one turn.
3. Spread the turns over about three quarters of the core.
4. Scrape the enamel off both ends until you see bright copper, then coat them with solder.
5. Check with the meter: the wire should read close to 0 ohms from end to end.

## Step 1: Build the shack end

![Shack end board with the 12 parts to fit](images/build-shack-end.png)

1. Solder **C1 to C4**. Put solder on one pad, slide the part in while the solder is melted, then solder the other end. Do not press on them. They crack easily.
2. Solder **R1** (100 k, the larger size: brown, black, yellow, gold).
3. Solder **D2**. The band goes to **K**.
4. Solder **C5, C6** (marked 104), **F1**, **J3** and **L2**.
5. Solder **L1**. The two ends go to the pads above and to the left of the ring. Hold the core with the **nylon** screw and washers. A metal screw would act as another turn.
6. Clip every lead on the back to 2 mm or less.

Leave everything else empty.

**Mount it:** put the board in a metal box behind two SO-239 jacks, the same way as the [switch board](../BUILD.md#step-8-mount-the-board-in-the-box). Use all four screws of each jack with equal metal spacers. Solder a short, heavy wire from each jack's center pin to the board. Label the jacks **COAX** and **RF OUT**.

### Test the shack end

Leave the radio and coax disconnected. Connect 12 V to J3 through the 1 A fuse, matching **+** and **−**.

| Measure to the metal box | You should see |
|---|---|
| COAX center pin | About 12 V |
| **RF OUT center pin** | **0 V** after a few seconds |

> **If RF OUT shows a steady voltage, stop.** It would put 12 V into your radio. Look for a solder bridge at C1 to C4.

Turn off the 12 V.

## Step 2: Build the switch end

![Switch end board with every part numbered in soldering order](images/build-switch-end.png)

Follow the numbers in the picture.

1. **U1 and C1 to C4.** For U1, line up all the pads, solder one corner, check the position, then solder the opposite corner. Add flux and do the rest. The pad underneath does not need solder. Look closely for bridges.
2. **Resistors.** Check each value:

| Resistors | Value | Stripes |
|---|---|---|
| R1 (larger size) | 100 k | brown, black, yellow, gold |
| R2 to R11 | 10 k | brown, black, orange, gold |
| R12 | 100 k | brown, black, yellow, gold |
| R13 | 18 k | brown, gray, orange, gold |
| R14, R15 | 470 | yellow, violet, brown, gold |

3. **D1 and D2.** Bands to **K**.
4. **Small capacitors.** **C12** is 1 uF, marked 105. The others are 100 nF, marked 104.
5. **U3, SW1, SW2 and F1.** U3's notch goes toward the LEDs.
6. **J3, J4, J5 and J6.** J5 and J6 are each made from **two** 3-way terminals side by side.
7. **C7, C9, C14, L2 and U2.** C9 and C14 are the same part. **Bolt the heat sink to U2 before you solder U2:** put a thin smear of thermal paste on U2's metal tab, set the flat of the heat sink against it with the fins pointing **away** from U2, and use an M3 x 8 mm screw and nut. On the board the fins point toward the RF OUT jack. Turned the other way, they hit C8 and C9.
8. **L1,** as on the shack end.
9. **D3 (green) and D4 (red).** Long lead to the round pad.

Leave J7 empty. Clip the leads on the back to 2 mm or less.

## Step 3: Test the power

Do this before you connect USB or the switch board.

1. With the meter set to ohms, check that **+** and **−** on J3 are not shorted.
2. Connect 12 V to **J3**. The green light should come on.
3. Measure from **−** to the right pin of U2. It should be **3.2 to 3.4 V**.
4. Feel U2 after a minute. Warm is fine. If it is too hot to touch, turn off and look for a short.

## Step 4: Program the processor

The board needs **12 V on J3 and the USB cable on J4** at the same time. USB alone does not power it. Keep the coax and the switch board disconnected.

There are two ways. Method A is quicker.

### Method A: load the ready-made firmware

You need [Python 3](https://www.python.org/downloads/). In a terminal, go to the `wireless-remote` folder of this project.

**Linux or Mac:**

```
python3 -m venv ~/esptool
~/esptool/bin/pip install esptool
~/esptool/bin/esptool --chip esp32c3 write-flash 0x0 firmware/bin/wireless-remote-full.bin
```

**Windows:**

```
py -m pip install esptool
py -m esptool --chip esp32c3 write-flash 0x0 firmware\bin\wireless-remote-full.bin
```

It finds the board by itself. When it says **Hash of data verified**, tap **RESET** (SW1).

This also erases any saved WiFi settings.

### Method B: build it with the Arduino IDE

Use this if you want to change the firmware.

1. Install the [Arduino IDE](https://www.arduino.cc/en/software), version 2.
2. In **File > Preferences**, put this in **Additional boards manager URLs**:

```
https://espressif.github.io/arduino-esp32/package_esp32_index.json
```

3. In **Tools > Board > Boards Manager**, install **esp32 by Espressif Systems**. This firmware was compiled with version 4.0.0.
4. Open `firmware/wireless-remote/wireless-remote.ino`.
5. Choose **Tools > Board > esp32 > ESP32C3 Dev Module**.
6. Set **Tools > USB CDC On Boot** to **Enabled**. Leave the other settings alone.
7. Choose the board under **Tools > Port** and click **Upload**.

No extra libraries are needed.

### If the computer cannot find the board

1. Check that the green light is on.
2. Try another USB cable. Many only carry power.
3. Put the chip in programming mode: hold **BOOT** (SW2), tap **RESET** (SW1), then let go of BOOT. Try again, and tap RESET when it finishes.
4. On Linux, if it says **permission denied**, run `sudo usermod -aG dialout $USER`, then log out and back in.
5. If more than one device is plugged in, name the port: add `--port /dev/ttyACM0` (Linux) or `--port COM5` (Windows) right after `esp32c3`.

**When it works, the red WiFi light blinks quickly.**

## Step 5: Connect the switch board

Turn off the 12 V and unplug USB.

![Wiring between the wireless remote board and the switch board](images/wiring.png)

1. Remove any rotary switch or other controller from the switch board.
2. Wire **J5** to the switch board's terminals: **+** to **+**, **3** to **3**, **2** to **2**, **1** to **1** and **−** to **−**.
3. Join **RF OUT** to the switch's **TRX** with short RG-142 coax, about 3 inches long. The center wire goes to RF OUT and to the bare TRX copper. The shield goes to ground at a jack screw on each board, with a ring terminal.

With both boards in one box, you can leave out the RF OUT jack here and the TRX jack on the switch board. For six antennas, see [Six antennas](MANUAL.md#six-antennas) in the users manual.

## Step 6: Mount it and fit the WiFi antenna

There is a [3D printed case](case/README.md) for this board with one or two switch boards. For a metal box, follow these steps.

1. Mount the board behind its coax jack with metal spacers, like the shack end.
2. Push the U.FL plug of the antenna cable straight down onto the socket on U1 until it clicks. It is delicate and only survives a few insertions.
3. Fit the other end through the wall of the box and screw on the 2.4 GHz antenna.

> **The antenna must be outside the metal box.** WiFi will not work with the box closed otherwise. Seal the hole against rain.

## Step 7: First-time setup

Follow [Set up the WiFi](MANUAL.md#set-up-the-wifi) in the users manual. You can power the board from J3 on the bench for this.

**To start over,** for example after a typing mistake in the password, hold **BOOT** for 5 seconds.

## Step 8: Final test

1. Turn off the 12 V and remove the supply from the switch end's J3. From now on its power comes over the coax.
2. Connect the two **COAX** jacks with your coax. Nothing in between may block or short DC.
3. Turn on 12 V at the shack end. The green light should come on at the switch end.
4. Select each antenna. The relays click and the matching light on the switch board comes on:

```
python3 cli/antenna.py 1
python3 cli/antenna.py 2
python3 cli/antenna.py 3
python3 cli/antenna.py off
```

5. Check the voltage it reports. It should be within about 1 V of your supply.
6. Connect the radio to **RF OUT** on the shack end and a dummy load to ANT 1. Select antenna 1 and transmit **10 W** for one minute. The SWR should be close to 1:1.
7. Stop transmitting, turn everything off and feel **L1** on both boards. Work up to 100 W in steps. L1 should be warm at most.

## Updating the firmware later

You can do this over WiFi, with the box closed. **Turn the antenna off first.**

```
python3 cli/antenna.py off
python3 cli/antenna.py update firmware/bin/wireless-remote-update.bin
```

Your settings are kept. Do not turn off the power until it restarts. If you build your own with the Arduino IDE, use **Sketch > Export Compiled Binary** and send the file ending in `.ino.bin`.

## If something is wrong

| Problem | Check |
|---|---|
| No green light on the bench | 12 V on J3, then D1, U2 and D3 direction |
| Green light on the bench, but not over the coax | DC at the shack COAX jack, L1 enamel scraped at both ends, F1, and anything in the coax that blocks DC |
| Green light, but red never lights | Not programmed, or D4 backwards |
| Red blinks slowly forever | Wrong WiFi password, a 5 GHz-only network, or the WiFi antenna. Hold BOOT for 5 seconds to start over. |
| "Wrong or missing control key" | Key typed wrong. Capital letters matter. |
| "Supply voltage is too low" | Supply, coax joints, and R12 and R13 values |
| Says selected, but no relay clicks | J5 wiring and U3 direction |
| The wrong antenna is selected | J5 wires crossed. The order is 3 2 1. |
| High SWR | C1 to C4 joints, jack wires, and L1 turns |

## Pins, for changing the firmware

| Function | ESP32-C3 pin |
|---|---|
| Antennas 1, 2, 3, 4, 5, 6 | IO4, IO5, IO6, IO7, IO10, IO3 (high selects) |
| WiFi light | IO1 (high is on) |
| Supply voltage | IO0 (supply x 0.153) |
| BOOT button | IO9 |

Run the relay logic test on a PC before you load your own version:

```
cd firmware/test
g++ -o test_selector test_selector.cpp && ./test_selector
```
