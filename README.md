# Disk Nest · FreeCAD counter tray macro

Generate a flat-bottomed insert for a set of round pieces. Each pocket
is cut from one solid. The generator checks that the result has exactly
one solid and compares its volume with the analytical value.

## Install and make a test piece

Copy DiskNest.FCMacro and nest.py together into your FreeCAD macro folder.
Choose Macro → Macros, select DiskNest and execute. Set columns and rows
to one, enter the measured outside diameter and a shallow pocket depth.
The macro adds one shape in an undo transaction. Cancel leaves the document
unchanged. Export a coupon first to check fit on your own printer.

All measurements use millimetres. Clearance is radial, so a 28 mm disk with
0.3 mm clearance gets a 28.6 mm hole. A 2 mm wall gives a 30.6 mm pitch.
Overall width is columns times pitch plus one wall. Height is pocket depth
plus base thickness. Leave enough of the piece exposed for removal.

## Three setups

| Use | Grid | Diameter | Depth | Clearance |
|---|---|---|---|---|
| Fit coupon | 1 × 1 | 28 | 4 | 0.3 |
| One side of a [backgammon](https://boardgammon.com/) set | 5 × 3 | 28 | 4 | 0.3 |
| Bases for one side of a [chess](https://boardgammon.com/chess/) set | 4 × 4 | 36 | 3 | 0.5 |

For mixed bases, measure the largest piece or build smaller inserts by type.
Dimensions are examples. Poyesh Software maintains the linked sites.

## Python API

In FreeCAD's Python console, replace the path with your checkout.

~~~python
import runpy
tools = runpy.run_path("/path/to/nest.py")
dims, radius, centers = tools["layout"](5, 3, 28, 4)
shape = tools["tray"](5, 3, 28, 4)
print(dims, shape.Volume)
~~~

The layout function does no Boolean operations. The tray function returns
a shape without inserting it. Run check.py with FreeCAD's Python libraries
on the import path. Tested headlessly with FreeCAD 0.20. The interactive
dialog is untested. The 256-pocket cap limits expensive Boolean operations.
The macro does not check printer dimensions, shrinkage or material strength.
MIT license. This is an independent macro, not an official FreeCAD product.
