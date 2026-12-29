# Security

## Report a problem in private

Use GitHub's [private vulnerability report](https://github.com/QuentinCar0n/fondation-keyboards/security/advisories/new). Do not open a public issue for a security problem. No email address is needed.

Please say which keyboard, which file or commit, and how to reproduce the problem. This is a spare-time project, so there is no promised response time.

## What counts

- **Firmware:** pairing without the owner's action, keys sent to the wrong computer, code that runs from a radio or USB message.
- **Electrical safety:** a fault that can overheat a part, the USB port or the battery. Report it in private if somebody may already have built the board. Otherwise a normal [design review issue](https://github.com/QuentinCar0n/fondation-keyboards/issues/new/choose) is better, because more people see it.

## What to know

- Only the newest design release is maintained.
- Nobody has built or attacked either keyboard, so no security claim is made.
- Both keyboards pair over Bluetooth without a code on a screen. A person near you at the moment of pairing could interfere. Pair in a place that you trust.
- A keyboard can send any key to your computer. Load only firmware that you built yourself or whose source you trust.
