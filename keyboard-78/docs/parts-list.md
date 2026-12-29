# Parts list, 78-key keyboard

> **Status: never built.** The list follows the design files. No order was ever placed with it.

[Overview](../README.md) · [Specifications](specifications.md) · [Board](board.md) · [Printing](printing.md) · [Assembly](assembly.md)

[`bom.csv`](../bom.csv) is the source for prices and links. `quantity` is the need for one keyboard. `buy_quantity` is what the price covers, because shops and the board factory have minimum orders.

Prices are in US dollars, without freight, duty or tax. They were read on 2026-12-28, or on 2026-12-29 where marked. Read them again before you buy.

- `seen`: read on the shop page
- `search extract`: shown by a search engine, page not opened or refused
- `estimated`: calculated
- `not found`: searched, no usable result

## On the board

Two boards are the minimum for assembly, so most lines cover two.

| Part | Exact number | LCSC / JLCPCB | Need | Buy | Price | Status |
|---|---|---|---|---|---|---|
| Bare board, 296.3 x 119.4 x 1.0 mm | [factory files](../factory) | | 1 | 5 | 70 | estimated |
| Assembly, parts side | Standard assembly | | 1 | 2 | 87 | seen |
| Key switch SK1 to SK78 | Kailh CPG1316S01D02 | C42372112 | 78 + 8 spare | 170 | 127.50 | seen |
| Radio module U1 | Raytac MDBT50Q-1MV2 | not stocked | 1 | 3 | 28.80 | seen |
| Dial sensor U4 | AS5600-ASOM | C79815 | 1 | 3 | 8.27 | seen |
| Diode D1 to D78 | 1N4148WT-7, SOD-523 | C83482 | 78 | 170 | 11.92 | seen |
| USB-C socket J1 | TYPE-C-31-M-12 | C165948 | 1 | 5 | 0.87 | seen |
| USB protection U2 | USBLC6-2SC6 | C7519 | 1 | 5 | 0.84 | seen |
| Charger U3 | MCP73831T-2ACI/OT | C424093 | 1 | 3 | 2.31 | seen |
| Fuse F1 | Littelfuse 0805L050WR | C207022 | 1 | 5 | 0.71 | seen |
| Reset button SW2 | Omron B3U-1000P | C231329 | 1 | 5 | 0.81 | seen |
| Battery socket J2 | JST SM02B-SURS-TF | C566239 | 1 | 5 | 1.48 | seen |
| Power switch SW1 | C&K PCM12SMTR | C221841 | 1 | 3 | 3.83 | seen |
| Dial transistor Q1 | AO3401A | C15127 | 1 | 5 | 0.40 | seen |
| Resistors, capacitors, charge LED | below | below | 17 | allowance | 3.00 | estimated |

Small parts:

| Reference | Value | Exact number | LCSC |
|---|---|---|---|
| C1, C2, C3, C6, C7 | 4.7 uF, 0603 | Samsung CL10A475KO8NNNC | C19666 |
| C4, C5, C9 | 100 nF, 0402 | Samsung CL05B104KO5NNNC | C1525 |
| C8 | 1 uF, 0402 | Samsung CL05A105KA5NQNC | C52923 |
| R1, R2 | 5.1k, 0402 | UNI-ROYAL 0402WGF5101TCE | C25905 |
| R3 | 10k, 0402 | UNI-ROYAL 0402WGF1002TCE | C25744 |
| R4 | 1k, 0402 | UNI-ROYAL 0402WGF1001TCE | C11702 |
| R5 | 100k, 0402 | UNI-ROYAL 0402WGF1003TCE | C25741 |
| R6, R7 | 4.7k, 0402 | UNI-ROYAL 0402WGF4701TCE | C25900 |
| D79 | amber LED, 0603 | Everlight 19-217/S2C-AL2M2VY/3T | not looked up |

Notes:

