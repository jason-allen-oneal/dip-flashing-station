# DIP Flashing Station

A USB-connected AVR programmer built around an ELEGOO Mega 2560, two permanently wired DIP-16 sockets, and three status LEDs. It runs ArduinoISP with a steady green indicator, while AVRDUDE on the computer programs the target chip over USB.

![P4 enclosure](hardware/enclosure/Preview.png)

*Historical P4 rendering. The P5 replacement revises the external screw tabs.*

## Features

- Socket A for top-aligned DIP-8 targets, tested with the ATtiny85.
- Socket B wired for the top-aligned ATtiny24A/44A/84A DIP-14 family; target testing pending.
- Green status, yellow programming, and red error LEDs.
- 3D-printed enclosure with editable OpenSCAD source and STL files. P5 uses four KM3 x 8 countersunk closure screws and preserves the owner-confirmed P4 electronics layout; P5 physical assembly remains unverified.

Designed for 5 V-compatible AVR targets using serial ISP.

## Build and use

1. [Build and install the Mega firmware](firmware/README.md).
2. [Assemble the board and wire the sockets](hardware/BUILD.md).
3. [Print and assemble the P5 enclosure](hardware/enclosure/p5/README.md).
4. [Program a target with AVRDUDE](docs/PROGRAMMING.md).

[Build and test results](docs/STATUS.md) include the firmware checksum and hardware checks.

## Handling chips

**Unplug USB before changing chips, and populate only one socket at a time.** Keep the target disconnected from its application circuit and other power supplies. Follow the socket contact map: A16 is +5 V, while B16 is GND.

## Files

```text
firmware/            ArduinoISP source, steady-green patch, and build instructions
hardware/BUILD.md    Parts list, wiring, and assembly
hardware/enclosure/  OpenSCAD, STLs, fit gauges, and geometry checks
docs/                Programming guide and test results
```

## Licensing

See [third-party notices](THIRD_PARTY.md). A project-wide license has not been selected for the original documentation and enclosure design.
