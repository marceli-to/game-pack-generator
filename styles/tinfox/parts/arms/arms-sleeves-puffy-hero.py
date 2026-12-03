# Puffy jacket sleeves (tinfox, hero-m; Line rider), from specs/rider/reference: thick loose sleeves (8-sided) from
# inside the jacket's shoulder, fullest at the elbow, a darker 10 cm cuff band standing 1 cm proud over the wrist,
# its opening dark inside. The mitten's cuff sits in it.
sh, el, wr = lm["shoulder.l"], lm["elbow.l"], lm["wrist.l"]
zc = sh.z
# (x, half depth (y), half height (z), role of the band after it)
rows = [(0.14, 0.1, 0.1, "primary"), (sh.x + 0.03, 0.112, 0.112, "primary"), (0.39, 0.118, 0.118, "primary"),
        (el.x + 0.02, 0.12, 0.12, "primary"), (0.6, 0.112, 0.112, "primary"), (wr.x - 0.115, 0.105, 0.105, "primary"),
        (wr.x - 0.113, 0.115, 0.115, "secondary"), (wr.x - 0.01, 0.112, 0.112, "secondary"),
        (wr.x - 0.008, 0.08, 0.08, "dark"), (wr.x - 0.06, 0.07, 0.07, None)]
def sec(xx, a, b):
    return P.rrect((xx, 0, zc), a, b, 0.38 * min(a, b), seg=1, axis="x")
faces = P.loft([sec(*r[:3]) for r in rows], [r[3] for r in rows[:-1]], cap_roles=("primary", "dark"))
P.mirror_x(faces)
