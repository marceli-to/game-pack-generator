# 8-seat gondola cabin (Line pistes sheet 06, hanging prop): origin at the cable grip (anchor grip); the cable runs
# along Y. Cabin 2.24 x 2.24 m in plan (8-sided: a square with chamfered corners), 2.37 m high, hanging 1.45 m below
# the grip. Deep-blue lower body (role primary), a big window band (role special) between black frame bands and
# corner pillars (role dark), light grey roof (role metal), sliding doors (two glazed leaves in a black frame) on the
# +X side, ski holders with three skis on both long sides (-X / +X, at the +Y end, role leather). The hanger rises
# from the roof centre and bends 0.35 m along the cable (+Y) to the grip, as drawn.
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
P.anchor("grip", (0, 0, 0))
Z0 = -3.82            # cabin bottom
PROF = [(0.0, 0.68), (0.3, 1.0), (0.62, 1.1), (0.7, 1.11), (1.98, 1.12), (2.05, 1.09), (2.12, 0.98), (2.37, 0.7)]
def half(z):
    for (z0, h0), (z1, h1) in zip(PROF, PROF[1:]):
        if z <= z1:
            return h0 + (h1 - h0) * (z - z0) / (z1 - z0)
    return PROF[-1][1]
def ring16(z, h):
    """Chamfered square (8 faces) with every corner split into a 5 cm strip: 16 points; edges 2k are the corner
    strips (window frames in the window band), edges 2k+1 the faces."""
    O = P.rect((0, 0, Z0 + z), h, h, h * 0.34)
    out = []
    for k in range(8):
        p, a, b = O[k], O[k - 1], O[(k + 1) % 8]
        out += [p + (a - p).normalized() * 0.04, p + (b - p).normalized() * 0.04]
    return out
rings = [ring16(z, h) for z, h in PROF]
BAND = ["primary", "primary", "dark", "special", "dark", "metal", "metal"]
def role(b, i):
    if BAND[b] == "special" and i % 2 == 0:
        return "dark"          # frame strips at the corners
    return BAND[b]
P.loft(rings, role)
# doors on the +X face: black frame plate following the body + two glass leaves
def door_grid(y0, y1, zs, out):
    return [[Vector((half(z) + out, y, Z0 + z)) for y in (y0, (y0 + y1) / 2, y1)] for z in zs]
P.shell(door_grid(-0.5, 0.5, [0.32, 0.7, 1.6, 2.02][::-1], 0.012), -0.02, "dark")
for y0, y1 in ((-0.44, -0.03), (0.03, 0.44)):
    P.shell(door_grid(y0, y1, [0.45, 1.1, 1.92][::-1], 0.045), -0.012, "special")
# ski holders: a basket on each long side (+Y end) with three skis standing in it
for s in (-1, 1):
    x = s * (half(0.7) + 0.08)
    P.box((x - 0.08, 0.5, Z0 + 0.5), (x + 0.08, 0.95, Z0 + 0.85), "leather")
    for k in range(3):
        y = 0.58 + k * 0.14
        P.box((x - 0.02, y - 0.035, Z0 + 0.6), (x + 0.02, y + 0.035, Z0 + 1.45), "leather")
# roof plate + hanger + grip
P.box((-0.35, -0.35, Z0 + 2.36), (0.35, 0.35, Z0 + 2.45), "metal")
HY = 0.35
bar([(0, 0, Z0 + 2.4), (0, 0, -0.95), (0, HY, -0.5), (0, HY, -0.12)], 0.07, 0.06, "metal", up=Vector((1, 0, 0)))
P.box((-0.13, HY - 0.25, -0.16), (0.13, HY + 0.25, 0.1), "metal", chamfer=0.04)
P.box((-0.16, -0.18, -0.08), (0.16, 0.18, 0.06), "metal")
for s in (-1, 1):
    disc_x((s * 0.22, 0, 0.0), 0.1, 0.08, "dark", n=6)
