# Roadmap

What comes next, in order. Nothing here has a date.

## 1. Measure the real specifications

Replace every figure in the [projected specifications](SPECIFICATIONS.md) with a measured one.

**Needed first:** one built switch board, two built Wireless Remote boards, and a passed [first test](MANUAL.md#first-test).

**Equipment:**

- Two-port network analyzer, such as a NanoVNA, with SO-239 adapters
- 50 ohm dummy load that can take the full test power
- Radio or amplifier, and a power meter
- Adjustable 10 to 14 V supply and a multimeter
- Thermometer that reads the parts with the transmitter off. RF can upset an electronic one.

> **Turn off the 12 V and take the coax off COAX before you connect an analyzer.** The 12 V will damage it. Test a remote's radio path with no 12 V, or through DC blocks.

### Small signal tests

Test at 1.8, 3.7, 7.1, 14, 21, 28.4 and 50.6 MHz.

- [ ] SWR and loss, TRX to each antenna, switch board alone
- [ ] SWR and loss of one remote, then of two remotes joined
- [ ] SWR and loss of the whole system
- [ ] Isolation from TRX to each antenna that is not selected
- [ ] Isolation between each pair of antennas
- [ ] Isolation between two radios, with two switch boards

### Power supply tests

- [ ] Current with no antenna, one antenna, and during WiFi peaks
- [ ] Voltage at the switch end with a long coax
- [ ] Lowest voltage that closes every relay, cold and hot. **Raise the 9.5 V firmware limit if needed.**

### Power tests

Do these last, into a dummy load. Go up in steps: 10, 25, 50, then 100 W. At each step transmit for one minute, turn everything off, and record the temperature of L1, the relays and the jacks. **Stop if anything passes 80 °C.**

- [ ] 100 W on every band, starting with 40 meters and ending with **160 meters**
- [ ] 10 minutes of FT8 style transmitting, one half on and one half off
- [ ] 50 W continuous carrier for 10 minutes
- [ ] The switch board alone, above 100 W, up to 500 W

### Other tests

- [ ] Receiver noise on each band with the Wireless Remote on, then off
- [ ] WiFi range with the box closed
- [ ] Temperature inside the closed box after a day in the sun
- [ ] Water test of the printed case, with no electronics in it

### Finish

- [ ] Put the results in `SPECIFICATIONS.md`, next to the projected figures
- [ ] Correct the limits in both users manuals, and rebuild the PDFs
- [ ] Fix anything that falls short, and give the board a new revision number
