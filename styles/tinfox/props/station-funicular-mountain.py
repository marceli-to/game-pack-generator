# Funicular mountain station (Line pistes sheet 15, bottom right; building prop): 12.5 x 25.9 m in plan, built into
# the slope at the top of the track. The track runs along Y on x = 0 and rises at 22 degrees towards -Y (uphill); it
# comes in from the downhill end (+Y) and ends at a red buffer stop. Glass hall over the track (plinths follow the
# slope, 0.5 m into it; roof parallel to the track 5 m above the rails, flat past the buffer), stepped platforms on
# both sides (+X = the car's door side), a landing in front of the drive room. Drive room behind the buffer (-Y,
# wooden, flat roof) with the big vertical wheel in a dark recess on its +X side; behind it a rock wedge with snow
# up to the roof (the slope at the back). On the -X side a door at landing level opens onto a snow terrace (start).
# Anchors: track_end (buffer face, rail top, x 0), platform (+X platform, middle step), start (terrace, door).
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
# --- Line pistes funicular station helpers (pasted in by run.py after _pistes_stations.py; metres, z up).
# Track along Y on x = 0, rising at 22 degrees towards -Y (uphill = -Y). The car's doors are on its +X side.
SLOPE = math.tan(math.radians(22.0))


def glass_wall_y(x, y0, y1, bot, top, cols, plinth=1.0, out=1):
    """Glass wall in the plane x = const from y0 to y1; bot / top numbers or f(x, y) (sloped). Concrete plinth,
    glass (role special), steel columns (role dark) at the ys in `cols`, standing out on the `out` side."""
    b, t = _zf(bot), _zf(top)
    sbox(x - 0.15, y0, x + 0.15, y1, b, lambda X, Y: b(X, Y) + plinth, "primary")
    sbox(x - 0.05, y0, x + 0.05, y1, lambda X, Y: b(X, Y) + plinth - 0.02, t, "special")
    for yc in cols:
        sbox(x - 0.12 + out * 0.08, yc - 0.13, x + 0.12 + out * 0.08, yc + 0.13, b, lambda X, Y: t(X, Y) + 0.02,
             "dark")


def glass_wall_x(y, x0, x1, bot, top, cols, plinth=1.0, out=-1):
    """The same in the plane y = const from x0 to x1."""
    b, t = _zf(bot), _zf(top)
    sbox(x0, y - 0.15, x1, y + 0.15, b, lambda X, Y: b(X, Y) + plinth, "primary")
    sbox(x0, y - 0.05, x1, y + 0.05, lambda X, Y: b(X, Y) + plinth - 0.02, t, "special")
    for xc in cols:
        sbox(xc - 0.13, y - 0.12 + out * 0.08, xc + 0.13, y + 0.12 + out * 0.08, b, lambda X, Y: t(X, Y) + 0.02,
             "dark")


def stairs(x0, x1, y_lo, y_hi, n, height, bottom, role="primary"):
    """n steps along Y between y_lo and y_hi (each a box from bottom(x, y) up to height(y_centre))."""
    d = (y_hi - y_lo) / n
    for k in range(n):
        a, c = y_lo + k * d, y_lo + (k + 1) * d
        h = height((a + c) / 2)
        sbox(x0, a - 0.01, x1, c + 0.01, bottom, h, role)


def roof_slab(x0, y0, x1, y1, under, slab=0.45, snow=0.4, over=0.25):
    """Roof slab (role primary) from under(x, y) up, with a snow slab (role armor) on top, eaves `over` out."""
    u = _zf(under)
    sbox(x0 - over, y0 - over, x1 + over, y1 + over, lambda X, Y: u(X, Y) - 0.02, lambda X, Y: u(X, Y) + slab,
         "primary")
    sbox(x0 - over + 0.05, y0 - over + 0.05, x1 + over - 0.05, y1 + over - 0.05, lambda X, Y: u(X, Y) + slab - 0.02,
         lambda X, Y: u(X, Y) + slab + snow, "armor")


