# Attribution and licensing

## ArduinoISP

The programmer is derived from [Arduino's ArduinoISP example](https://github.com/arduino/arduino-examples/tree/main/examples/11.ArduinoISP/ArduinoISP), copyright (c) 2008-2011 Randall Bohn. The original source notice and BSD 3-Clause terms are retained in `firmware/upstream/ArduinoISP/LICENSE.txt` and alongside the patched sketch.

The only station-specific firmware change is the steady-green indicator patch. The upstream source and patch are included separately so the change is inspectable and reproducible.

Building requires the separately installed Arduino AVR core and its SPI library. Those components have their own LGPL/GPL notices; the license of ArduinoISP alone does not describe a complete linked binary. This repository distributes sketch source, not the linked firmware HEX, ELF, or core binaries. The recorded installed-image hash is a reproducibility reference.

## Mechanical reference

The enclosure uses mounting/connector coordinates measured from Arduino's [Mega 2560 Rev3 CAD files](https://content.arduino.cc/assets/MEGA2560_Rev3e.zip), linked from the [Mega 2560 hardware page](https://docs.arduino.cc/hardware/mega-2560/).

## Original project materials

The original documentation, enclosure design, and validation helpers do not yet have a project-wide license. Third-party components retain their own licenses as noted above.
