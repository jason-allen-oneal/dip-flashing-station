# Build and verification status

Last reconciled: 2026-12-24. Historical hardware checks are distinguished from offline repository checks; preparing this repository did not flash, reset, or operate the station.

## Confirmed on hardware

- **2026-12-22:** Two DIP-16 sockets and status LEDs soldered for the Mega programmer. Mega RESET suppression capacitor is permanent.
- **2026-12-22:** Steady-green ArduinoISP installed on the Mega. All 4764 flash bytes verified twice. Green indicator appearance confirmed by the builder. Steady illumination is not a watchdog or proof that the firmware remains responsive.
- **2026-12-22:** Permanent socket A detected the ATtiny85 and reflashed the existing Rainbow Meteor V5 application. A separate readback matched all 8192 flash bytes. Signature `1e930b`, fuse/lock bytes `e2 dd ff ff`, and blank 512-byte EEPROM were unchanged.
- **2026-12-23:** A later Rainbow Meteor V6 update through the Mega passed full readback and unchanged fuse/EEPROM checks. Application code and images belong to the separate lighting project and are not included here.

## Enclosure

- P4 supersedes P1-P3. It uses the corrected 33.7 mm outer LED span and has no assumed RESET access hole.
- SCAD and exported STLs have digital mesh, dimension, mounting, connector, and opening checks.
- A P4 base/lid print was started on 2026-12-22. No completion or actual fit receipt was found. Do not interpret a slicer result or design rendering as a completed physical assembly.
- ELEGOO mounting alignment, perfboard dimensions, solder clearance, fastener fit, LED alignment, and cable access still require checks on the actual unpowered build.

## Offline checks for this repository

- Patched ArduinoISP compiled for `arduino:avr:mega:cpu=atmega2560`; resulting HEX matches the recorded installed-image SHA-256 `893efd570e1f5b75f1c8fe842aaad440578755dc307a3094c020c8623b693100`.
- Enclosure validation passed with its local mesh helper, including invocation from outside the repository. See the enclosure README for its command and dependency.
- A source build and a geometric validator do not establish target programming reliability, electrical safety, or enclosure fit.

## Remaining physical checks

1. Confirm P4 print outcome and dry-fit the unpowered assembly without forcing boards or wires.
2. Verify socket B continuity and then perform a separately authorized read/program/verify test with the exact compatible target.
3. Verify any additional intended AVR variant before listing it as tested support.

The owner explicitly removed the screen requirement on 2026-12-24. A display, SD module, and standalone menu are not a backlog for this station.