def wood_wall(x0, y0, x1, y1, bot, top, battens=(), axis="y", face=1):
    """Wooden wall (role leather) with vertical battens (role leather, 4 cm proud) on its `face` side."""
    sbox(x0, y0, x1, y1, bot, top, "leather")
    t = _zf(top)
    for p in battens:
        if axis == "y":    # wall in a plane x = const: battens at ys, on the +X (face 1) or -X side
            xf = x1 if face > 0 else x0
            sbox(min(xf, xf + face * 0.05), p - 0.04, max(xf, xf + face * 0.05), p + 0.04, bot,
                 lambda X, Y: t(X, Y) - 0.05, "leather")
        else:
            yf = y1 if face > 0 else y0
            sbox(p - 0.04, min(yf, yf + face * 0.05), p + 0.04, max(yf, yf + face * 0.05), bot,
                 lambda X, Y: t(X, Y) - 0.05, "leather")
# --- end of funicular station helpers
YD = 12.6                                 # downhill end wall
YB = -6.0                                 # buffer stop face (the car's uphill end)
YL = -7.8                                 # landing / drive room front
YR, YW = -11.6, -13.1                     # drive room back, rock wedge back
XW = 6.0
RB = 1.0 + SLOPE * (YD - YB)              # rail top at the buffer (rail 1 m above the origin at the downhill end)
def R(y):
    return RB + SLOPE * (YB - y)
def G(x, y):                              # plinth bottoms: 0.5 m into the slope
    return max(0.0, R(y) - 1.0)
def U(x, y):                              # hall roof underside, flat past the buffer
    return R(max(y, YB)) + 5.0
UT = U(0, YB)
L = RB + 0.8                              # landing level (car floor at the top)
# track bed + red buffer stop
sbox(-1.1, YB - 0.45, 1.1, YD, G, lambda x, y: R(y) - 0.22, "primary")
sbox(-0.95, YB - 0.45, 0.95, YB - 0.05, lambda x, y: R(YB) - 0.25, R(YB) + 1.1, "accent")
sbox(-0.8, YB - 0.06, 0.8, YB, R(YB) + 0.35, R(YB) + 0.8, "dark")
# stepped platforms (+X car side, -X walkway); the top step runs on as the landing
N = 16
stairs(1.6, XW - 0.1, YB + 0.2, YD, N, lambda y: R(y) + 0.8, G)
stairs(-XW + 0.1, -1.6, YB + 0.2, YD, N, lambda y: R(y) + 0.8, G)
sbox(1.25, YL, XW - 0.1, YB + 0.21, G, L, "primary")
sbox(-XW + 0.1, YL, -1.25, YB + 0.21, G, L, "primary")
for s in (-1, 1):
    xs = sorted((s * 1.6, s * 1.75))
    d = (YD - YB - 0.2) / N
    for k in range(N):
        yc = YB + 0.2 + (k + 0.5) * d
        sbox(xs[0], YB + 0.2 + k * d, xs[1], YB + 0.2 + (k + 1) * d, R(yc) + 0.78, R(yc) + 0.83, "dark")
# hall side walls + downhill end wall with the car's opening
cols = [YL + 0.15, -3.6, 0.6, 4.8, 9.0, YD - 0.15]
for s in (-1, 1):
    glass_wall_y(s * XW, YL, YD, G, U, cols, plinth=1.0, out=s)
    sbox(s * XW - 0.12 + s * 0.08, YL, s * XW + 0.12 + s * 0.08, YD,
         lambda x, y: G(x, y) + 3.3, lambda x, y: G(x, y) + 3.45, "dark")
GD = G(0, YD)
for x0, x1, c in ((-XW, -1.75, [-4.0, -1.85]), (1.75, XW, [1.85, 4.0])):
    glass_wall_x(YD, x0, x1, GD, U, c, plinth=1.0, out=1)
sbox(-1.75, YD - 0.2, 1.75, YD + 0.2, R(YD) + 4.4, lambda x, y: U(x, y) + 0.02, "primary")
for s in (-1, 1):
    sbox(s * XW - 0.2, YD - 0.2, s * XW + 0.2, YD + 0.2, GD, lambda x, y: U(x, y) + 0.02, "leather")
