# Aerial tramway cabin (Line pistes sheet 14, hanging prop): ~80 standing passengers, 8.0 m long along Y (the ropes),
# 3.2 m wide, 3.0 m high, chamfered plan corners. Origin = anchors grip / carriage: on the rope line between the two
# track ropes (track_left / track_right at x -/+0.5); the carriage's eight rollers (four per rope, along Y) sit on
# the ropes, its frame between them; a tapered hanger arm leans from the roof (a little towards -Y, as drawn) up to
# the carriage; the cabin floor 8.0 m below the origin. Red body (primary) with a window band (special) all round,
# black frame bands, mullions and corner posts (dark), white roof (secondary) with a conductor's platform railing
# (armor, light grey), double sliding doors on the +X side. Hanger + carriage dark grey (metal), rollers (accent).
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
P.anchor("carriage", (0, 0, 0))
P.anchor("track_left", (-0.5, 0, 0))
P.anchor("track_right", (0.5, 0, 0))
Z0, CY = -8.0, -0.3              # cabin floor, cabin centre along Y
HX, HY, CH = 1.6, 4.0, 0.35      # half sizes, plan chamfer


def ring8(z, inset=0.0):
    return P.rect((0, CY, Z0 + z), HX - inset, HY - inset, CH - inset * 0.4)


# lower body (red, a chamfered bottom edge) and upper body (red band, white roof)
P.loft([ring8(0.0, 0.14), ring8(0.22), ring8(0.84), ring8(0.9)], ["primary", "primary", "dark"])
P.loft([ring8(2.4), ring8(2.46), ring8(2.66), ring8(2.72), ring8(3.0, 0.22)],
       ["dark", "primary", "secondary", "secondary"])

# window band: the chamfered outline with a 10 cm post at each corner and mullions on the straight edges
W = 0.05
MULL_LONG = [-2.35, -1.0, 0.0, 1.0, 2.35]   # along Y, cabin-local
MULL_END = [-0.47, 0.47]                    # along X on the ends


def band_ring(z):
    O = P.rect((0, CY, z), HX, HY, CH)
    pts, kinds = [], []
    for k in range(8):
        p, a, b = O[k], O[k - 1], O[(k + 1) % 8]
        pts += [p + (a - p).normalized() * W, p + (b - p).normalized() * W]
        kinds += ["post", "face"]
        if k % 2 == 1:                 # straight edge from O[k] to O[k+1]
            ms = MULL_END if k in (1, 5) else MULL_LONG
            d = (b - p).normalized()
            axis = 0 if k in (1, 5) else 1
            cs = sorted(ms, key=lambda m: (m - (p[axis] - (CY if axis else 0))) * (d[axis]))
            for m in cs:
                c = Vector(p); c[axis] = m + (CY if axis else 0)
                pts += [c - d * W, c + d * W]
                kinds += ["post", "face"]
    return pts, kinds


rb, kinds = band_ring(Z0 + 0.9)
rt, _ = band_ring(Z0 + 2.4)
# kinds[i] = kind of the edge pts[i] -> pts[i+1]
P.loft([rb, rt], lambda b, i: "dark" if kinds[i] == "post" else "special")

# double sliding doors on the +X side: black frame, two red leaves, a window in each
X = HX
P.box((X - 0.02, CY - 1.06, Z0 + 0.08), (X + 0.025, CY + 1.06, Z0 + 2.5), "dark")
for y0, y1 in ((-0.98, -0.04), (0.04, 0.98)):
    P.box((X, CY + y0, Z0 + 0.13), (X + 0.045, CY + y1, Z0 + 2.43), "primary")
    P.box((X + 0.02, CY + y0 + 0.17, Z0 + 0.98), (X + 0.06, CY + y1 - 0.17, Z0 + 2.22), "special")

# roof: conductor's platform railing (posts + top and middle rail)
RT = Z0 + 3.0
RX, RY = 1.05, 2.7
for x, y in ((-RX, -RY), (RX, -RY), (RX, RY), (-RX, RY), (-RX, 0), (RX, 0)):
    P.box((x - 0.04, CY + y - 0.04, RT - 0.05), (x + 0.04, CY + y + 0.04, RT + 0.95), "armor")
loop = [(-RX, CY - RY), (RX, CY - RY), (RX, CY + RY), (-RX, CY + RY), (-RX, CY - RY)]
rail_loop(loop, RT + 0.92, 0.035, "armor")
rail_loop([(-RX, CY - RY), (-RX, CY + RY)], RT + 0.5, 0.025, "armor")
rail_loop([(RX, CY - RY), (RX, CY + RY)], RT + 0.5, 0.025, "armor")

# hanger: base plate on the roof, an arm tapering and leaning up to the carriage (its top at y 0)
P.box((-0.62, CY - 0.95, RT - 0.02), (0.62, CY + 0.75, RT + 0.14), "metal", chamfer=0.15)
P.loft([P.rect((0, CY - 0.1, RT + 0.12), 0.5, 0.62, 0.12), P.rect((0, CY + 0.05, RT + 1.2), 0.38, 0.5, 0.1),
        P.rect((0, 0.0, -0.75), 0.26, 0.34, 0.07)], "metal")

# carriage: a frame between the ropes (below the roller tops), four axles, eight rollers riding on the ropes
RR = 0.38
P.box((-0.32, -2.5, -0.78), (0.32, 2.5, 0.2), "metal", chamfer=0.14)
for y in (-1.95, -0.65, 0.65, 1.95):
    P.box((-0.64, y - 0.07, RR - 0.04), (0.64, y + 0.07, RR + 0.1), "metal")
    for s in (-1, 1):
        disc_x((s * 0.5, y, RR + 0.03), RR, 0.16, "accent", n=8)
        disc_x((s * 0.6, y, RR + 0.03), 0.14, 0.05, "metal", n=6)
