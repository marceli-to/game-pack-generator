# Snowboard jacket (tinfox, hero-m; Line rider), from specs/rider/reference (2.11 mm/px): a loose boxy body (green since 2026-12-03)
# (8-sided sections) from broad shoulders to a hem 13 cm below the hips, a darker hem band standing 1 cm proud,
# a tall stand-up funnel collar (front 1.48, back 1.515) with the chin just behind it, a teal zip line from the
# collar rim to the hem. (v1 carried the pack's shoulder straps; the pack was dropped, 2026-12-03.)
def ring(z, sx, f, b, r):
    return P.rrect((0, (f + b) / 2, z), sx, (b - f) / 2, r, seg=1)
# (z, half width, front, back, chamfer)
body = [(1.4, 0.2, -0.16, 0.17, 0.09), (1.365, 0.262, -0.188, 0.19, 0.12), (1.29, 0.275, -0.203, 0.2, 0.13),
        (1.12, 0.272, -0.222, 0.2, 0.12), (0.96, 0.272, -0.232, 0.2, 0.11), (0.815, 0.272, -0.234, 0.2, 0.11)]
band = [(0.815, 0.282, -0.244, 0.21, 0.11), (0.725, 0.28, -0.242, 0.208, 0.11)]
rings = [ring(*b) for b in body] + [ring(*b) for b in band] + [ring(0.725, 0.25, -0.212, 0.178, 0.1),
                                                              ring(0.8, 0.22, -0.18, 0.15, 0.09)]
roles = ["primary"] * (len(body) - 1) + ["primary", "secondary", "dark", "dark"]
P.loft(rings, roles, cap_roles=("primary", "dark"))
# collar: a stand-up funnel, its rim sloping down to the front
def sloped(rg, z_back, z_front):
    ys = [q.y for q in rg]
    y0, y1 = min(ys), max(ys)
    return [Vector((q.x, q.y, z_front + (z_back - z_front) * ((q.y - y0) / (y1 - y0)) ** 0.8)) for q in rg]
col = [sloped(ring(1.38, 0.17, -0.155, 0.155, 0.07), 1.385, 1.37),
       sloped(ring(1.44, 0.182, -0.168, 0.175, 0.075), 1.465, 1.43),
       sloped(ring(1.48, 0.188, -0.174, 0.19, 0.075), 1.515, 1.48)]
P.shell(col, 0.02, "primary", cyclic=True)
# zip: down the collar front and the body front to the hem
zip_path = [(1.478, -0.176), (1.43, -0.17), (1.385, -0.162), (1.365, -0.19), (1.29, -0.205), (1.12, -0.224),
            (0.96, -0.234), (0.82, -0.236), (0.81, -0.246), (0.728, -0.244)]
P.sweep([Vector((0, y, z)) for z, y in zip_path], P.strap_profile(0.032, 0.004, 0.0012), "accent",
        [Vector((0, -1, 0))] * len(zip_path))
