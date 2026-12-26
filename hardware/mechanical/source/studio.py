"""Scale model of the Webots studio. Units are mm, bottom of each solid at zero."""
from pathlib import Path
import math
import struct
import cadquery as cq

ROOT = Path(__file__).resolve().parents[1]
S = 1000 / 12
D = .60 * S


def parts():
    for i, (radius, height) in enumerate(((.89, .12), (.881, .018), (.918, .052), (.906, .02))):
        yield f"ST0{i + 1}-A", cq.Workplane("XY").circle(radius*S).extrude(height*S)
    yield "SP01-A", cq.Workplane("XY").box(D, D, D, centered=(True, True, False))
    yield "SP02-A", cq.Workplane("XY").sphere(D/2).translate((0, 0, D/2))
    yield "SP03-A", cq.Workplane("XY").circle(D/2).extrude(D)


def clean_sphere(path):
    """Merge coincident seam vertices and discard collapsed polar triangles."""
    data = path.read_bytes()
    triangles = []
    for f in struct.iter_unpack("<12fH", data[84:]):
        coords = [round(v, 5) for v in f[3:12]]
        if len({tuple(coords[i:i+3]) for i in (0, 3, 6)}) == 3:
            triangles.append(struct.pack("<12fH", *f[:3], *coords, f[-1]))
    path.write_bytes(data[:80] + struct.pack("<I", len(triangles)) + b"".join(triangles))


def export():
    assembly = cq.Assembly(name="Inspection_stage")
    z = 0.0
    for name, obj in parts():
        assert obj.solids().size() == 1 and obj.val().isValid()
        for fmt in ("step", "stl"):
            path = ROOT / fmt / f"{name}.{fmt}"
            path.parent.mkdir(parents=True, exist_ok=True)
            cq.exporters.export(obj, str(path), tolerance=0.03, angularTolerance=0.14)
        if name == "SP02-A":
            clean_sphere(ROOT / "stl" / "SP02-A.stl")
        loaded = cq.importers.importStep(str(ROOT / "step" / f"{name}.step")).val()
        assert loaded.isValid() and math.isclose(loaded.Volume(), obj.val().Volume(), rel_tol=1e-6)
        box = loaded.BoundingBox()
        print(name, *(round(v, 3) for v in (box.xlen, box.ylen, box.zlen)))
        if name.startswith("ST"):
            assembly.add(obj, name=name, loc=cq.Location(cq.Vector(0, 0, z)))
            z += box.zlen
    assert abs(z - 17.5) < 1e-4
    path = ROOT / "step" / "ST00-A.step"
    assembly.export(str(path))
    assert cq.importers.importStep(str(path)).solids().size() == 4


if __name__ == "__main__":
    export()
