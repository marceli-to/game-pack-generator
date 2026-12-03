# Plain male head (rts, soldier-m), measured on specs/man-at-arms/reference (1.867 mm/px): chin 1.53, eyes 1.66,
# skull top 1.80, face ~0.17 wide. Few large planes: 12-point rings (smooth by angle), a jaw, a straight nose wedge,
# brow ridge, flat dark eye plates and brows, a short mouth line, simple ear plates (hidden under coifs and hoods).
N = 12
# (z, half width, front depth, back depth, y centre)
PROF = [(1.44, 0.055, 0.05, 0.055, 0.02), (1.50, 0.06, 0.055, 0.06, 0.015), (1.525, 0.07, 0.075, 0.075, 0.01),
        (1.545, 0.082, 0.095, 0.09, 0.01), (1.58, 0.09, 0.1, 0.105, 0.012), (1.62, 0.094, 0.1, 0.112, 0.012),
        (1.665, 0.098, 0.1, 0.118, 0.012), (1.70, 0.098, 0.1, 0.12, 0.012), (1.74, 0.09, 0.092, 0.112, 0.014),
        (1.775, 0.07, 0.07, 0.09, 0.016), (1.797, 0.035, 0.035, 0.045, 0.018)]
def ring(z, rx, rf, rb, cy, p=2.6):
    pts = []
    for i in range(N):
        t = math.radians(15 + i * 360 / N)
        c, s = math.cos(t), math.sin(t)
        x = rx * math.copysign(abs(c) ** (2 / p), c)
        y = (rb if s > 0 else rf) * math.copysign(abs(s) ** (2 / p), s)
        pts.append((x, cy + y, z))
    return pts
head = P.loft([ring(*r) for r in PROF] + [[(0, 0.02, 1.80)]], "skin")
def front(z):   # face surface y at the centre line
    for a, b in zip(PROF, PROF[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return -(a[2] + (b[2] - a[2]) * t) + (a[4] + (b[4] - a[4]) * t)
    return -0.09
# nose: wedge from the brow down to the tip, sticking out 2.6 cm
yb, yt = front(1.665), front(1.605)
nose = P.loft([[(-0.012, yb + 0.01, 1.668), (0.012, yb + 0.01, 1.668), (0.0, yb - 0.008, 1.668)],
               [(-0.02, yt + 0.012, 1.603), (0.02, yt + 0.012, 1.603), (0.0, yt - 0.026, 1.598)]], "skin")
P.loft([[(-0.022, yt + 0.012, 1.6), (0.022, yt + 0.012, 1.6), (0.0, yt - 0.024, 1.596)],
        [(-0.012, yt + 0.02, 1.588), (0.012, yt + 0.02, 1.588), (0.0, yt + 0.004, 1.588)]], "skin")
# brow ridge (a shallow wedge across the face), brows on it
yr = front(1.682)
P.loft([[(x, yr + 0.012, 1.672) , (x, yr - 0.008, 1.684), (x, yr + 0.012, 1.698)] for x in (-0.075, 0.075)], "skin")
for s in (-1, 1):
    bw = P.loft([[(s * x, yr - 0.01, z - 0.004), (s * x, yr - 0.004, z + 0.006), (s * x, yr + 0.004, z - 0.004)]
                 for x, z in ((0.012, 1.684), (0.068, 1.69))], "hair")
    # eyes: dark almond plates just in front of the face
    ye = front(1.662)
    P.loft([P.ring((s * 0.036, ye + 0.006, 1.662), 0.014, 0.006, n=6, axis="y"),
            P.ring((s * 0.036, ye - 0.004, 1.662), 0.012, 0.005, n=6, axis="y")], "eyes")
# mouth line
ym = front(1.565)
P.box((-0.022, ym - 0.004, 1.562), (0.022, ym + 0.01, 1.567), "dark")
# ears: flat plates on the sides
ears = P.loft([P.rrect((0.093, 0.025, 1.645), 0.022, 0.035, 0.015, seg=1, axis="x"),
               P.rrect((0.108, 0.03, 1.645), 0.018, 0.03, 0.012, seg=1, axis="x")], "skin")
P.mirror_x(ears)
