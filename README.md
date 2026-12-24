# DIP Flashing Station

A USB-connected AVR programmer built around an ELEGOO Mega 2560, two permanently wired DIP-16 sockets, and three status LEDs. Based on ArduinoISP, with a steady green indicator instead of its breathing heartbeat.

**No screen, SD card, or standalone firmware selector is part of this build.** A computer supplies the target HEX file and runs AVRDUDE over USB.

![P4 enclosure design preview](hardware/enclosure/Preview.png)

*Design rendering, not a photograph of a fit-tested assembly. LED colors and component placement in the preview are illustrative.*

## Start here

1. [Build guide, parts, and socket wiring](hardware/BUILD.md).
2. [Programmer source and offline build](firmware/README.md).
3. [Programming workflow and safety checks](docs/PROGRAMMING.md).
4. [P4 printable enclosure and assembly notes](hardware/enclosure/README.md).
5. [Verification status and remaining checks](docs/STATUS.md).

## What works

- The Mega runs the steady-green ArduinoISP build, with D7 programming and D8 error indicators.
- Socket A has programmed an ATtiny85, including an independent full 8192-byte flash comparison with unchanged fuses and EEPROM.
- The firmware rebuild reproduces the installed image's SHA-256 digest.
- P4 includes editable OpenSCAD source, base/lid STLs, fit gauges, and a digital geometry validator.

## What is not verified

- Socket B and the other intended AVR variants have not been physically programming-tested.
- Enclosure print completion and physical fit are not confirmed. Check the gauges and actual board/wire clearances before assembly.
- This is not a universal DIP programmer. The current wiring is for compatible low-voltage serial-ISP AVR families, not arbitrary microcontrollers, EEPROMs, or high-voltage programming.

## Safety rules

**Unplug USB before inserting or removing a chip. Populate only one socket at a time.** Both sockets share signals and power. Keep the target isolated from batteries, application circuits, and other supplies. Socket A contact 16 is +5 V; socket B contact 16 is GND: never join them by matching contact numbers.

Use the exact chip's datasheet and AVRDUDE part identifier. Never force a signature mismatch, disable verification, or casually change clock, RESET, SPI-enable, or lock settings.

## Repository layout

```text
firmware/           Patched ArduinoISP, original source, patch, and build notes
hardware/BUILD.md  Parts, dual-socket wiring, LEDs, and assembly checks
hardware/enclosure/ P4 OpenSCAD, STLs, previews, and geometry validation
docs/              Programming instructions and verified status
THIRD_PARTY.md     Source attribution and license boundaries
```

This repository packages the station, not its lighting projects. Target application images, private device dumps, printer credentials, photos from the workbench, and machine-specific G-code are not included.

See [third-party notices](THIRD_PARTY.md). No project-wide open-source license has been selected for the original station documentation or enclosure files.
