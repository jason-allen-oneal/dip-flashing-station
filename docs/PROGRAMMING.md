# Using the station

The computer sends an AVRDUDE programming session to ArduinoISP on the Mega. The Mega's USB bootloader and the socket's ISP protocol are different interfaces.

- **Target chip through the station:** `-c stk500v1 -b 19200`, with the exact target part (`-p t85` for ATtiny85).
- **Replacing the Mega sketch itself:** Mega 2560 bootloader, normally `-c wiring -b 115200 -p atmega2560`. This is not a target programming command. See [firmware build notes](../firmware/README.md).

## 1. Prepare the unpowered station

1. Unplug USB. Keep the target disconnected from its finished circuit, battery, regulator, and any second supply.
2. Inspect the socket wiring and capacitors against the [build guide](../hardware/BUILD.md).
3. Insert exactly one supported chip, top-aligned at the notched end of the correct socket. Empty the other socket.
4. Connect Mega USB. Close any serial monitor before AVRDUDE uses the port.

The permanent 10 uF capacitor belongs between **Mega RESET and GND**, not between target RESET/D10 and ground. Leave it in place for ordinary target programming.

## 2. Identify the Mega's USB port

On Linux, inspect `arduino-cli board list` and `ls -l /dev/serial/by-id/` with the Mega unplugged and connected. Use the verified by-ID path when available. Do not guess `/dev/ttyACM0` or select the first serial device. A USB identity identifies the Mega, not the chip in its socket.

The commands below assume AVRDUDE 8 with its matching configuration is available as `avrdude`. Arduino installations may require its full executable path and `-C /path/to/avrdude.conf`. Do not combine an executable and config from different versions.

## 3. Read the ATtiny85 before writing

These commands are **read-only**. They do not authorize a subsequent write. Run in Bash and enter the actual verified Mega path when prompted:

```bash
read -r -p 'Verified Mega serial path: ' PORT
READBACK=$(mktemp -d)
printf 'Private readback directory: %s\n' "$READBACK"
ISP=(avrdude -N -p t85 -c stk500v1 -P "$PORT" -b 19200)
"${ISP[@]}" -n -A \
  -U signature:r:"$READBACK/signature":r \
  -U lfuse:r:"$READBACK/lfuse":r \
  -U hfuse:r:"$READBACK/hfuse":r \
  -U efuse:r:"$READBACK/efuse":r \
  -U lock:r:"$READBACK/lock":r \
  -U flash:r:"$READBACK/flash":r \
  -U eeprom:r:"$READBACK/eeprom":r
```

Require a successful exit, signature `1e930b`, 8192 flash bytes, and 512 EEPROM bytes. Stop on connection errors, wrong signature, or unexpected state. Do not add `-F`, `-V`, or automatic retries.

- A **factory-configured blank ATtiny85** has low/high/extended/lock bytes `62 df ff ff`, with all flash and EEPROM bytes `ff`.
- Our existing 8 MHz lighting chip has `e2 dd ff ff`, **nonblank flash**, and blank EEPROM. It is not a factory chip, and its first-use setup must not be repeated.
- `F_CPU=8000000UL` in an application build does not configure hardware clock fuses. Factory configuration is different. Fuse choices are application-specific; this repository has no automatic fuse writer.

Inspect the bytes with `od -An -tx1 "$READBACK/signature"` and the corresponding fuse files. Use `wc -c "$READBACK/flash" "$READBACK/eeprom"` for lengths. Merely recognizing the signature does not identify the installed application.

For a trusted ATtiny85 flash-only HEX beginning at address zero, compare the whole device, including erased trailing space:

```bash
avr-objcopy -I ihex -O binary --gap-fill 0xff --pad-to 8192 \
  known-current.hex "$READBACK/expected.bin"
cmp "$READBACK/expected.bin" "$READBACK/flash"
```

Use the actual trusted application file, not the literal placeholder. Keep readbacks private and outside the repository.

## 4. Flash only a known, replaceable application

This step **erases/replaces the target application**. A normal chip erase can also erase EEPROM; retain a backup and stop for an explicit preservation plan if EEPROM contains data you need. Do not use this on an unknown or locked target. Confirm the same chip, port, expected fuse state, and correct chip/clock application build before proceeding.

For a separately approved **ATtiny85 flash-only** update, in the same Bash session, with the actual application named `project.hex`:

```bash
"${ISP[@]}" -U flash:w:project.hex:i && \
  "${ISP[@]}" -U flash:v:project.hex:i
```

Leave fuses and lock settings unchanged. No target HEX is supplied here: the programmer's Mega HEX is **not** an ATtiny application. If any command fails after writing begins, stop and inspect the result rather than blindly repeating it.

Repeat step 3 in a **new** readback directory after the write. Compare all 8192 flash bytes against the new application and confirm signature, fuses, lock byte, and EEPROM state against the preflight. Matching bytes verify installation, not the application's physical behavior.

Unplug USB before removing or swapping a chip. Never populate both sockets.

## Updating the station's Mega firmware

Normal target use does not require reloading ArduinoISP. Build the patched sketch in [firmware/](../firmware/README.md) first; the original upstream sketch restores a breathing LED.

For the initial build, install and verify the Mega sketch with both sockets empty **before** fitting the 10 uF RESET capacitor. For the existing station with that capacitor soldered in place, bootloader auto-reset may not work. Its prior update used a supervised manual RESET press at upload start, exact USB identity/image checks, Mega `wiring`/115200 settings, and verification. Do not remove soldered components or start repeated uploads as a generic troubleshooting step.

For an **initial Mega setup only**, after compiling the patched sketch using the firmware guide, with the same Bash `BUILD` directory still present, both sockets empty, no target wiring, and no RESET capacitor yet:

```bash
read -r -p 'Verified Mega serial path: ' PORT
arduino-cli upload \
  --fqbn arduino:avr:mega:cpu=atmega2560 \
  --port "$PORT" --input-dir "$BUILD" --verify \
  firmware/ArduinoISP
```

This replaces the **Mega's** sketch. Require upload and verification success before unplugging USB and adding the fixture wiring and RESET capacitor. This is not needed for each new target chip and is not an unattended update procedure for the existing soldered station.

## References

- [Arduino as ISP](https://docs.arduino.cc/built-in-examples/arduino-isp/ArduinoISP/).
- [AVRDUDE 8 manual](https://avrdudes.github.io/avrdude/8.0/avrdude.html).
- [Microchip ATtiny25/45/85 datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-2586-AVR-8-bit-Microcontroller-ATtiny25-ATtiny45-ATtiny85_Datasheet.pdf).
