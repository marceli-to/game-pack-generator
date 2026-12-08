# Bottom station of a chairlift (Line pistes sheet 03, top row; building prop): ~30 x 14.4 m, 8 m high.
# A long glazed steel hall (blue mullions, light glass, concrete plinth) under a flat roof sloping down to the
# front right (snow slab on top, role armor = its own cell), open at the front below a lintel where the chairs
# come in; inside, the blue bull wheel (r 2.6 m: the cable lines are 5.2 m apart, as on the chair towers) on a
# steel post, cable height 3.2 m (a chair's seat then sits ~0.65 m above the snow). In front: a covered loading
# area (canopy on two posts) with four turnstiles beside the outgoing line, and a wooden control cabin (blue
# window, door) at the right. Front = -Y (where the cable leaves towards the line). Chairs are not modelled.
# Anchors: cable_in (-X line) / cable_out (+X line) at the canopy's front edge, 3.2 m; start = the loading point.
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
# --- Line pistes station helpers (pasted in by run.py after _pistes.py; metres, z up, front = -Y)
def _zf(z):
    return z if callable(z) else (lambda x, y, z=z: z)


def sbox(x0, y0, x1, y1, z0, z1, role):
    """Axis-aligned box in plan; bottom z0 and top z1 may be numbers or functions f(x, y) (sloped tops)."""
    f0, f1 = _zf(z0), _zf(z1)
    q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    return P.loft([[Vector((x, y, f0(x, y))) for x, y in q], [Vector((x, y, f1(x, y))) for x, y in q]], role)


def disc_z(c, r, z0, z1, role, n=16):
    """Horizontal disc (wheel) centred at c = (x, y), from z0 to z1."""
    return P.loft([[Vector((c[0], c[1], z0)) + p for p in P.ring((0, 0, 0), r, n=n)],
                   [Vector((c[0], c[1], z1)) + p for p in P.ring((0, 0, 0), r, n=n)]], role)


def bullwheel(cx, cy, zc, base, r=2.6):
    """Blue horizontal bull wheel (z centre zc, radius r) with a dark hub on a chamfered steel post from `base`."""
    P.loft([P.rect((cx, cy, base), 0.5, 0.5, 0.15), P.rect((cx, cy, zc - 0.55), 0.5, 0.5, 0.15)], "primary")
    P.loft([P.ring((cx, cy, zc - 0.56), 0.55, n=8), P.ring((cx, cy, zc - 0.17), 0.95, n=8)], "primary")
    disc_z((cx, cy), r, zc - 0.18, zc + 0.18, "accent")
    disc_z((cx, cy), 0.6, zc + 0.17, zc + 0.3, "dark", n=8)
    disc_z((cx, cy), r * 0.82, zc + 0.17, zc + 0.2, "accent", n=16)   # raised inner ring: reads as a rim


def window_y(x0, x1, z0, z1, yf, out=-1):
    """Window on a wall face at y = yf (out = -1: the face looks to -Y): blue frame, glass set in front of it."""
    s = out
    sbox(x0, yf + s * 0.1, x1, yf - s * 0.05, z0, z1, "accent")
    sbox(x0 + 0.1, yf + s * 0.12, x1 - 0.1, yf - s * 0.03, z0 + 0.1, z1 - 0.1, "special")


def window_x(y0, y1, z0, z1, xf, out=1):
    s = out
    sbox(xf - s * 0.05, y0, xf + s * 0.1, y1, z0, z1, "accent")
    sbox(xf - s * 0.03, y0 + 0.1, xf + s * 0.12, y1 - 0.1, z0 + 0.1, z1 - 0.1, "special")
# --- end of station helpers
def R(x, y):                       # top of the roof snow
    return 7.1 - 0.035 * x + 0.06 * y
def U(x, y):                       # roof underside
    return R(x, y) - 0.95
XW, YF, YB = 14.4, -4.3, 6.8       # wall lines: sides, front, back
WX, WY, CZ = -1.5, 2.5, 3.2        # bull wheel centre, cable height
# roof: grey slab + snow slab
sbox(-15.0, -5.1, 15.0, 7.6, lambda x, y: R(x, y) - 0.95, lambda x, y: R(x, y) - 0.49, "primary")
sbox(-14.95, -5.05, 14.95, 7.55, lambda x, y: R(x, y) - 0.5, R, "armor")
# floor + plinths
sbox(-XW, YF, XW, YB, 0.0, 0.15, "secondary")
sbox(-XW - 0.175, YF, -XW + 0.175, YB, 0.0, 1.1, "secondary")
sbox(XW - 0.175, YF, XW + 0.175, YB, 0.0, 1.1, "secondary")
sbox(-XW, YB - 0.175, XW, YB + 0.175, 0.0, 1.1, "secondary")
sbox(-XW, YF - 0.175, -8.5, YF + 0.175, 0.0, 1.1, "secondary")
sbox(4.5, YF - 0.175, XW, YF + 0.175, 0.0, 1.1, "secondary")
top = lambda x, y: U(x, y) + 0.05
# glass walls
sbox(-XW - 0.05, YF, -XW + 0.05, YB, 1.05, top, "special")
sbox(XW - 0.05, YF, XW + 0.05, YB, 1.05, top, "special")
sbox(-XW, YB - 0.05, XW, YB + 0.05, 1.05, top, "special")
sbox(-XW, YF - 0.05, -8.5, YF + 0.05, 1.05, top, "special")
sbox(4.5, YF - 0.05, XW, YF + 0.05, 1.05, top, "special")
sbox(-8.45, YF - 0.05, 4.45, YF + 0.05, 4.65, top, "special")
# lintel over the opening, columns
sbox(-8.6, YF - 0.15, 4.6, YF + 0.15, 4.4, 4.7, "primary")
mtop = lambda x, y: U(x, y) + 0.04
for x, y in ((-XW, YF), (XW, YF), (-XW, YB), (XW, YB), (-8.5, YF), (4.5, YF), (-XW, 1.25), (XW, 1.25)):
    sbox(x - 0.225, y - 0.225, x + 0.225, y + 0.225, 0.0, top, "primary")
