# Chairlift tower (Line pistes sheet 02, world prop): 14 m. Concrete foot 2.5 x 2.5 x 1.0 m (role secondary),
# an 8-sided tapered steel tube (role primary) 1.8 m across at the foot -> 0.9 m at the platform (10.6 m),
# a ladder on its front (-Y) up to the platform, a 4.4 x 3.2 m grated platform with a railing on four struts,
# a 4.9 m cross beam (12.25-12.55 m) with a truss to 13.85 m, and just outside each end a sheave train of four dark wheels
# (role dark) along the line (Y), wheel tops at 13.2 m where the cable runs: anchors cable_left (-X) / cable_right (+X)
# at (-/+2.6, 0, 13.2). The cable runs along Y; the game turns the tower to the lift line.
# --- Line pistes helpers (pasted in by run.py; metres, z up from the snow, front = -Y)
def hexpole(x, y, z0, bands, r=0.02, n=6, top_bevel=0.006):
    """Thin n-sided pole at (x, y) from z0 up; bands = [(z_top, role), ...] bottom to top. Flat on the front."""
    def ring(z, rr):
        return [Vector((x, y, z)) + p for p in P.ring((0, 0, 0), rr, n=n, phase=0.0 if n == 6 else None)]
    rings, roles = [ring(z0, r)], []
    for i, (z, role) in enumerate(bands):
        last = i == len(bands) - 1
        rings.append(ring(z - (top_bevel if last and top_bevel else 0), r)); roles.append(role)
        if last and top_bevel:
            rings.append(ring(z, r * 0.6)); roles.append(role)
    return P.loft(rings, roles)


def clamp(x, y, z, r=0.02, h=0.035, role="metal"):
    """Pipe clamp round a pole: a slightly wider 6-sided collar."""
    return P.loft([[Vector((x, y, z - h / 2)) + p for p in P.ring((0, 0, 0), r + 0.008, n=6)],
                   [Vector((x, y, z + h / 2)) + p for p in P.ring((0, 0, 0), r + 0.008, n=6)]], role)


def plate_y(poly, y0, y1, role, side=None):
    """Convex XZ polygon extruded along Y from y0 (front) to y1 (back); side = role of the rim faces."""
    return P.loft([[Vector((x, y0, z)) for x, z in poly], [Vector((x, y1, z)) for x, z in poly]],
                  side or role, cap_roles=(role, role))


def inset_poly(poly, d):
    """Convex polygon shrunk by d (each edge moved inwards; CCW or CW)."""
    n = len(poly)
    cx = sum(p[0] for p in poly) / n; cz = sum(p[1] for p in poly) / n
    lines = []
    for i in range(n):
        (x0, z0), (x1, z1) = poly[i], poly[(i + 1) % n]
        dx, dz = x1 - x0, z1 - z0; L = math.hypot(dx, dz)
        nx, nz = dz / L, -dx / L
        if (cx - x0) * nx + (cz - z0) * nz < 0:
            nx, nz = -nx, -nz
        lines.append(((x0 + nx * d, z0 + nz * d), (dx, dz)))
    out = []
    for i in range(n):
        (p, u), (q, w) = lines[i - 1], lines[i]
        den = u[0] * w[1] - u[1] * w[0]
        t = ((q[0] - p[0]) * w[1] - (q[1] - p[1]) * w[0]) / den
        out.append((p[0] + u[0] * t, p[1] + u[1] * t))
    return out


def framed_board(poly, y_front, depth, edge_role, face_role, border, proud=0.004):
    """A board whose rim (border) is edge_role and whose front face is a plate of face_role, `proud` in front."""
    plate_y(poly, y_front, y_front + depth, edge_role)
    plate_y(inset_poly(poly, border), y_front - proud, y_front + 0.002, face_role)
# --- end of pistes helpers


