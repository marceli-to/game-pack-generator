# Snowboard helmet + goggles (tinfox, hero-m; Line rider), from specs/rider/reference (2.11 mm/px): a big rounded
# off-white shell (12 columns, a flat facet at the front) to 1.89 m, its rim low over the ears (1.52 m) and high in
# front (hidden behind the goggles); big ski goggles in front of the eyes: a teal frame with a notch over the nose,
# a dark smoky lens, a wide teal strap round the helmet. Covers the ears (the eyes are under the lens).
P.covers = ["ears"]
N = 12
yc = 0.02
# (z, half width, front, back)
dims = [(1.5, 0.2, 0.196, 0.238), (1.58, 0.205, 0.202, 0.245), (1.68, 0.206, 0.206, 0.247), (1.76, 0.196, 0.196, 0.236),
        (1.83, 0.16, 0.16, 0.195), (1.875, 0.095, 0.095, 0.12)]
def dim(z):
    z = max(dims[0][0], min(dims[-1][0], z))
    for a, b in zip(dims, dims[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return [u + (v - u) * t for u, v in zip(a[1:], b[1:])]
def col(k):
    t = 2 * math.pi * (k + 0.5) / N
    return math.sin(t), -math.cos(t)
def pt(k, z, out=0.0, n=2.6):
    s, c = col(k)
    sx, f, b = dim(z)
    x = (sx + out) * math.copysign(abs(s) ** (2 / n), s)
    y = (f + out if c < 0 else b + out) * math.copysign(abs(c) ** (2 / n), c)
    return Vector((x, yc + y, z))
def rim(k):
    s, c = col(k)
    return 1.52 + 0.16 * max(0.0, -c) ** 3 + 0.01 * max(0.0, c)
top = 1.875
levels = [0.0, 0.22, 0.47, 0.7, 0.88, 1.0]
outer = [[pt(k, rim(k) + (top - rim(k)) * s) for k in range(N)] for s in levels]
inner_rim = [pt(k, rim(k) + 0.004, -0.028) for k in range(N)]
inner_up = [pt(k, 1.74, -0.06) for k in range(N)]
rings = [[Vector((0, yc, 1.895))]] + outer[::-1] + [inner_rim, inner_up, [Vector((0, yc, 1.79))]]
P.loft(rings, lambda b, i: "dark" if b >= len(outer) else "armor")
# goggles: on an ellipse in front of the face; the frame is one rounded loop (a bevelled strap swept round the lens:
# straight top at 1.705, rounded corners, a notch over the nose rising to 1.625), the dark lens recessed inside it
Rx, Ry, gy = 0.192, 0.212, 0.02
def gp(phi, z, out=0.0):
    return Vector(((Rx + out) * math.sin(phi), gy - (Ry + out) * math.cos(phi), z))
def nrm(phi):
    return Vector((math.sin(phi) / Rx, -math.cos(phi) / Ry, 0)).normalized()
def zb(phi):   # lower edge: the notch over the nose
    x = abs(Rx * math.sin(phi))
    return 1.596 + 0.03 * max(0.0, 1 - x / 0.042) ** 1.5
P0, ZT, rc, rz = 64.0, 1.703, 14.0, 0.032
loop = []
for a in range(-50, 51, 10):                                   # top, left to right
    loop.append((a, ZT))
for k in range(1, 4):                                          # corner top right
    u = math.radians(90 - 30 * k)
    loop.append((P0 - rc + rc * math.cos(u), ZT - rz + rz * math.sin(u)))
loop.append((P0, (ZT + 1.6) / 2))
for k in range(0, 3):                                          # corner bottom right
    u = math.radians(-30 * k)
    loop.append((P0 - rc + rc * math.cos(u), 1.6 + rz - rz + rz * math.sin(u) * 0 + (rz * (1 - math.cos(math.radians(30 * k))) * 0)))
loop = loop[:-3]
for k in range(0, 4):
    u = math.radians(-30 * k)
    loop.append((P0 - rc + rc * math.cos(u), 1.596 + rz + rz * math.sin(u)))
for a in (36, 22, 10, 4, 0, -4, -10, -22, -36):                # bottom, right to left (notch in the middle)
    loop.append((a, zb(math.radians(a))))
for k in range(0, 4):
    u = math.radians(180 + 30 * k)
    loop.append((-P0 + rc + rc * math.cos(u), 1.596 + rz + rz * math.sin(u)))
loop.append((-P0, (ZT + 1.6) / 2))
for k in range(0, 3):
    u = math.radians(180 - 30 * k)
    loop.append((-P0 + rc + rc * math.cos(u), ZT - rz + rz * math.sin(u)))
path = [gp(math.radians(a), z, 0.022) for a, z in loop]
P.sweep(path, P.strap_profile(0.024, 0.024, 0.006, inset=0.006), "accent", [nrm(math.radians(a)) for a, z in loop],
        cyclic=True)
lens_phis = [math.radians(a) for a in (-62, -50, -36, -22, -10, -4, 0, 4, 10, 22, 36, 50, 62)]
P.shell([[gp(p, 1.7, 0.026) for p in lens_phis], [gp(p, zb(p) + 0.004, 0.026) for p in lens_phis]], -0.035, "dark")
# strap: a wide teal band from the frame's sides round the back of the helmet, z 1.628-1.700, 1.2 cm proud of its
# facets (not across the front, where it would show through the lens)
def sp(k, z):
    return pt(k, z, 0.012)
def row(z):
    return [gp(math.radians(60), z, 0.02)] + [sp(k, z) for k in range(2, 10)] + [gp(math.radians(-60), z, 0.02)]
P.shell([row(1.7), row(1.628)], 0.014, "accent")
