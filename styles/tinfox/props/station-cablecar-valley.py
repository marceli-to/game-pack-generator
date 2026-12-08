# Valley station of the aerial tramway (Line pistes sheet 14, right, top row; building prop): solid concrete block
# (15.6 x 18 m in plan without the platform tongues, 14 m high to the top of the roof snow) with two open bays at
# the front (-Y) where the track ropes come in: bay centres x = -/+3.5 (the tower's rope_left / rope_right), each
# cabin (3.2 x 8 m) stops above a pit beside its platform (island between the bays, one by the right wall: the
# cabin's doors are on its +X side), timber railing panels at the platform fronts, dark bay interiors, a dark-grey
# column between the bays. Behind the bays the rope room; outside the back wall two rope anchoring blocks (sloped
# concrete wedges with a steel plate). To the +X side a glazed waiting hall (13 x 11 m, flat roof sloping slightly
# to +X, 8.6 m high, steel mullions, timber cladding at the front right, double door). Snow (role armor, its own cell) on the
# roofs. Anchors: rope_left / rope_right at the bays' front opening, carriage height; platform_left / platform_right
# = the cabin's origin (carriage top) when it stands in the station.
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
# --- Line pistes cable-car station helpers (sheet 14; pasted in after _pistes.py + _pistes_stations.py;
# metres, z up, front = -Y where the ropes come in). Shared layout of the two stations' main block: two open bays
# side by side, bay centres at x = -/+BX (the tower's rope_left / rope_right), the cabin (3.2 x 8 m, floor 8.0 m
# under its carriage) stops in each bay above a pit; boarding platforms on the cabin's +X side (its doors): an island
# between the bays and one by the right wall. Roles: primary concrete, armor snow, dark bay interior / steel,
# secondary dark-grey column, leather wood, special glass.
BX = 3.5                  # bay centres
CW = 1.6                  # cabin half width
XL, XR = -7.8, 7.8        # main block outer faces
WL, WR = -7.0, 7.0        # bay side walls' inner faces
ZP = 1.2                  # platform top above the floor
CARR = ZP + 8.05          # carriage (cabin origin) above the floor
OPEN = CARR + 1.7         # top of the bay opening


def railing_panel(x0, y0, x1, y1, z0, h=1.0, role="leather"):
    """Solid timber railing panel (10 cm) from (x0, y0) to (x1, y1), axis-aligned."""
    if abs(x1 - x0) > abs(y1 - y0):
        sbox(min(x0, x1), y0 - 0.05, max(x0, x1), y0 + 0.05, z0, z0 + h, role)
    else:
        sbox(x0 - 0.05, min(y0, y1), x0 + 0.05, max(y0, y1), z0, z0 + h, role)


def steel_rail_x(x0, x1, y, z0, h=1.0, step=1.5, post="dark", top="leather"):
    """Open railing along X: steel posts + mid rail, timber hand rail."""
    n = max(1, round((x1 - x0) / step))
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        sbox(x - 0.05, y - 0.05, x + 0.05, y + 0.05, z0, z0 + h - 0.08, post)
    sbox(x0 - 0.04, y - 0.03, x1 + 0.04, y + 0.03, z0 + h * 0.5, z0 + h * 0.5 + 0.06, post)
    sbox(x0 - 0.06, y - 0.07, x1 + 0.06, y + 0.07, z0 + h - 0.08, z0 + h, top)


def steel_rail_y(y0, y1, x, z0, h=1.0, step=1.5, post="dark", top="leather"):
    n = max(1, round((y1 - y0) / step))
    for k in range(n + 1):
        y = y0 + (y1 - y0) * k / n
        sbox(x - 0.05, y - 0.05, x + 0.05, y + 0.05, z0, z0 + h - 0.08, post)
    sbox(x - 0.03, y0 - 0.04, x + 0.03, y1 + 0.04, z0 + h * 0.5, z0 + h * 0.5 + 0.06, post)
    sbox(x - 0.07, y0 - 0.06, x + 0.07, y1 + 0.06, z0 + h - 0.08, z0 + h, top)


def roof(x0, y0, x1, y1, z_under, holes=()):
    """Flat concrete roof slab (0.55) + snow slab (0.45) over x0..x1, y0..y1; `holes` = [(hx0, hy0, hx1, hy1)]
    (one hole: the slab is split into four pieces round it)."""
    def slabs(a0, b0, a1, b1):
        sbox(a0, b0, a1, b1, z_under, z_under + 0.55, "primary")
        sbox(a0 + 0.05, b0 + 0.05, a1 - 0.05, b1 - 0.05, z_under + 0.55, z_under + 1.0, "armor")
    if not holes:
        slabs(x0, y0, x1, y1)
        return
    hx0, hy0, hx1, hy1 = holes[0]
    slabs(x0, y0, x1, hy0)
    slabs(x0, hy1, x1, y1)
    slabs(x0, hy0, hx0, hy1)
    slabs(hx1, hy0, x1, hy1)