def bar(path, w, h, role, up=Vector((0, 0, 1)), caps=True):
    """Rectangular bar (half sizes w across, h along `up`) along a polyline; rings perpendicular to the path
    (mitred at the joints)."""
    path = [Vector(p) for p in path]
    rings = []
    for i, p in enumerate(path):
        t = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        if 0 < i < len(path) - 1:
            a = (p - path[i - 1]).normalized(); b = (path[i + 1] - p).normalized()
            t = (a + b).normalized(); k = 1 / max(0.35, a.dot(t))
        else:
            k = 1.0
        u = (up - t * up.dot(t)).normalized()
        s = t.cross(u).normalized()
        # scale the ring in the bend plane so the bar keeps its width through the mitre
        bend = (s if abs(s.dot((path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized())) > 0.5 else u)
        su, ss = (h * (k if bend is u else 1), w * (k if bend is s else 1))
        rings.append([p + s * ss + u * su, p - s * ss + u * su, p - s * ss - u * su, p + s * ss - u * su])
    return P.loft(rings, role, cap_start=caps, cap_end=caps)


def disc_x(c, r, th, role, n=8):
    """Wheel / disc with its axle along X, centred c, thickness th."""
    c = Vector(c)
    return P.loft([[c + Vector((-th / 2, 0, 0)) + p for p in P.ring((0, 0, 0), r, n=n, axis="x")],
                   [c + Vector((th / 2, 0, 0)) + p for p in P.ring((0, 0, 0), r, n=n, axis="x")]], role)
# foot
P.loft([P.rect((0, 0, 0), 1.25, 1.25, 0.12), P.rect((0, 0, 0.92), 1.25, 1.25, 0.12),
        P.rect((0, 0, 1.0), 1.15, 1.15, 0.08)], "secondary")
# tube (flat at the front)
def tube_r(z):
    return 0.9 + (0.46 - 0.9) * min(1.0, z / 10.6) if z <= 10.6 else 0.46 - 0.06 * (z - 10.6) / 1.7
def oct(z):
    r = tube_r(z)
    return P.rect((0, 0, z), r, r, r * 0.42)
P.loft([oct(0.95), oct(5.0), oct(10.6), oct(12.3)], "primary")
# ladder on the front face, foot (1.0 m) to the platform deck
LX, LY0 = 0.2, 0.14
def ly(z):
    return -tube_r(z) - LY0
for s in (-1, 1):
    bar([(s * LX, ly(1.0), 1.0), (s * LX, ly(10.6), 10.6)], 0.025, 0.02, "primary", up=Vector((0, 1, 0)))
for k in range(1, 16):
    z = 1.0 + k * 0.95
    if z > 10.4:
        break
    y = ly(z)
    P.loft([[Vector((-LX, y - 0.02, z)), Vector((-LX, y + 0.02, z)), Vector((-LX, y, z + 0.035))],
            [Vector((LX, y - 0.02, z)), Vector((LX, y + 0.02, z)), Vector((LX, y, z + 0.035))]], "primary")
for s in (-1, 1):           # stand-offs holding the rails off the tube
    for z in (2.5, 9.5):
        P.box((s * LX - 0.02, ly(z) + 0.02, z - 0.02), (s * LX + 0.02, -tube_r(z) + 0.05, z + 0.02), "primary")
# platform: deck, struts, railing
PX, PY, PZ = 2.2, 1.6, 10.6
P.box((-PX, -PY, PZ - 0.12), (PX, PY, PZ), "primary")
for sx in (-1, 1):
    for sy in (-1, 1):
        bar([(sx * 0.4, sy * 0.3, 9.6), (sx * (PX - 0.3), sy * (PY - 0.3), PZ - 0.1)], 0.06, 0.06, "primary")
RH = 1.0
# top rail: four bars between the corner posts (the posts hide the joints)
q = [Vector(p) for p in ((-PX + 0.05, -PY + 0.05, PZ + RH - 0.04), (PX - 0.05, -PY + 0.05, PZ + RH - 0.04),
                         (PX - 0.05, PY - 0.05, PZ + RH - 0.04), (-PX + 0.05, PY - 0.05, PZ + RH - 0.04))]
for i in range(4):
    a, b = q[i], q[(i + 1) % 4]
    d = (b - a).normalized() * 0.035
    bar([a + d, b - d], 0.03, 0.03, "primary", up=Vector((0, 0, 1)))
for x, y in ((-PX, -PY), (PX, -PY), (PX, PY), (-PX, PY), (0, -PY), (0, PY)):
    x = x - math.copysign(0.05, x) if x else 0
    y = y - math.copysign(0.05, y) if y else 0
    P.box((x - 0.045, y - 0.045, PZ), (x + 0.045, y + 0.045, PZ + RH), "primary")
# cross beam + truss
BX = 2.45
P.box((-BX, -0.2, 12.25), (BX, 0.2, 12.55), "primary")
P.box((-BX, -0.12, 13.7), (BX, 0.12, 13.85), "primary")
P.box((-0.15, -0.15, 12.3), (0.15, 0.15, 14.0), "primary")
for s in (-1, 1):
    bar([(s * (BX - 0.1), 0, 12.55), (s * (BX - 0.1), 0, 13.7)], 0.08, 0.08, "primary", up=Vector((0, 1, 0)))
    bar([(s * 0.15, 0, 12.6), (s * 1.4, 0, 13.7)], 0.07, 0.07, "primary", up=Vector((0, 1, 0)))
    bar([(s * 1.2, 0, 12.55), (s * 2.05, 0, 13.7)], 0.07, 0.07, "primary", up=Vector((0, 1, 0)))
# sheave trains on the cable lines (x = +/-2.6), just outside the beam ends: a hanger from the beam end, a beam
# along Y on the inner side, four dark wheels; the cable runs over the wheel tops at 13.2 m
CX, CZ, WR = 2.6, 13.2, 0.3
for s in (-1, 1):
    x = s * CX
    P.box((min(s * 2.3, s * 2.49), -0.15, 12.3), (max(s * 2.3, s * 2.49), 0.15, CZ - WR + 0.05), "primary")
    xb0, xb1 = sorted((s * 2.37, s * 2.51))
    P.box((xb0, -1.25, CZ - WR - 0.06), (xb1, 1.25, CZ - WR + 0.06), "primary")
    for k in range(4):
        y = -0.93 + k * 0.62
        disc_x((x, y, CZ - WR), WR, 0.22, "dark", n=6)
    P.anchor("cable_right" if s > 0 else "cable_left", (x, 0, CZ))
