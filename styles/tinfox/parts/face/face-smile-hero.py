# Calm smile (tinfox, hero-m; Line rider), from specs/rider/reference: a thin dark curved line under the nose, a
# shallow U with the corners turned up, lying on the hero head's real facets (head-hero-plain).
# Shared hero-m head shape (head-hero-square's rings and face surface), pasted into the rider's head and smile.
z1 = lm["head_top"].z
W = 0.93   # rider: face 7 % narrower than the guard's (sheet: skin ±0.12 m at the cheeks), 2026-12-03
N = 12   # facet pass (2026-11-19): 12 points, few broad planes like the sheet (v6 had 20)
def ring(z, sx, fy, by, bump, n=3.2):
    pts = []
    for k in range(N):
        t = 2 * math.pi * (k + 0.5) / N   # a flat face at the front, not a centre ridge
        s, c = math.sin(t), -math.cos(t)          # t = 0: front (-Y)
        x = W * sx * math.copysign(abs(s) ** (2 / n), s)
        r = fy if c < 0 else by
        y = r * math.copysign(abs(c) ** (2 / n), c)
        y -= bump * max(0.0, -c) ** 6               # centre-front profile
        pts.append(Vector((x, y, z)))
    return pts
prof = [(1.443, 0.07, 0.1, 0.05, 0.0), (1.455, 0.088, 0.116, 0.07, 0.03), (1.472, 0.103, 0.126, 0.088, 0.036),
        (1.49, 0.118, 0.132, 0.1, 0.03), (1.51, 0.126, 0.135, 0.115, 0.014), (1.535, 0.13, 0.136, 0.13, 0.002), (1.575, 0.132, 0.139, 0.145, 0.01), (1.615, 0.127, 0.139, 0.152, 0.0),
        (1.66, 0.124, 0.137, 0.156, 0.02), (1.7, 0.119, 0.13, 0.156, 0.005), (1.75, 0.108, 0.118, 0.146, 0.0),
        (z1, 0.08, 0.085, 0.112, 0.0)]
def face_y(x, z, out=0.0):
    """Front surface y at (x, z) on the actual facets (polygon incl. the centre-front bump, not the analytic
    superellipse), so features sit on the planes."""
    def on_ring(p):
        pts = sorted((q for q in ring(*p) if q.y < 0), key=lambda q: q.x)
        ax = abs(x)
        for a, b in zip(pts, pts[1:]):
            if a.x <= ax <= b.x or a.x <= -ax <= b.x:
                xx = ax if a.x <= ax <= b.x else -ax
                return a.y + (b.y - a.y) * (xx - a.x) / max(1e-9, b.x - a.x)
        return pts[len(pts) // 2].y
    for a, b in zip(prof, prof[1:]):
        if a[0] <= z <= b[0]:
            s = (z - a[0]) / (b[0] - a[0])
            return on_ring(a) + (on_ring(b) - on_ring(a)) * s - out
    return -0.1
xs = [-0.05, -0.04, -0.026, -0.012, 0.0, 0.012, 0.026, 0.04, 0.05]
zc = 1.528
def zz(x):
    u = abs(x) / 0.05
    return zc + 0.014 * u * u + 0.006 * max(0.0, u - 0.8) / 0.2
P.sweep([Vector((x, face_y(x, zz(x)) - 0.002, zz(x))) for x in xs],
        P.strap_profile(0.0075, 0.004, 0.0015), "eyes", [Vector((0, -1, 0))] * len(xs))
