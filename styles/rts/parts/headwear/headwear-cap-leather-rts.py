# Leather cap (rts, soldier-m), measured on specs/militia/reference: a round skull cap with a rolled band, low at the
# back (front edge 1.685, back 1.62), top 1.84. Sits over the hair.
# shared: the plain head's profile (head-plain-rts), for parts that sit on it
HP = [(1.44, 0.055, 0.05, 0.055, 0.02), (1.50, 0.06, 0.055, 0.06, 0.015), (1.525, 0.07, 0.075, 0.075, 0.01),
      (1.545, 0.082, 0.095, 0.09, 0.01), (1.58, 0.09, 0.1, 0.105, 0.012), (1.62, 0.094, 0.1, 0.112, 0.012),
      (1.665, 0.098, 0.1, 0.118, 0.012), (1.70, 0.098, 0.1, 0.12, 0.012), (1.74, 0.09, 0.092, 0.112, 0.014),
      (1.775, 0.07, 0.07, 0.09, 0.016), (1.797, 0.035, 0.035, 0.045, 0.018)]
def hprof(z):
    for a, b in zip(HP, HP[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return [a[k] + (b[k] - a[k]) * t for k in range(1, 5)]
    return list(HP[0][1:]) if z < HP[0][0] else list(HP[-1][1:])
def hpt(ang, z, d=0.0, p=2.4):
    """point on the head surface at angle ang (deg; 0 = +x, 90 = back, 270 = front), height z, d metres out"""
    rx, rf, rb, cy = hprof(z)
    t = math.radians(ang); c, s = math.cos(t), math.sin(t)
    x = (rx + d) * math.copysign(abs(c) ** (2 / p), c)
    y = ((rb if s > 0 else rf) + d) * math.copysign(abs(s) ** (2 / p), s)
    return (x, cy + y, z)
P.covers = ["ears"]
N = 16
def band_z(ang, front, back):   # edge height round the head: front (270°) -> back (90°)
    return back + (front - back) * (1 - math.sin(math.radians(ang))) / 2
rings = []
for zf, zb, d in ((1.672, 1.615, 0.014), (1.677, 1.62, 0.036), (1.715, 1.66, 0.04), (1.72, 1.665, 0.03)):
    rings.append([hpt(i * 360 / N, band_z(i * 360 / N, zf, zb), d) for i in range(N)])
# round crown: rings follow a dome over the head (top 1.845), not the head's own narrowing top
for z, k in ((1.75, 1.0), (1.785, 0.9), (1.815, 0.72), (1.835, 0.45)):
    rx, rf, rb, cy = hprof(1.72)
    rings.append([(x * k * 1.33, cy + (y - cy) * k * 1.3, z) for x, y, _ in [hpt(i * 360 / N, 1.72, 0.0) for i in range(N)]])
P.loft(rings + [[(0, 0.022, 1.848)]], "leather", cap_roles=("dark", "leather"))
