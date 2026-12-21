import FreeCAD
import nest
for grid in [(1,1),(3,5),(4,4)]:
    s = nest.tray(*grid,28,4)
    assert s.isValid() and len(s.Solids)==1
    assert s.BoundBox.ZLength == 6
for inputs in [(0,1,1,1),(20,20,1,1),(2,3,float('nan'),1),(1,1,2,1,-1)]:
    try:
        nest.tray(*inputs)
    except ValueError:
        continue
    raise AssertionError(inputs)
print("Geometry verified")
