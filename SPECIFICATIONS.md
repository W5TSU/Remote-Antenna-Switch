# Projected Specifications

> **None of these figures has been measured on these boards.** They have not been built yet. Use this page to plan, not to set your power level. Real measurements are the first job on the [roadmap](ROADMAP.md#1-measure-the-real-specifications).

Each figure says where it comes from:

| Basis | Meaning |
|---|---|
| **Datasheet** | The part maker's rating |
| **Original** | The designer, OK1HRA, measured it in 2016 on a 12 antenna, 4 radio version. The signal path has the same two relays as this board. |
| **Calculated** | Worked out from the circuit, the board and the datasheets |
| **Estimate** | Judgment. The least certain. |

## Whole system

Two Wireless Remote boards, the coax between them, and one antenna switch board.

| Item | Projected | Basis |
|---|---|---|
| Frequency | 1.8 to 30 MHz. Usable on 6 meters with higher SWR. | Original |
| Transmit power, 80 to 6 meters | 100 W on SSB, CW and FT8, with SWR of 2:1 or less | Calculated |
| Transmit power, 160 meters | 100 W is the goal. **Least certain, see below.** | Estimate |
| Transmit power, continuous carrier (AM, RTTY, long tuning) | 50 W | Estimate |
| Antennas | 3 with one switch board, 6 with two | By design |
| Radios | 1 | By design |
| Supply, in the shack | 13.8 V DC recommended, 12 V minimum | Calculated |
| Current | 0.18 A with an antenna selected, 0.42 A peak | Calculated |
| Coax between the boxes, RG-8X | Up to 300 feet at 13.8 V, 100 feet at 12 V | Calculated |
| Time to change antennas | 0.1 second | By design |
| Outdoor temperature | −20 to +50 °C (−4 to +122 °F) | Estimate |

### SWR and loss

Into a perfect 50 ohm load, using the worst length of coax between the boxes. **The loss of your own coax is not included.**

| Frequency | SWR, switch board only | SWR, whole system | Loss, switch board only | Loss, whole system |
|---|---|---|---|---|
| 1.8 MHz | 1.05 | 1.05 | 0.05 dB | 0.1 dB |
| 3.7 MHz | 1.05 | 1.05 | 0.05 dB | 0.15 dB |
| 7.1 MHz | 1.1 | 1.1 | 0.05 dB | 0.15 dB |
| 14 MHz | 1.15 | 1.15 | 0.05 dB | 0.15 dB |
| 21 MHz | 1.2 | 1.2 | 0.1 dB | 0.2 dB |
| 28.4 MHz | 1.3 | 1.3 | 0.1 dB | 0.2 dB |
| 50.6 MHz | 1.6 | 1.6 | 0.3 dB | 0.35 dB |

Basis: **Original** for the switch board, rounded up. **Calculated** for the two remotes, then added.

A loss of 0.2 dB turns about 5 W out of 100 W into heat.

## Antenna switch board

| Item | Projected | Basis |
|---|---|---|
| Transmit power, without the Wireless Remote | 500 W at SWR 2:1, or 1000 W at 1:1 | Calculated |
| Current in the board copper | 8 A at low frequency, about 4.7 A at 30 MHz | Original, Calculated |
| Relay contacts | 16 A, 250 V AC (mains rating, not RF) | Datasheet |
| Isolation | See the next table | Original |
| Supply | 12 to 13.8 V DC, 15 V maximum | Datasheet |
| Current, each selected antenna | 75 mA at 12 V, 86 mA at 13.8 V | Calculated |
| Relay speed | 8 ms to close and 6 ms to open, at most, plus 4 to 6 ms of contact bounce | Datasheet |
| Relay life | More than 30 million operations, if never switched while transmitting | Datasheet |
| Temperature at the board | −40 to +70 °C | Estimate |
| Size | 85 x 85 mm | By design |

The power figure allows for current, heat and voltage. At 500 W and SWR 2:1, the board carries 4.5 A and 316 V peak. **Full legal power (1500 W) is not projected.** At 2:1 it reaches 7.7 A and about 550 V, which is more than the copper can carry on the high bands and more than the usual 500 V peak rating of an SO-239 jack.

### Isolation

How well a second radio, or an antenna that is not selected, is kept apart from the first radio. Higher is better.

| Frequency | Designer's higher reading | Designer's lower reading | Projected minimum |
|---|---|---|---|
| 1.8 MHz | 96 dB | 83 dB | 80 dB |
| 3.7 MHz | 80 dB | 78 dB | 75 dB |
| 7.1 MHz | 72 dB | 71 dB | 65 dB |
| 14 MHz | 67 dB | 60 dB | 55 dB |
| 21 MHz | 63 dB | 54 dB | 50 dB |
| 28.4 MHz | 62 dB | 49 dB | 45 dB |
| 50.6 MHz | 59 dB | 39 dB | 35 dB |

The readings are from the two pairs of neighboring radios he published: 1 to 2, and 2 to 3. An unselected antenna passes the same kind of open relays with a grounded strip between them, so it should be similar.

**When both radios choose the same antenna,** the radio that loses out is much less protected. The designer measured only 51 dB at 1.8 MHz, falling to 29 dB at 28.4 MHz.

## Wireless Remote board

| Item | Projected | Basis |
|---|---|---|
| Transmit power | The same limits as the whole system | Calculated |
| SWR added by both boards | 1.10 or less, 1.8 to 54 MHz | Calculated |
| Loss added by both boards | 0.1 dB or less | Calculated |
| Choke (L1) impedance | 1,650 ohms at 1.8 MHz, 5,000 at 7 MHz, 1,100 at 50 MHz | Calculated |
| Choke heating, 100 W continuous at SWR 1:1 | 0.6 to 1 W, about 30 to 40 °C above the air in the box | Calculated |
| Voltage lost in both boards | 0.6 V typical, 0.8 V worst, 1.2 V worst during WiFi peaks | Calculated |
| Lowest voltage to select an antenna | 9.5 V at the switch end, set by the firmware | By design |
| WiFi | 2.4 GHz, 802.11 b/g/n, up to 20.5 dBm | Datasheet |
| Temperature at the board | −40 to +70 °C. The driver chip and the fuse set the upper limit. | Datasheet |
| Size | 100 x 80 mm | By design |

## Weak spots

These are the figures most likely to be wrong.

1. **Power on 160 meters.** The choke core works hardest here, and the calculation uses ferrite data taken at very low power. Real heating will be higher than calculated. Start at 25 W and feel L1 before going up.
2. **High SWR.** At 2:1 the choke can get twice as hot as at 1:1. Above 2:1, reduce power.
3. **A hot box on a 12 V supply.** Relays need more voltage as they warm: 8.4 V at 23 °C, but about 10 V at 70 °C. The driver chip uses up to another 1 V. The 9.5 V firmware limit may be **too low on a hot day**, so a relay could fail to close. Use a 13.8 V supply until this is tested.
4. **Isolation between antennas on the same board.** The designer's readings were between radios.

## Not projected

There is no sound basis for a figure yet, so these wait for real tests:

- Receiver noise from the WiFi board
- WiFi range through your walls and distance
- How waterproof the printed case is
- Protection from nearby lightning. **Assume none.**
- Isolation between antennas with only one radio connected

## How these were worked out

Run `python3 docs/projected_specs.py` to repeat the calculations. The designer's SWR readings all fit one simple cause: about 60 nH of extra wire length in the path. That gives some confidence in the switch board figures.

Sources:

- [OK1HRA's measurements](https://remoteqth.com/modular-antenna-switch.php), June 2016
- The part makers' datasheets, in [docs/datasheets](docs/datasheets/README.md) and [wireless-remote/docs/datasheets](wireless-remote/docs/datasheets/README.md)
- Fair-Rite 43 material data, February 2020

Licensed under [CC BY-SA 4.0](LICENSE).
