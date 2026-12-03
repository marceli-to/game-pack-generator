# Shaggy mane (lowpoly chibi, under a face mask), from specs/shaman/reference: a big rounded core (12 columns) much
# wider and deeper than the head (+-0.29 at the cheeks, 0.32 behind it), its front edge hidden under the mask (bottom
# at 1.0 in front, tucked into the head), down to ~0.8 beside the lower face and at the nape; on it ~18 broad flat
# 4-sided locks in layers pointing down and out (sides) and down and back (back), a few at the crown pointing back,
# so the outline reads jagged in every view. Meant for `headwear-mask-antlers-block`; not for helmets.
prof = [(0.80, 0.27, -0.12, 0.29, 0.11), (0.9, 0.305, -0.15, 0.33, 0.13), (1.0, 0.31, -0.16, 0.34, 0.13),
        (1.1, 0.28, -0.165, 0.32, 0.12), (1.19, 0.2, -0.14, 0.26, 0.09), (1.245, 0.1, -0.07, 0.14, 0.045)]
N = 12
ref = P.rrect((0, 0, 0), 1, 1, 0.4, seg=2)
def dims(z):
    z = max(prof[0][0], min(prof[-1][0], z))
    for a, b in zip(prof, prof[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return [u + (v - u) * t for u, v in zip(a[1:], b[1:])]
def pt(j, z, o=0.0, front_in=0.0):
    sx, f, b, r = dims(z)
    d = Vector((ref[j].x, ref[j].y, 0)).normalized()
    if d.y < -0.5:
        f += front_in              # front columns pulled back behind the mask
    p = P.rrect((0, (f + b) / 2, z), sx + o, (b - f) / 2 + o, r, seg=2)[j]
    return Vector((p.x, p.y, z))
def z_bottom(j):
    d = Vector((ref[j].x, ref[j].y, 0)).normalized()
    if d.y < -0.5:
        return 1.0                 # under the mask
    return 0.8 - 0.02 * max(0.0, d.y)
rings = [[pt(j, z, 0.0, 0.03 if z < 1.17 else 0.0) for j in range(N)] for z in (1.215, 1.15, 1.06)]
rings.append([pt(j, 1.06 + (z_bottom(j) - 1.06) * 0.55, 0.0, 0.03) for j in range(N)])
rings.append([pt(j, z_bottom(j), -0.01, 0.03) for j in range(N)])
rings.append([pt(j, z_bottom(j) + 0.015, -0.09, 0.07) for j in range(N)])   # tucked in towards the head
P.loft([[Vector((0, 0.03, 1.26))]] + rings, "hair")

# locks: broad flat leaves lying on the core and sticking out past it
C = Vector((0, 0.06, 1.0))
R = Vector((0.29, 0.29, 0.22))
def lock(az, el, L, w, flow, lift=0.6):
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    base = C + Vector((d.x * R.x, d.y * R.y, d.z * R.z))
    f = Vector(flow) - d * Vector(flow).dot(d)
    out = (d * lift + (f.normalized() if f.length > 1e-3 else d)).normalized()
    t = d.cross(out).normalized()
    n = out.cross(t).normalized()
    if n.dot(d) < 0:
        n = -n
    def ring(c, s):
        return [c + t * w * s, c + n * w * 0.35 * s, c - t * w * s, c - n * w * 0.35 * s]
    mid = base + out * L * 0.45 + n * 0.02
    tip = base + out * L + n * 0.005
    return P.loft([ring(base - out * 0.03, 1.0), ring(mid, 0.85), [tip]], "hair")
for az in (-60, 60):                                   # beside the cheeks: down
    lock(az, -30, 0.12, 0.085, Vector((0.25 * math.copysign(1, az), 0.1, -1)), 0.35)
for az in (-95, 95, -130, 130):                       # sides: down, a little out
    lock(az, -8, 0.15, 0.1, Vector((0.35 * math.copysign(1, az), 0.2, -1)), 0.4)
for az in (-160, 160, 180):                            # back: down
    lock(az, -12, 0.15, 0.11, Vector((0.15 * math.copysign(1, az) if az != 180 else 0, 0.35, -1)), 0.4)
for az in (-112, 112, -148, 148):                      # upper layer, sides/back: shingles over the lower ones
    lock(az, 30, 0.13, 0.11, Vector((0.3 * math.copysign(1, az), 0.3, -1.0)), 0.25)
for az in (-75, 75):                                   # above the temples, beside the mask's corners
    lock(az, 35, 0.12, 0.09, Vector((0.6 * math.copysign(1, az), 0.3, -0.5)), 0.45)
for az in (-145, 145, 180):                            # crown: back and down, lying on the mass
    lock(az, 58, 0.12, 0.11, Vector((0, 0.6, -0.6)), 0.2)
lock(180, 28, 0.12, 0.12, Vector((0, 0.3, -1.0)), 0.2)
