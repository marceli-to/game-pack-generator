# Longsword (rts, soldier-m), from specs/weapons/reference/sheet.png (item 2), 1.10 m: as the arming sword, with a
# hand-and-a-half grip and a longer blade. Weapon grip along the handslot axis (-Y in the T-pose).
hs = lm["handslot.r"]
def at(y, u=0.0, v=0.0):
    return Vector((hs.x + u, y, hs.z + v))
def sec(y, w, t):
    return [at(y, u, v) for u, v in ((w, 0), (0.45 * w, t), (-0.45 * w, t), (-w, 0), (-0.45 * w, -t), (0.45 * w, -t))]
P.loft([[at(0.215)], P.ring(at(0.208), 0.024, n=8, axis="y"), P.ring(at(0.19), 0.033, n=8, axis="y"),
        P.ring(at(0.172), 0.024, n=8, axis="y"), [at(0.165)]], "metal")
P.cylinder(at(0.17), at(-0.085), 0.019, n=8, role="leather")
P.loft([P.rect(at(-0.097 - abs(u) * 0.12, u), d, h, chamfer=0.004, axis="x") for u, d, h in
        ((-0.12, 0.016, 0.016), (-0.08, 0.012, 0.014), (0.0, 0.014, 0.016), (0.08, 0.012, 0.014), (0.12, 0.016, 0.016))],
       "metal")
P.loft([sec(-0.105, 0.036, 0.009), sec(-0.78, 0.032, 0.008), sec(-0.82, 0.024, 0.007), [at(-0.885)]], "metal")
