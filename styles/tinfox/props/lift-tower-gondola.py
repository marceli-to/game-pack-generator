# Gondola tower (Line pistes sheet 06, world prop): 22 m. Concrete foot 3.6 x 3.6 x 0.8 m (role secondary), an
# 8-sided tapered steel tube (role primary) 2.7 m across at the foot -> 1.1 m under the head, a ladder on its front
# (-Y) from the foot through a mid platform (15.3 m, railed on three sides) up past the top deck, a railed top deck
# (20.6 m, 6 x 2.4 m) on a cross beam with diagonal struts, and under each beam end a sheave train of four dark
# wheels (role dark) along the line (Y), wheel tops at 20.2 m where the cable runs: anchors cable_left (-X) /
# cable_right (+X) at (-/+3.2, 0, 20.2). Cable along Y; the game turns the tower to the lift line.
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
# --- Line pistes lift helpers (pasted in by run.py after _pistes.py)
def tri_bar(a, b, r, role, up=Vector((0, 0, 1))):
    """Thin triangular prism from a to b (8 tris): lattice members."""
    a, b = Vector(a), Vector(b)
    t = (b - a).normalized()
    u = up - t * up.dot(t)
    if u.length < 1e-4:
        u = Vector((1, 0, 0)) - t * t.x
    u.normalize()
    s = t.cross(u)
    pts = [u * r, -u * r * 0.5 + s * r * 0.87, -u * r * 0.5 - s * r * 0.87]
    return P.loft([[a + p for p in pts], [b + p for p in pts]], role)


def rail_loop(pts, z, w, role):
    """Railing top rail through corner points (x, y), open polyline at height z, bars stopping 1.5 cm short of
    each corner so separate shells never share a vertex (posts hide the joints)."""
    for i in range(len(pts) - 1):
        a, b = Vector((*pts[i], z)), Vector((*pts[i + 1], z))
        d = (b - a).normalized() * 0.015
        bar([a + d, b - d], w, w, role)
# --- end of lift helpers
P.loft([P.rect((0, 0, 0), 1.8, 1.8, 0.15), P.rect((0, 0, 0.72), 1.8, 1.8, 0.15),
        P.rect((0, 0, 0.8), 1.65, 1.65, 0.1)], "secondary")
for sx in (-1, 1):     # anchor bolts on the foot
    for sy in (-1, 1):
        P.box((sx * 1.25 - 0.08, sy * 1.25 - 0.08, 0.79), (sx * 1.25 + 0.08, sy * 1.25 + 0.08, 0.92), "primary")
TUBE = [(0.75, 1.36), (10.0, 0.86), (15.3, 0.64), (20.35, 0.55)]
def tube_r(z):
    for (z0, r0), (z1, r1) in zip(TUBE, TUBE[1:]):
        if z <= z1:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return TUBE[-1][1]
P.loft([P.rect((0, 0, z), r, r, r * 0.42) for z, r in TUBE], "primary")
# ladder on the front face, foot to 1.2 m above the top deck (rails only up there)
LX = 0.22
def ly(z):
    return -tube_r(min(z, 20.35)) - 0.16
for s in (-1, 1):
    bar([(s * LX, ly(0.8), 0.8), (s * LX, ly(15.3), 15.3), (s * LX, ly(20.35), 20.35), (s * LX, ly(20.35), 21.9)],
        0.03, 0.025, "primary", up=Vector((0, 1, 0)))
z = 1.8
while z < 21.6:
    y = ly(z)
    P.loft([[Vector((-LX, y - 0.025, z)), Vector((-LX, y + 0.025, z)), Vector((-LX, y, z + 0.04))],
            [Vector((LX, y - 0.025, z)), Vector((LX, y + 0.025, z)), Vector((LX, y, z + 0.04))]], "primary")
    z += 1.2
for s in (-1, 1):
    for z in (3.0, 12.0):
        P.box((s * LX - 0.025, ly(z) + 0.02, z - 0.025), (s * LX + 0.025, -tube_r(z) + 0.06, z + 0.025), "primary")
# mid platform (front side): deck, two struts, railing on front and ends
MZ, MX, MY0, MY1 = 15.3, 1.9, -1.9, 0.62
P.box((-MX, MY0, MZ - 0.12), (MX, MY1, MZ), "primary")
for s in (-1, 1):
    bar([(s * 0.45, -0.45, 13.6), (s * (MX - 0.3), MY0 + 0.4, MZ - 0.1)], 0.06, 0.06, "primary")
rail_loop([(-MX + 0.05, MY1 - 0.05), (-MX + 0.05, MY0 + 0.05), (MX - 0.05, MY0 + 0.05), (MX - 0.05, MY1 - 0.05)],
          MZ + 0.96, 0.03, "primary")
for x, y in ((-MX, MY0), (MX, MY0), (-MX, MY1), (MX, MY1)):
    x -= math.copysign(0.05, x); y -= math.copysign(0.05, y)
    P.box((x - 0.045, y - 0.045, MZ), (x + 0.045, y + 0.045, MZ + 1.0), "primary")
# head: cross beam, deck, struts, railing
TZ, TX, TY = 20.6, 3.0, 1.2
P.box((-3.4, -0.25, 20.32), (3.4, 0.25, TZ), "primary")
P.box((-TX, -TY, TZ), (TX, TY, TZ + 0.12), "primary")
for s in (-1, 1):
    bar([(s * 0.5, 0, 17.4), (s * 2.6, 0, 20.33)], 0.08, 0.08, "primary", up=Vector((0, 1, 0)))
    bar([(s * 0.5, 0, 18.6), (s * 1.3, 0, 20.33)], 0.06, 0.06, "primary", up=Vector((0, 1, 0)))
RZ = TZ + 0.12
rail_loop([(-TX + 0.05, -TY + 0.05), (TX - 0.05, -TY + 0.05), (TX - 0.05, TY - 0.05), (-TX + 0.05, TY - 0.05),
           (-TX + 0.05, -TY + 0.05)], RZ + 0.96, 0.03, "primary")
for x, y in ((-TX, -TY), (TX, -TY), (TX, TY), (-TX, TY), (0, -TY), (0, TY)):
    x = x - math.copysign(0.05, x) if x else 0.6
    y -= math.copysign(0.05, y)
    P.box((x - 0.045, y - 0.045, RZ), (x + 0.045, y + 0.045, RZ + 1.0), "primary")
# sheave trains under the beam ends (x = +/-3.2): hanger, a beam along Y on the inner side, four wheels
CX, CZ, WR = 3.2, 20.2, 0.45
for s in (-1, 1):
    x = s * CX
    a0, a1 = sorted((s * 2.95, s * 3.08))
    P.box((a0, -0.2, CZ - WR - 0.02), (a1, 0.2, 20.33), "primary")
    P.box((a0, -1.75, CZ - WR - 0.08), (a1, 1.75, CZ - WR + 0.08), "primary")
    for k in range(4):
        disc_x((x, -1.35 + k * 0.9, CZ - WR), WR, 0.24, "dark", n=6)
    P.anchor("cable_right" if s > 0 else "cable_left", (x, 0, CZ))
