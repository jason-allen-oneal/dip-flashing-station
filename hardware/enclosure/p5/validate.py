"""P5 KM3 x 8 closure and unchanged P4 electronics checks on exported STLs."""
from collections import Counter, defaultdict
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from mesh_checks import mesh, contours, check_ring, spans


def eq(actual, expected):
    assert np.allclose(actual, expected, atol=.004, rtol=0), (actual, expected)


def read(folder, name, dimensions):
    triangles = mesh(str(folder / name)).astype(float)
    vertices = triangles.reshape(-1, 3)
    eq(np.ptp(vertices, axis=0), dimensions)
    eq(vertices[:, 2].min(), 0)
    assert np.all(np.linalg.norm(np.cross(triangles[:, 1] - triangles[:, 0],
                                         triangles[:, 2] - triangles[:, 0]), axis=1) > 1e-7)
    edges = Counter((tuple(a), tuple(b)) for tri in triangles
                    for a, b in zip(tri, np.roll(tri, 1, axis=0)))
    assert all(edges[b, a] == count == 1 for (a, b), count in edges.items())
    neighbors = defaultdict(set)
    for a, b in edges:
        neighbors[a].add(b)
    unseen = set(neighbors)
    pending = [unseen.pop()]
    while pending:
        for point in neighbors[pending.pop()] & unseen:
            unseen.remove(point)
            pending.append(point)
    assert not unseen, "Each enclosure half must be one connected solid"
    print(name, "one connected, nondegenerate, consistently oriented manifold", dimensions)
    return triangles


base = read(HERE, "Base", [79.6, 109, 23.2])
lid = read(HERE, "Lid", [79.6, 109, 6.8]) * [-1, 1, -1] + [64, 0, 30]
ears = [(x, y) for x in (-3, 67) for y in (10, 99)]
for point in ears:
    x, y = point
    check_ring(contours(base, 23.2), point, [2.6, 2.6])
    check_ring(contours(lid, 23.2), point, [3.4, 3.4])
    check_ring(contours(lid, 30), point, [6.4, 6.4])
    for z in (16.3, 20, 23.1):
        hits = spans(base, y, z)
        eq(hits[abs(hits - x) < 1.6], [x - 1.3, x + 1.3])
    eq(spans(base[:, :, [2, 0, 1]], x, y), [0, 16.2])
    for z, diameter in ((23.3, 3.4), (24.89, 3.4), (25.65, 4.9), (26.5, 6.4), (29.9, 6.4)):
        hits = spans(lid, y, z)
        eq(hits[abs(hits - x) < 3.3], [x - diameter / 2, x + diameter / 2])
    # The 90-degree seat accepts the recorded nominal 5.6-6.0 mm KM head.
    for head_diameter in (5.6, 6.0):
        head_top = 26.4 - (6.4 - head_diameter) / 2
        tip = head_top - 8
        assert 23.2 - tip >= 5, "At least 5 mm of nominal screw engagement"
        assert tip - 16.2 >= 1, "Screw must not bottom in the blind pilot"
print("Four aligned M3 closures: 3.4 mm clearance, recessed 90-degree seats, 2.6 x 7 mm pilots")
print("Nominal KM3 x 8 engagement 5.0-5.2 mm; actual screw/printed-thread fit remains physical validation")

# Compare actual ray boundaries against owner-confirmed P4 inside the walls.
# External ears can change; board mounts, ports, panel, windows and insertion space cannot.
old_base = mesh(str(HERE.parent / "Base")).astype(float)
old_lid = mesh(str(HERE.parent / "Lid")).astype(float) * [-1, 1, -1] + [64, 0, 30]
for candidate, reference, heights in (
    (base, old_base, (.1, 2.01, 2.39, 2.5, 4.5, 8.39, 8.45, 9.01, 16.4, 23.1)),
    (lid, old_lid, (23.21, 23.9, 24.1, 25.4, 27.59, 27.61, 28.8, 29.7, 29.99)),
):
    for y in sorted(set(np.arange(2.1, 107, 1.7).tolist() +
                        [8.78, 10, 14, 15.13, 25, 26.5, 39.26, 56, 80, 90.06, 91.33, 99, 107.05, 108, 108.95])):
        for z in heights:
            a, b = spans(candidate, y, z), spans(reference, y, z)
            eq(a[(a >= 2) & (a <= 62)], b[(b >= 2) & (b <= 62)])
print("P4 electronics-space boundary regression passed for base and assembled lid")
