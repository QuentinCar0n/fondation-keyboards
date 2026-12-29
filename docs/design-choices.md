# Design choices

Each choice has a reason and a cost. None of them has been confirmed on a built unit.

## Both keyboards

| Choice | Reason | Cost |
|---|---|---|
| Our own boards, cases and caps | The keyboards that inspired us are closed products. We take general ideas and copy no file, drawing or logo | Nothing here is proven yet |
| Radio modules, not bare radio chips | The antenna and its matching come ready from the maker | Larger and dearer than a chip |
| Two-layer boards | Cheap, and most factories make them | Less room for ground and wires |
| Same shortcuts on both | One app setting serves both | Unusual key combinations, which an app must learn |
| `-design` in each version | A reader must see at once that no unit exists | None |

## Command keyboard

| Choice | Reason | Cost |
|---|---|---|
| USB-C power, no battery | Simpler and safer for a first version | One cable stays on the desk |
| Commands over Bluetooth | Works while the cable goes to a plain charger | Pairing is needed. USB sends no keys |
| MX switches in sockets | One key can be changed by hand | The sockets make the keyboard thicker |
| Visible blue board at 25 degrees | The labels stay readable behind the keys | Bare electronics near the fingers. Static discharge is not tested |
| Steel bar in the base | The calculated push that tips it rises to about 3.3 N, from about 1.6 N in the first draft | About 261 g more |
| Light only for agent states | Colour always means something | No decorative light |
| Refuse at the far right, Accept at the far left | A slip does not turn one into the other | None known |

A simpler version with six keys and no lights was also drawn. It is not published, because it has no schematic to compare with its board. The owner has not made the final choice between the two.

## 78-key keyboard

| Choice | Reason | Cost |
|---|---|---|
| Kailh PG1316S switches | They make a body of about 9 mm possible at the keys | They need reflow. No shop sells stabilisers for them |
| Steel wires under the wide caps | They replace the missing stabilisers | Hand work, and no sample has been tried |
| nRF52840 and ZMK | Low power, Bluetooth and USB in one known project | The first load needs a debug probe |
| Magnet and sensor for the dial | The knob lifts off and nothing wears | The sensor uses most of the battery in our estimate |
| Slide switch in the battery line | The cell can be cut off for assembly and transport | One more opening in the case |
| Three feet on the centre line | The calculated bending drops from 1.2 mm to 0.15 mm | None known |

The other way was a hot-swap version, about 15 mm thick. It would need a new board and a new case.

## Licences

Strongly reciprocal for the hardware (CERN-OHL-S-2.0): if you share or sell a changed version, you share its files too. MIT for the firmware, so that it mixes easily with ZMK and the Arduino core. CC BY 4.0 for the pictures and guides. [LICENSING.md](../LICENSING.md) has the details.
