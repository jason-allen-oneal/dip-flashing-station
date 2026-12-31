# Mega DIP station enclosure - P5

Replacement **base and lid**, revised December 31, 2026 for the owner's four
**KM3 x 8 countersunk machine screws**. Exactly two printed parts; no nuts,
inserts, loose screw blocks or added internal restraints.

P4 was printed and its electronics fit was confirmed. P5 preserves that layout;
its new fastening geometry is checked in exported meshes, but actual screw fit
and printed-thread holding strength still require physical assembly.

## Print files

- `Base.stl`: base down, as exported.
- `Lid.stl`: outer face down, as exported.
- `Mega-ISP.scad`: editable P5 source.
- `export.py`: exports both meshes, cleans two inherited sub-0.004 mm post/floor
  triangulation slivers without changing the CAD, validates the result, and
  writes a centered two-part plate to `.build/p5/Plate.stl` at the repository root.
- `validate.py`: new fastening checks and sampled boundary regression against
  the preserved, owner-confirmed P4 electronics geometry.

Run from the repository root:

```sh
python3 hardware/enclosure/validate.py
python3 hardware/enclosure/p5/export.py
```

Use 100% scale, 0.20 mm layers, three walls, no supports, and by-layer printing.
The two-part layout is 171.2 x 109 mm with a 12 mm gap. P5 retains the P4 process
settings apart from the current outer/inner wall speeds of 40/60 mm/s.

## What changed

- The body remains 64 x 109 x 30 mm; the electronics cavity, socket/LED openings,
  PCB mounts, USB/power openings, stack heights and insertion access remain P4's.
- Four external tab axes: X = -3 / 67, Y = 10 / 99 mm in the P4 assembly frame.
- Tab diameter: 9.6 mm; total width across tabs: 79.6 mm.
- Lid clearance: 3.4 mm. Recessed 6.4 mm head wells and 90-degree conical seats
  accommodate the recorded nominal 5.6-6.0 mm KM head without loading a flat seat.
- The narrow lid section below each countersink is 1.7 mm thick.
- Base: 2.6 mm direct screw pilots, 7 mm deep. An 8 mm countersunk screw
  (length includes its head) has nominal 5.0-5.2 mm base engagement and at least
  1.8 mm bottom clearance for the recorded head-size range.

## Assembly

Disconnect USB and remove chips. Transfer the electronics using the unchanged
[P4 orientation and internal mounting instructions](../README.md#assembly).
The existing M2.5 x 6 Mega and M2 x 5 perfboard mounts were not redesigned.

Close P5 with **four KM3 x 8 screws**, not the P4 M2 x 12 specification.
Check each head seats in the recess before tightening. Start the machine-screw
threads into the plastic pilots slowly by hand; back out to clear chips as
needed. Stop if a tab deforms or excessive force is required. Do not use a
powered driver or use the screws to pull misaligned halves together.

The source files and mesh checks do not establish actual screw-head dimensions,
printed-hole accuracy, thread-forming torque or holding strength. Confirm these
on the printed replacement before treating the fasteners as physically verified.
