# Build the Mega DIP flashing station

## Scope and current status

This is a USB-connected AVR ISP programmer built around an ELEGOO Mega 2560.
The Mega runs ArduinoISP with a steady-green ready indication. A computer still
selects the firmware and sends programming commands. The documented build is
the USB-connected station with its sockets, status LEDs and enclosure.

The permanent fixture has two **16-pin sockets**:

- **A:** top-aligned 8-pin ATtiny85. This socket has passed a real flash and
  independent full-chip readback check. Related pin-compatible devices are
  intended extensions, not individually verified support.
- **B:** top-aligned 14-pin ATtiny84A-family layout. This socket has not yet been
  tested with a target. Treat its wiring below as the recovered build netlist,
  not a successful hardware test receipt.

The two sockets share power and ISP signals. **Insert only one target, in one
socket, at a time. Disconnect USB and any other supply before inserting,
removing, rotating or moving a chip.** Neither socket is universal.

## Parts

| Part | Quantity | Notes |
| --- | --- | --- |
| ELEGOO Mega 2560 | 1 | Reserved as the station controller |
| USB data cable for the Mega | 1 | Current power and computer connection |
| DIP-16 socket, 7.62 mm row spacing | 2 | A holds DIP-8; B holds DIP-14, both top-aligned |
| Perfboard and insulated hookup wire | As needed | P4 assumes a 50 x 70 mm board; confirm actual dimensions |
| 100 nF ceramic capacitor, marked 104 | 2 | One across each socket's VCC/GND, close to the socket |
| 10 uF electrolytic capacitor | 1 | Mega RESET (+) to GND (-); already permanently fitted on our build |
| Green, red and yellow indicator LEDs | 1 each | Ready, error and programming |
| LED series resistors | 3 | One per LED; installed values were not recorded. 1 kohm is a conservative suggested value for ordinary indicator LEDs, not an as-built measurement |
| P4 enclosure base and lid | 1 each | Optional fit prototype; see [enclosure notes](enclosure/README.md) |
| Plastic-thread enclosure screws | As needed | Nominal M2.5 x 6, M2 x 5 and M2 x 12; actual pilot/head/clearance fit remains unconfirmed |

No battery, charger, regulator, relay, SD card or external target supply is part
of this fixture. Do not connect it to a complete powered product using this
5 V bare-chip wiring.

## Orientation: chip pins are not socket contact numbers

Look down from above with each socket's notch at the top. The DIP-16 socket
contacts count down the left side and back up the right side:

```text
          NOTCH
       +---U---+
     1 |       | 16
     2 |       | 15
     3 |       | 14
     4 |       | 13
     5 |       | 12
     6 |       | 11
     7 |       | 10
     8 |_______|  9
```

Place the smaller chip flush with the **top/notch end**, with its notch aligned
with the socket notch. Do not center it or place it at the bottom.

- Socket A: ATtiny85 chip pins 1, 2, 3, 4 use socket contacts 1, 2, 3, 4;
  chip pins 5, 6, 7, 8 use socket contacts 13, 14, 15, 16. Contacts 5-12 are
  unused.
- Socket B: ATtiny84A chip pins 1-7 use socket contacts 1-7; chip pins 8-14
  use socket contacts 10-16. Contacts 8 and 9 are unused.

## Permanent wiring netlist

Numbers prefixed A/B below are **DIP-16 socket contacts**, not target chip pins.
The chip-pin columns make the top alignment explicit.

| Mega signal | Socket A contact | ATtiny85 chip pin | Socket B contact | ATtiny84A chip pin |
| --- | --- | --- | --- | --- |
| 5V | A16 | 8 VCC | B1 | 1 VCC |
| GND | A4 | 4 GND | B16 | 14 GND |
| D10 target RESET | A1 | 1 RESET | B4 | 4 RESET |
| D51 MOSI | A13 | 5 PB0/MOSI | B7 | 7 PA6/MOSI |
| D50 MISO | A14 | 6 PB1/MISO | B10 | 8 PA5/MISO |
| D52 SCK | A15 | 7 PB2/SCK | B11 | 9 PA4/SCK |

Fit a 100 nF capacitor across **A16-A4**, and another across **B1-B16**.
These ceramics are nonpolar. Keep their leads short and insulated from adjacent
contacts. The socket signals are shared; do not load both sockets.

