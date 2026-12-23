# Build Instructions

How to solder one antenna switch board and mount it in a box. To buy the parts, see the [ordering guide](ORDERING.md). To wire it up and use it, see the [users manual](MANUAL.md).

> **Nine parts have a direction: six diodes (D4 to D9) and three LEDs (D1 to D3).** Put in backwards, a diode can blow the fuse or stop a light from working, and an LED will not light. Check each one twice before you solder it.

## What you need

- Soldering iron, 60 W or more, with a wide tip. The big copper areas soak up a lot of heat.
- Rosin-core solder, side cutters and small pliers
- Multimeter with a **diode test** setting
- Safety glasses, for when you clip leads
- A 3 V coin cell (CR2032) to test the LEDs

## Know your parts

![The eight kinds of parts, showing which ones have a direction](images/build/parts.png)

| Part | Labels | Qty | How to recognize it | Direction? |
|---|---|---:|---|---|
| Resistor, 1.2 k | R1 to R3 | 3 | Small tan tube with brown, red, red and gold stripes | No |
| **Diode, 1N4007** | D4 to D9 | 6 | Black tube with a **light band at one end** | **Yes** |
| Capacitor, 4700 pF | C1 to C4 | 4 | Small bead marked **472** | No |
| Varistor, 22 V | V1 to V4 | 4 | Flat round disc marked **07D220K** | No |
| Screw terminal | K1, K2 | 2 | Block with three screws | Wire openings face the board edge |
| Relay, 12 V | RL1 to RL6 | 6 | Black box marked **RT314012** | Fits only one way |
| **LED, red** | D1 to D3 | 3 | Red dome with **one long lead** | **Yes** |
| SO-239 jack | ANT 1 to 3, TRX | 4 | Threaded coax jack on a square plate | Mounts on the panel |

Colors and shapes may differ a little from the pictures. Go by the markings. Do not mix up the capacitors and varistors: both have two leads, but only the varistors are flat discs.

**What the parts do**

- **Relays** switch the antennas. Each antenna uses two.
- **D4 to D6** absorb the voltage kick when a relay turns off.
- **D7 to D9** keep the lights separate when boards are linked.
- **LEDs** show which antenna is selected. **R1 to R3** limit their current.
- **Capacitors** keep radio signals out of the control wires.
- **Varistors** absorb voltage spikes on the control wires.

## Parts with a direction

![How to match the band on a diode and the long lead on an LED to the board](images/build/polarity.png)

**Diodes:** the band goes to the **square** pad, at the double line.

**LEDs:** the long lead is **+**. It goes in the hole nearer the board edge. The flat side of the LED matches the flat side of the printed outline. Both LED pads are round, so go by the outline.

If an LED's leads have been cut to the same length, use the flat side. It marks the short lead (−).

## Where everything goes

![Position of every part on the relay side, with the soldering order](images/build/placement.png)

The **relay side** is the one with the relay outlines. All parts go on this side **except the LEDs**, which go on the back.

## Step 1: Resistors

1. Bend the leads and fit **R1, R2 and R3**. Either way around.
2. Solder on the other side and clip the leads short.

Clip every lead to **2 mm or less**. The back of the board faces the metal panel, and a long lead could touch it.

## Step 2: Diodes

![Close-up of the six diodes with the band direction of each one](images/build/diodes.png)

Hold the board with the screw terminal corner at the **top right**, as in the picture.

| Diode | Band points | Done |
|---|---|---|
| D4 | Up, to the left | ☐ |
| **D5** | **Down, to the right** | ☐ |
| D6 | Up, to the left | ☐ |
| D7 | Top | ☐ |
| D8 | Up, to the left | ☐ |
| D9 | Top | ☐ |

> **Watch D5.** It sits in line with D4 but faces the **opposite way**.

**Raise D8.** D6 and D8 are too close to lie side by side. Fit D6 flat on the board, then fit D8 about 3 mm above it.

1. Fit all six diodes, but do not solder yet.
2. Check each band against the table and the **square** pad.
3. **D6 and D8** are too close together to both lie flat. Raise one a few millimeters so the bodies do not press together.
4. Solder and clip the leads.

### Check the diodes now

Do this before you fit anything else. Once the relays are in, this test no longer works.

Set the meter to **diode test**. Touch the empty pads for the screw terminals, which are marked `+ + 3 2 1 −`, and the four holes under the label **K3**.

