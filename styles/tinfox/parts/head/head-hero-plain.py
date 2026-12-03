# Plain hero head (tinfox, hero-m; Line rider), from specs/rider/reference: head-hero-square without eyes, brows and
# mouth (the goggles cover the eyes; the smile is the `face` part). Neck and nose (no ears: under the helmet).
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
P.loft([P.ring((0, 0.01, 1.38), 0.075, 0.07, n=8), P.ring((0, 0.01, 1.48), 0.08, 0.075, n=8)], "skin")
P.loft([[Vector((0, 0.0, 1.44))]] + [ring(*p) for p in prof] + [[Vector((0, 0.012, z1 + 0.006))]], "skin")
# no ears (2026-12-03): the helmet always covers them, and their tips showed below the goggles
# nose (v6): a rounded 8-sided loft from the bridge between the brows to a broad tip, back into the face under it;
# a broad tip (no nostril wings: Marcel)
# each ring spans from the nose's front back to 1 cm inside the face, so the nose is solid against it (v6: a
# tube of round rings floated up to 9 mm in front of the face and showed a gap from the side)
def nose_ring(z, front, rx, back=-0.13):
    return P.ring((0, (front + back) / 2, z), rx, (back - front) / 2, n=8)
P.loft([nose_ring(z, f, rx) for z, f, rx in ((1.655, -0.143, 0.009), (1.625, -0.162, 0.012), (1.6, -0.174, 0.019),
                                           (1.584, -0.18, 0.027), (1.568, -0.175, 0.025), (1.561, -0.156, 0.02))],
       "skin")