def cc_bays(z0, yf, ybay, ytop, tongue=1.0):
    """The two open bays from the front face yf back to ybay, floor z0, ceiling ytop (the roof's underside):
    dark liners on the bay walls / ceiling / back, platforms, the centre column, the lintel, rope fixings."""
    zc = z0 + ytop
    # pit floors under the cabins
    for c in (-BX, BX):
        sbox(c - CW - 0.05, yf, c + CW + 0.05, ybay, z0, z0 + 0.2, "dark")
    # platforms (concrete, the front faces read as the white counters) + timber railing panels at the front
    for x0, x1 in ((WL, -BX - CW - 0.05), (-BX + CW + 0.05, BX - CW - 0.05), (BX + CW + 0.05, WR)):
        if x1 - x0 < 0.6:
            continue
        sbox(x0, yf - tongue, x1, ybay, z0, z0 + ZP, "primary")
        if x0 < 0 < x1:     # island: a panel either side of the column
            railing_panel(x0 + 0.1, yf - tongue + 0.1, -0.5, yf - tongue + 0.1, z0 + ZP)
            railing_panel(0.5, yf - tongue + 0.1, x1 - 0.1, yf - tongue + 0.1, z0 + ZP)
        else:
            railing_panel(x0 + 0.1, yf - tongue + 0.1, x1 - 0.1, yf - tongue + 0.1, z0 + ZP)
    # dark liners: side walls, ceiling, back wall
    sbox(WL - 0.02, yf + 0.5, WL + 0.03, ybay, z0 + 0.2, zc, "dark")
    sbox(WR - 0.03, yf + 0.5, WR + 0.02, ybay, z0 + 0.2, zc, "dark")
    sbox(WL, yf + 0.5, WR, ybay, zc - 0.05, zc + 0.02, "dark")
    sbox(WL, ybay - 0.05, WR, ybay + 0.02, z0 + 0.2, zc, "dark")
    # centre column (dark grey steel-clad, as drawn) on the island, at the front
    sbox(-0.35, yf - 0.05, 0.35, yf + 0.65, z0, zc, "secondary")
    # lintel over the opening
    sbox(XL, yf, XR, yf + 0.6, z0 + OPEN, zc, "primary")
    # track-rope fixings + hauling-rope sheaves on the bay back wall, at carriage height (behind the stop)
    for c in (-BX, BX):
        for s in (-1, 1):
            sbox(c + s * 0.5 - 0.22, ybay - 0.7, c + s * 0.5 + 0.22, ybay, z0 + CARR - 0.35, z0 + CARR + 0.1, "secondary")
        sbox(c - 0.85, ybay - 0.25, c + 0.85, ybay, z0 + CARR + 0.1, z0 + CARR + 0.5, "secondary")


def rim_wheel(cx, cy, z, r, role="dark", n=12, w=0.35, t=0.3, spokes=6):
    """Horizontal bull wheel: n rim segments (separate shells), a hub and spokes."""
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        def sec(a):
            c, s = math.cos(a), math.sin(a)
            return [Vector((cx + c * (r - w), cy + s * (r - w), z - t / 2)), Vector((cx + c * r, cy + s * r, z - t / 2)),
                    Vector((cx + c * r, cy + s * r, z + t / 2)), Vector((cx + c * (r - w), cy + s * (r - w), z + t / 2))]
        P.loft([sec(a0), sec(a1)], role)
    disc_z((cx, cy), 0.55, z - 0.3, z + 0.3, role, n=8)
    for k in range(spokes):
        a = 2 * math.pi * (k + 0.5) / spokes
        d = Vector((math.cos(a), math.sin(a), 0))
        bar([Vector((cx, cy, z)) + d * 0.5, Vector((cx, cy, z)) + d * (r - w + 0.02)], 0.09, 0.09, role)
