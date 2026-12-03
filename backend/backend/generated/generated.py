
import FreeCAD
import Part
import sys

try:
    import FreeCAD as App
    import Part
    import math
    
    doc = App.newDocument()
    
    l1_len = 120.0
    l2_len = 100.0
    width = 30.0
    thick = 5.0
    k_dia = 10.0
    k_len = 30.0
    p_dia = 8.0
    p_len = 35.0
    chamfer_val = 2.0
    
    leaf1 = Part.makeBox(l1_len, width, thick)
    leaf2 = Part.makeBox(l2_len, width, thick)
    
    knuckle_cyl = Part.makeCylinder(k_dia / 2.0, k_len)
    knuckle_cyl.rotate(App.Vector(0,0,0), App.Vector(1,0,0), 90)
    knuckle_cyl.translate(App.Vector(0, width / 2.0, -k_len / 2.0))
    
    pin = Part.makeCylinder(p_dia / 2.0, p_len)
    pin.rotate(App.Vector(0,0,0), App.Vector(1,0,0), 90)
    pin.translate(App.Vector(0, width / 2.0, -p_len / 2.0))
    
    leaf1.translate(App.Vector(0, 0, -thick / 2.0))
    leaf2.translate(App.Vector(0, 0, -thick / 2.0))
    
    def apply_chamfer(shape, val):
        edges = shape.Edges
        return shape.makeChamfer(val, edges)
    
    leaf1 = apply_chamfer(leaf1, chamfer_val)
    leaf2 = apply_chamfer(leaf2, chamfer_val)
    
    combined_hinge = leaf1.fuse(leaf2).fuse(knuckle_cyl)
    final_obj = combined_hinge.cut(pin)
    
    obj = doc.addObject("Part::Feature", "Hinge")
    obj.Shape = final_obj
    
    doc.recompute()
    doc.saveAs("model.FCStd")
    doc = FreeCAD.ActiveDocument
    if doc:
        doc.saveAs('backend/generated/model.FCStd')
        # Simple export of all objects
        import Mesh
        objs = doc.Objects
        if objs:
            Mesh.export(objs, 'backend/generated/model.STL')
            Part.export(objs, 'backend/generated/model.BREP')
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)
