# Top station of a chairlift (Line pistes sheet 03, bottom row; building prop): ~20.5 x 12.4 m (+ the ramp),
# 7.2 m high. A steel-post shelter (roof span 15.5 m) under a snow-covered gable roof (ridge along the line,
# trusses front and back: tie beam, king post, struts, knee braces), open at the front (-Y, downhill) where the
# chairs come in; the bull wheel (blue, r 2.6 m) on its post stands on a packed-snow deck 1.0 m above the ground,
# cable 3.2 m above the deck (4.2 m). An unloading ramp of packed snow slopes from the deck's front down to the
# snow (5.6 m, widening). A wooden control hut with a monopitch snow roof at the back right, window, door and steps.
# Chairs are not modelled. Anchors: cable_in / cable_out at the roof's front edge, start = the ramp's foot.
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
XS, HS = -2.25, 7.75               # shelter centre, half roof span
PX = 6.6                           # posts at XS +/- PX
DZ, CZ = 1.0, 4.2                  # deck top, cable height
WY = 1.0
EAVE, RIDGE, T, SN = 4.75, 6.0, 0.35, 0.85
# packed-snow deck, concrete footings, posts
sbox(XS - 7.35, -6.0, XS + 7.25, 6.0, 0.0, DZ, "metal")
for sx in (-1, 1):
    for y in (-5.4, 5.4):
        x = XS + sx * PX
        sbox(x - 0.6, y - 0.6, x + 0.6, y + 0.6, 0.0, 1.25, "secondary")
        sbox(x - 0.35, y - 0.35, x + 0.35, y + 0.35, 1.2, EAVE, "primary")
        # knee brace to the tie beam
        bar([(x, y, 3.4), (x - sx * 1.8, y, 4.6)], 0.15, 0.15, "primary", up=Vector((0, 1, 0)))
    # eave beam along Y
    sbox(XS + sx * PX - 0.3, -6.0, XS + sx * PX + 0.3, 6.0, 4.45, EAVE + 0.05, "primary")
def roof_under(x):
    return RIDGE - (RIDGE - EAVE) * abs(x - XS) / HS
for y in (-5.4, 5.4):
    sbox(XS - PX, y - 0.3, XS + PX, y + 0.3, 4.45, 4.8, "primary")                # tie beam
    sbox(XS - 0.25, y - 0.25, XS + 0.25, y + 0.25, 4.75, RIDGE + 0.05, "primary")    # king post
    for s in (-1, 1):
        bar([(XS + s * 0.2, y, 4.8), (XS + s * 4.0, y, roof_under(XS + s * 4.0) + 0.1)], 0.13, 0.13,
            "primary", up=Vector((0, 1, 0)))
# gable roof: two slabs + snow, ridge along Y
Y0, Y1 = -6.2, 6.2
for s in (-1, 1):
    e, r = XS + s * HS, XS + s * 0.002
    poly = [(e, EAVE), (r, RIDGE), (r, RIDGE + T), (e, EAVE + T)]
    plate_y(poly if s < 0 else poly[::-1], Y0, Y1, "primary")
    e2 = XS + s * (HS - 0.06)
    sn = [(e2, EAVE + T - 0.01), (r, RIDGE + T - 0.01), (r, RIDGE + T + SN), (e2, EAVE + T + SN * 0.8)]
    plate_y(sn if s < 0 else sn[::-1], Y0 + 0.06, Y1 - 0.06, "armor")
# bull wheel on the deck
bullwheel(XS, WY, CZ, DZ - 0.01)
# unloading ramp: from the deck's front edge down to the snow, widening
A = [Vector((XS - 6.3, -5.95, 0.0)), Vector((XS + 5.8, -5.95, 0.0)), Vector((XS + 5.8, -5.95, DZ)), Vector((XS - 6.3, -5.95, DZ))]
B = [Vector((XS - 7.4, -11.6, 0.0)), Vector((XS + 6.9, -11.6, 0.0)), Vector((XS + 6.9, -11.6, 0.04)), Vector((XS - 7.4, -11.6, 0.04))]
P.loft([A, B], "metal")
# control hut (wood, monopitch roof sloping to +X), back right
HX0, HX1, HY0, HY1 = 5.2, 10.2, 0.3, 6.0
HT = lambda x, y: 4.2 - 0.24 * (x - HX0)
sbox(HX0 - 0.05, HY0 - 0.05, HX1 + 0.05, HY1 + 0.05, 0.0, DZ + 0.05, "secondary")
sbox(HX0, HY0, HX1, HY1, DZ, HT, "leather")
sbox(HX0 - 0.3, HY0 - 0.4, HX1 + 0.35, HY1 + 0.3, lambda x, y: HT(x, y) - 0.02, lambda x, y: HT(x, y) + 0.22, "primary")
sbox(HX0 - 0.25, HY0 - 0.35, HX1 + 0.3, HY1 + 0.25, lambda x, y: HT(x, y) + 0.21, lambda x, y: HT(x, y) + 0.5, "armor")
window_y(5.8, 7.9, 2.0, 3.0, HY0)
sbox(6.8, HY0 - 0.15, 6.9, HY0, 2.1, 2.9, "accent")
sbox(8.6, HY0 - 0.08, 9.6, HY0 + 0.05, DZ + 0.03, 3.0, "accent")
sbox(8.85, HY0 - 0.1, 9.35, HY0, 2.2, 2.7, "special")
window_x(2.4, 4.2, 2.0, 2.9, HX1)
for k, (y0, z1) in enumerate(((-0.9, 0.34), (-0.6, 0.67))):     # steps up to the door
    sbox(8.5 + k * 0.002, y0, 9.7 - k * 0.002, HY0 - 0.01 + k * 0.005, 0.0, z1, "secondary")
P.anchor("cable_in", (XS - 2.6, Y0, CZ))
P.anchor("cable_out", (XS + 2.6, Y0, CZ))
P.anchor("start", (XS - 0.25, -11.6, 0.0))
