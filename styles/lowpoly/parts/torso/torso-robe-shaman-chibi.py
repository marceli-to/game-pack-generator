# Shaman robe (lowpoly chibi), from specs/shaman/reference: a long robe (`primary`, 20 facets, a flat facet at the
# front) flaring from the waist to a ragged hem whose points hang down to z ~0.10 (every other column), so the
# trousers and foot wraps show between them; a wrap-over V at the neck (two raised lapels); a soft hood lying on the
# shoulders and the upper back; a necklace (dark cord) of seven teeth and fangs (`secondary`), the longest in the
# middle; a thick rope belt (`accent`) with a knot on the wearer's right front and two long hanging ends with knots.
# Shoulder feathers are in the arms part, the pouch is an accessory. th: 0 = front (-Y), 90 = +X (wearer's left).
NC = 20
TH = [9 + 18 * k for k in range(NC)]
rings = [  # (z, rx, ry, y offset)
    (0.778, 0.07, 0.066, 0.0), (0.764, 0.15, 0.12, 0.0), (0.726, 0.19, 0.142, 0.0), (0.62, 0.186, 0.145, 0.0),
    (0.52, 0.18, 0.145, 0.0), (0.42, 0.195, 0.158, 0.004), (0.30, 0.24, 0.19, 0.008), (0.19, 0.27, 0.215, 0.01),
]
def pt(th, rx, ry, dy, z):
    t = math.radians(th)
    return Vector((rx * math.sin(t), -ry * math.cos(t) + dy, z))
body = [[pt(th, rx, ry, dy, z) for th in TH] for z, rx, ry, dy in rings]
# ragged hem: alternate columns hang down to a point, the others are cut higher; both flare a little more
hem = []
for k, th in enumerate(TH):
    z = 0.1 if k % 2 == 0 else 0.165
    o = 1.06 if k % 2 == 0 else 1.03
    hem.append(pt(th, 0.27 * o, 0.215 * o, 0.012, z))
P.loft(body + [hem], "primary", cap_roles=("primary", "dark"))

def size(z):
    for (z1, a1, b1, d1), (z0, a0, b0, d0) in zip(rings, rings[1:]):
        if z0 <= z <= z1:
            t = (z - z0) / (z1 - z0)
            return a0 + (a1 - a0) * t, b0 + (b1 - b0) * t, d0 + (d1 - d0) * t
    return rings[0][1:] if z > rings[0][0] else rings[-1][1:]

def surf(th, z, out=0.0):
    """Point on the faceted robe surface (on the facet chord at angle th), pushed out along the facet normal."""
    rx, ry, dy = size(z)
    th = th % 360
    k = int(((th - 9) % 360) // 18)
    a0 = 9 + 18 * k
    a, b = pt(a0, rx, ry, dy, z), pt(a0 + 18, rx, ry, dy, z)
    f = ((th - a0) % 360) / 18
    p = a.lerp(b, f)
    e = b - a
    n = Vector((e.y, -e.x, 0)).normalized()
    if n.dot(Vector((p.x, p.y - dy, 0))) < 0:
        n = -n
    return p + n * out

# lapels: two raised straps from the collar down to a V on the chest (the wearer's left over the right)
for s, o in ((1, 0.006), (-1, 0.0)):
    path = [surf(s * 30, 0.77, o), surf(s * 14, 0.715, o), surf(s * 2, 0.655, o)]
    P.sweep(path, P.strap_profile(0.03, 0.01, 0.004), "primary", [Vector((0, -1, 0.3))] * len(path))

# hood lying on the shoulders (as on the healer)
def edge_z(th):
    d = abs(((th - 180) + 180) % 360 - 180) / 130.0
    return 0.60 + (0.755 - 0.60) * min(1.0, d) ** 0.8
cols = [50 + 260 * k / 12 for k in range(13)]
hood = []
for t, bulge in ((0.0, 0.012), (0.3, 0.03), (0.65, 0.036), (1.0, 0.016)):
    row = []
    for th in cols:
        z = 0.785 + (edge_z(th) - 0.785) * t
        if t == 0.0:
            row.append(pt(th, 0.088, 0.084, 0.006, z))
        else:
            row.append(surf(th, z, bulge + 0.012))
    hood.append(row)
P.shell(hood, 0.016, "primary", edge_role="primary")

# necklace: a cord hanging in a U round the neck, teeth hanging from it
def cord_z(th):
    return 0.668 + 0.08 * min(1.0, abs(th) / 75.0) ** 1.6
cord = [surf(th, cord_z(th), 0.016) for th in range(-75, 76, 15)]
P.sweep(cord, P.strap_profile(0.009, 0.007, 0.002), "dark", [Vector((0, -1, 0.2))] * len(cord))
for th, L, w in ((0, 0.105, 0.026), (14, 0.085, 0.022), (-14, 0.085, 0.022), (29, 0.07, 0.019), (-29, 0.07, 0.019),
                 (45, 0.055, 0.016), (-45, 0.055, 0.016)):
    top = surf(th, cord_z(th) + 0.004, 0.022)
    n = (surf(th, cord_z(th), 0.03) - surf(th, cord_z(th), 0.0)).normalized()
    side = Vector((math.cos(math.radians(th)), math.sin(math.radians(th)), 0))
    down = Vector((0, 0, -1))
    def tring(c, s):
        return [c + side * w * s, c + n * w * 0.6 * s, c - side * w * s, c - n * w * 0.6 * s]
    mid = top + down * L * 0.5 + n * 0.008
    tip = top + down * L + n * 0.018 + side * (0.01 if th >= 0 else -0.01)
    P.loft([tring(top, 1.0), tring(mid, 0.8), [tip]], "secondary")

# rope belt: a thick round band, a knot on the wearer's right front, two hanging ends with knots
BZ = 0.47
rx, ry, dy = size(BZ)
P.loft([P.ring((0, dy, z), rx + o, ry + o, n=12, phase=0) for z, o in ((BZ - 0.016, -0.002), (BZ - 0.008, 0.014),
                                                                           (BZ + 0.008, 0.014), (BZ + 0.016, -0.002))],
       "accent")
knot = surf(-20, BZ, 0.026)
P.loft([[knot + Vector((0, 0, -0.03))]] + [P.ring(knot + Vector((0, 0, h)), r, r * 0.8, n=6) for h, r in
                                            ((-0.016, 0.026), (0.0, 0.032), (0.016, 0.026))]
       + [[knot + Vector((0, 0, 0.03))]], "accent")
for dx, z1, zk in ((-0.016, 0.255, 0.33), (0.016, 0.28, 0.36)):
    a = knot + Vector((dx, 0.0, -0.012))
    b = Vector((a.x + dx * 0.4, surf(-20, z1, 0.03).y, z1))
    P.cylinder(a, b, 0.015, n=5, role="accent")
    k = a.lerp(b, (a.z - zk) / (a.z - z1))
    P.loft([[k + Vector((0, 0, 0.016))], P.ring(k, 0.022, n=5), [k + Vector((0, 0, -0.016))]], "accent")
    P.loft([[b + Vector((0, 0, 0.012))], P.ring(b, 0.021, n=5), [b + Vector((0, 0, -0.022))]], "accent")
