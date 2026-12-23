# Ordering boards and parts

This builds one box that switches **3 antennas to 1 radio**, using one board.
For more antennas, see [Bigger switches](#bigger-switches).

| Order | From | File | About |
|---|---|---|---|
| Bare boards (set of 3) | OSH Park | `orders/oshpark-gerbers.zip` | $56 |
| Parts for one board | Mouser **or** DigiKey, not both | `orders/mouser-bom.csv` or `orders/digikey-bom.csv` | $67 at Mouser, $72 at DigiKey |

Prices are estimates from December 2026, before shipping and tax. The DigiKey prices are less certain, so go by your cart. [See the price of each part](#what-the-parts-cost).

Order the parts first, or at least load the cart. If something is out of stock, you want to know before you buy boards.

## 1. Order the boards from OSH Park

1. Go to [oshpark.com](https://oshpark.com) and drop **`orders/oshpark-gerbers.zip`** onto the upload box. Do not unzip it.
2. Check what it reports:
   - **2 layers**
   - **About 3.34 x 3.34 inches**
   - A note that slots were found. That is correct: the board has six cable-tie slots.
3. Look at the preview pictures and compare them with [board-top.png](images/board-top.png) and [board-bottom.png](images/board-bottom.png). OSH Park boards are purple.
4. Choose the standard **2 Layer Prototype** service (1.6 mm thick, 1 oz copper). It ships in 9-12 days. **Super Swift** costs twice as much and ships in about 5 business days.
5. Leave the quantity at **3**, the minimum, and check out.

**The white printing must show in the previews,** on both sides: the part labels, RemoteQTH.com and the W5TSU logo. If it is missing, do not order.

**Why the zip?** Uploading `hardware/ant-sw.kicad_pcb` gave the warning "We couldn't find a silkscreen layer". Silkscreen is the white printing. The board would still work, but it could arrive with no labels. The zip holds the printing as separate files under the names OSH Park looks for.

These messages are normal: blank paste layers, fill zones not updated, drilled slots found, and two drill files merged.

**Bare copper at two board edges is normal.** It is there so boards placed side by side can be soldered together. It is closer to the edge than OSH Park recommends, so check those edges for burrs when the boards arrive.

## 2. Order the parts

Use one store. Both files contain the same parts.

### DigiKey

**[Load all the parts into a DigiKey cart](https://www.digikey.com/classic/ordering/fastadd.aspx?part1=PB1693-ND&qty1=6&cref1=RL1-RL6&part2=ARF1005-ND&qty2=4&cref2=ANT1-ANT3%20TRX&part3=277-1578-ND&qty3=2&cref3=K1%20K2&part4=118-MOV-07D220K-ND&qty4=4&cref4=V1-V4&part5=399-4244-ND&qty5=4&cref5=C1-C4&part6=1N4007RLGOSCT-ND&qty6=6&cref6=D4-D9&part7=754-1264-ND&qty7=3&cref7=D1-D3&part8=1.2KQBK-ND&qty8=3&cref8=R1-R3)**

Or upload `orders/digikey-bom.csv` to **myLists** on digikey.com and add the list to your cart.

### Mouser

1. Sign in and open the [BOM Tool](https://www.mouser.com/bomtool/).
2. Upload `orders/mouser-bom.csv`.
3. Match the columns **Mouser Part Number** and **Quantity**.
4. Add everything to your cart.

### Check the cart

You should have **8 lines and 32 pieces**:

| Qty | Part | Board label | Mouser | DigiKey |
|---:|---|---|---|---|
| 6 | 12 V relay, 16 A, TE RT314012 | RL1-RL6 (outlines only) | 655-RT314012 | PB1693-ND |
| 4 | SO-239 panel jack, Amphenol 83-1R | ANT 1-3, TRX | 523-083-1R | ARF1005-ND |
| 2 | 3-position screw terminal, 5.00 mm | top right corner | 651-1935174 | 277-1578-ND |
| 4 | Varistor, 22 V (18 VDC) | V1-V4 | 652-MOV-07D220KTR | 118-MOV-07D220K-ND |
| 4 | 4700 pF capacitor, 50 V | C1-C4 | 80-C317C472K5R | 399-4244-ND |
| 6 | 1N4007 diode | D4-D9 | 863-1N4007RLG | 1N4007RLGOSCT-ND |
| 3 | Red 5 mm LED | D1-D3 (back side) | 604-WP7113ID | 754-1264-ND |
| 3 | 1.2 k resistor, 1/4 W | R1-R3 | 603-CFR-25JB-52-1K2 | 1.2KQBK-ND |

### What the parts cost

| Part | Qty | Mouser each | Mouser total | DigiKey each | DigiKey total |
|---|---:|---:|---:|---:|---:|
| Relay | 6 | $5.75 | $34.50 | $6.68 | $40.08 |
| SO-239 jack | 4 | $6.40 | $25.60 | $6.40 | $25.60 |
| Screw terminal | 2 | $0.72 | $1.44 | $0.72 | $1.44 |
| Varistor | 4 | $0.22 | $0.88 | $0.23 | $0.92 |
| Capacitor | 4 | $0.46 | $1.84 | $0.35 | $1.40 |
| Diode | 6 | $0.24 | $1.44 | $0.24 | $1.44 |
| LED | 3 | $0.21 | $0.63 | $0.21 | $0.63 |
| Resistor | 3 | $0.10 | $0.30 | $0.10 | $0.30 |
| **Total** | **32** | | **$66.63** | | **$71.81** |

### If the relay is out of stock

Buy the Omron **G2RL-1-E DC12**. It has the same pins and rating. Don't use the relay names in the original KiCad files (AZ850, FTR-F1CA). They are not the 16 A relay the designer fitted.

## 3. Other things you need

These are not in the parts files:

- A metal box. The front panel drawing is `hardware/original/ant-sw-04-front-xl.dxf`. It is drawn for the full 12-antenna panel.
- M3 screws, nuts and spacers for the jacks and board. Measure the spacer length with a jack in hand.
- Short pieces of heavy solid wire to join the jack center pins to the board.
- A 12 V DC supply. Each selected antenna draws about 75 mA.

## Choose one control connector

The corner of the board takes **screw terminals or an RJ12 jack, not both**. They use the same space. The parts files include screw terminals, as in the designer's photos.

The terminals are marked `+ + 3 2 1 -`. Connect 12 V to `+` and `-`. To select an antenna, connect its number to `-`.

If you want RJ12, leave out K1 and K2 and try Amphenol **87180-066LF** (Mouser 649-87180-066LF, DigiKey 609-1057-ND). **Its fit has not been checked against this board**, so compare its datasheet first. The jack that matches exactly, 54601-906WPLF, is discontinued.

## Bigger switches

Each board adds 3 antennas. For one radio:

| Antennas | Boards | SO-239 jacks | All other parts |
|---:|---:|---:|---|
| 3 | 1 | 4 | as listed |
| 6 | 2 | 7 | x 2 |
| 9 | 3 | 10 | x 3 |
| 12 | 4 (order 6) | 13 | x 4 |

For two or more radios, boards are stacked in layers and also need 4-pin headers (K3, K4) and RG-142 coax. See the [original project page](https://remoteqth.com/modular-antenna-switch.php).
