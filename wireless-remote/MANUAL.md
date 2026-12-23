# Wireless Remote Users Manual

The Wireless Remote lets you choose antennas from a phone, tablet or computer over WiFi. It also sends 12 V up your antenna coax to run the switch, so you need no control cable and no power at the far end.

This manual is for connecting and using a finished unit. To build and program one, see the [build instructions](BUILD.md). There is also a [printable PDF](Users-Manual.pdf).

> **This is a new design that has not been built or tested yet.** Do every test in the build instructions before you connect a radio.

## Safety rules

1. **Stop transmitting before you change antennas.** The switch cannot tell when you are on the air. Changing while you transmit can damage the relays, the radio or both.
2. **Never connect your radio to the jack marked COAX.** It carries 12 V. The radio goes on **RF OUT** of the shack box.
3. **100 W maximum.** Do not use an amplifier.
4. **Turn off the 12 V before you connect or disconnect any coax,** and before you use an antenna analyzer.
5. **No power means no antenna.** With the 12 V off, or Off selected, do not transmit.
6. **It is not lightning protection.** Unselected antennas are not grounded. Use grounded arrestors on the antenna lines, and disconnect the coax before storms.

## What you have

![The shack box, the coax and the switch box, with the radio, supply and antennas](images/hookup.png)

| Unit | Where | What it does |
|---|---|---|
| Shack box | Next to your radio | Puts 12 V onto the coax |
| Switch box | At the antennas | Takes the 12 V off the coax, receives your WiFi commands and works the relays |

The switch box holds two boards: the Wireless Remote and the antenna switch.

## Connect the shack box

1. Turn off your radio and the 12 V supply.
2. Connect your radio to **RF OUT**. A tuner or SWR meter goes here, between the radio and RF OUT.
3. Connect the coax that runs to the antennas to **COAX**.
4. Connect a 12 to 13.8 V DC supply to **12V IN/OUT** through a **1 A fuse**. Match **+** and **−**.

**Nothing between the two boxes may block or short DC.** Common problems are antenna tuners, some SWR meters, and lightning arrestors that block DC.

## Connect the remote to the switch board

Do this once, inside the switch box, with the power off.

![Wiring between the wireless remote board and the switch board](images/wiring.png)

| Wireless Remote | Switch board |
|---|---|
| J5 **+** | **+** (either one) |
| J5 **3** | **3** |
| J5 **2** | **2** |
| J5 **1** | **1** |
| J5 **−** | **−** |
| **RF OUT**, center | Bare **TRX** copper at the corner |
| Ground at an RF OUT jack screw | Ground at the nearest jack screw |

- Keep the coax short, about 3 inches, and keep its bare ends as short as you can. Use a ring terminal under the screw for each shield.
- With both boards in one box, this coax replaces two jacks. You can leave out **RF OUT** on the remote and **TRX** on the switch board.
- **Remove any rotary switch or other controller.** If two controls are connected at once, they could join two antennas together.
- The switch board needs no 12 V supply of its own.

### Six antennas

Wire **J6** to the second switch board. Its numbers are different:

| Wireless Remote J6 | Second switch board |
|---|---|
| **+** | **+** |
| **6** | **3** |
| **5** | **2** |
| **4** | **1** |
| **−** | **−** |

