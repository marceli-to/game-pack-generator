# Snowboard jacket (tinfox, hero-m; Line rider), from specs/rider/reference (2.11 mm/px): a loose boxy orange body
# (8-sided sections) from broad shoulders to a hem 13 cm below the hips, a darker hem band standing 1 cm proud,
# a tall stand-up funnel collar (front 1.48, back 1.515) with the chin just behind it, a teal zip line from the
# collar rim to the hem; the pack's two sage shoulder straps (part of the jacket so they bend with it): over the
# shoulder top, down the chest sides to under the arms, and down the back into the pack.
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
# body surface (front side -1 / back +1) at (x, z), on the chamfered sections
def surf_y(x, z, side):
    for a, b in zip(body, body[1:]):
        if b[0] <= z <= a[0]:
            t = (z - a[0]) / (b[0] - a[0])
            _, sx, f, bk, r = [u + (v - u) * t for u, v in zip(a, b)]
            y = f if side < 0 else bk
            dx = abs(x) - (sx - r)
            if dx > 0:
                y -= side * min(dx, r)
            return y
    return 0.0
def top_z(x, y):   # top of the shoulder (the body's top ring and the 1.365 ring)
    return 1.4 - 0.12 * max(0.0, abs(x) - 0.17)
prof = P.strap_profile(0.085, 0.018, 0.005)
# front: from behind the collar over the shoulder, down the chest side to under the arm
front = [(0.165, 0.02), (0.165, -0.06), (0.17, -0.13)]
path = [Vector((x, y, top_z(x, y) + 0.003)) for x, y in front]
nrm = [Vector((0, 0, 1)), Vector((0, -0.3, 1)).normalized(), Vector((0, -0.7, 0.7)).normalized()]
for x, z in ((0.178, 1.33), (0.198, 1.24), (0.218, 1.15), (0.232, 1.07)):
    path.append(Vector((x, surf_y(x, z, -1), z)))
    nrm.append(Vector((0.25, -1, 0)).normalized())
s1 = P.sweep(path, prof, "special", nrm)
# back: from the shoulder top down into the pack
back = [(0.165, 0.0, None), (0.165, 0.1, None), (0.165, None, 1.35), (0.165, None, 1.3)]
path, nrm = [], []
for x, y, z in back:
    if z is None:
        path.append(Vector((x, y, top_z(x, y) + 0.003))); nrm.append(Vector((0, 0.4, 1)).normalized())
    else:
        path.append(Vector((x, surf_y(x, z, 1), z))); nrm.append(Vector((0, 1, 0)))
s2 = P.sweep(path, prof, "special", nrm)
P.mirror_x(s1 + s2)