Use D50-D52 for Mega hardware SPI, not an Uno's D11-D13 wiring. D10 here is
the programmer's target-reset output, not the Mega's own RESET terminal.

The separate 10 uF electrolytic goes between the **Mega's RESET (+)** and
**Mega GND (-)**. The striped negative lead goes to GND. It suppresses
automatic reset during target programming. It also affects normal sketch
uploads: do not reupload ArduinoISP merely to start a programming session, and
follow the firmware installation instructions if the Mega itself needs updating.

## Indicator wiring

For ordinary indicator LEDs, each signal drives its own series resistor and LED
to GND. The resistor may be on either side of its LED; it must be in series.

| Mega pin | Indicator | Connection |
| --- | --- | --- |
| D9 | Green: ready | D9 -> resistor -> LED anode; cathode -> GND |
| D8 | Red: error | D8 -> resistor -> LED anode; cathode -> GND |
| D7 | Yellow: programming | D7 -> resistor -> LED anode; cathode -> GND |

The steady-green firmware deliberately replaces the stock breathing animation.
A steady green light is not target identification and does not prove the target
is correctly inserted. Firmware byte verification likewise does not prove a
finished application's physical behavior. Do not infer LED function from its
left/right position in the illustrative enclosure preview.

## Assembly and first power

1. For a new station, [build and install the Mega firmware](../docs/PROGRAMMING.md#updating-the-stations-mega-firmware)
   with the Mega alone, no targets, wiring, or RESET capacitor. Verify the upload,
   then disconnect USB. Skip this upload for the existing programmed station.
2. **Disconnect all power and remove all targets.** Install the sockets with
   their notches consistently oriented and label them A / 8 PIN and B / 14 PIN.
3. Wire the netlist and both local 100 nF capacitors. Fit the indicator branches.
   Verify the capacitor polarity on Mega RESET. Do not add unrecorded target
   fuse settings or an automatic power switch.
4. With a meter and the board unpowered, check every net end-to-end, adjacent
   contacts for shorts and 5V-to-GND for an unintended short. Check the actual
   soldered board, not only a diagram.
5. With both sockets empty, connect only the Mega USB. Verify the empty-socket
   supply polarity and approximately 5 V at A16 relative to A4 and B1 relative
   to B16. Disconnect USB again before inserting any target.
6. Insert one known 5 V-compatible target in its correct, top-aligned socket.
   Connect USB and perform a read-only signature/fuse check using the matching
   target part definition. Stop if identification or wiring is unexpected.
7. Only after identifying that chip and explicitly choosing to replace its
   contents, program the intended application and verify it. Unplug USB before
   removing the target.

For the original ATtiny85, the verified identity is `1e930b`. Its configured
application state was `lfuse=e2`, `hfuse=dd`, `efuse=ff`, `lock=ff`: nominal
8 MHz internal clock, RESET/ISP retained and nominal 2.7 V brownout detection.
Those are **recorded settings for that ATtiny85 application**, not universal
settings to apply to every chip or to an ATtiny84A. Do not force signatures,
disable verification or disable RESET/ISP to get past a failed check.

## Enclosure and physical limits

Use [P4](enclosure/README.md), which supersedes P1-P3. It has no RESET access
opening: the owner confirmed the earlier opening did not align with a button.
Do not relocate or reintroduce a hole without an actual measurement.

Start with `Deck-check.stl` if a fit check is needed, then optionally
`Mega-check.stl`. Both are test gauges, not installed components. Dry-fit
unpowered and without a chip. Verify the real board, solder tails, wire routing,
USB and DC connector clearance before closing the case. Do not force boards or
pull them into line with screws.

The P4 model and STL geometry have been digitally checked, and a base/lid print
was started on December 22, 2026. Print completion and physical fit are not
confirmed. The model uses Arduino Mega Rev3e reference mechanics and several
photo-derived perfboard assumptions, not a measured ELEGOO mechanical drawing.

## Evidence boundaries

- Steady-green Mega firmware was installed and byte-verified; the owner confirmed
  the green indication looks correct.
- Socket A passed an ATtiny85 write and full 8192-byte readback on December 22,
  with the 512-byte EEPROM still blank and signature/fuses/lock unchanged.
- Socket B and other target families are not yet hardware-verified.
- No hardware was operated merely to prepare these repository documents.
