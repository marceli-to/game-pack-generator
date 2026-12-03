# Mail shirt + team tabard + belt (rts, soldier-m), measured on specs/man-at-arms/reference: mail body to a knee-length
# skirt (hem 0.51, ±0.21), tabard front and back as one sheet over the shoulders (±0.19 at the chest, hem 0.59,
# square-ish under the coif), broad leather belt at 1.0. Roles: armor (mail), primary (team tabard), accent (belt).
# (z, half width, front depth, back depth)
PROF = [(0.51, 0.24, 0.16, 0.16), (0.75, 0.215, 0.14, 0.14), (0.93, 0.195, 0.125, 0.12),
        (1.0, 0.185, 0.118, 0.115), (1.12, 0.2, 0.125, 0.12), (1.3, 0.225, 0.135, 0.125),
        (1.42, 0.225, 0.125, 0.115), (1.47, 0.16, 0.105, 0.1), (1.51, 0.07, 0.065, 0.07)]
PW = 2.8
def prof(z):
    for a, b in zip(PROF, PROF[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return [a[k] + (b[k] - a[k]) * t for k in (1, 2, 3)]
    return list(PROF[-1][1:]) if z > PROF[-1][0] else list(PROF[0][1:])
def ring(z, d=0.0, n=12):
    rx, rf, rb = prof(z)
    pts = []
    for i in range(n):
        t = math.radians(360 / n / 2 + i * 360 / n)
        c, s = math.cos(t), math.sin(t)
        pts.append(((rx + d) * math.copysign(abs(c) ** (2 / PW), c),
                    ((rb if s > 0 else rf) + d) * math.copysign(abs(s) ** (2 / PW), s), z))
    return pts
def surf_y(x, z, side, d=0.0):  # side -1 front, +1 back
    rx, rf, rb = prof(z)
    rx, r = rx + d, (rf if side < 0 else rb) + d
    u = min(abs(x) / rx, 0.999)
    return side * r * (1 - u ** PW) ** (1 / PW)
P.loft([ring(r[0]) for r in PROF], "armor", cap_roles=("dark", "armor"))
# tabard: columns across x, each running front hem -> over the shoulder -> back hem
XS = [-0.205, -0.14, -0.07, 0.0, 0.07, 0.14, 0.205]
ZF = [0.59, 0.8, 0.95, 1.0, 1.1, 1.27, 1.39]
def top_z(x):   # where the torso narrows to |x| (shoulder line)
    ax = abs(x)
    for a, b in zip(PROF[5:], PROF[6:]):
        if a[1] >= ax >= b[1]:
            return a[0] + (b[0] - a[0]) * (a[1] - ax) / (a[1] - b[1])
    return 1.42
D = 0.014
cols = []
for x in XS:
    zt = top_z(x * 1.06) + D
    col = [(x * (1.02 if z < 0.95 else 1.0), surf_y(x, z, -1, D), z) for z in ZF]
    col += [(x, surf_y(x, 1.4, -1, D) * 0.55, zt - 0.006), (x, 0.0, zt), (x, surf_y(x, 1.4, 1, D) * 0.55, zt - 0.006)]
    col += [(x * (1.02 if z < 0.95 else 1.0), surf_y(x, z, 1, D), z) for z in reversed(ZF)]
    cols.append(col)
grid = [[cols[j][i] for j in range(len(XS))] for i in range(len(cols[0]))]
P.shell(grid, -0.008, "primary")
# belt over the tabard
P.loft([ring(z, d) for z, d in ((0.975, 0.02), (0.982, 0.027), (1.03, 0.027), (1.037, 0.02))], "accent")
