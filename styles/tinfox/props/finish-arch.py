# Finish arch (Line pistes sheet 11, world prop): an inflatable arch 8.0 m wide, 4.5 m high: a 12-sided white
# tube (1.1 m) up the legs, 45 deg corners with orange bands, a top bar whose middle 3.5 m is the plain banner
# (role special, palette cell unique in this file: the game puts the name / logo there), standing on two navy
# weighted feet (1.8 x 1.8 x 0.45 m, role secondary) with orange straps. Faces the front (-Y).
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
LX, TZ, R = 3.15, 3.95, 0.55
CX = 2.2           # where the corners meet the top bar
path = [(-LX, 0, 0.42), (-LX, 0, 1.6), (-LX, 0, 2.95)]
c0, c1 = Vector((-LX, 0, 2.95)), Vector((-CX, 0, TZ))
path += [tuple(c0.lerp(c1, f)) for f in (0.33, 0.67)]
path += [(-CX, 0, TZ), (-1.75, 0, TZ), (1.75, 0, TZ), (CX, 0, TZ)]
c0, c1 = Vector((CX, 0, TZ)), Vector((LX, 0, 2.95))
path += [tuple(c0.lerp(c1, f)) for f in (0.33, 0.67)]
path += [(LX, 0, 2.95), (LX, 0, 1.6), (LX, 0, 0.42)]
seg = ["primary", "primary", "primary", "accent", "primary", "primary", "special", "primary", "primary", "accent",
       "primary", "primary", "primary"]
tube(path, R, 12, seg, normal=Vector((0, 1, 0)), phase=15)
for s in (-1, 1):
    x = s * LX
    P.loft([P.rect((x, 0, 0.0), 0.9, 0.9, 0.18), P.rect((x, 0, 0.38), 0.9, 0.9, 0.18),
            P.rect((x, 0, 0.46), 0.78, 0.78, 0.12)], "secondary")
    for dx in (-0.35, 0.35):     # straps up the front and back of each foot
        for sy in (-1, 1):
            P.box((x + dx - 0.05, sy * 0.9 - 0.012, 0.0), (x + dx + 0.05, sy * 0.9 + 0.012, 0.6), "accent")
