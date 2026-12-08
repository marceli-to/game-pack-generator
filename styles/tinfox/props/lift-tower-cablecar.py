# Aerial tramway tower (Line pistes sheet 14, world prop): 35 m steel lattice tower. Four legs (role primary, light
# grey) on concrete feet (role secondary) from a 10 x 6 m base (feet outside) tapering to 4.0 x 2.4 m under the
# saddle, horizontal girts at seven levels with X bracing on every face (triangular members), a broad saddle beam
# (10 m across X) on knee struts, and on it two pairs of track-rope shoes (role dark), one pair per cabin: shoes at
# x = -/+3.5 -/+ 0.5 (each cabin's two track ropes, 1 m apart), rope groove tops at 35.0 m -> anchors rope_left /
# rope_right at (-/+3.5, 0, 35.0). Ladder on the front face (-Y) from the ground to the saddle, a railed service
# platform on the front at 24.6 m, a short railing on the saddle between the shoe pairs. Ropes along Y.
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
LEVELS = [0.6, 8.0, 14.5, 20.0, 24.6, 28.8, 33.0]
B, T = (4.4, 2.4), (2.0, 1.2)      # leg half spread at the base / at the top (x, y)


def half(z):
    k = (z - LEVELS[0]) / (LEVELS[-1] - LEVELS[0])
    return B[0] + (T[0] - B[0]) * k, B[1] + (T[1] - B[1]) * k


def corner(sx, sy, z):
    hx, hy = half(z)
    return Vector((sx * hx, sy * hy, z))


# concrete feet + legs
for sx in (-1, 1):
    for sy in (-1, 1):
        c = corner(sx, sy, 0.6)
        P.loft([P.rect((c.x, c.y, 0), 0.75, 0.75, 0.12), P.rect((c.x, c.y, 0.45), 0.75, 0.75, 0.12),
                P.rect((c.x, c.y, 0.6), 0.55, 0.55, 0.1)], "secondary")
        bar([corner(sx, sy, 0.5), corner(sx, sy, 33.05)], 0.3, 0.3, "primary", up=Vector((1, 0, 0)))
# girts at every level, X bracing on every face between levels
FACES = [((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))]
for i, z in enumerate(LEVELS):
    for a, b in FACES:
        tri_bar(corner(*a, z), corner(*b, z), 0.2, "primary")
    if i:
        z0 = LEVELS[i - 1]
        for a, b in FACES:
            tri_bar(corner(*a, z0), corner(*b, z), 0.14, "primary")
            tri_bar(corner(*b, z0), corner(*a, z), 0.14, "primary")
# saddle: a broad beam across the top on knee struts
ZS = 33.0
P.box((-5.2, -1.4, ZS - 0.1), (5.2, 1.4, ZS + 0.6), "primary", chamfer=0.2)
for sx in (-1, 1):
    for sy in (-1, 1):
        tri_bar(corner(sx, sy, 28.8), (sx * 4.5, sy * 1.0, ZS - 0.05), 0.18, "primary")
# track-rope shoes: a pedestal and a saddle-shaped shoe along the rope (Y), groove top at 35.0
SHOE = [(-1.3, 0.0), (1.3, 0.0), (1.3, 0.75), (0.75, 1.15), (0.0, 1.25), (-0.75, 1.15), (-1.3, 0.75)]
Z1 = ZS + 0.6 + 0.15
for cx in (-3.5, 3.5):
    for dx in (-0.5, 0.5):
        x = cx + dx
        P.box((x - 0.32, -0.8, ZS + 0.55), (x + 0.32, 0.8, Z1 + 0.05), "dark")
        P.loft([[Vector((x - 0.3, y, Z1 + z)) for y, z in SHOE], [Vector((x + 0.3, y, Z1 + z)) for y, z in SHOE]],
               "dark")
P.anchor("rope_left", (-3.5, 0, Z1 + 1.25))
P.anchor("rope_right", (3.5, 0, Z1 + 1.25))
# railing on the saddle between the shoe pairs
RZ = ZS + 0.6
for x, y in ((-2.2, -1.15), (2.2, -1.15), (-2.2, 1.15), (2.2, 1.15)):
    P.box((x - 0.05, y - 0.05, RZ - 0.02), (x + 0.05, y + 0.05, RZ + 1.0), "primary")
for y in (-1.15, 1.15):
    rail_loop([(-2.2, y), (2.2, y)], RZ + 0.97, 0.04, "primary")
# service platform on the front face (-Y) at 24.6 m: deck, two struts, railing on the front and the ends
PZ = 24.6
hx, hy = half(PZ)
PX, PY0 = hx + 0.6, -hy - 1.5
P.box((-PX, PY0, PZ - 0.16), (PX, -hy + 0.1, PZ), "primary")
for sx in (-1, 1):
    tri_bar(corner(sx, -1, 20.0), (sx * (PX - 0.3), PY0 + 0.2, PZ - 0.15), 0.08, "primary")
for x, y in ((-PX + 0.05, PY0 + 0.05), (PX - 0.05, PY0 + 0.05), (-PX + 0.05, -hy), (PX - 0.05, -hy)):
    P.box((x - 0.05, y - 0.05, PZ), (x + 0.05, y + 0.05, PZ + 1.05), "primary")
rail_loop([(-PX + 0.05, -hy), (-PX + 0.05, PY0 + 0.05), (PX - 0.05, PY0 + 0.05), (PX - 0.05, -hy)], PZ + 1.0, 0.04,
          "primary")
# ladder on the front face, 0.45 m outside it, from the ground through the platform to the saddle
def ly(z):
    return -half(z)[1] - 0.5
for sx in (-1, 1):
    bar([(sx * 0.25, ly(0.05), 0.05), (sx * 0.25, ly(ZS), ZS)], 0.035, 0.03, "primary", up=Vector((0, 1, 0)))
z = 1.0
while z < ZS:
    y = ly(z)
    P.loft([[Vector((-0.25, y - 0.03, z)), Vector((-0.25, y + 0.03, z)), Vector((-0.25, y, z + 0.05))],
            [Vector((0.25, y - 0.03, z)), Vector((0.25, y + 0.03, z)), Vector((0.25, y, z + 0.05))]], "primary")
    z += 1.6
