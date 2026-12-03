# Padded gambeson tunic (rts, soldier-m), measured on specs/militia/reference: mid-thigh tunic (hem 0.69, ±0.22) with a
# team band round the hem and a team stand-up collar, rope belt at 1.04 with a knot and two hanging ends on the
# wearer's left. Roles: secondary (tunic), primary (team), special (rope).
PROF = [(0.69, 0.22, 0.155, 0.15), (0.85, 0.205, 0.138, 0.132), (0.95, 0.19, 0.128, 0.122), (1.04, 0.178, 0.118, 0.112),
        (1.15, 0.19, 0.122, 0.116), (1.3, 0.205, 0.126, 0.116), (1.4, 0.2, 0.116, 0.106), (1.46, 0.14, 0.095, 0.09),
        (1.5, 0.07, 0.065, 0.07)]
PW = 2.8
def prof(z):
    for a, b in zip(PROF, PROF[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return [a[k] + (b[k] - a[k]) * t for k in (1, 2, 3)]
    return list(PROF[-1][1:]) if z > PROF[-1][0] else list(PROF[0][1:])
def ring(z, d=0.0, n=14):
    rx, rf, rb = prof(z)
    pts = []
    for i in range(n):
        t = math.radians(360 / n / 2 + i * 360 / n)
        c, s = math.cos(t), math.sin(t)
        pts.append(((rx + d) * math.copysign(abs(c) ** (2 / PW), c),
                    ((rb if s > 0 else rf) + d) * math.copysign(abs(s) ** (2 / PW), s), z))
    return pts
P.loft([ring(r[0]) for r in PROF], "secondary", cap_roles=("dark", "secondary"))
# team hem band
P.loft([ring(z, d) for z, d in ((0.685, 0.004), (0.69, 0.012), (0.735, 0.012), (0.742, 0.004))], "primary")
# stand-up collar round the neck
P.shell([P.ring((0, 0.008, z), rx, ry, n=12) for z, rx, ry in ((1.46, 0.097, 0.09), (1.54, 0.08, 0.076))],
        -0.012, "primary", cyclic=True)
# rope belt, knot and two ends on the wearer's left front
P.loft([ring(z, d, n=16) for z, d in ((1.025, 0.008), (1.03, 0.016), (1.05, 0.016), (1.055, 0.008))], "special")
yk = -prof(1.04)[1] - 0.02
P.loft([P.ring((0.05, yk + 0.005, 1.04), 0.022, 0.02, n=8, axis="y"), P.ring((0.05, yk - 0.012, 1.04), 0.02, 0.018, n=8, axis="y")], "special")
for dx, zb in ((0.035, 0.84), (0.065, 0.87)):
    P.loft([P.ring((dx, yk - 0.004, z), 0.011, n=6) for z in (1.03, 0.94, zb)], "special")
