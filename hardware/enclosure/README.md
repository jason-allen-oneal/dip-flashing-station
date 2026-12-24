# AVR ISP / Mega 2560 - P4 fit prototype - measured outer LED edges; replaces P3
All dimensions in millimetres. No printer-specific G-code is included.

## Status
P4 supersedes P1-P3. A base-and-lid print was started on December 22, 2026.
Completion, assembly and physical fit have not been confirmed in the project records.
The files remain a fit prototype, not a proven production enclosure.
The model was checked digitally, not against the physical ELEGOO or wired stack.

## Which file first?
1. Deck-check.stl (about 9 min): 1 mm flat template. With USB disconnected and chips out, lay over the green board, two long holes toward the sockets, three LED openings offset to the left as viewed from above. Confirm corner hole alignment, access to both sockets and clearance for all LEDs. Don't force bent LEDs or use fasteners to pull the PCB into line.
2. Mega-check.stl (about 40 min, optional): low-material skeleton of the six posts and connector wall. Place the unpowered Mega on it. All six holes must align without flex. Dry-fit the unpowered USB cable and check DC access. The two gauges are tests, NOT installed parts.
3. Base.stl and Lid.stl are the complete case. Use 100% scale, as exported (floor down; outer lid face down), nominal 0.20 mm layers, 0.4 nozzle, three walls, no supports. Separate offline Adventurer 5M PLA slices: base 1h17 / 32.89 g, lid approximately 47 min. Times depend on profile. Lightly fill recessed labels after printing for the contrast illustrated in Preview.png. LED colors and components in preview are illustrative only. Ports.png looks from the cable end, reversing left/right.

## Assembly
Use the same orientation as the user's photo: sockets nearest you, cable end away, power jack left, USB-B right. Print, test and assemble unpowered.
- Seat the Mega without pinching wires. Six 4.6 mm seating lands, 6 mm above the 2.4 mm floor. 2.1 mm blind pilots (6.4 deep) intended for short M2.5 x 6 plastic-thread screws with small heads through nominal 1.6 mm PCB. Use only accessible holes with head clearance; do not press on headers or components.
- Attach the green board behind the lid from the underside of the PCB; LEDs and sockets face out. Four 1.7 mm pilots, 4.8 deep. Nominal M2 x 5 screws for plastic through 1.6 mm PCB. Leave slack to lift lid. Do not pull on soldered joints. Use the individual DIP openings; notch end toward the arrows. One chip at a time; unplug before swapping.
- Check the lower green wire, solder tails, headers and loose wire loops. Keep metal away from exposed pads. Lid must seat freely. Four external screw tabs, 2.45 mm through holes and 1.7 mm pilots 8 deep: nominal M2 x 12 plastic-thread screws. Hardware and pilot fit are starting points only. Hand-tighten, no countersunk heads. Do not connect power just to test the cutouts.

## Datum, sources and assumptions
60 wide x 105 long clear rectangular cavity inside 2 mm walls, excluding the mounting posts. Body 64 x 109 x 30; 70 wide across the four screw tabs. External connector protrusions and screw heads excluded. 15.5 from Mega underside to green PCB upper surface; 3.7 gap from there to underside of 2.4 lid. If stack changes adjust stack in Mega-ISP.scad, not the in-plane dimensions.
- Arduino reference: https://docs.arduino.cc/hardware/mega-2560/ > CAD Files, MEGA2560_Rev3e.brd (also https://content.arduino.cc/assets/MEGA2560_Rev3e.zip). Measured outline 101.60 x 53.34; holes 3.2. Rounded PCB-origin offsets <0.03. The ELEGOO is a compatible board, not a confirmed identical mechanical drawing.
- Case XY from lower left of rectangular body, ignoring screw tabs, X right/Y toward plugs. Post axes (7.87,91.33), (56.13,90.06), (7.87,8.78), (56.13,15.13), (12.95,39.26), (40.89,39.26). Z from underside. USB-B cut X35.63-51.23; barrel X7.30-19.70. Both Z9-23.2, open at the base rim for drop-in fit. Nominal PCB top Z10. Upper lid area is solid.
- Photo-based estimates, NOT factory dimensions: 50 x 70 perfboard, 46 x 66 corner-hole spacing; nominal board starts 10 from inside socket-end wall. Socket length is not measured; the bottom of the opening is provisionally 3 above the board edge. Check actual solder and wire clearances; the model does not include the wire runs.
- All horizontal measurements below reference the green board right edge, looking down at the sockets with ports away from you. Socket left edges 41 and 20.2 from right, bodies 10.7 wide, tops 25.5 above the board bottom. Separate 11.7 x 23 openings, 0.5 clearance on each side and at the top. Solid 9.1 between sockets.
- LED group runs from 43.2 to 9.5 from right (33.7 total; replaces earlier 32 estimate). Three equal rounded 6.233 x 7 openings, two 7.5 solid separators. Vertical extent 15 to 22 above socket bodies, or 40.5 to 47.5 from green board bottom. Check the 1 mm template first: uneven LED positions and physical fit are not confirmed.
- Edit in OpenSCAD. Set part to base, lid, gauge or deckcheck to export; assembly and exploded show illustrative components only. Example:
  openscad --export-format binstl -D 'part="lid"' -o Lid.stl Mega-ISP.scad

## Recheck the exported meshes
The existing mesh validator is included with its local helper functions. It checks
the committed STLs, not whether a newly edited SCAD model matches those exports.
Python 3 and NumPy are required. From any working directory:

```sh
python3 /path/to/dip-flashing-station/hardware/enclosure/validate.py
```

For a local environment, install `requirements.txt` using your normal Python
virtual-environment workflow. No printer or connected board is needed for these
checks. The validator checks closed mesh edges, dimensions, mounting features,
connector reliefs and socket/LED windows. Passing it does not confirm physical fit.
