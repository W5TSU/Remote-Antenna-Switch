# AI Prompts

These prompts make this whole project again with an AI coding assistant. They are based on the requests that built it, rewritten to include the decisions and mistakes that came up along the way.

You will not get identical files. You should get the same design, with the same limits.

## Before you start

- **Assistant:** one that can run commands, read and write files, look at pictures, and search the web. This project used Claude Code.
- **Software:** KiCad 9, Python 3, Google Chrome, OpenSCAD, arduino-cli, git and the GitHub command line.
- **Original files:** [ant-sw-05.zip](https://remoteqth.com/modular-antenna-switch.php) from OK1HRA, rev 0.5. The license is CC BY-SA 4.0, so credit must stay.
- **Order:** use the prompts in order. Look at each result before going on.
- Replace `W5TSU` and the GitHub address with your own.

Give this first. It applies to everything after it:

```
Rules for this whole project:
- Write for a ham radio operator who is not an engineer. Plain words, short steps, pictures.
- Do not guess. Take part numbers, sizes and ratings from the maker's datasheet, and say where each came from.
- Say plainly what has been measured, what is calculated, and what has never been built.
- After every board change, run KiCad's electrical and design rule checks, then look at a picture of the board.
- After every drawing change, look at the picture yourself and fix overlaps before showing me.
- Keep the credit to OK1HRA and RemoteQTH, and the CC BY-SA 4.0 license.
- Do not commit passwords, my email or paths from my computer. Commit when a step is done. Ask before you push.
```

## Part 1: The antenna switch board

### 1. Study the original

```
Review https://remoteqth.com/modular-antenna-switch.php and the KiCad files in ant-sw-05.zip.
I want my own version with simple instructions for ordering the boards and parts in the USA.
Tell me how the board works, what the website leaves out, and any problem that would stop a US board house from making it.
Check the part names in the KiCad files against the photos on the website. They may not match.
```

*What this found: the relay names in the files are wrong. The real part is a 16 A changeover relay with doubled contact pins. TE RT314012 fits.*

### 2. Make it ready for OSH Park

```
Fix a copy of the board for OSH Park's 2-layer service. Leave the original files alone.
- Check every hole against their minimum copper ring (5 mil), drill size (10 mil) and edge rules.
- Look for holes drilled twice, and for mounting holes that cut into copper of a different signal.
- Refill the copper areas, because OSH Park does not.
- Do not change the circuit. Prove it by comparing every pad and its connection with the original.
Make a zip of Gerbers named the way OSH Park's help page lists them: .GTL .GBL .GTS .GBS .GTO .GBO .GKO and .XLN.
Open the zip with a different program to prove that both silkscreen layers are inside.
Move any text that sits outside the board edge off the silkscreen layer.
```

*What this fixed: 275 holes changed from 0.5 to 0.3 mm, four duplicate holes removed, and four terminal pads cut back from the RJ12 holes. The last three lines are there because OSH Park reported no silkscreen when given the KiCad file.*

### 3. Parts lists and ordering guide

```
Make parts lists that upload directly to Mouser and to DigiKey, and an ORDERING.md that explains both and OSH Park, step by step.
For every part, confirm from the datasheet that it fits the holes on this board: pin spacing, pin size and body size.
Tell me which parts are in stock at each store and what each one costs, with the date. Name a second choice for the relay.
```

### 4. GitHub

```
Create a public GitHub project named Remote-Antenna-Switch with everything needed for the board and all the ordering information.
Write a README that lists the files and every change from the original.
```

### 5. Users manual

```
Write a users manual with wiring diagrams. Cover: assembly, mounting in a metal box, a rotary switch, control from an Arduino through a ULN2803A, first tests with a meter, everyday use, up to 12 antennas, two radios, and troubleshooting.
Put the safety rules first. Unselected antennas are not grounded, and with the power off the radio is connected to nothing.
Draw the diagrams with a script so they can be made again. Also make a PDF to print.
```

### 6. Build instructions

```
Write BUILD.md with a picture and description of every part and the soldering order.
Pay close attention to parts that have a direction. Work out each diode and LED from the circuit, not from the drawing on the board.
Check whether any parts are too close together to lie flat.
```

*What to look for: D5 faces the opposite way from D4. The LEDs go on the back. D8 must sit about 3 mm above D6.*

## Part 2: The Wireless Remote

### 7. Design the board

```
On a new branch named Wireless-Remote, design a KiCad board that controls the switch over WiFi.
- ESP32-C3-WROOM-02U module with an outside antenna, because the box is metal.
- ULN2003A driving up to 6 antenna lines, to match the switch board's + 3 2 1 - terminals. Screw terminals in the same order.
- Power for this board and the switch comes up the antenna coax through a bias tee. The same board, with only some parts fitted, puts the 12 V onto the coax in the shack.
- 100 W maximum, 1.8 to 54 MHz. Added SWR 1.10 or less for both boards together. Calculate the choke and capacitors from the ferrite maker's data.
- Every relay must stay off while the processor starts.
- 100 x 80 mm, two layers, OSH Park rules. Two SO-239 jacks on the back. Place COAX so it lines up with the center of the antenna jacks in a 6 antenna box.
Generate the schematic too, and make sure the board matches it. Make parts lists for both ends.
```

*The design this produced (not built yet): four 10 nF 630 V C0G capacitors in parallel, a choke of 16 turns on an FT-82-43 core, a 100 uH second choke, a 0.75 A resettable fuse, and an LM2937 3.3 V regulator with a heat sink. Keep all RF copper on the parts side, with ground under it. Put a 100 uF capacitor beside the ESP32.*

### 8. Firmware and command line

```
Write the firmware for the Arduino IDE, and a command line program in plain Python 3.
- First start: the board makes its own WiFi network with a setup page for the WiFi name, password, a control key, and 3 or 6 antennas.
- Then: a web page with one button per antenna, at http://antenna-switch.local
- Web commands for status, select and firmware update. Changing anything needs the control key.
- Always open every relay and wait 50 ms before closing one, so two antennas are never joined.
- Always start with no antenna. Refuse to connect one when the supply is too low for the relays.
- Hold the BOOT button for 5 seconds to erase the settings.
Keep the relay logic separate so it can be tested on a PC, and test it. Compile the firmware and include the finished files.
Write build instructions that include how to program the processor. Test each stage before going on.
```

### 9. Remote manual

```
Write a users manual for the remote: hooking up both ends, wiring it to one and to two switch boards, WiFi setup, everyday use, what happens when power or WiFi fails, security, and troubleshooting.
Warn that the radio must never go on the jack marked COAX.
```

## Part 3: The box

### 10. Ideas

```
How can the Wireless Remote and any number of switch boards go into a box? Show me example pictures of one, two and four switch boards, and of the outside on a mast.
```

### 11. 3D printed case

```
Design a printed case in OpenSCAD for the 3 and 6 antenna layouts: a flat base that holds the jacks and boards, and a weather cover with a mast mount.
It must print without supports and fit a 220 mm printer.
Check by computer that every hole matches the boards, nothing overlaps, and the files are solid. Do not let screw holes break through to the inside.
Include a drawing for cutting the base from aluminum instead.
```

*Sizes: jack holes 18.2 mm apart, 16.3 mm center hole, boards held 12 mm behind the panel by metal spacers.*

### 12. Ready-made metal box

```
Which outdoor metal boxes fit the 3 and 6 antenna layouts? List the price and where to buy each.
Make a drilling template I can print at full size for each one, with rulers to check the scale, and a DXF file.
Use the box maker's own drawing. Look for corner posts inside the box.
```

*Answer: Bud AN-1323-A for 3 antennas, Hammond 1590Z231 for 6.*

## Part 4: Finishing

### 13. Call sign and logo

```
Put my call sign and a black and white version of my logo (my GitHub picture) on both sides of both boards.
If there is only a small color picture, redraw it by hand as clean shapes. Lines at least 5 mil wide when printed.
Keep it off pads, holes and other printing. Change only the silkscreen and prove it by comparing every layer before and after.
Update every picture, drawing and manual that shows the boards.
```

### 14. Projected specifications and roadmap

```
Write a projected specifications page for both boards. For each figure say if it is from a datasheet, a calculation, the original designer's measurements, or an estimate.
Save the calculations as a script. List the figures most likely to be wrong, and what cannot be projected.
Start a roadmap with measuring the real specifications first, as a checklist.
```

*Check these: choke heating on 160 meters, and whether the relays still close in a hot box on 12 V.*

### 15. Datasheets

```
Download the maker's datasheet for every part and put it in a docs/datasheets folder for each board, with an index.
Open each one and confirm it covers the exact part number. Link to any that cannot be downloaded.
Then compare the datasheets with our instructions and fix anything that is wrong.
```

*What this found: the regulator's heat sink bolts on. The instructions had said to clip it on.*

### 16. 3D models and pictures

```
Add a KiCad footprint and 3D model for every ordered part, stored with each board so the project works on any computer.
Use KiCad's own library where it has the part. Draw the others from the datasheet: SO-239 jack with its spacers, wound choke, heat sink, fuse and USB jack.
Line each model up with the pads on the board. Do not move any pads or change any copper, and prove it.
Check the parts for collisions. Make 3D pictures of both sides of both boards in OSH Park purple and gold.
```

### 17. This file

```
Create a file AI-Prompts.md with the prompts to reproduce everything here. Include the decisions and mistakes, so the next person does not repeat them.
```

## Making the files again without AI

| To rebuild | Run |
|---|---|
| Diagrams, both PDF manuals and drilling templates | `python3 docs/build_manual.py` |
| Projected specifications | `python3 docs/projected_specs.py` |
| Logo, then put it on both boards | `python3 assets/make_logo.py`, then `assets/add_logo.py` |
| 3D models, attach them, make the pictures | `tools/make_models.py`, `tools/add_models.py`, `tools/render_3d.py` |
| Test of the relay logic | See the top of `wireless-remote/firmware/test/test_selector.cpp` |

`add_logo.py` and `add_models.py` need the Python that comes with KiCad 9. The case pictures and flat board pictures were made by hand-run commands and have no script here.

## What AI cannot do for you

- **Check the boards and parts that arrive.** Nothing here has been built yet.
- **Measure anything.** Every radio figure is a projection until someone tests it.
- **Take responsibility.** Read the safety rules, use the meter checks, and start at low power.
