# Mega programmer firmware

`ArduinoISP/ArduinoISP.ino` is the station's steady-green version of ArduinoISP.
It serves a computer running AVRDUDE over serial at **19200 baud**, using
`stk500v1`. This firmware is for the current USB-connected Mega ISP station.

## What changed

- D9 goes HIGH after the normal programming/error LED startup pulses.
- The stock breathing heartbeat is removed.
- D8 error and D7 programming indications are unchanged.

**Steady green is not a liveness indicator.** It does not prove that the target,
wiring, or a programming operation is working.

The untouched original sketch and its BSD 3-Clause notice are retained under
`upstream/ArduinoISP/`. `steady-green.patch` documents the complete change from
that original to `ArduinoISP/ArduinoISP.ino`. The active sketch keeps the
original copyright header and adjacent license.

## Build without touching hardware

From the repository root, with Arduino CLI on `PATH` and the Arduino AVR Boards
core installed:

```bash
arduino-cli core install arduino:avr@1.8.8
BUILD=$(mktemp -d)
arduino-cli compile \
  --fqbn arduino:avr:mega:cpu=atmega2560 \
  --jobs 2 \
  --build-path "$BUILD" \
  firmware/ArduinoISP
sha256sum "$BUILD/ArduinoISP.ino.hex"
```

Core installation downloads the toolchain if needed. The compile command does
not select a serial port or upload to a board. Its temporary directory contains
local build output, not source; remove it when no longer needed.

### Verified build

The repository sketch was compiled offline on December 24, 2026 with:

- Arduino CLI 1.5.1; the same source/patch also reproduced the image with CLI 1.4.1.
- Arduino AVR Boards `arduino:avr` 1.8.8.
- Arduino AVR GCC `7.3.0-atmel3.6.1-arduino7`.
- Board FQBN `arduino:avr:mega:cpu=atmega2560` (Mega 2560, 16 MHz).

Result: **4764 flash bytes and 476 bytes of static RAM**, with an exact Intel HEX
file match to the image installed and read-verified on the station on December
22, 2026. No hardware was opened or written during this repository verification.

Expected HEX SHA-256:

```text
893efd570e1f5b75f1c8fe842aaad440578755dc307a3094c020c8623b693100
```

Exact matches require the same source and toolchain; other core/toolchain
versions may produce different bytes. No HEX, ELF, object files, or bootloader
images are distributed in this repository.

## Source provenance

- Original ArduinoISP: Copyright (c) 2008-2011 Randall Bohn.
- Upstream reference: [arduino/arduino-examples, ArduinoISP](https://github.com/arduino/arduino-examples/blob/main/examples/11.ArduinoISP/ArduinoISP/ArduinoISP.ino).
- Original source SHA-256: `9d6318e03dce7c12825fed3abe82a6c8a6d16842d2b38d64b278c37844d011e2`.
- Steady-green source SHA-256: `fac353593492e7bffd328230298f8335ce044eb5e29a9a000251bd998c3d905e`.
- Patch SHA-256: `98c6987a44852b0af07c8795c1fbe6652e0058772d75e415c6b456db6d71446e`.

The copied original is the preserved bench source, not a claim that upstream's
current main branch is byte-identical. Reapplying `steady-green.patch` from this
directory to an untouched copy of `upstream/ArduinoISP` reproduces the active
sketch.

ArduinoISP's BSD notice does not relicense its dependencies. Builds also link
Arduino AVR core code (LGPL-2.1-or-later) and SPI library code (GPL-2.0 or
LGPL-2.1, as offered by its notices). Those dependencies are obtained through the
Arduino board package and retain their own copyright and licensing terms.