# --- end of cable-car station helpers
YF, YBAY, YB, H = -9.0, 1.0, 9.0, 14.0
ZU = H - 1.0                              # roof underside
# main block: plinth band, side walls, back block
sbox(XL, YF, WL, YB, 0.0, ZU, "primary")
sbox(WR, YF, XR, YB, 0.0, ZU, "primary")
sbox(WL - 0.5, YBAY, WR + 0.4, YB - 0.01, 0.0, ZU, "primary")
cc_bays(0.0, YF, YBAY, ZU)
roof(XL - 0.3, YF - 0.3, XR + 0.3, YB + 0.3, ZU)
# small windows high on the -X wall (rope room), as on the side view
for y0 in (3.0, 5.0):
    window_x(y0, y0 + 1.3, 10.2, 11.3, XL, out=-1)
    window_x(y0, y0 + 1.3, 10.2, 11.3, XR, out=1)
# back: rope anchoring blocks (wedges) with a steel plate on the slope
for c in (-BX, BX):
    top = lambda x, y: 6.0 - (y - YB) * 1.6
    sbox(c - 1.6, YB, c + 1.6, YB + 3.0, 0.0, top, "primary")
    sbox(c - 1.0, YB + 0.2, c + 1.0, YB + 2.0, lambda x, y: top(x, y) - 0.1, lambda x, y: top(x, y) + 0.12, "dark")
    sbox(c - 0.3, YB - 0.1, c + 0.3, YB + 0.5, 6.0, 7.2, "secondary")   # rope exit collar in the wall
# waiting hall on +X
HX0, HX1, HY0, HY1 = XR, XR + 13.0, -4.5, 6.5
HT = lambda x, y: 8.0 - 0.03 * (x - HX0)      # roof underside
sbox(HX0, HY0, HX1, HY1, 0.0, 0.3, "primary")
GT = lambda x, y: HT(x, y) + 0.02
sbox(HX0, HY0 - 0.05, HX1, HY0 + 0.05, 0.3, GT, "special")       # front glass
sbox(HX1 - 0.05, HY0, HX1 + 0.05, HY1, 0.3, GT, "special")       # side glass
sbox(HX0, HY1 - 0.05, HX1, HY1 + 0.05, 0.3, GT, "special")       # back glass
sbox(HX1 - 4.0, HY0 - 0.12, HX1 + 0.12, HY0 + 0.05, 0.3, 2.4, "leather")   # timber cladding, front right
sbox(HX1 - 0.05, HY0, HX1 + 0.12, HY0 + 4.0, 0.3, 2.4, "leather")
MT = lambda x, y: HT(x, y) + 0.01
for x in (HX0 + 0.12, HX0 + 2.6, HX0 + 5.1, HX0 + 7.9, HX0 + 10.5, HX1 - 0.12):
    sbox(x - 0.08, HY0 - 0.15, x + 0.08, HY0 + 0.1, 0.3, MT, "dark")
    sbox(x - 0.08, HY1 - 0.1, x + 0.08, HY1 + 0.15, 0.3, MT, "dark")
for y in (HY0 + 3.6, HY0 + 7.3):
    sbox(HX1 - 0.1, y - 0.08, HX1 + 0.15, y + 0.08, 0.3, MT, "dark")
for z in (2.4, 5.2):
    sbox(HX0, HY0 - 0.14, HX1 - 4.0, HY0 + 0.08, z, z + 0.14, "dark")
    sbox(HX0, HY1 - 0.08, HX1, HY1 + 0.14, z, z + 0.14, "dark")
    sbox(HX1 - 0.08, HY0 + 4.0, HX1 + 0.14, HY1, z, z + 0.14, "dark")
# double door in the front glass
DX = HX0 + 6.5
sbox(DX - 1.2, HY0 - 0.2, DX + 1.2, HY0 + 0.06, 0.3, 2.75, "dark")
sbox(DX - 1.05, HY0 - 0.24, DX - 0.04, HY0 - 0.1, 0.35, 2.6, "special")
sbox(DX + 0.04, HY0 - 0.24, DX + 1.05, HY0 - 0.1, 0.35, 2.6, "special")
# roof
RT = lambda x, y: HT(x, y) + 0.5
sbox(HX0 - 0.05, HY0 - 0.3, HX1 + 0.3, HY1 + 0.3, HT, RT, "primary")
sbox(HX0, HY0 - 0.25, HX1 + 0.25, HY1 + 0.25, lambda x, y: RT(x, y) - 0.01, lambda x, y: RT(x, y) + 0.4, "armor")
for i, c in enumerate((-BX, BX)):
    side = "left" if i == 0 else "right"
    P.anchor(f"rope_{side}", (c, YF, CARR))
    P.anchor(f"platform_{side}", (c, -4.2, CARR))
