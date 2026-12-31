"""Export P5 halves, remove inherited STL slivers, and lay out one of each."""
from pathlib import Path
import struct
import subprocess

import numpy as np

HERE = Path(__file__).resolve().parent
BUILD = HERE.parents[2] / ".build" / "p5"
STL = np.dtype([("normal", "<f4", (3,)), ("vertices", "<f4", (3, 3)), ("attribute", "<u2")])


def write(path, triangles):
    records = np.zeros(len(triangles), dtype=STL)
    records["vertices"] = triangles
    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    records["normal"] = normals / np.linalg.norm(normals, axis=1)[:, None]
    path.write_bytes(b"Mega ISP P5".ljust(80, b" ") + struct.pack("<I", len(records)) + records.tobytes())


def remove_slivers(triangles):
    # P4's post/floor triangulation has two near-collinear faces. Contract only
    # their sub-0.004 mm edges; do not change CAD, normal-size features or tests.
    points, inverse = np.unique(triangles.reshape(-1, 3), axis=0, return_inverse=True)
    faces = inverse.reshape(-1, 3)
    cross = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    bad = np.flatnonzero(np.linalg.norm(cross, axis=1) <= 1e-7)
    for index in bad:
        face = faces[index]
        distance, a, b = min((np.linalg.norm(points[a] - points[b]), a, b)
                             for a, b in zip(face, np.roll(face, 1)))
        assert distance < .004, "Unexpected sliver; stop instead of altering a larger feature"
        faces[faces == a] = b
    keep = ((faces[:, 0] != faces[:, 1]) & (faces[:, 1] != faces[:, 2]) &
            (faces[:, 0] != faces[:, 2]))
    print("Contracted", len(bad), "inherited sub-0.004 mm sliver edges")
    return points[faces[keep]]


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    plate = []
    for name, offset in (("Base", [-77.8, -54.5, 0]), ("Lid", [13.8, -54.5, 0])):
        path = HERE / (name + ".stl")
        subprocess.run(["openscad", "--export-format", "binstl", "-D",
                        'part="' + name.lower() + '"', "-o", str(path),
                        str(HERE / "Mega-ISP.scad")], check=True)
        triangles = np.fromfile(path, dtype=STL, offset=84)["vertices"].astype(float)
        triangles = remove_slivers(triangles)
        write(path, triangles)
        plate.append(triangles + offset)
    write(BUILD / "Plate.stl", np.concatenate(plate))
    subprocess.run(["python3", str(HERE / "validate.py")], check=True)


if __name__ == "__main__":
    main()
