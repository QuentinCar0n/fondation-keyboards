# User manual

[Command keyboard](../README.md) · Before: [Firmware](firmware.md) · Problems: [Troubleshooting](troubleshooting.md)

> Never built. This manual describes what the program should do. It has not been tried on a real keyboard.

![Key map: six command keys in front, four agent keys and the dial behind](images/key-map.svg)

## Know this first

- The keyboard needs its **USB-C cable for power**. It has no battery.
- Commands go over **Bluetooth**, even when the cable is in your computer.
- It sends keyboard shortcuts. **An app must be set to react to them.** No app does so by default today.
- The agent lights stay off until a program sends them. No such program is in this repository.

## Start and pair

1. Connect the USB-C cable to your computer or to a 5 V USB charger. Do not touch the keys while you do it.
2. The four agent lights pulse white slowly. The keyboard is ready to pair.
3. On your computer, open the Bluetooth settings. Choose **Clavier Fondation**.
4. Accept. There is no code to type.
5. The white pulse stops. Check that **your** computer shows the keyboard as connected.

Pair at once: while the lights pulse, any computer nearby can take the keyboard.

Next time, connect the power and wait. The keyboard should connect again alone.

## The controls

From left to right, seen from your side:

| Front row | Printed label | Meaning | Shortcut |
|---|---|---|---|
| 1, with a small bar to feel | Accepter | Accept | Ctrl + Option + Shift + F13 |
| 2 | Continuer | Continue | Ctrl + Option + Shift + F16 |
| 3 | Dictée | Dictate | Ctrl + Option + Shift + F17 |
| 4 | Chat suivant | Next chat | Ctrl + Option + Shift + F18 |
| 5 | Arrêter | Stop | Ctrl + Option + Shift + F19 |
| 6 | Refuser | Refuse | Ctrl + Option + Shift + F20 |

| Rear row | Meaning | Sends |
|---|---|---|
| 1 to 4 | Go to agent 1 to 4 | Ctrl + Option + Shift + 1 to 4 |
| Dial, turn | Scroll | Mouse wheel |
| Dial, push | Go to the end | Ctrl + Option + Shift + End |

On Windows and Linux, Option is Alt. One press gives one command. Holding a key does not repeat it.

## Teach an app the shortcuts

1. Open the shortcut settings of your app, or of a tool that starts actions from shortcuts.
2. Click the field for a new shortcut. Press the key on the keyboard.
3. Repeat for each key. Do not give one shortcut to two actions.

**Take care with Accept.** Use it only with an app that shows you the request first and asks again for a risky one. A press reaches the app that listens, even if you look at something else.

## The agent lights

| Light | Meaning |
|---|---|
| Off | No agent, or no recent news |
| Blue, breathing | Working |
| Amber, blinking | Waiting for you |
| Green | Finished |
| Red | Stopped |
| All four pulse white | Ready to pair |

The lights go off when the computer sends nothing for 10 seconds. Off does not mean "finished".

Blinking and breathing help if you do not see the colours well. Green and red are both steady, so look for the number of the agent on the screen too.

## Use another computer

The keyboard remembers one computer.

1. **Close every app that reacts to Accept or Refuse.** The gesture sends both commands.
2. Hold **Accept** and **Refuse**, the first and last keys of the front row, for 5 seconds.
3. The lights pulse white. The old computer is forgotten.
4. On the old computer, delete "Clavier Fondation" from the Bluetooth list.
5. Pair the new one.

## Care

- Unplug USB before you clean. Use a dry or slightly damp cloth. No spray and no solvent.
- Keep liquids away. The board is open around the keys.
- Pull a cap or a switch straight up, with a puller, with USB unplugged.
- Your computer may show a battery at 100%. Ignore it.
- Unplug the keyboard and do not use it again if it smells, gets hot or shows damage.
