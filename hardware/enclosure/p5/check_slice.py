"""Check the actual P5 two-part extrusion paths and heater commands before upload."""
from pathlib import Path
import hashlib
import json
import re
import struct
import sys

import numpy as np

path = Path(sys.argv[1])
text = path.read_text()
result = json.loads((path.parent / "result.json").read_text())
plate, = result["sliced_plates"]
assert result["return_code"] == 0 and not plate["warning_message"]
count, = struct.unpack_from("<I", (path.parent.parent / "Plate.stl").read_bytes(), 80)
assert plate["triangle_count"] == count
for marker in ("; total layer number: 116", "; total layers count = 116",
               "; max_z_height: 23.20", "; layer_height = 0.2",
               "; wall_loops = 3", "; outer_wall_speed = 40", "; inner_wall_speed = 60",
               "; enable_support = 0", "; print_sequence = by layer",
               "; nozzle_diameter = 0.4", "; filament_type = PLA",
               "; curr_bed_type = Textured PEI Plate", "; brim_type = no_brim",
               "M83 ; use relative distances", "M73 P100 R0\n; EXECUTABLE_BLOCK_END"):
    assert marker in text, marker
assert not re.search(r"^(?:G91|M82|G2|G3|M25|M600|M0|PAUSE)(?:\s|$)", text, re.M)
temperatures = re.findall(r"^M(?:109|104|190|140) S[0-9]+", text, re.M)
assert temperatures == ["M190 S55", "M104 S220", "M109 S220", "M140 S60", "M104 S0", "M140 S0"], temperatures

layers = []
paths = []
prime = []
x = y = z = 0.
layer = 0
kind = ""
for line in text.split("; EXECUTABLE_BLOCK_END")[0].splitlines():
    if line == ";LAYER_CHANGE":
        if layer:
            layers.append(np.array(paths))
        paths = []
        layer += 1
    if line.startswith(";Z:"):
        assert abs(float(line[3:]) - layer / 5) < .0001
    if line.startswith(";TYPE:"):
        kind = line[6:]
        assert "Support" not in kind
    if not line.startswith(("G0 ", "G1 ")):
        continue
    args = {k: float(v) for k, v in re.findall(r"([XYZE])([\d.\-]+)", line.split(";")[0])}
    a, b, z = args.get("X", x), args.get("Y", y), args.get("Z", z)
    assert max(abs(a), abs(b)) <= 110 and 0 <= z <= 220
    if args.get("E", 0) > 0 and (a, b) != (x, y):
        if layer:
            assert kind != "Custom" and abs(z - layer / 5) < .0001
            paths.append([x, y, a, b])
        else:
            prime.append((x, y, a, b))
    x, y = a, b
layers.append(np.array(paths))
assert len(layers) == layer == 116
assert prime == [(55., -100., -55., -100.), (-55., -99.6, 55., -99.6)] * 2


def distance(paths, point):
    start, vector = paths[:, :2], paths[:, 2:] - paths[:, :2]
    fraction = np.clip(((point - start) * vector).sum(1) / (vector * vector).sum(1), 0, 1)
    return np.linalg.norm(point - start - fraction[:, None] * vector, axis=1).min()


for number, paths in enumerate(layers, 1):
    left = paths[(paths[:, [0, 2]] < -5.9).all(1)]
    right = paths[(paths[:, [0, 2]] > 5.9).all(1)]
    assert len(left) and bool(len(right)) == (number <= 34)
    assert len(left) + len(right) == len(paths), "Extrusion crosses the 12 mm part gap"
    assert np.max(abs(paths[:, [0, 2]])) < 85.7 and np.max(abs(paths[:, [1, 3]])) < 54.6
    for sx in (-3, 67):
        for sy in (10, 99):
            if number >= 83:
                assert distance(left, [sx - 77.8, sy - 54.5]) > 1.29
            if number <= 34:
                radius = 3.19 if number <= 18 else 1.69
                assert distance(right, [77.8 - sx, sy - 54.5]) > radius
    if 11 <= number <= 42:
        for sx, sy in ((7.87, 91.33), (56.13, 90.06), (7.87, 8.78),
                       (56.13, 15.13), (12.95, 39.26), (40.89, 39.26)):
            assert distance(left, [sx - 77.8, sy - 54.5]) > 1.05
    if number > 45:
        for sx, radius in ((13.5, 6.15), (43.43, 7.75)):
            assert distance(left, [sx - 77.8, 53.5]) > radius
    if number <= 12:
        for sx in (16.9167, 30.65, 44.38333):
            assert distance(right, [77.8 - sx, 1.5]) > 3.1
        for sx in (21.35, 42.15):
            assert distance(right, [77.8 - sx, -28]) > 5.8
print("PASS: 1 base/116 layers + 1 lid/34 layers; no supports, gap extrusion or blocked access")
print("PASS: M3 pilots, head wells, PCB pilots, ports, LEDs and sockets open in actual extrusion paths")
print("PASS: 40/60 mm/s walls; 220 C nozzle wait; 55/60 C bed; explicit heater shutdown")
print("G-code SHA256", hashlib.sha256(path.read_bytes()).hexdigest())
print(re.search(r"; estimated printing time \(normal mode\) = (.+)", text).group(0))
