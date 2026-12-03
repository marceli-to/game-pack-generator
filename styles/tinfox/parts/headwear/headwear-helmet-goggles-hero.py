# Snowboard helmet + goggles (tinfox, hero-m; Line rider), v2 from rows measured on specs/rider/reference (2.11 mm/px).
# Shell: a rounded off-white dome (12 columns, flat facet at the front) to 1.893 m, widest at the strap (±0.206,
# back 0.245); its edge is high in front (1.755, a rolled lip over the goggles), drops behind the goggle sides to the
# strap and runs low over the ears and the nape (1.54). Goggles: one chunky teal frame on a gently curved front
# (centre y −0.207, sides 6 cm further back), thin above the lens, wide at the sides where it runs into the strap,
# a notch over the nose; the dark lens is recessed inside it. Strap: a wide teal band round the back at the
# frame's side height (1.615–1.678). Covers the ears (the eyes are under the lens).
P.covers = ["ears"]
N = 12
# (z, half width, front, back), from the sheet's front and side views
dims = [(1.54, 0.183, 0.19, 0.198), (1.58, 0.194, 0.2, 0.224), (1.65, 0.207, 0.205, 0.245),
        (1.72, 0.205, 0.208, 0.243), (1.765, 0.197, 0.202, 0.237), (1.8, 0.179, 0.182, 0.215),
        (1.832, 0.155, 0.16, 0.188), (1.866, 0.117, 0.115, 0.14), (1.884, 0.078, 0.074, 0.106)]
TOP = 1.893
def dim(z):
    z = max(dims[0][0], min(dims[-1][0], z))
    for a, b in zip(dims, dims[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return [u + (v - u) * t for u, v in zip(a[1:], b[1:])]
def col(k):
    t = 2 * math.pi * (k + 0.5) / N
    return math.sin(t), -math.cos(t)
def pt(k, z, out=0.0, n=2.4):
    s, c = col(k)
    sx, f, b = dim(z)
    x = (sx + out) * math.copysign(abs(s) ** (2 / n), s)
    y = (f + out if c < 0 else b + out) * math.copysign(abs(c) ** (2 / n), c)
    return Vector((x, y, z))
# edge height per column (front 15 deg, 45, 75 = behind the goggle side, 105.., back 165)
RIM = {0: 1.738, 1: 1.715, 2: 1.56, 3: 1.548, 4: 1.54, 5: 1.542}
def rim(k):
    return RIM[min(k, N - 1 - k)]
def lip(k):
    s, c = col(k)
    return 0.016 * max(0.0, -c) ** 2
levels = [0.0, 0.05, 0.22, 0.44, 0.64, 0.82, 0.94]
outer = []
for i, s in enumerate(levels):
    o = [1.0, 0.55] + [0.0] * (len(levels) - 2)
    outer.append([pt(k, rim(k) + (TOP - rim(k)) * s, lip(k) * o[i]) for k in range(N)])
inner_rim = [pt(k, rim(k) + 0.004, -0.028) for k in range(N)]
inner_up = [pt(k, max(1.79, rim(k) + 0.03), -0.05) for k in range(N)]
rings = [[Vector((0, 0.012, TOP))]] + outer[::-1] + [inner_rim, inner_up, [Vector((0, 0.01, 1.84))]]
P.loft(rings, lambda b, i: "dark" if b >= len(outer) else "armor")

# goggles (v3, after Marcel's crop of the sheet): narrower than the helmet (±0.185), a soft frame of even width (top
# 1.8 cm, sides 3.5, bottom 2) round a big lens (±0.15, 8.5 cm tall, notch over the nose), only 5 cm deep so its top
# tucks under the helmet's lip; the strap (5.4 cm) leaves the frame's sides and wraps the helmet.
K = 1.4
def y0(x):
    return -0.207 + K * x * x
def S(x, z, d):                       # d: offset along the front's normal (+ = out)
    n = Vector((2 * K * x, -1, 0)).normalized()
    return Vector((x, y0(x), z)) + n * d
# v4 (Marcel: rounder at the sides, rounder than the sheet): flat top, each end an almost circular arc round
# (±0.115, 1.665), the bottom running in to the notch over the nose. Outer: ±0.19, 1.583-1.747; lens: ±0.155,
# 1.609-1.722. Both use the same arc angles so the frame's rings line up.
XC, ZM = 0.115, 1.665
ARC = (65, 40, 15, -10, -35, -60, -82)
def arc(rx, rz):
    return [(XC + rx * math.cos(math.radians(t)), ZM + rz * math.sin(math.radians(t))) for t in ARC]
lens_h = ([(0, 1.722), (0.06, 1.722), (0.105, 1.721)] + arc(0.04, 0.056)
          + [(0.075, 1.611), (0.05, 1.62), (0.025, 1.637), (0, 1.65)])
out_h = ([(0, 1.747), (0.06, 1.747), (0.105, 1.746)] + arc(0.075, 0.082)
         + [(0.07, 1.586), (0.04, 1.603), (0.017, 1.618), (0, 1.623)])
def full(h):                           # right half top -> bottom, then the left half back up
    return h + [(-x, z) for x, z in h[-2:0:-1]]
L, O = full(lens_h), full(out_h)
def mix(t):
    return [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(L, O)]
ZC = 1.668
def on(cont, d):
    return [S(x, z, d) for x, z in cont]
g_rings = [[S(0, ZC, -0.01)],
           on([(x * 0.55, ZC + (z - ZC) * 0.55) for x, z in L], -0.008),
           on(L, -0.005), on(L, 0.008), on(mix(0.2), 0.015), on(mix(0.5), 0.018), on(mix(0.8), 0.015),
           on(O, 0.006), on(O, -0.008), on(O, -0.05)]
P.loft(g_rings, lambda b, i: "dark" if b < 2 else "accent")

# strap: from inside the frame's sides round the back, 0.5 cm proud of the shell's facets
def row(z):
    a = Vector((0.178, y0(0.178) + 0.03, z))
    return [a] + [pt(k, z, 0.005) for k in range(2, 10)] + [Vector((-a.x, a.y, z))]
P.shell([row(1.699), row(1.632)], 0.01, "accent")
