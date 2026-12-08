# Start hut (Line pistes sheet 11, world prop): a small open-fronted wooden hut, 3.6 m wide, 1.8 m deep, open to
# the front (-Y). Plank floor, side and back walls (outside wood, the inside darker), corner posts with knee braces
# under a front beam, a flat roof sloping down to the back (3.2 m at the front, 2.85 m at the back) with an
# overhang; in front of the opening the start gate: two short posts with grey caps and an orange wand at 0.6 m,
# and a timing box (orange, dark screen) on a post at the right. Roles: leather wood, dark inside, accent orange,
# metal caps, secondary screen.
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
# --- Line pistes helpers, slope kit (sheets 09-11); pasted in after _pistes.py (metres, z up, front = -Y)
def tube(path, r, n, roles, normal=Vector((0, 1, 0)), phase=0.0, caps=True, ry=None):
    """n-sided tube along a PLANAR polyline (plane normal `normal`), mitred at the joints so it keeps its
    thickness through bends. r = radius in the bend plane, ry = radius along `normal` (default r).
    roles: one role, a list (one per segment) or a function (segment, side) -> role."""
    path = [Vector(p) for p in path]
    nrm = Vector(normal).normalized()
    ry = r if ry is None else ry
    rings = []
    for i, p in enumerate(path):
        if i == 0:
            t = (path[1] - p).normalized(); k = 1.0
        elif i == len(path) - 1:
            t = (p - path[i - 1]).normalized(); k = 1.0
        else:
            a = (p - path[i - 1]).normalized(); b = (path[i + 1] - p).normalized()
            t = (a + b).normalized(); k = 1.0 / max(0.3, a.dot(t))
        e1 = nrm.cross(t).normalized()
        ring = []
        for j in range(n):
            f = math.radians(phase) + 2 * math.pi * j / n
            ring.append(p + e1 * (r * k * math.cos(f)) + nrm * (ry * math.sin(f)))
        rings.append(ring)
    if isinstance(roles, (list, tuple)) or callable(roles):
        role = roles
    else:
        role = roles
    return P.loft(rings, role, cap_start=caps, cap_end=caps)


def cyl(a, b, r, n, role, r_end=None):
    """n-sided tube from a to b (wraps P.cylinder)."""
    return P.cylinder(Vector(a), Vector(b), r, n=n, role=role, r_end=r_end)


def prism_x(poly, x0, x1, role, side=None):
    """Convex YZ polygon extruded along X from x0 to x1."""
    return P.loft([[Vector((x0, y, z)) for y, z in poly], [Vector((x1, y, z)) for y, z in poly]],
                  side or role, cap_roles=(role, role))


def tri_strip(p0, p1, w, role, up=Vector((0, 1, 0))):
    """Thin straight strip of triangular section (w = half width) from p0 to p1: 8 tris."""
    p0, p1 = Vector(p0), Vector(p1)
    t = (p1 - p0).normalized()
    u = (up - t * up.dot(t)).normalized(); s = t.cross(u).normalized()
    ring = lambda p: [p + u * w, p - u * w * 0.5 + s * w * 0.87, p - u * w * 0.5 - s * w * 0.87]
    return P.loft([ring(p0), ring(p1)], role)
# --- end of slope helpers
W, D = 1.8, 0.9           # half width, half depth (y from -D front to +D back)
ZF, ZB = 3.05, 2.75       # wall tops front / back
def zt(y):
    return ZF + (ZB - ZF) * (y + D) / (2 * D)
T = 0.1
P.box((-W - 0.05, -D - 0.1, 0.0), (W + 0.05, D + 0.05, 0.16), "leather", chamfer=0.03)
# back wall: outside wood, inside dark lining
P.box((-W + 0.002, D - T, 0.16), (W - 0.002, D - 0.001, zt(D)), "leather")
P.box((-W + T, D - T - 0.012, 0.16), (W - T, D - T + 0.005, zt(D) - 0.02), "dark")
for s in (-1, 1):
    x0, x1 = sorted((s * W, s * (W - T)))
    prism_x([(-D + 0.15, 0.16), (D, 0.16), (D, zt(D)), (-D + 0.15, zt(-D + 0.15))], x0, x1, "leather")
    xi = s * (W - T) - s * 0.006
    a, b = sorted((xi, s * (W - T) + s * 0.002))
    prism_x([(-D + 0.2, 0.16), (D - T, 0.16), (D - T, zt(D - T) - 0.02), (-D + 0.2, zt(-D + 0.2) - 0.02)],
            a, b, "dark")
    for y in (-0.4, 0.4):          # battens on the outside
        a, b = sorted((s * W, s * (W + 0.025)))
        P.box((a, y - 0.04, 0.2), (b, y + 0.04, zt(y) - 0.08), "leather")
    # front corner post + knee brace
    P.box((s * W - 0.08, -D - 0.02, 0.16), (s * W + 0.08, -D + 0.14, ZF + 0.02), "leather")
    bar([(s * (W - 0.05), -D + 0.06, ZF - 0.75), (s * (W - 0.6), -D + 0.06, ZF - 0.1)], 0.05, 0.05, "leather",
        up=Vector((0, 1, 0)))
P.box((-W - 0.05, -D - 0.03, ZF - 0.22), (W + 0.05, -D + 0.15, ZF), "leather")
# roof: a slab with an overhang, sloping down to the back
OV = 0.25
prism_x([(-D - OV, zt(-D - OV) + 0.02), (D + OV, zt(D + OV) + 0.02), (D + OV, zt(D + OV) + 0.2),
         (-D - OV, zt(-D - OV) + 0.2)], -W - OV, W + OV, "leather")
# start gate
GY = -D - 0.5
for x in (-0.7, 0.7):
    P.box((x - 0.07, GY - 0.07, 0.0), (x + 0.07, GY + 0.07, 0.85), "leather")
    P.box((x - 0.08, GY - 0.08, 0.85), (x + 0.08, GY + 0.08, 0.95), "metal", chamfer=0.02)
cyl((-0.63, GY, 0.62), (0.63, GY, 0.62), 0.035, 6, "accent")
for x in (-0.63, 0.63):
    cyl((x - 0.0, GY - 0.06, 0.62), (x, GY + 0.06, 0.62), 0.06, 6, "secondary")
# timing box on a post
P.box((1.18, GY - 0.05, 0.0), (1.28, GY + 0.05, 1.15), "leather")
P.box((1.05, GY - 0.12, 1.15), (1.41, GY + 0.08, 1.45), "accent", chamfer=0.03)
P.box((1.1, GY - 0.13, 1.2), (1.36, GY - 0.11, 1.4), "secondary")
