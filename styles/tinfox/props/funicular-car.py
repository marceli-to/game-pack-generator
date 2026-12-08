# Funicular car (Line pistes sheet 15, railcar prop): 20 m along the rails, 2.8 m wide, modelled on its track at
# 22 deg: the rails rise towards -Y (glTF +Z), origin = the middle of the car on the rail top. Underframe (role
# metal) parallel to the rails; the red body (primary) is stepped into four 5 m compartments, each with a level
# roof (white slab, secondary, chamfered all round) so every floor is level; the compartments' walls are vertical.
# Raked driver's windscreens at both ends (glass = special, side windows in the chamfered corners), white sill
# strip, two lamps (accent) on each end. +X side: a glazed double sliding door + a window per compartment; -X side:
# windows. A low dark bogie (dark) at each end with four small wheels on the 1 m gauge, a cable hitch under the
# uphill end. Anchors bogie_up / bogie_down (wheel centres), cable (hitch).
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
# --- Line pistes funicular helpers (pasted in by run.py; metres, z up, the track rises towards -Y)
FA = math.radians(22.0)                       # track grade (40 %)
FD = Vector((0, -math.cos(FA), math.sin(FA)))  # along the rails, uphill
FN = Vector((0, math.sin(FA), math.cos(FA)))   # perpendicular to the rails, up


def rp(s, h=0.0, x=0.0):
    """Point s metres along the rails from the car's middle, h above the rail top (perpendicular), x across."""
    return FD * s + FN * h + Vector((x, 0, 0))


def rbox(s0, s1, x0, x1, h0, h1, role, ch=0.0):
    """Box in the rail frame (s along, x across, h perpendicular), optionally chamfered round the s axis."""
    xc, hc, sx, sh = (x0 + x1) / 2, (h0 + h1) / 2, (x1 - x0) / 2, (h1 - h0) / 2
    def ring(s):
        return [rp(s, hc + p.y, xc + p.x) for p in P.rect((0, 0, 0), sx, sh, ch)]
    return P.loft([ring(s0), ring(s1)], role)


def yz_loft(poly, xs_pull, role):
    """Loft along X of a convex YZ polygon. xs_pull = [(x, {vertex index: (dy, dz)}), ...]: rings at those x with some
    vertices moved (chamfered car ends). role: list (one per band) or function (band, edge) -> role."""
    rings = []
    for x, pull in xs_pull:
        rings.append([Vector((x, y + pull.get(i, (0, 0))[0], z + pull.get(i, (0, 0))[1])) for i, (y, z) in enumerate(poly)])
    return P.loft(rings, role)


def pane_x(xf, y0, y1, z0, z1, frame="secondary", glass="special", fw=0.09, out=1):
    """Window on a side wall at x = xf (out = +1: the wall faces +X): white frame plate, glass plate proud of it."""
    s = out
    P.box((min(xf, xf + s * 0.035), y0, z0), (max(xf, xf + s * 0.035), y1, z1), frame)
    P.box((min(xf, xf + s * 0.06), y0 + fw, z0 + fw), (max(xf, xf + s * 0.06), y1 - fw, z1 - fw), glass)