| Diode | Red lead on | Black lead on |
|---|---|---|
| D4 | Terminal pad **3** | A **+** pad |
| D5 | Terminal pad **2** | A **+** pad |
| D6 | Terminal pad **1** | A **+** pad |
| D7 | K3, first hole (nearest the label) | Terminal pad **3** |
| D8 | K3, second hole | Terminal pad **2** |
| D9 | K3, third hole | Terminal pad **1** |

- **About 0.5 to 0.7 V:** correct.
- **OL or open:** the diode is backwards, or a joint is bad. Swap the meter leads. If it now reads 0.5 to 0.7 V, the diode is **backwards**. Remove it and turn it around.

## Step 3: Capacitors and varistors

1. Fit **C1 to C4** in the straight outlines. Either way around.
2. Fit **V1 to V4** in the row beside them. Either way around.
3. Solder and clip.

## Step 4: Screw terminals

1. Stand **K1** and **K2** side by side along the angled corner.
2. Turn them so the **wire openings face the edge** of the board.
3. Solder one pin of each. Check that they sit flat and straight, then solder the rest.

Leave the RJ12 position empty. It uses the same space.

## Step 5: Relays

1. Fit **RL1 to RL6**. The two pins at one end go to the coil symbol. They will not fit the wrong way around, so never force one.
2. Press each relay flat. Solder two opposite corner pins, check that it is still flat, then solder the rest.
3. Use plenty of heat on the six pins at the contact end. They carry your transmitter power. The solder should flow smoothly around each pin.

Leave **K3** and **K4** empty for one radio.

## Step 6: Look it over

- No solder bridges, especially between the screw terminal pads
- Every joint is shiny and smooth, not a dull ball
- All leads on the back are 2 mm or shorter
- Every diode band is at its square pad

## Step 7: Fit the LEDs, but do not solder yet

![Back of the board showing the long lead position for each LED](images/build/leds.png)

**Test each LED first.** Touch the long lead to the **+** side of the coin cell and the short lead to the other side. It should light. If it lights only the other way around, the lead lengths are wrong, so mark the real **+** lead.

1. Turn the board over and hold it with the screw terminal corner at the **top left**, as in the picture.
2. Push the LEDs in from the **back**:

| LED | Shows | Long lead (+) points | Done |
|---|---|---|---|
| D1 | Antenna 1 | Left edge | ☐ |
| D2 | Antenna 2 | Cut corner, toward the screw terminals | ☐ |
| D3 | Antenna 3 | Top edge | ☐ |

3. Bend the leads slightly so the LEDs stay in. **Do not solder or cut them.** You set their height in the next step.

## Step 8: Mount the board in the box

![Side view of the board mounted behind the front panel](images/manual/mounting.png)

Use a **metal** box. The panel drilling plan is `hardware/original/ant-sw-04-front-xl.dxf`. It shows holes for 12 antennas, so drill only the ones you need.

1. Fit the four SO-239 jacks to the outside of the panel.
2. On each jack, one screw hole lines up with a hole in the board. Put a **longer M3 screw** there, with a **metal spacer** behind the panel.
3. Choose spacers long enough that nothing on the back of the board touches the panel. All four must be the same length.
4. Lower the board onto the four screws. Guide the LEDs into their holes and add the nuts.
5. Solder a short, heavy solid wire from each ANT jack's center pin to its hole in the board.
6. Solder a short, heavy wire from the TRX jack's center pin to the bare **TRX copper** at the corner of the board, on the relay side.
7. Push each LED into its panel hole. **Check the long lead one last time**, then solder it from the relay side and clip the leads.
8. Label the jacks. From the front, the layout is a mirror image of the relay side.

It is easier to solder the jack wires to the pins before you fit the board.

## Step 9: Test it

Follow [First test](MANUAL.md#first-test) in the users manual before you connect a radio.

| If this happens | Look at |
|---|---|
| Fuse blows when you select antenna 1, 2 or 3 | D6, D5 or D4 is backwards, in that order, or the supply is connected backwards |
| Antenna 1, 2 or 3 works but its light does not | D1, D2 or D3 (LED) is backwards, or D9, D8 or D7 is backwards |
| One antenna's relays do not click | Joints on that antenna's two relays: RL1 and RL3 for 1, RL2 and RL4 for 2, RL5 and RL6 for 3 |

## Credit and license

Based on the Modular Antenna Switch by OK1HRA, [RemoteQTH.com](https://remoteqth.com/modular-antenna-switch.php). Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
