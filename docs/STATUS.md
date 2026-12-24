# Build and test results

## Hardware

- **Mega firmware:** Steady-green ArduinoISP installed on December 22, 2026; all 4764 flash bytes verified twice.
- **Socket A / ATtiny85:** Programming and a separate full 8192-byte flash comparison passed. Signature `1e930b`, fuse/lock bytes `e2 dd ff ff`, and the blank 512-byte EEPROM were unchanged.
- **Application update:** A subsequent ATtiny85 firmware update on December 23 passed the same full readback and fuse/EEPROM checks.
- **P4 enclosure:** Printed and confirmed to fit the assembled station by the builder on December 24, 2026.

Socket B and other AVR variants have not yet been programming-tested.

## Firmware build

The patched sketch builds for `arduino:avr:mega:cpu=atmega2560` and reproduces the installed image:

```text
SHA-256: 893efd570e1f5b75f1c8fe842aaad440578755dc307a3094c020c8623b693100
Flash:   4764 bytes
RAM:     476 bytes
```

See the [firmware instructions](../firmware/README.md) for toolchain versions and build commands.

## Enclosure geometry

The STL validator passes checks for closed mesh edges, dimensions, mounting features, connector reliefs, and socket/LED openings. See the [enclosure guide](../hardware/enclosure/README.md#mesh-validation) to run it.
