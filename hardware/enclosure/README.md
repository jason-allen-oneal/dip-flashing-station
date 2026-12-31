# Mega DIP station enclosure - P4

**Historical fit reference. For the KM3 x 8 replacement, use the
[P5 base, lid and assembly guide](p5/README.md).** Do not mix P4 and P5 halves.

The P4 base and lid have been printed and fit the assembled station, confirmed
December 24, 2026. P4 supersedes P1-P3. All dimensions below are in millimetres.

![P4 enclosure preview](Preview.png)

## Files

| File | Use |
| --- | --- |
| `Base.stl` | Lower case, Mega mounting posts and cable openings |
| `Lid.stl` | Upper case with socket and LED openings |
| `Deck-check.stl` | 1 mm template for checking a different perfboard layout |
| `Mega-check.stl` | Low-material mounting-hole and connector gauge |
| `Mega-ISP.scad` | Editable OpenSCAD source |
| `Ports.png` | Cable-end view; left/right are reversed from the top view |

## Printing

Print the supplied STLs at **100% scale**, with the base floor down and the
lid's outer face down. Use 0.20 mm layers, a 0.4 mm nozzle, three walls and no
supports. Lightly fill the recessed labels after printing for the contrast
shown in the preview.

Reference PLA slices for an Adventurer 5M estimated about 1h17 for the base
(32.89 g) and 47 minutes for the lid. The optional deck template takes about
9 minutes; the Mega gauge about 40 minutes. Times vary with your profile.

If your board or component positions differ, print the small gauges first:

1. Lay `Deck-check.stl` over the unpowered perfboard with the two long openings
   over the sockets. Check the four board holes, socket access and LED positions.
2. Seat the unpowered Mega on `Mega-check.stl`. Check all six mounting holes,
   USB plug clearance and DC-jack access.
3. Adjust the source dimensions where needed, then export the base and lid.

## Assembly

Orient the case with sockets nearest you and the cable end away: power jack
left, USB-B right. Disconnect USB and remove chips while assembling.

1. Seat the Mega on the six mounting posts without pinching wires. The 4.6 mm
   seating lands are 6 mm above the 2.4 mm floor. The 2.1 mm blind pilots are
   6.4 mm deep, intended for **M2.5 x 6 plastic-thread screws** through a nominal
   1.6 mm PCB. Use small heads and accessible holes clear of components.
2. Attach the perfboard behind the lid, with LEDs and sockets facing out. The
   four 1.7 mm pilots are 4.8 mm deep, intended for **M2 x 5 plastic-thread
   screws** through a nominal 1.6 mm PCB. Keep the socket notch ends toward the
   lid arrows and leave enough wire slack to lift the lid.
3. Route wires clear of headers, solder tails, screw posts and the lid seam.
   The lid should seat freely; do not use screws to pull boards into alignment.
4. The four external tabs are designed for **M2 x 12 plastic-thread screws**.
   Lid holes are 2.45 mm; base pilots are 1.7 mm and 8 mm deep. Check screw
   length and head clearance, then hand-tighten. Use flat-bottomed heads, not
   countersunk screws.

## Dimensions and layout

| Feature | Dimension |
| --- | --- |
| Clear cavity, excluding mounting posts | 60 x 105 |
| Body, excluding screws and connectors | 64 x 109 x 30 |
| Width across external tabs | 70 |
| Walls | 2 |
| Floor and lid panel | 2.4 each |
| Mega underside to perfboard top | 15.5 |
| Perfboard top to lid underside | 3.7 |
| Perfboard | 50 x 70 |
| Perfboard mounting-hole spacing | 46 x 66 |

The perfboard begins 10 mm from the inside socket-end wall. Adjust `stack` in
`Mega-ISP.scad` if you change the vertical board spacing. Adjust `board`, `pitch`
and the socket/LED parameters for a different perfboard layout.

### Socket and LED positions

Looking down with the ports away from you, measure horizontal positions
leftward from the perfboard's right edge:

- Socket left edges: 41 and 20.2 from the right edge. Socket bodies are 10.7
  wide, with their tops 25.5 above the board bottom.
- Socket openings: 11.7 x 23, with 0.5 clearance at each side and the top.
  A solid 9.1 mm web separates them. The bottom of each opening is 3 mm above
  the board bottom.
- LED row: left edge 43.2 and right edge 9.5 from the board right edge, giving
  a 33.7 mm span. Three rounded 6.233 x 7 openings have two 7.5 mm separators.
  The row extends 40.5-47.5 above the board bottom, or 15-22 above the socket
  tops.

### Mega mounting and ports

The model uses the Arduino Mega Rev3e reference board outline, 101.60 x 53.34,
with 3.2 mm mounting holes. Reference CAD: [Arduino Mega 2560](https://docs.arduino.cc/hardware/mega-2560/),
[MEGA2560 Rev3e download](https://content.arduino.cc/assets/MEGA2560_Rev3e.zip).

Case XY coordinates start at the lower-left corner of the rectangular body,
excluding screw tabs; X points right and Y toward the ports. Z starts at the
underside. Rounded PCB-origin offsets are below 0.03 mm.

- Post axes: (7.87, 91.33), (56.13, 90.06), (7.87, 8.78), (56.13, 15.13),
  (12.95, 39.26), (40.89, 39.26).
- USB-B opening: X35.63-51.23; barrel opening: X7.30-19.70. Both run from
  Z9 to Z23.2 and open at the base rim for drop-in assembly.
- Nominal Mega PCB top: Z10. Lid seam: Z23.2.

## Editing and exporting

Set `part` to `base`, `lid`, `gauge` or `deckcheck` in OpenSCAD. The `assembly`
and `exploded` views show the arrangement and illustrative component shapes.
For example:

```sh
openscad --export-format binstl -D 'part="lid"' -o Lid.stl Mega-ISP.scad
```

Re-export the affected STLs after changing the source.

## Mesh validation

The validator checks the exported STLs for closed mesh edges, dimensions,
mounting features, connector reliefs and socket/LED windows. It requires
Python 3 and NumPy; `requirements.txt` lists the dependency. Run it from any
working directory:

```sh
python3 /path/to/dip-flashing-station/hardware/enclosure/validate.py
```

Check modified layouts with the gauges before final assembly.
