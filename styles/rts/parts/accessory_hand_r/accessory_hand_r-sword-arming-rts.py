# Arming sword (rts, soldier-m), from specs/weapons/reference/sheet.png (item 1), 0.90 m: weapon grip along the
# handslot bone axis (-Y in the T-pose), edges along the forearm (X). Round pommel, leather grip, a steel crossguard
# whose ends turn towards the blade, a broad blade with a raised centre ridge and a long point.
hs = lm["handslot.r"]
def at(y, u=0.0, v=0.0):
    return Vector((hs.x + u, y, hs.z + v))
def sec(y, w, t):   # blade section: edges along X, ridge along Z
    return [at(y, u, v) for u, v in ((w, 0), (0.45 * w, t), (-0.45 * w, t), (-w, 0), (-0.45 * w, -t), (0.45 * w, -t))]
P.loft([[at(0.135)], P.ring(at(0.128), 0.022, n=8, axis="y"), P.ring(at(0.112), 0.03, n=8, axis="y"),
        P.ring(at(0.096), 0.022, n=8, axis="y"), [at(0.09)]], "metal")
P.cylinder(at(0.095), at(-0.085), 0.019, n=8, role="leather")
P.loft([P.rect(at(-0.097 - abs(u) * 0.12, u), d, h, chamfer=0.004, axis="x") for u, d, h in
        ((-0.105, 0.016, 0.016), (-0.07, 0.012, 0.014), (0.0, 0.014, 0.016), (0.07, 0.012, 0.014), (0.105, 0.016, 0.016))],
       "metal")
P.loft([sec(-0.105, 0.034, 0.009), sec(-0.62, 0.03, 0.008), sec(-0.7, 0.02, 0.007), [at(-0.765)]], "metal")