roof_slab(-XW, YL, XW, YD, U)
# drive room: wooden block with the wheel recess on +X (y RY0..RY1, z RZ0..RZ1, back face at x RX)
RY0, RY1, RZ0, RZ1, RX = -11.4, -8.0, 10.5, 14.2, 4.4
GR = G
UD = UT + 1.0                             # drive room roof a step above the hall's
sbox(-XW, YR, RX, YL, GR, UD, "leather")
sbox(RX - 0.02, YR + 0.01, XW, RY0 + 0.01, GR, UD, "leather")
sbox(RX - 0.02, RY1 - 0.01, XW, YL - 0.01, GR, UD, "leather")
sbox(RX - 0.01, RY0, XW - 0.01, RY1, GR, RZ0, "leather")
sbox(RX - 0.01, RY0, XW - 0.01, RY1, RZ1, UD, "leather")
sbox(RX - 0.05, RY0, RX + 0.02, RY1, RZ0, RZ1, "metal")
for y in (-11.0, -8.4):                   # battens on the -X face
    sbox(-XW - 0.06, y - 0.05, -XW, y + 0.05, GR, UD - 0.1, "leather")
roof_slab(-XW, YR, XW, YL, UD, over=0.25)
# the wheel: rim (16-sided bar loop), six spokes, hub; plane x = WX, axle along X
WX, WY, WZ, WR = 5.3, (RY0 + RY1) / 2, (RZ0 + RZ1) / 2, 1.66
rim = [(WX, WY + WR * math.cos(a), WZ + WR * math.sin(a))
       for a in [2 * math.pi * k / 16 for k in range(16)] + [2 * math.pi * 15.8 / 16]]
bar(rim, 0.12, 0.1, "dark", up=Vector((1, 0, 0)))
for k in range(6):
    a = math.pi * k / 3 + math.pi / 6
    bar([(WX, WY + 0.25 * math.cos(a), WZ + 0.25 * math.sin(a)),
         (WX, WY + (WR - 0.08) * math.cos(a), WZ + (WR - 0.08) * math.sin(a))], 0.06, 0.05, "dark",
        up=Vector((1, 0, 0)))
disc_x((WX, WY, WZ), 0.34, 0.3, "dark", n=8)
bar([(RX, WY, WZ), (WX, WY, WZ)], 0.1, 0.1, "dark")
# rock wedge behind, snow on top level with the roof
TOP = UD + 0.45
sbox(-XW - 0.3, YW, XW + 0.3, YR, lambda x, y: G(x, y), TOP - 0.05, "secondary")
sbox(-XW - 0.3, YW - 0.05, XW + 0.3, YR + 0.3, TOP - 0.1, TOP + 0.4, "armor")
for s in (-1, 1):                         # shoulders falling away to the sides (as in the sheet's front view)
    x0, x1 = sorted((s * (XW + 0.29), s * (XW + 2.3)))
    hi = lambda x, y, s=s: TOP - 0.05 - 2.6 * (abs(x) - XW - 0.29) / 2.01
    sbox(x0, YW + 0.4, x1, YR - 0.02, lambda x, y: G(x, y), hi, "secondary")
    sbox(x0, YW + 0.35, x1, YR + 0.2, lambda x, y: hi(x, y) - 0.05, lambda x, y: hi(x, y) + 0.35, "armor")
# -X door at landing level onto a snow terrace (rock + snow)
sbox(-XW - 0.08, -10.6, -XW + 0.02, -8.8, L - 0.05, L + 2.4, "dark")
sbox(-XW - 0.12, -10.45, -XW, -8.95, L, L + 2.25, "special")
sbox(-XW - 2.2, YR, -XW, YL + 1.2, lambda x, y: min(G(x, y), L - 0.8), L - 0.35, "secondary")
sbox(-XW - 2.15, YR + 0.05, -XW + 0.01, YL + 1.15, L - 0.4, L, "armor")
P.anchor("track_end", (0.0, YB, R(YB)))
d = (YD - YB - 0.2) / N
ym = YB + 0.2 + (N // 2 + 0.5) * d
P.anchor("platform", ((1.6 + XW - 0.1) / 2, ym, R(ym) + 0.8))
P.anchor("start", (-XW - 1.1, -9.7, L))
