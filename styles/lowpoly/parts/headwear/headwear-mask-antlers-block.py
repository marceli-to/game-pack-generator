# Bone mask with antlers (lowpoly chibi), from specs/shaman/reference: a thick bone plate (`secondary`) over the upper
# face, following the chibi head's facets (12 columns from the wearer's left round the front to the right, a flat
# front), its top edge straight across the brow at z ~1.18 and standing off the forehead (the hair sits under it), its
# lower edge rising from the cheek corners (z 0.865) to a shallow point over the nose (0.935), so the mouth shows; two
# dark eye holes over the head's eyes; red paint (`special`): a stripe from the top edge tapering to a point between
# the eyes and two slanted stripes on each cheek; a bevelled socket at each upper corner from which an antler
# (`accent`, 5-sided chamfered lofts) rises up, out and back to a fork with three tines (inner up, top up, outer out
# and back). Not for helmets/hats.
z0, z1 = lm["head_base"].z, lm["head_top"].z
HEAD = [(z0, 0.11, -0.12, 0.08, 0.05), (0.85, 0.17, -0.17, 0.14, 0.07), (0.97, 0.19, -0.18, 0.165, 0.08),
        (1.08, 0.18, -0.172, 0.16, 0.08), (z1, 0.12, -0.11, 0.11, 0.05)]

def head_at(z):
    z = max(HEAD[0][0], min(HEAD[-1][0], z))
    for a, b in zip(HEAD, HEAD[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return [u + (v - u) * t for u, v in zip(a[1:], b[1:])]

def surf(a, z, off):
    """Point on the head's faceted surface at angle a (deg, 0 = front, + towards the wearer's left), pushed off."""
    sx, f, b, r = head_at(z)
    cy, hy = (f + b) / 2, (b - f) / 2
    ring = P.rrect((0, cy, z), sx + off, hy + off, r + 0.4 * off, seg=1)
    d = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a))))
    best = 0.0
    for q0, q1 in zip(ring, ring[1:] + ring[:1]):
        a0, e = Vector((q0.x, q0.y - cy)), Vector((q1.x - q0.x, q1.y - q0.y))
        den = d.x * e.y - d.y * e.x
        if abs(den) < 1e-12:
            continue
        t_ = (a0.x * e.y - a0.y * e.x) / den
        u_ = (a0.x * d.y - a0.y * d.x) / den
        if t_ > 0 and -1e-9 <= u_ <= 1 + 1e-9:
            best = t_
    return Vector((d.x * best, cy + d.y * best, z))

def lerp(tab, x):
    for (x0, y0), (x1, y1) in zip(tab, tab[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return tab[0][1] if x < tab[0][0] else tab[-1][1]

BOTTOM = [(0, 0.928), (12, 0.92), (30, 0.89), (55, 0.852), (75, 0.842), (95, 0.858), (108, 0.89)]
TOP = [(0, 1.18), (60, 1.18), (85, 1.15), (108, 1.08)]
def off(a, z):
    """stands off the head 2 cm at the cheeks, more at the brow (the hair runs under it)"""
    return 0.02 + 0.03 * max(0.0, (z - 1.0) / 0.18) * (1 - 0.5 * abs(a) / 108)
COLS = [108 - 216 * k / 9 for k in range(10)]          # wearer's left -> front -> right
ROWS = [1.0, 0.62, 0.28, 0.0]                       # top -> bottom
def mpt(a, v, extra=0.0):
    zb, zt = lerp(BOTTOM, abs(a)), lerp(TOP, abs(a))
    z = zb + (zt - zb) * v
    return surf(a, z, off(a, z) + extra)
P.shell([[mpt(a, v) for a in COLS] for v in ROWS], 0.016, "secondary")

# eye holes: dark ovals set into the plate over the head's eyes
for s in (1, -1):
    c = surf(s * 22, 0.975, off(22, 0.975))
    P.loft([P.ring((c.x, c.y + 0.012, 0.975), 0.025, 0.042, n=8, axis="y"),
            P.ring((c.x, c.y - 0.003, 0.975), 0.025, 0.042, n=8, axis="y")], "eyes")

# red paint: thin plates lying 3 mm on the mask
def paint(grid_av):
    P.shell([[mpt(a, v, 0.003) for a, v in row] for row in grid_av], 0.004, "special")
P.shell([[mpt(8, 1.0, 0.003), mpt(0, 1.0, 0.003), mpt(-8, 1.0, 0.003)],
         [mpt(4.5, 0.62, 0.003), mpt(0, 0.62, 0.003), mpt(-4.5, 0.62, 0.003)],
         [mpt(1.2, 0.3, 0.003), mpt(0, 0.28, 0.003), mpt(-1.2, 0.3, 0.003)]], 0.004, "special")
for s in (1, -1):
    for v0 in (0.2, 0.03):
        row = lambda dv: [mpt(s * a, v0 + dv + 0.004 * (a - 30), 0.003) for a in (54, 42, 30)]
        g = [row(0.075), row(0.0)]
        if s < 0:
            g = [r[::-1] for r in g]
        P.shell(g, 0.004, "special")

# antler sockets at the upper corners, and the antlers
def frame(d):
    d = d.normalized()
    up = Vector((0, 0, 1)) if abs(d.z) < 0.9 else Vector((1, 0, 0))
    t = d.cross(up).normalized()
    return t, d.cross(t).normalized()
def ring5(c, d, r):
    t, b = frame(d)
    return [c + (t * math.cos(math.radians(90 + 72 * k)) + b * math.sin(math.radians(90 + 72 * k))) * r for k in range(5)]
def tube(pts, rs, role="accent"):
    rings = []
    for i, (p, r) in enumerate(zip(pts, rs)):
        a = pts[max(0, i - 1)]
        b = pts[min(len(pts) - 1, i + 1)]
        rings.append(ring5(p, b - a, r))
    tip = pts[-1] + (pts[-1] - pts[-2]).normalized() * rs[-1] * 0.6
    return P.loft(rings + [[tip]], role)

left = []
corner = mpt(80, 1.0)
sock = corner + Vector((-0.02, 0.0, -0.01))
left += P.loft([ring5(sock + Vector((-0.015, 0.02, -0.03)), Vector((0.3, 0.2, 1)), 0.04),
                ring5(sock + Vector((0.0, 0.0, 0.0)), Vector((0.3, 0.2, 1)), 0.048),
                ring5(sock + Vector((0.012, -0.01, 0.025)), Vector((0.3, 0.2, 1)), 0.036)], "secondary")
base = sock + Vector((0.0, 0.0, 0.0))
fork = Vector((0.25, 0.05, 1.3))
mid = base.lerp(fork, 0.5) + Vector((0, 0, 0.01))
left += tube([base, mid, fork], [0.044, 0.042, 0.04])
left += tube([fork - Vector((0.01, 0, 0.015)), Vector((0.24, 0.09, 1.465))], [0.036, 0.03])
left += tube([fork - Vector((0.015, 0, 0)), Vector((0.36, 0.17, 1.335)), Vector((0.43, 0.25, 1.39))], [0.036, 0.033, 0.029])
left += tube([mid, Vector((0.15, -0.01, 1.385))], [0.032, 0.027])
P.mirror_x(left)