# --- end of funicular helpers
HB, H, W = 0.8, 2.45, 1.4          # body bottom above the rail, roof underside above the floor line, half width
RAKE, SILL = 0.55, 1.45            # windscreen rake (m back at the roof), windscreen sill below the roof
EDGE = 0.3                          # plan chamfer of the car ends
comps = []
for k in range(4):
    s0, s1 = -10.0 + 5 * k, -5.0 + 5 * k
    Bd, Bu = rp(s0, HB), rp(s1, HB)
    Yd, Yu, zd, zu = Bd.y, Bu.y, Bd.z, Bu.z
    Zr = zu + H
    comps.append((Yd, Yu, zd, zu, Zr))
    xs = lambda pull: [(-W, pull), (-W + 0.25, {}), (W - 0.25, {}), (W, pull)]
    if k == 0:        # downhill end: vertical lower face, white sill strip, raked windscreen
        zs = Zr - SILL
        poly = [(Yd, zd), (Yu - 0.05, zu), (Yu - 0.05, Zr), (Yd - RAKE, Zr), (Yd, zs + 0.12), (Yd, zs)]
        pull = {i: (-EDGE, 0) for i in (3, 4, 5, 0)}
        er = ["primary", "primary", "primary", "special", "secondary", "primary"]
        glass = 3
    elif k == 3:      # uphill end: nose leaning out, sill strip, windscreen raked back
        zs = Zr - SILL
        poly = [(Yd, zd), (Yu, zu), (Yu - 0.35, zs), (Yu - 0.35, zs + 0.12), (Yu + 0.2, Zr), (Yd, Zr)]
        pull = {i: (EDGE, 0) for i in (1, 2, 3, 4)}
        er = ["primary", "primary", "secondary", "special", "primary", "primary"]
        glass = 3
    else:
        poly = [(Yd, zd), (Yu - 0.05, zu), (Yu - 0.05, Zr), (Yd, Zr)]
        pull, er, glass = {}, ["primary"] * 4, None
    yz_loft(poly, xs(pull), lambda b, i, er=er: er[i])
    # roof slab over this compartment's top edge, chamfered all round
    ya = (Yu + 0.2 if k == 3 else Yu - 0.08)
    yb = (Yd - RAKE + 0.06 if k == 0 else Yd + 0.03)
    zl, zt = Zr - 0.03, Zr + 0.36
    rpoly = [(yb, zl), (ya, zl), (ya, zt - 0.14), (ya + 0.14, zt), (yb - 0.14, zt), (yb, zt - 0.14)]
    yz_loft(rpoly, [(-W - 0.03, {2: (0.05, -0.05), 3: (0.05, -0.16), 4: (-0.05, -0.16), 5: (-0.05, -0.05)}),
                    (-W + 0.2, {}), (W - 0.2, {}),
                    (W + 0.03, {2: (0.05, -0.05), 3: (0.05, -0.16), 4: (-0.05, -0.16), 5: (-0.05, -0.05)})],
            "secondary")
    # side openings, measured from the compartment's downhill wall (Yd) towards -Y
    zf = zu + 0.2
    zw0, zw1 = zf + 0.55, Zr - 0.15
    off = 0.6 if k == 0 else 0.0
    def span(a, b):
        return Yd - off - b, Yd - off - a
    # +X: double sliding door + one window
    y0, y1 = span(0.3, 1.8)
    P.box((W, y0, zf + 0.05), (W + 0.035, y1, zw1), "secondary")
    for a, b in ((y0 + 0.08, (y0 + y1) / 2 - 0.03), ((y0 + y1) / 2 + 0.03, y1 - 0.08)):
        P.box((W, a, zf + 0.25), (W + 0.06, b, zw1 - 0.08), "special")
    pane_x(W, *span(2.0, 3.3), zw0, zw1)
    # -X: three windows
    for a, b in ((0.3, 1.5), (1.7, 2.9), (3.1, 4.3)):
        if b + off > 4.4:
            b = 4.4 - off
        pane_x(-W, *span(a, b), zw0, zw1, out=-1)
    if k == 3:   # driver's side windows at the uphill end, both sides
        pane_x(W, Yu + 0.3, Yu + 1.0, zw0, zw1)
# lamps on both ends
Yd, Yu, zd, zu, Zr = comps[0]
zs = Zr - SILL
for x in (-0.85, 0.85):
    P.box((x - 0.17, Yd - 0.02, zs - 0.6), (x + 0.17, Yd + 0.04, zs - 0.42), "accent")
Yd, Yu, zd, zu, Zr = comps[3]
zs = Zr - SILL
lam = Vector((0, Yu, zu)).lerp(Vector((0, Yu - 0.35, zs)), 0.7)
for x in (-0.85, 0.85):
    P.box((x - 0.17, lam.y - 0.06, lam.z - 0.09), (x + 0.17, lam.y + 0.02, lam.z + 0.09), "accent")
# underframe, bogies, wheels, cable hitch
rbox(-9.4, 9.4, -1.15, 1.15, 0.55, 0.82, "metal")
SB, WR = 7.9, 0.33
for sb in (-SB, SB):
    rbox(sb - 1.15, sb + 1.15, -0.72, 0.72, 0.22, 0.58, "dark", ch=0.08)
    for s in (sb - 0.68, sb + 0.68):
        for x in (-0.5, 0.5):
            disc_x(rp(s, WR, x), WR, 0.12, "dark", n=6)
rbox(9.3, 9.95, -0.16, 0.16, 0.2, 0.58, "dark")
P.anchor("bogie_up", rp(SB, WR))
P.anchor("bogie_down", rp(-SB, WR))
P.anchor("cable", rp(9.95, 0.35))
