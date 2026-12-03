# Battering ram (lowpoly, AoE), from ~/Desktop/aoe-prompts/lowpoly/02-battering-ram.png (side, front, back, top).
# WORLD prop (root STYLE.md §9b): front (ram head) towards -Y, origin on the floor at the footprint's centre.
# ~1.9 m wide, ~3.6 m long, ~2.5 m high. Main mesh: wooden frame (two rails, cross beams, four posts with braces,
# A-frame gables, ridge beam), axles, hides on the roof (`primary` -> team cell 17), cream ropes over the hides.
# Pieces the game moves: `wheel_fl/fr/bl/br` (children of `axle_*` anchors at the wheel centres: turn about X)
# and `log` (log + iron head + chains, child of `log_pivot` on the beam it hangs from: swing about X).
V = Vector
def bx(x0, y0, z0, x1, y1, z1, role="secondary"):
    P.box((x0, y0, z0), (x1, y1, z1), role)
def beam(a, b, s, role="secondary"):
    """Square beam from a to b, side s (4-sided cylinder turned 45 deg so its faces are axis-aligned)."""
    a, b = V(a), V(b)
    d = (b - a).normalized()
    up = V((0, 0, 1)) if abs(d.z) < 0.9 else V((1, 0, 0))
    t = d.cross(up).normalized(); u = t.cross(d).normalized()
    h = s / 2
    ring = lambda c: [c + t * h + u * h, c - t * h + u * h, c - t * h - u * h, c + t * h - u * h]
    P.loft([ring(a), ring(b)], role)

RX, RY = 0.62, 1.42          # rails: half width (centre), half length
RZ0, RZ1 = 0.46, 0.66        # rail bottom/top
PX, PY = 0.62, 1.2           # posts
EZ = 1.86                    # eave / tie beam top
WX, WY, WR = 0.84, 0.86, 0.42  # wheel centre x, y, radius
# base frame
for s in (1, -1):
    bx(s * RX - 0.1, -RY, RZ0, s * RX + 0.1, RY, RZ1)
for y in (-RY + 0.1, RY - 0.1):
    bx(-RX + 0.1, y - 0.09, RZ0 + 0.02, RX - 0.1, y + 0.09, RZ1 - 0.02)
bx(-RX + 0.1, -0.08, RZ0 + 0.02, RX - 0.1, 0.08, RZ1 - 0.02)
# axles under the rails
for y in (-WY, WY):
    P.cylinder((-WX + 0.06, y, WR), (WX - 0.06, y, WR), 0.055, n=6, role="secondary")
    for s in (1, -1):
        bx(s * RX - 0.08, y - 0.08, WR, s * RX + 0.08, y + 0.08, RZ0 + 0.01)
# posts, braces, eave beams, tie beams
for s in (1, -1):
    for y in (-PY, PY):
        bx(s * PX - 0.08, y - 0.08, RZ1 - 0.01, s * PX + 0.08, y + 0.08, EZ)
        yi = y * 0.55
        beam((s * PX, yi, RZ1), (s * PX, y * 0.93, EZ - 0.35), 0.1)
    bx(s * PX - 0.09, -RY, EZ - 0.16, s * PX + 0.09, RY, EZ)
for y in (-PY, PY):
    bx(-PX - 0.2, y - 0.09, EZ - 0.16, PX + 0.2, y + 0.09, EZ)
    bx(-0.12, y - 0.09, EZ - 0.17, 0.12, y + 0.09, EZ + 0.01)
# A-frame gables + ridge
RZ = 2.36
for y in (-RY + 0.02, RY - 0.02):
    for s in (1, -1):
        beam((s * (PX + 0.24), y, EZ - 0.12), (0, y, RZ + 0.04), 0.13)
    bx(-0.1, y - 0.1, RZ - 0.06, 0.1, y + 0.1, RZ + 0.14)
