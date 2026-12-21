"""FreeCAD geometry for rectangular trays with cylindrical counter pockets."""
from math import isfinite, pi
from numbers import Real
import Part
from FreeCAD import Vector


def layout(columns, rows, diameter, depth, clearance=0.3, wall=2, base=2):
    """Return outer dimensions, pocket radius and XY centers in millimetres."""
    if any(type(n) is not int or n < 1 for n in (columns, rows)) or columns*rows > 256:
        raise ValueError("use 1 to 256 pockets in a positive integer grid")
    for x in (diameter, depth, clearance, wall, base):
        if isinstance(x, bool) or not isinstance(x, Real) or not isfinite(x) or x > 10000:
            raise ValueError("dimensions must be finite millimetres up to 10000")
    if min(diameter, depth, wall, base) < 0.1 or clearance < 0:
        raise ValueError("use positive dimensions and nonnegative radial clearance")
    r = diameter/2 + clearance
    pitch = 2*r + wall
    centers = [(wall+r+i*pitch, wall+r+j*pitch)
               for j in range(rows) for i in range(columns)]
    return (columns*pitch+wall, rows*pitch+wall, depth+base), r, centers


def tray(columns, rows, diameter, depth, clearance=0.3, wall=2, base=2):
    """Construct and check a single solid. No document is modified."""
    dims, r, centers = layout(columns, rows, diameter, depth, clearance, wall, base)
    block = Part.makeBox(*dims)
    cutters = [Part.makeCylinder(r, depth + 1, Vector(x, y, base)) for x, y in centers]
    solid = block.cut(tuple(cutters))
    expected = dims[0]*dims[1]*dims[2] - len(centers)*pi*r*r*depth
    if not solid.isValid() or len(solid.Solids) != 1 or abs(solid.Volume - expected) > 1e-6*expected:
        raise RuntimeError("Pocket subtraction failed validation")
    return solid
