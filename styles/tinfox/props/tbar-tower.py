# T-bar tower (Line pistes sheet 04, world prop): an 8 m tapered lattice mast (role primary) of four corner legs
# with horizontal and diagonal members, on a base plate; at the top a cap and an arm sticking out 1.6 m to +X with a
# strut, carrying a sheave train of two dark wheels (role dark) along the line (Y). Anchor `cable` at the wheel tops
# (1.6, 0, 7.55). Cable along Y. The sheet draws the arm both ways and the wheels both edge-on and face-on; built
# with one arm, as the brief says (sheaves on one side).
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
H = 7.2
def leg(sx, sy, z):
    t = z / H
    return Vector((sx * (0.95 + (0.3 - 0.95) * t), sy * (0.55 + (0.22 - 0.55) * t), z))
P.box((-1.15, -0.72, 0.0), (1.15, 0.72, 0.06), "primary")
for sx in (-1, 1):
    for sy in (-1, 1):
        bar([leg(sx, sy, 0.06), leg(sx, sy, H)], 0.05, 0.05, "primary", up=Vector((0, 0, 1)))
LEV = [0.06, 1.8, 3.4, 4.8, 6.0, 6.8]
for i, z in enumerate(LEV):
    for sy in (-1, 1):
        if i:
            tri_bar(leg(-1, sy, z) + Vector((0.05, 0, 0)), leg(1, sy, z) - Vector((0.05, 0, 0)), 0.035, "primary")
        if i < len(LEV) - 1:      # one diagonal per panel, zig-zag
            d = 1 if i % 2 == 0 else -1
            tri_bar(leg(-d, sy, z), leg(d, sy, LEV[i + 1]), 0.035, "primary")
# top cap + cross arm with struts, a sheave train at each end
P.box((-0.42, -0.3, H - 0.05), (0.42, 0.3, H + 0.25), "primary")
P.box((-1.62, -0.09, H + 0.05), (1.62, 0.09, H + 0.22), "primary")
CX, CZ, WR = 1.6, 7.55, 0.2
for s in (-1, 1):
    bar([(s * 0.3, 0, 6.2), (s * 1.2, 0, H + 0.06)], 0.05, 0.05, "primary", up=Vector((0, 1, 0)))
    x0, x1 = sorted((s * (CX - 0.2), s * (CX - 0.1)))
    P.box((x0, -0.45, CZ - WR - 0.05), (x1, 0.45, H + 0.22), "primary")
    for y in (-0.25, 0.25):
        disc_x((s * CX, y, CZ - WR), WR, 0.12, "dark", n=6)
    P.anchor("cable" if s > 0 else "cable_return", (s * CX, 0, CZ))
