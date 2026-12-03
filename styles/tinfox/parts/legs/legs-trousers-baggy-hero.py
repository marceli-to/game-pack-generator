# Baggy snow trousers (tinfox, hero-m; Line rider), from specs/rider/reference (2.11 mm/px): wide straight legs
# (8-sided), widening to the knee and below, centred further out towards the boots (x 0.135 at the crotch, 0.19
# at the cuff), falling over the boot tops to 0.18 m; the cuff opening dark inside.
hip, kn = lm["hip.l"], lm["knee.l"]
# (z, centre x, half width, half depth, y centre)
rows = [(0.93, 0.115, 0.1, 0.105, 0.0), (hip.z, 0.13, 0.12, 0.14, -0.01), (0.72, 0.14, 0.13, 0.162, -0.02),
        (0.56, 0.168, 0.142, 0.166, -0.03), (kn.z, 0.183, 0.152, 0.176, -0.02), (0.3, 0.192, 0.165, 0.19, -0.008),
        (0.225, 0.19, 0.16, 0.188, 0.0), (0.185, 0.19, 0.15, 0.18, 0.004)]
def sec(z, x, rx, ry, dy):
    return P.rrect((x, dy, z), rx, ry, 0.36 * min(rx, ry), seg=1)
rings = [sec(*r) for r in rows] + [sec(0.185, 0.19, 0.115, 0.14, 0.004), sec(0.24, 0.19, 0.1, 0.12, 0.004)]
legs = P.loft(rings, ["metal"] * (len(rows) - 1) + ["dark", "dark"], cap_roles=("metal", "dark"))
P.mirror_x(legs)
