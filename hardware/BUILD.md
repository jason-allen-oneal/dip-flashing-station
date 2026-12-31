# Build the Mega DIP flashing station

The Mega 2560 runs ArduinoISP and programs bare AVR chips over USB. Three LEDs
show ready, error and programming activity. The P4 enclosure has been printed
and fits this build, confirmed December 24, 2026. The P5 replacement retains that
electronics layout and changes the case closure to four KM3 x 8 screws.

The fixture uses two **16-pin sockets**:

- **A:** top-aligned 8-pin ATtiny85; tested with programming and full readback.
- **B:** top-aligned 14-pin ATtiny84A-family layout; not yet tested with a target.

The sockets share power and ISP signals. **Use one chip at a time. Disconnect
USB before inserting, removing or moving a chip.**

## Parts

| Part | Quantity | Notes |
| --- | --- | --- |
| ELEGOO Mega 2560 | 1 | Station controller |
| USB data cable for the Mega | 1 | Power and computer connection |
| DIP-16 socket, 7.62 mm row spacing | 2 | A holds DIP-8; B holds DIP-14, both top-aligned |
| Perfboard and insulated hookup wire | As needed | 50 x 70 mm board for the P4 enclosure |
| 100 nF ceramic capacitor, marked 104 | 2 | One across each socket's VCC/GND, close to the socket |
| 10 uF electrolytic capacitor | 1 | Mega RESET (+) to GND (-) |
| Green, red and yellow indicator LEDs | 1 each | Ready, error and programming |
| LED series resistors | 3 | One per LED; 1 kohm suggested for ordinary indicators. The original build's resistor values were not recorded |
| P5 enclosure base and lid | 1 each | [Print files and assembly](enclosure/p5/README.md) |
| KM3 x 8 countersunk screws | 4 | P5 case closure; direct plastic pilots, no nuts or inserts |
| Existing internal board screws | As fitted | Unchanged M2.5 x 6 Mega / M2 x 5 perfboard mounting; see the enclosure guide |

The sockets supply **5 V for compatible bare chips**. Do not connect an external
supply or a complete powered product to this fixture.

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

Green stays on when the programmer is ready. Check the target signature before
writing; the ready LED does not identify the chip.

## Assembly and first power

1. For a new station, [build and install the Mega firmware](../docs/PROGRAMMING.md#updating-the-stations-mega-firmware)
   with the Mega alone, no targets, wiring, or RESET capacitor. Verify the upload,
   then disconnect USB. Skip this upload for the existing programmed station.
2. **Disconnect all power and remove all targets.** Install the sockets with
   their notches consistently oriented and label them A / 8 PIN and B / 14 PIN.
3. Wire the netlist and both local 100 nF capacitors. Fit the indicator branches.
   Verify the capacitor polarity on Mega RESET.
4. With a meter and the board unpowered, check every net end-to-end, adjacent
   contacts for shorts and 5V-to-GND for an unintended short. Check the actual
   soldered board, not only a diagram.
5. With both sockets empty, connect only the Mega USB. Verify the empty-socket
   supply polarity and approximately 5 V at A16 relative to A4 and B1 relative
   to B16. Disconnect USB again before inserting any target.
6. Insert one known 5 V-compatible target in its correct, top-aligned socket.
   Connect USB and perform a read-only signature/fuse check using the matching
   target part definition. Stop if identification or wiring is unexpected.
7. Program the intended application and verify it. Programming replaces the
   existing application, so back up anything needed first. Unplug USB before
   removing the target.

## ATtiny85 reference settings

The tested ATtiny85 uses signature `1e930b`, `lfuse=e2`, `hfuse=dd`,
`efuse=ff`, `lock=ff`: nominal 8 MHz internal clock, RESET/ISP retained and
nominal 2.7 V brownout detection. These settings are specific to that ATtiny85
application; do not copy them to an ATtiny84A or another target. Leave signature
and write-verification checks enabled, and keep RESET/ISP enabled.

## Fit the enclosure

Use the [P5 print files and assembly guide](enclosure/p5/README.md) for the four
KM3 x 8 case screws. P4 remains the preserved physical-fit reference; use both
P5 halves together. P5 actual screw fit remains to be checked after printing.

For a different board layout, use `Deck-check.stl` to check the socket and LED
positions and `Mega-check.stl` to check the mounting holes and ports before
printing the complete case. These are test gauges, not installed components.
Dry-fit with USB disconnected and no chip in either socket. Route the wires
clear of screw posts and the lid seam, and check USB access before closing.
