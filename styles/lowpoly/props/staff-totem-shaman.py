# Totem staff (lowpoly), from specs/shaman/reference (the held item on the sheet, at 0.8 of the sheet's scale like the
# other Heerschar weapons: 0.92 m). MELEE prop (root STYLE.md §9b): upright in the hand slot's frame (+Z = glTF +Y),
# skull facing -Y (glTF +Z). A crooked 6-sided wooden shaft (`leather`) with a kink above the hand; a cream cloth wrap
# where the hand holds it (the origin, `grip`) and a tan wrap (`accent`) under the head; a Y-shaped fork carrying a
# small carved skull (`secondary`, dark sockets and nose, a row of teeth), two cords hanging from the fork's arms with
# a gold bead (`metal`) and a rust feather (`special`) each. `tip` at the skull's centre (spell origin).
K = 0.0016584                                 # m per sheet pixel at 0.8 x the sheet's scale
X0 = 1350
def z(y): return (790 - y) * K                # sheet row -> height; the grip wrap's centre (row 790) is the origin
def x(px): return (px - X0) * K
R = 0.021

def frame(d):
    d = d.normalized()
    up = Vector((0, 1, 0)) if abs(d.y) < 0.9 else Vector((1, 0, 0))
    t = up.cross(d).normalized()
    return t, d.cross(t).normalized()
def ring6(c, d, r):
    t, b = frame(d)
    return [c + (t * math.cos(math.radians(60 * k)) + b * math.sin(math.radians(60 * k))) * r for k in range(6)]

# shaft: one loft along the crooked path, ring orientation = bisector of the neighbouring segments
path = [Vector((x(px), 0, z(y))) for px, y in ((1350, 912), (1349, 755), (1385, 690), (1322, 612), (1350, 540),
                                                (1350, 452))]
rings = []
for i, p in enumerate(path):
    a, b = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
    rings.append(ring6(p, b - a, R * (0.9 if i == 0 else 1.0)))
P.loft(rings, "leather")
# fork: two arms from the shaft top out and up to under the skull
fork = []
for s in (1, -1):
    a = Vector((0, 0, z(465)))
    b = Vector((x(X0 + s * 44), 0, z(432)))
    fork += P.loft([ring6(a, b - a, R * 0.8), ring6(b, b - a, R * 0.7), [b + (b - a).normalized() * 0.008]],
                   "leather")
# wraps: the grip (cream) and under the head (tan); 8-sided bands a little proud of the shaft, with a raised middle
def wrap(y0, y1, r, role):
    zs = [z(y1), z(y1) + 0.004, (z(y0) + z(y1)) / 2, z(y0) - 0.004, z(y0)]
    rs = [r * 0.92, r, r * 1.08, r, r * 0.92]
    P.loft([P.ring((0, 0, zz), rr, n=8) for zz, rr in zip(zs, rs)], role)
wrap(755, 825, 0.034, "secondary")
wrap(487, 535, 0.03, "accent")
# skull: rounded cranium, narrower jaw, dark sockets, nose and a row of teeth
cz = z(398)
def srings(c):
    out = []
    for dz, rx, ry in ((-0.075, 0.035, 0.034), (-0.055, 0.05, 0.05), (-0.03, 0.06, 0.058), (0.0, 0.072, 0.064),
                       (0.035, 0.076, 0.068), (0.06, 0.066, 0.06), (0.078, 0.04, 0.038)):
        out.append(P.rrect((0, -0.004, c + dz), rx, ry, min(rx, ry) * 0.45, seg=1))
    return out
P.loft(srings(cz), "secondary")
for s in (1, -1):
    P.loft([P.ring((s * 0.031, -0.05, cz + 0.012), 0.019, 0.021, n=6, axis="y"),
            P.ring((s * 0.031, -0.0745, cz + 0.012), 0.019, 0.021, n=6, axis="y")], "eyes")
P.loft([[Vector((0, -0.074, cz - 0.008))], P.ring((0, -0.07, cz - 0.026), 0.01, 0.007, n=4, axis="z")], "eyes")
for k in range(-2, 3):
    P.box((k * 0.013 - 0.0045, -0.058, cz - 0.07), (k * 0.013 + 0.0045, -0.04, cz - 0.047), "secondary")
P.box((-0.034, -0.052, cz - 0.052), (0.034, -0.036, cz - 0.047), "eyes")
# cords, beads and feathers hanging from the fork arms, in the skull's plane (+-X)
for s in (1, -1):
    top = Vector((x(X0 + s * 42), 0, z(436)))
    bead = Vector((x(X0 + s * 44), 0, z(467)))
    P.cylinder(top, bead + Vector((0, 0, 0.01)), 0.004, n=4, role="accent")
    P.loft([P.ring(bead + Vector((0, 0, 0.012)), 0.011, n=6), P.ring(bead + Vector((0, 0, -0.012)), 0.011, n=6)],
           "metal")
    root = bead + Vector((0, 0, -0.012))
    d = Vector((s * 0.12, 0, -1)).normalized()
    t = Vector((0, 1, 0)).cross(d).normalized()     # flat face towards -Y, like the skull
    n = d.cross(t).normalized()
    L, w = 0.145, 0.03
    def fr(c, sc):
        return [c + t * w * sc, c + n * w * 0.25 * sc, c - t * w * sc, c - n * w * 0.25 * sc]
    P.loft([fr(root, 0.3), fr(root + d * L * 0.4, 1.0), fr(root + d * L * 0.8, 0.65), [root + d * L]], "special")
P.anchor("grip", (0, 0, 0))
P.anchor("tip", (0, 0, cz))
