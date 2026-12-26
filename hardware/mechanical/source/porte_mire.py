"""Porte-mire de table PM01, révision A. Cotes en mm, prototype non imprimé."""
from pathlib import Path

import cadquery as cq

ROOT = Path(__file__).resolve().parents[1]
NAME = "PM01-A"


def holder(width=60.0, thickness=2.0, clearance=0.4):
    """Rainure ouverte aux extrémités pour une carte rigide verticale."""
    gap = thickness + clearance
    if width < 20 or thickness <= 0 or clearance < 0 or gap > 12:
        raise ValueError("Dimensions incompatibles avec le socle de 32 mm")
    length = width + 4
    base = cq.Workplane("XY").box(length, 32, 3, centered=(True, True, False))
    base = base.edges("|Z").fillet(3)
    for side in (-1, 1):
        rail = (cq.Workplane("XY").box(length, 3, 8, centered=(True, True, False))
                .edges(">Z").chamfer(0.5)
                .translate((0, side * (gap + 3) / 2, 3)))
        base = base.union(rail)
    return base


if __name__ == "__main__":
    part = holder()
    assert part.val().isValid() and part.solids().size() == 1
    for fmt in ("step", "stl"):
        folder = ROOT / fmt
        folder.mkdir(exist_ok=True)
        cq.exporters.export(part, str(folder / f"{NAME}.{fmt}"), tolerance=0.02)
    check = cq.importers.importStep(str(ROOT / "step" / f"{NAME}.step")).val()
    assert check.isValid() and abs(check.Volume() - part.val().Volume()) < 0.01
    bounds = check.BoundingBox()
    print(NAME, bounds.xlen, bounds.ylen, bounds.zlen, "mm", check.Volume(), "mm3")