# blue mullions (0.1 proud each side of the glass) and transoms
for y in (-1.55, 4.05):
    for x in (-XW, XW):
        sbox(x - 0.15, y - 0.07, x + 0.15, y + 0.07, 1.08, mtop, "accent")
for x in (-10.8, -7.2, -3.6, 0.0, 3.6, 7.2, 10.8):
    sbox(x - 0.07, YB - 0.15, x + 0.07, YB + 0.15, 1.08, mtop, "accent")
for x in (-11.45, 7.8, 11.1):
    sbox(x - 0.07, YF - 0.15, x + 0.07, YF + 0.15, 1.08, mtop, "accent")
for x in (-5.0, -1.5, 2.0):
    sbox(x - 0.07, YF - 0.15, x + 0.07, YF + 0.15, 4.68, mtop, "accent")
sbox(-XW - 0.15, YF + 0.23, -XW + 0.15, YB - 0.23, 3.3, 3.45, "accent")
sbox(XW - 0.15, YF + 0.23, XW + 0.15, YB - 0.23, 3.3, 3.45, "accent")
sbox(-XW + 0.23, YB - 0.15, XW - 0.23, YB + 0.15, 3.3, 3.45, "accent")
sbox(-XW + 0.23, YF - 0.15, -8.73, YF + 0.15, 3.3, 3.45, "accent")
sbox(4.73, YF - 0.15, XW - 0.23, YF + 0.15, 3.3, 3.45, "accent")
# bull wheel
bullwheel(WX, WY, CZ, 0.14)
# loading canopy on two posts with knee braces
sbox(-10.0, -7.0, 7.0, -4.35, 3.85, 4.15, "primary")
sbox(-9.95, -6.95, 6.95, -4.4, 4.14, 4.42, "armor")
for x, s in ((-9.6, 1), (6.6, -1)):
    sbox(x - 0.15, -6.75, x + 0.15, -6.45, 0.0, 3.86, "primary")
    bar([(x, -6.6, 2.9), (x + s * 1.1, -6.6, 3.9)], 0.09, 0.09, "primary", up=Vector((0, 1, 0)))
    bar([(x, -6.55, 2.9), (x, -5.4, 3.9)], 0.09, 0.09, "primary", up=Vector((1, 0, 0)))
# turnstiles beside the outgoing line (posts + dark arms)
for x in (2.9, 3.9, 4.9, 5.9):
    sbox(x - 0.11, -5.11, x + 0.11, -4.89, 0.0, 1.0, "primary")
    sbox(x - 0.62, -5.04, x - 0.1, -4.96, 0.82, 0.9, "dark")
# control cabin (wood, monopitch roof sloping to +X)
CT = lambda x, y: 4.1 - 0.1 * (x - 7.2)
sbox(7.15, -7.45, 14.45, -4.3, 0.0, 0.45, "secondary")
sbox(7.2, -7.4, 14.4, -4.3, 0.4, CT, "leather")
sbox(6.9, -7.8, 14.8, -4.32, lambda x, y: CT(x, y) - 0.02, lambda x, y: CT(x, y) + 0.23, "primary")
sbox(6.95, -7.75, 14.75, -4.37, lambda x, y: CT(x, y) + 0.22, lambda x, y: CT(x, y) + 0.5, "armor")
window_y(7.9, 10.9, 1.9, 3.1, -7.4)
sbox(9.35, -7.55, 9.45, -7.4, 2.0, 3.0, "accent")
sbox(11.4, -7.48, 12.5, -7.35, 0.45, 2.6, "accent")
sbox(11.7, -7.5, 12.2, -7.4, 1.75, 2.35, "special")
window_x(-6.7, -5.0, 1.9, 3.0, 14.4)
P.anchor("cable_in", (WX - 2.6, -7.0, CZ))
P.anchor("cable_out", (WX + 2.6, -7.0, CZ))
P.anchor("start", (WX + 2.6, -5.6, 0.0))