Join the two switch boards to each other as shown in the [antenna switch manual](../MANUAL.md#more-than-three-antennas). They share one TRX connection.

## Set up the WiFi

You do this once. Stay near the switch box, because its setup network has a short range.

1. Turn on the 12 V in the shack. The red WiFi light in the switch box blinks **quickly**.
2. On your phone or computer, join the WiFi network **AntennaSwitch-Setup**. The password is **antennaswitch**.
3. Open **http://192.168.4.1** in a web browser. If your phone warns that there is no internet, stay connected.
4. Enter your WiFi name and password. It must be a **2.4 GHz** network.
5. Make up a **control key** of 8 to 32 letters and numbers, with no spaces. Write it down. You need it to change antennas.
6. Choose 3 or 6 antennas, then press **Save and restart**.
7. Return to your normal WiFi and open **http://antenna-switch.local**.

![The control page and the setup page](images/web-pages.png)

**If that address does not open,** look for **antenna-switch** in your router's list of devices and use its number, such as `http://192.168.1.50`. Ask your router to always give it the same number.

## Choose an antenna

1. **Stop transmitting.**
2. Open **http://antenna-switch.local**.
3. The first time, enter your control key. The browser remembers it.
4. Press an antenna button. It turns blue when that antenna is connected.
5. Check the SWR at low power, then operate.
6. Press **Off** when you finish.

The page also shows the supply voltage at the switch. It is normally a little below your supply's voltage.

Add the page to your phone's home screen to open it with one tap.

## Use the command line

Your computer needs [Python 3](https://www.python.org/downloads/). Download `cli/antenna.py`, open a terminal in its folder, and type:

```
python3 antenna.py status
python3 antenna.py 2
python3 antenna.py off
```

On Windows, type `py` instead of `python3`.

It asks for your control key when you change antennas. To enter it once for the whole session on Linux or Mac:

```
export ANTENNA_KEY='your-control-key'
```

If the name does not work on your network, give the address:

```
python3 antenna.py --host 192.168.1.50 status
```

To control it from logging software or your own scripts, see [Commands for programmers](#commands-for-programmers).

## What to expect

| When this happens | The switch does this |
|---|---|
| You choose another antenna | Disconnects the old one, waits a moment, then connects the new one |
| The 12 V goes off and on | Starts with **no antenna**. Choose one again. |
| WiFi drops out | Keeps the antenna you had, and reconnects by itself |
| The supply is below 9.5 V | Refuses to connect an antenna, because the relays may not close properly |
| Two people use it | The last choice wins. Both screens update. |

**If you lose control,** stop transmitting, then turn the 12 V in the shack off, wait 10 seconds and turn it on. This restarts the switch with no antenna connected.

### Lights in the switch box

| Light | Meaning |
|---|---|
| Green steady | Power is on |
| Red quick blink | Setup mode |
| Red slow blink | Looking for your WiFi |
| Red steady | Connected to WiFi |

## Change the WiFi or the control key

You need to open the switch box for this.

1. Press **Off** on the control page.
2. In the switch box, hold **BOOT** for 5 seconds. The red light blinks quickly.
3. Follow [Set up the WiFi](#set-up-the-wifi) again.

This erases the WiFi name, password, control key and antenna count. Do this before you give the unit to someone else.

## Update the firmware

You can do this over WiFi with the box closed.

1. Select **Off**.
2. Download the new `wireless-remote-update.bin` file.
3. Send it, and leave the power on until it restarts:

```
python3 antenna.py update wireless-remote-update.bin
```

Your settings are kept.

## Security

- The switch answers anyone on your network who asks for its status. **Changing antennas needs the control key.**
- The key is not encrypted when it is sent. Do not use a password that you use elsewhere.
- **Do not open the switch to the internet** through your router. To use it away from home, connect to your home network with a VPN.

## If something is wrong

| Problem | What to do |
|---|---|
| Page does not open | Check that your phone is on the same WiFi. Try the address from your router. Check the 12 V in the shack. |
| Page opens sometimes | Weak WiFi. Move the switch's WiFi antenna higher, or add a WiFi extender. It must be outside the metal box. |
| "Wrong or missing control key" | Type it again. Capital letters matter. |
| "Supply voltage is too low" | Check the supply, the fuse and every coax connector. |
| "No such antenna" | You chose 3 antennas during setup, but asked for 4 or more |
| "No answer from the switch" | It may be restarting. Wait 30 seconds, then turn the 12 V off and on. |
| Antenna shows blue, but the radio hears nothing | Check the J5 wires and the RF OUT to TRX coax |
| The wrong antenna is selected | J5 wires are crossed. The order is 3 2 1. |
| No green light in the switch box | Something in the coax blocks DC, or the fuse is blown |
| Fuse blows | Supply connected backwards, or a short in the coax |
| New noise in the receiver | Turn the 12 V off and on while listening. If the noise follows, try a different 12 V supply first. |
| High SWR on every antenna | Check the RF OUT to TRX coax and the coax between the boxes |

## Specifications

| Item | Value |
|---|---|
| Transmit power | 100 W maximum |
| Frequency | 1.8 to 54 MHz. The antenna switch itself is best below 30 MHz. |
| Supply | 12 to 13.8 V DC, 1 A fuse |
| Current | About 0.18 A with an antenna selected, 0.42 A peak |
| Antennas | 3, or 6 with two switch boards |
| Radios | One |
| WiFi | 2.4 GHz |
| Added SWR | 1.10 or less for both boxes (calculated, without the switch board) |
| Added loss | About 0.1 dB for both boxes (calculated, without the switch board) |

These are not measured yet. The [projected specifications](../SPECIFICATIONS.md) explain them and point out the least certain ones, such as power on 160 meters.

## Commands for programmers

| Request | What it does | Needs key |
|---|---|---|
| `GET /api/status` | Reports the current state | No |
| `POST /api/select?antenna=2` | Selects an antenna. 0 is off. | Yes |
| `POST /api/update` | Installs firmware, sent as a file upload | Yes |

Send the key in a header named `X-Key`:

```
curl http://antenna-switch.local/api/status
curl -X POST -H "X-Key: your-control-key" "http://antenna-switch.local/api/select?antenna=2"
```

Status and select both reply like this:

```
{"antenna":2,"antennas":3,"volts":13.4,"wifi_dbm":-61,"uptime_s":3605,"version":"1.0"}
```

A refused request replies with a reason, such as `{"error":"No such antenna"}`:

| Code | Reason |
|---|---|
| 400 | Bad antenna number, or the update was refused |
| 401 | Wrong or missing key |
| 503 | Supply voltage is too low |

A select request replies after the relays have finished moving, in about a tenth of a second.

## Credit and license

Made for the antenna switch based on OK1HRA's Modular Antenna Switch, [RemoteQTH.com](https://remoteqth.com/modular-antenna-switch.php). Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
