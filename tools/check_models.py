import csv
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FACET = np.dtype([("normal", "<f4", 3), ("corner", "<f4", (3, 3)), ("extra", "<u2")])


def read_stl(path):
    data = Path(path).read_bytes()
    n = int.from_bytes(data[80:84], "little")
    if len(data) != 84 + 50 * n:
        raise ValueError(f"{path} is not a binary STL file")
    return np.frombuffer(data, FACET, n, 84)["corner"].astype(float)


def open_edges(tri):
    points, index = np.unique(np.round(tri.reshape(-1, 3), 4), axis=0, return_inverse=True)
    t = index.reshape(-1, 3)
    t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
    edges = np.sort(np.vstack([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), axis=1)
    return int((np.unique(edges, axis=0, return_counts=True)[1] % 2).sum())


def volume(tri):
    return float(np.einsum("ij,ij->i", tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() / 6000)


def size(tri):
    return np.ptp(tri.reshape(-1, 3), axis=0)


def read_step(path):
    text = Path(path).read_text(errors="ignore")
    names = re.findall(r"PRODUCT\('([^']*)'", text)
    return len(re.findall(r"MANIFOLD_SOLID_BREP|BREP_WITH_VOIDS", text)), names[1:]


def table():
    rows = []
    for stl in sorted(ROOT.glob("*/*.stl")):
        tri = read_stl(stl)
        solids, names = read_step(stl.with_suffix(".step"))
        rows.append(dict(model=stl.stem, length_mm=round(size(tri)[0], 1), width_mm=round(size(tri)[1], 1),
                         height_mm=round(size(tri)[2], 1), volume_cm3=round(volume(tri), 1), triangles=len(tri),
                         open_edges=open_edges(tri), solid_bodies=solids, named_parts=len(names)))
    return rows


if __name__ == "__main__":
    rows = table()
    with open(ROOT / "models.csv", "w", newline="") as f:
        w = csv.DictWriter(f, rows[0])
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['model']:32s} {r['length_mm']:6.0f} x {r['width_mm']:4.0f} x {r['height_mm']:4.0f} mm  {r['volume_cm3']:7.0f} cm3  "
              f"{r['solid_bodies']:3d} bodies  {'closed' if r['open_edges'] == 0 else 'OPEN'}")
