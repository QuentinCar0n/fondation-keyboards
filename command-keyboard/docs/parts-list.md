# Parts list

[Command keyboard](../README.md) · Before: [Specifications](specifications.md) · Next: [Printing](printing.md)

> Never built. No part was fitted to another. The part numbers were compared with the board files, and the prices were read on the dates shown.

[`bom.csv`](../bom.csv) holds the same list for a machine, with makers, packages and alternatives. This page is for one keyboard.

## Board parts

The factory places these parts. Prices are for one piece at JLCPCB, read on 2026-12-29. The factory sells most small parts in larger minimum quantities.

| Reference | Value | Part number | Order code | Quantity | USD each |
|---|---|---|---|---|---|
| U1 | ESP32-S3-WROOM-1-N8R2 | ESP32-S3-WROOM-1-N8R2 | [C2913204](https://jlcpcb.com/partdetail/C2913204) | 1 | 4.6566 |
| C1, C10 to C14 | 100n | CL05B104KO5NNNC | [C1525](https://jlcpcb.com/partdetail/C1525) | 6 | 0.0021 |
| C2, C3, C9 | 10u | CL10A106KP8NNNC | [C19702](https://jlcpcb.com/partdetail/C19702) | 3 | 0.0131 |
| R1, R2, R26 | 10k | 0402WGF1002TCE | [C25744](https://jlcpcb.com/partdetail/C25744) | 3 | 0.0009 |
| C4, C7 | 1u | CL05A105KA5NQNC | [C52923](https://jlcpcb.com/partdetail/C52923) | 2 | 0.0039 |
| R3, R4 | 22 | 0402WGF220JTCE | [C25092](https://jlcpcb.com/partdetail/C25092) | 2 | 0.0010 |
| JK1 to JK6, JA1 to JA4 | CPG151101S11-16 | CPG151101S11-16 | [C41430893](https://jlcpcb.com/partdetail/C41430893) | 10 | 0.0448 |
| R5 to R14, R18 to R20 | 1k | 0402WGF1001TCE | [C11702](https://jlcpcb.com/partdetail/C11702) | 13 | 0.0009 |
| ENC1 | EC11E15244G1 | EC11E15244G1 | [C370970](https://jlcpcb.com/partdetail/C370970) | 1 | 2.3904 |
| R15, R16 | 2.2k | 0402WGF2201TCE | [C25879](https://jlcpcb.com/partdetail/C25879) | 2 | 0.0009 |
| R17 | 4.7k | 0402WGF4701TCE | [C25900](https://jlcpcb.com/partdetail/C25900) | 1 | 0.0010 |
| C5, C6 | 10n | CL05B103KB5NNNC | [C15195](https://jlcpcb.com/partdetail/C15195) | 2 | 0.0037 |
| J1 | TYPE-C-31-M-12 | TYPE-C-31-M-12 | [C165948](https://jlcpcb.com/partdetail/C165948) | 1 | 0.1866 |
| U2 | USBLC6-2SC6 | USBLC6-2SC6 | [C7519](https://jlcpcb.com/partdetail/C7519) | 1 | 0.1663 |
| R21, R22 | 5.1k | 0402WGF5101TCE | [C25905](https://jlcpcb.com/partdetail/C25905) | 2 | 0.0008 |
| U3 | TLV75901PDRVR | TLV75901PDRVR | [C544759](https://jlcpcb.com/partdetail/C544759) | 1 | 0.2218 |
| C8 | 4.7u | CL10A475KO8NNNC | [C19666](https://jlcpcb.com/partdetail/C19666) | 1 | 0.0114 |
| R23 | 39k | 0402WGF3902TCE | [C25783](https://jlcpcb.com/partdetail/C25783) | 1 | 0.0012 |
| R24 | 8.2k | 0402WGF8201TCE | [C25924](https://jlcpcb.com/partdetail/C25924) | 1 | 0.0011 |
| U4 | SN74AHCT1G125DBVR | SN74AHCT1G125DBVR | [C7484](https://jlcpcb.com/partdetail/C7484) | 1 | 0.1330 |
| R25 | 330 | 0402WGF3300TCE | [C25104](https://jlcpcb.com/partdetail/C25104) | 1 | 0.0010 |
| D1 to D4 | SK6812MINI-E | SK6812MINI-E | [C5149201](https://jlcpcb.com/partdetail/C5149201) | 4 | 0.0804 |

Sum of one set at these prices: 8.63 USD for 60 parts, 22 different. Every order code opens the named part.

**Replacements.** The LCSC shop had 0 of C15195 and 20 of C19702 on 2026-12-28. JLCPCB showed millions of both on 2026-12-29. If one is missing:

| Instead of | Use | Difference |
|---|---|---|
| C15195, 10 nF | [C60133](https://jlcpcb.com/partdetail/C60133), YAGEO CC0402KRX7R9BB103 | None in value, voltage or size. 0.0022 USD |
| C19702, 10 uF 10 V | [C96446](https://jlcpcb.com/partdetail/C96446), Samsung CL10A106MA8NRNC | 25 V, 20% tolerance. 0.0244 USD |

The regulator C544759 had the smallest stock, 1,257 pieces. For the other parts no second source was checked. Do not replace the lights, the sockets or the encoder without a new check of the footprint.

## Mechanical parts

| Part | Exact size | Quantity | Where | Price | Date |
|---|---|---|---|---|---|
| Base | [`base.3mf`](../print/base.3mf), white PETG, 94 g | 1 | You print it | 1.88 USD, if PETG costs 20 USD per kg | 2026-12-28 |
| Knob | [`knob.3mf`](../print/knob.3mf), white PETG, 4.5 g | 1 | You print it | 0.09 USD, same rule | 2026-12-28 |
| White caps | [`keycaps-white-x6.3mf`](../print/keycaps-white-x6.3mf), resin | 6 | You or a print shop | Not known | |
| Frosted caps | [`keycaps-frosted-x4.3mf`](../print/keycaps-frosted-x4.3mf), clear resin | 4 | You or a print shop | Not known | |
| Switch | Gateron G Pro 3.0 White, linear, clear top, 3 pins, two-stage version | 10 | [KBDfans](https://kbdfans.com/products/gateron-g-pro-3-0-white-switches) | 10.85 USD for 35 | 2026-12-28 |
| Steel bar | 16 x 16 x 130 mm | 1 | [Zoro, 5/8 inch bar](https://www.zoro.com/zoro-select-cold-rolled-bar-csq1018625-108/i/G215771235/) | 6.10 USD for one cut piece. **Confirm the length sold and the cutting** | 2026-12-28 |
| Screw | M3 x 6, button head, ISO 7380-1, black, M07150.030.0006 | 6 | [Zoro](https://www.zoro.com/zoro-select-m3-050-socket-head-cap-screw-button-black-oxide-steel-6-mm-length-100-pk-m071500300006/i/G2651997) | 4.29 USD for 100, read in a search result | 2026-12-29 |
| Insert | CNC Kitchen TC-M3x3.0: M3, 3.0 mm long, 4.6 mm outside, for a 4.0 mm hole | 6 | [3DJake](https://www.3djake.com/cnc-kitchen/threaded-inserts-m3-short) or [Prusa](https://www.prusa3d.com/product/threaded-inserts-m3-short-100-pcs/) | 9.33 USD without VAT, or 10.99 USD, for 100 | 2026-12-29 |
| Foot | Round, adhesive, 10 mm wide, 3 mm high. Candidate: Ettinger 17.52.108, 3.2 mm high | 4 | [Farnell](https://uk.farnell.com/ettinger/17-52-108/bumper-adhesive-round-10mm-black/dp/2494553) | USD price not known. **Not confirmed**: the page did not answer | 2026-12-29 |
| Insulating tape | 16 mm wide or more. Candidate: Olimex KAPTON-TAPE20MM | 1 roll | [DigiKey](https://www.digikey.com/en/products/detail/olimex-ltd/KAPTON-TAPE20MM/19204413) | USD price not known | 2026-12-29 |
| Double-sided adhesive | For the bar. Not chosen | 1 | Not sourced | Not known | |
| USB-C cable | USB 2.0, **with data**, SparkFun CAB-16905 | 1 | [SparkFun](https://www.sparkfun.com/usb-2-0-type-c-cable-1-meter.html) | 6.50 USD | 2026-12-29 |

Three limits that matter:

- **Screws: never longer than 6 mm.** The insert hole ends 6.5 mm below the board. A 6 mm screw reaches 4.4 mm into it, calculated.
- **Inserts: at most 5.5 mm long, for a 4.0 mm hole.** The common "M3 x 5.7" insert is too long.
- **Feet: at most 10.2 mm wide.** The recess is 10.4 mm wide and 1 mm deep.

### Alternatives

| Part | Other choice | Effect |
|---|---|---|
| White caps | 6 DSA 1u caps, [Adafruit 4999](https://www.adafruit.com/product/4999), 5.95 USD for 10 on 2026-12-28 | Smaller top, no icon |
| Frosted caps | 4 translucent caps, [Adafruit 4956](https://www.adafruit.com/product/4956), 4.95 USD for 10 on 2026-12-28 | The shop does not name the shape |
| Switch | Gateron Pro 3.0 Red, 5 pins, [CannonKeys](https://cannonkeys.com/products/gateron-pro-3-0-red-linear-switch), 8.64 USD for 36 on 2026-12-28 | Two more pins hold it upright. The red stem may tint the lit caps |

No combination was tried. They are chosen from the MX format in the shop pages.

## Tools

- FDM printer with a bed of 160 x 100 mm or more, and access to a resin printer or a print shop
- Soldering iron with adjustable heat and an insert tip for M3
- Hex key for the screws. The M3 size in ISO 7380-1 is 2 mm, but the Zoro page says 2.5 mm: check yours
- Multimeter with a continuity test
- 5 V supply with an adjustable current limit, and two thin probes or clips
- Caliper, fine file or sandpaper for the panel tabs, wrist strap
- Solder and a normal tip, if you solder the encoder yourself
- Switch puller and keycap puller, useful for repair
- For the test plan only: a USB-C current meter that shows peaks, and a force gauge up to 30 N

## Cost summary

Calculated from prices of 2026-12-28, for one keyboard with **shop caps**. The price of the resin caps is not known.

| You make | Assembled board, without the bare board | Switches, caps, plastic, bar | Known total each |
|---|---|---|---|
| 1 | 107.68 USD | 16.72 USD | 124.40 USD |
| 10 | 19.46 USD | 16.72 USD | 36.18 USD |
| 100 | 10.58 USD | 14.64 USD | 25.22 USD |

The factory asks fixed fees of about 86 USD for each order, for setup, stencil and part types. It assembles at least two boards, so the first line pays for two.

Switches and caps are counted as a share of a pack. For one keyboard you must buy whole packs: about 29.80 USD instead of 16.72 USD, so about 137.50 USD in total.

**Not included:** the bare blue board with gold finish, shipping, customs, tax, screws, inserts, feet, tape, adhesive, cable, your work, printer time, bad parts and radio certification. This is not a quote.