- **Fuse:** the board file says 0805L050YR. The letters Y and W only give the reel size (4000 or 3000). Hold current, trip current and voltage are the same. Buy WR.
- **Switch:** only the `S` version (surface mount) fits. It can only be soldered by reflow. Kailh advises storage for about 6 months at most before soldering.
- **Switch source:** first look at [C42372112](https://jlcpcb.com/partdetail/Kailh-CPG1316S01D02/C42372112) in the JLCPCB library. The page shows neither stock nor price without an account. If it is out of stock, buy at [modulo.industries](https://modulo.industries/product/pg1316s-switch/) and [send the switches to the factory](board.md#3-consigned-parts).
- **Shortages seen on 2026-12-28:** the module had 2 left at SparkFun, 50 at a Tindie shop, 0 at LCSC and Adafruit. The power switch had 0 at LCSC. The sensor had 122 at LCSC.
- **Other power switch:** MSK12C02 is cheap and in stock, but needs another footprint. It does not fit this board.

## Case, caps and hardware

| Part | Exact number | Need | Buy | Price | Status |
|---|---|---|---|---|---|
| Tray, frame, strip cover, knob in black MJF nylon | [print files](../print/case) | 1 set | 1 | 27.80 | estimated |
| 78 keycaps | [print files](../print/keycaps) | 78 | 78 | 25.00 | estimated |
| Legends, white decal sheet | made to order | 1 | 1 | 66.99 | seen |
| Spring steel wire, 0.81 mm | K&S 501, 0.032 in x 36 in | about 0.5 m | 4 pcs | 3.79 | seen |
| Tinned copper wire, 0.51 mm | 24 AWG bus wire | about 0.3 m | 100 ft | 10.00 | search extract |
| Flat head screws | M2 x 5, DIN 965 or ISO 7046 | 18 | 20 | 9.18 | estimated from M2 x 4 |
| Adhesive feet, 7.9 x 2.2 mm | 3M SJ5302 | 9 | 10 | 1.20 | seen |
| Magnet, 6 x 2.5 mm, **diametric** | Radial Magnets 9042 | 1 | 2 | 1.60 | seen |
| Battery | Protected cell, 4 to 4.5 mm thick: **not sourced yet**. The price is for a 501535, which has no room to swell | 1 | 1 | 10.59 | seen |
| Battery lead | JST 02SUR-32S housing with wires | 1 | 1 | 3.00 | search extract |

- **Screws:** the case has 18 screw holes. Older lists said ten M2 x 4 screws and ten heat-set inserts. M2 x 4 would hold only about 1 mm of plastic. M2 x 5 holds about 2 mm (calculated). The holes are 1.7 mm wide and the frame is 3 mm high, so **no heat-set insert fits**. The screws cut their own thread.
- **Screw price:** the only dollar price is for M2 x 4. RS lists 100 pieces of M2 x 5 as [1795668](https://uk.rs-online.com/web/p/machine-screws/1795668), 5.46 GBP, search extract of 2026-12-29.
- **Magnet:** the poles must be on opposite sides of the round edge (diametric). Never buy 9028, which is axial. The dial would not work.

### Battery choice

The pocket is 17 x 40 x 5 mm. Choose a cell with all of these:

- One LiPo cell, 3.7 V nominal, 4.20 V charge
- **Its own protection circuit** (sold as PCM or protected)
- Maximum charge current of 100 mA or more
- At most 16 mm wide and 39 mm long with its circuit, and 4 to 4.5 mm thick if you can find one. A 5.0 mm cell has no room to swell

The cells found hold 240 to 250 mAh and are marketplace products. No test report was seen. The 501535 in `bom.csv` is exactly 5.0 mm thick. **Do not build with a 5.0 mm cell** until the pocket is deeper or the free height is measured. Type 501240 also exists, but it is 5.0 mm thick and 40 mm long, so it does not meet the limits either.

The plug may not fit, and makers do not agree on the wire order. See [battery safety](assembly.md#battery-safety).

## Tools

| Tool | Use |
|---|---|
| Multimeter | checks before power. Needed |
| Bench supply, 3.7 V with a 100 mA limit | first power-up without a battery. Needed |
| SWD probe for 1.8 V targets | loads the bootloader once. Needed |
| Fine soldering iron, solder, desoldering braid, tweezers | staples, test wires, repair |
| Thin insulated wires, or a holder with spring pins, and a breakout for the probe cable | connect the probe to TP1, TP2, TP4 and TP5, and the supply to TP6 and TP7. The probe cable does not fit the pads. Not sourced |
| Pliers, cutter for hard wire, caliper, eye protection | wires and staples |
| Small screwdriver for your screws | case |
| Epoxy or cyanoacrylate glue | magnet, and split case parts |
| Hot air station | only to change a switch |

**Probe:** a blank module runs at 1.8 V. The listed [Black Magic Probe V2.3](https://www.adafruit.com/product/3839) (74.95, seen 2026-12-29) accepts 1.7 to 5 V targets. A [SEGGER J-Link BASE](https://www.segger.com/products/debug-probes/j-link/models/j-link-base/) accepts 1.2 to 5 V. **Do not use a Raspberry Pi Debug Probe** or another probe with fixed 3.3 V signals: that is above the limit of the module pins at 1.8 V.

## Cost of one keyboard

Estimated on 2026-12-28, in US dollars, for one keyboard delivered in the United States. Recalculated on 2026-12-29 without the heat-set inserts.

| One unit, cash paid | Low | Likely | High |
|---|---|---|---|
| Nylon case | 423 | 775 | 1435 |
| Resin case | 403 | 751 | 1377 |
| Aluminium case | 660 | 1193 | 2182 |
| Part of it that is spares and leftovers | 145 | 229 | 318 |
| SWD probe, not included above | 80 | 82 | 83 |
| Space bar sample alone, not included above | 60 | 86 | 141 |

Likely total for nylon: parts and services 517, duty 90, sales tax 49, freight 118.

Assumptions:

- **Low** needs every good guess: Economic assembly and switches from the factory library. The board page advises Standard assembly, so do not plan with the low column.
- Minimum orders are paid in full: 5 boards, 2 assembled boards, 170 switches. The second assembled board is a spare.
- Duty: 35% on boards and assembly, 40% on nylon and resin, 90% on aluminium. These rates came from factory pages dated March 2026 and can change.
- Sales tax: 7.25% low, 9.75% likely, 10.75% high.
- Freight is almost all estimated. Shops show it only at checkout.
- Not included: work time, solder, glue, clear coat, a bench supply, a failed board, a second case print.

The weakest prices are the case (28 to 131 for the same volume), the freight, the board (40 to 110) and the caps (4.50 to 78).
