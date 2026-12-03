# Kettle hat over a mail coif (rts, soldier-m), measured on specs/long-swordsman/reference: a steel dome (top 1.84,
# base radius 0.116) on a wide brim (radius 0.2), the hat tipped back 12° (brim front 1.72, back 1.63); the coif frames the face and
# falls onto the shoulders (bottom ±0.17 at 1.43).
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
N = 12
def ell(z, rx, rf, rb, cy=0.012, p=2.4, a0=0.0, a1=360.0, n=N, closed=True):
    pts = []
    for i in range(n if closed else n + 1):
        t = math.radians(a0 + (a1 - a0) * i / n)
        c, s = math.cos(t), math.sin(t)
        pts.append((rx * math.copysign(abs(c) ** (2 / p), c), cy + (rb if s > 0 else rf) * math.copysign(abs(s) ** (2 / p), s), z))
    return pts
# coif: closed cone round the neck onto the shoulders, open hood round the face
low = [(1.425, 0.175, 0.14, 0.14, 0.0), (1.46, 0.15, 0.122, 0.128, 0.004), (1.505, 0.104, 0.09, 0.104, 0.01),
       (1.545, 0.102, 0.08, 0.116, 0.014)]
P.loft([ell(*r) for r in low], "armor", cap_roles=("armor", "dark"))
rows = [(1.53, 0.1, 0.1, 0.11), (1.59, 0.102, 0.108, 0.12), (1.65, 0.108, 0.11, 0.128), (1.72, 0.108, 0.108, 0.128)]
P.shell([ell(z, rx, rf, rb, a0=-72, a1=252, n=8, closed=False) for z, rx, rf, rb in rows], -0.012, "armor")
# brim: a sloping ring, thick at the rim
N2 = 12
def circ(z, r, cy=0.012):
    return [(r * math.cos(math.radians(i * 360 / N2)), cy + r * math.sin(math.radians(i * 360 / N2)), z) for i in range(N2)]
brim = P.loft([circ(1.69, 0.118), circ(1.668, 0.196), circ(1.656, 0.2), circ(1.65, 0.192), circ(1.675, 0.118)], "metal")
dome = P.loft([circ(1.695, 0.12), circ(1.74, 0.118), circ(1.79, 0.1), circ(1.825, 0.066), circ(1.838, 0.03), [(0, 0.012, 1.843)]], "metal")
# the sheet wears it tipped back: brim front 1.72, back 1.63
piv = Vector((0, 0.012, 1.70))
P.transform(brim + dome, Matrix.Translation(piv) @ Matrix.Rotation(math.radians(-12), 4, "X") @ Matrix.Translation(-piv))
