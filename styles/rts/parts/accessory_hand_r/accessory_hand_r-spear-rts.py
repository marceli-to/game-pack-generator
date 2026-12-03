# Spear (rts, soldier-m), from specs/weapons/reference/sheet.png (item 3), 2.2 m: held a third from the butt, the
# head forward along the handslot axis (-Y in the T-pose). Wooden shaft (role special), steel socket and a long
# leaf-shaped head with a centre ridge.
hs = lm["handslot.r"]
def at(y, u=0.0, v=0.0):
    return Vector((hs.x + u, y, hs.z + v))
P.cylinder(at(0.72), at(-1.18), 0.018, n=8, role="special")
P.loft([P.ring(at(-1.16), 0.022, n=8, axis="y"), P.ring(at(-1.25), 0.02, n=8, axis="y")], "metal")
P.loft([[at(y, u, v) for u, v in ((w, 0), (0, t), (-w, 0), (0, -t))] for y, w, t in
        ((-1.24, 0.016, 0.016), (-1.3, 0.042, 0.014), (-1.36, 0.044, 0.013), (-1.42, 0.026, 0.01))] + [[at(-1.48)]],
       "metal")
