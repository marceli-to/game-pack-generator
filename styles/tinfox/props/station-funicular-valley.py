# Funicular valley station (Line pistes sheet 15, top right; building prop): 10.5 x 30.3 m in plan. The track runs
# along Y on x = 0 and rises at 22 degrees towards -Y (uphill), so the station is built on the slope: a glass hall
# (20 m) whose concrete plinths follow the slope and whose flat roof runs parallel to the track 5 m above the rails
# (the car is 3.5 m high), and at its downhill end (+Y) a flat-roofed wooden block (10 m) on level ground with the
# entrance, standing at the buffer stop. Inside: a concrete track bed, a dark steel buffer stop, stepped platforms on
# both sides of the track that follow the car's steps (the car's doors face +X; the -X stairs are a second walkway as
# drawn). The uphill end wall (-Y) is glazed with an opening where the car runs out. Snow on the roofs = role armor.
# Anchors: track_end (buffer face, rail top, x 0), platform (+X platform, middle step's walking surface).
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
YB = 8.8                                  # buffer stop face (the car's downhill end)
YU, YD = -11.2, 18.8                      # uphill end wall, downhill end of the wooden block
XW = 5.0
def R(y):                                 # rail top
    return 0.5 + SLOPE * (YB - y)
def G(x, y):                              # ground / plinth bottom along the hall
    return max(0.0, R(y) - 1.0)       # 0.5 m into the slope: hides small grade differences
def U(x, y):                              # hall roof underside
    return R(y) + 5.0
# track bed + buffer stop
sbox(-1.1, YU, 1.1, YB + 0.2, G, lambda x, y: R(y) - 0.22, "primary")
sbox(-0.95, YB, 0.95, YB + 0.45, lambda x, y: R(YB) - 0.25, R(YB) + 1.1, "dark")
sbox(-0.8, YB - 0.2, 0.8, YB + 0.01, R(YB) + 0.35, R(YB) + 0.8, "dark")
# stepped platforms (+X: the car's door side; -X: walkway), level per step, the car's floor 0.8 m above the rails
Y0, N = YB - 19.0, 16
stairs(1.6, XW - 0.1, Y0, YB + 0.2, N, lambda y: R(y) + 0.8, G)
stairs(-XW + 0.1, -1.6, Y0, YB + 0.2, N, lambda y: R(y) + 0.8, G)
for s in (-1, 1):                         # platform edge strip (dark steel nosing along the track)
    xs = sorted((s * 1.6, s * 1.75))
    d = (YB + 0.2 - Y0) / N
    for k in range(N):
        yc = Y0 + (k + 0.5) * d
        sbox(xs[0], Y0 + k * d, xs[1], Y0 + (k + 1) * d, R(yc) + 0.78, R(yc) + 0.83, "dark")
# side walls: glass over a concrete plinth, steel columns every 4 m, a transom band
cols = [YU + 0.15, -7.2, -3.2, 0.8, 4.8, YB + 0.05]
for s in (-1, 1):
    glass_wall_y(s * XW, YU, YB + 0.2, G, U, cols, plinth=1.0, out=s)
    sbox(s * XW - 0.12 + s * 0.08, YU, s * XW + 0.12 + s * 0.08, YB + 0.1,
         lambda x, y: G(x, y) + 3.3, lambda x, y: G(x, y) + 3.45, "dark")
# uphill end wall (-Y): glass either side of the car's opening, concrete lintel over it
GU = G(0, YU)
for x0, x1, c in ((-XW, -1.75, [-3.4, -1.85]), (1.75, XW, [1.85, 3.4])):
    glass_wall_x(YU, x0, x1, GU, U, c, plinth=1.0, out=-1)
sbox(-1.75, YU - 0.2, 1.75, YU + 0.2, R(YU) + 4.4, lambda x, y: U(x, y) + 0.02, "primary")
for s in (-1, 1):
    sbox(s * XW - 0.2, YU - 0.2, s * XW + 0.2, YU + 0.2, GU - 0.2, lambda x, y: U(x, y) + 0.02, "leather")
roof_slab(-XW, YU, XW, YB + 0.2, U)
# wooden block at the downhill end (level ground): plinth, cladding, flat snow roof
BH = 6.8
sbox(-XW - 0.05, YB + 0.2, XW + 0.05, YD + 0.05, 0.0, 0.8, "primary")
sbox(-XW, YB + 0.2, XW, YD, 0.75, BH, "leather")
for x in (-4.2, -2.6, 2.6, 4.2):          # vertical battens on the +Y face
    sbox(x - 0.05, YD, x + 0.05, YD + 0.06, 0.8, BH - 0.1, "leather")
roof_slab(-XW, YB + 0.2, XW, YD, BH)
# entrance on the +Y face: steel frame, glass doors, a canopy
sbox(-1.6, YD - 0.02, 1.6, YD + 0.1, 0.78, 3.4, "dark")
sbox(-1.45, YD, -0.03, YD + 0.14, 0.82, 3.25, "special")
sbox(0.03, YD, 1.45, YD + 0.14, 0.82, 3.25, "special")
sbox(-2.2, YD, 2.2, YD + 1.4, 3.5, 3.75, "dark")
# windows on the block's sides (+/-X) and on the +Y face
for s in (-1, 1):
    xf = s * XW
    for y0, y1 in ((10.2, 13.4), (14.6, 17.8)):
        sbox(min(xf, xf + s * 0.08), y0, max(xf, xf + s * 0.08), y1, 2.0, 4.6, "dark")
        sbox(min(xf, xf + s * 0.12), y0 + 0.12, max(xf, xf + s * 0.12), y1 - 0.12, 2.12, 4.48, "special")
    x0, x1 = sorted((s * 2.3, s * 4.4))
    sbox(x0, YD - 0.02, x1, YD + 0.08, 2.2, 4.6, "dark")
    sbox(x0 + 0.12, YD, x1 - 0.12, YD + 0.12, 2.32, 4.48, "special")
P.anchor("track_end", (0.0, YB, R(YB)))
d = (YB + 0.2 - Y0) / N
ym = Y0 + (N // 2 + 0.5) * d
P.anchor("platform", ((1.6 + XW - 0.1) / 2, ym, R(ym) + 0.8))