beam((0, -RY - 0.06, RZ), (0, RY + 0.06, RZ), 0.14)
# chain beam under the ridge (the log hangs from it)
bx(-0.07, -PY, EZ - 0.12, 0.07, PY, EZ)
# hides: two roof slopes, jagged lower edge, sagging between the ropes
ROPES = (-1.125, -0.375, 0.375, 1.125)
def k_rope(y):
    return any(abs(y - r) < 0.05 for r in ROPES)
def slope(s):
    ys = [-1.5 + 3.0 * k / 8 for k in range(9)]
    rows = []
    for i, f in enumerate((0.0, 0.33, 0.66, 1.0)):
        row = []
        for j, y in enumerate(ys):
            sag = 0.0 if abs(y) > 1.45 or k_rope(y) else 0.035
            x = s * (0.04 + f * 0.92)
            z = RZ + 0.1 - f * (RZ + 0.1 - 1.72) - sag * math.sin(math.pi * min(f * 1.4, 1.0))
            if f == 1.0:
                z -= 0.08 * (j % 2)        # jagged hem
            row.append(V((x, y, z)))
        rows.append(row)
    return rows if s > 0 else [r[::-1] for r in rows]
for s in (1, -1):
    P.shell(slope(s), 0.035, "primary")
# ropes over the hides: eave -> ridge -> eave, cream
for y in ROPES:
    pts = [V((-1.0, y, 1.69)), V((-0.5, y, 2.13)), V((0, y, RZ + 0.2)), V((0.5, y, 2.13)), V((1.0, y, 1.69))]
    for a, b in zip(pts, pts[1:]):
        P.cylinder(a, b, 0.024, n=4, role="special")

# wheels: iron tyre, wooden disc, iron hub with a pointed cap; each its own piece about its axle
for tag, sx, y in (("fl", 1, -WY), ("fr", -1, -WY), ("bl", 1, WY), ("br", -1, WY)):
    c = V((sx * WX, y, WR))
    P.anchor(f"axle_{tag}", c)
    P.piece(f"wheel_{tag}", parent=f"axle_{tag}")
    o = V((sx, 0, 0))
    P.cylinder(c - o * 0.065, c + o * 0.065, WR, n=8, role="metal")
    P.cylinder(c - o * 0.085, c + o * 0.085, WR - 0.07, n=8, role="secondary")
    P.loft([P.ring(c - o * 0.11, 0.085, n=6, axis="x"), P.ring(c + o * 0.11, 0.085, n=6, axis="x"),
            [c + o * 0.17]], "metal")

# log: hangs on two chains from the chain beam; swings about log_pivot
LZ, LR = 1.0, 0.17
P.anchor("log_pivot", (0, 0, EZ - 0.12))
P.piece("log", parent="log_pivot")
P.loft([[V((0, 1.52, LZ))], P.ring((0, 1.5, LZ), LR * 0.85, n=8, axis="y"), P.ring((0, 1.46, LZ), LR, n=8, axis="y"),
        P.ring((0, -1.72, LZ), LR, n=8, axis="y")], "secondary")
P.loft([P.ring((0, -1.7, LZ), LR * 1.18, n=8, axis="y"), P.ring((0, -1.84, LZ), LR * 1.18, n=8, axis="y"),
        P.ring((0, -1.92, LZ), LR * 1.08, n=8, axis="y"), P.ring((0, -2.0, LZ), LR * 0.7, n=8, axis="y"),
        [V((0, -2.08, LZ))]], "metal")
for y in (-0.62, 0.62):
    P.loft([P.ring((0, y - 0.09, LZ), LR * 1.1, n=8, axis="y"), P.ring((0, y + 0.09, LZ), LR * 1.1, n=8, axis="y")],
           "metal")
    z0, z1 = LZ + LR, EZ - 0.12
    n = 5
    for k in range(n):
        za = z0 + (z1 - z0) * k / n - 0.015
        zb = z0 + (z1 - z0) * (k + 1) / n + 0.015
        w = 0.05
        if k % 2:
            bx(-0.012, y - w, za, 0.012, y + w, zb, "metal")
        else:
            bx(-w, y - 0.012, za, w, y + 0.012, zb, "metal")
