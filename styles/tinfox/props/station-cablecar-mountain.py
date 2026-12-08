# Mountain station of the aerial tramway (Line pistes sheet 14, right, bottom row; building prop): a compact
# concrete block (15.6 x 17.2 m in plan, 12.5 m high above its floor) on a low-poly rock plinth (3.0 m, grey rock
# with a flat snow top, role metal / armor). The same two open bays as the valley station facing downhill (-Y)
# (bay centres x = -/+3.5, platforms on the cabins' +X side, timber railing panels, dark interiors, column between
# the bays). Behind them the drive room with the big horizontal bull wheel (r 3.5 m, so both hauling-rope lines
# meet the bay centres), visible from above through an opening in the roof, as on the top view. On the +X side a
# low annex (monopitch roof, door, window) and a timber terrace with a steel railing, the gap in its front railing
# leading out onto the snow. Snow (role armor) on the roofs and the rock top.
# Anchors: rope_left / rope_right at the bays' front opening, carriage height; platform_left / platform_right = the
# cabin's origin (carriage top) when it stands in the station; start = on the snow in front of the terrace gap.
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
    slabs(x0 + 0.01, hy0 - 0.02, hx0, hy1 + 0.02)     # overlapping, never sharing an edge
    slabs(hx1, hy0 - 0.02, x1 - 0.01, hy1 + 0.02)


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
        a0, a1 = 2 * math.pi * (k + 0.01) / n, 2 * math.pi * (k + 0.99) / n   # tiny gaps: separate shells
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
RH = 3.0                                  # rock plinth: building floor height
YF, YBAY, YB, H = -8.0, 0.8, 9.2, 12.5
ZU = RH + H - 1.0                         # roof underside
Z0 = RH
# --- rock plinth: an irregular 14-sided loft, flat snow top at the building floor
TOP = [(-9.6, -10.6), (-5.0, -11.2), (1.5, -10.9), (8.0, -11.3), (13.5, -10.4), (18.2, -8.8), (18.6, -1.5),
       (18.0, 5.5), (15.0, 10.8), (8.5, 11.4), (1.0, 11.0), (-5.5, 11.6), (-9.9, 9.8), (-10.3, 0.5)]
CX = sum(p[0] for p in TOP) / len(TOP); CY = sum(p[1] for p in TOP) / len(TOP)
JIT = [0.7, -0.4, 0.9, -0.6, 0.3, 1.0, -0.5, 0.6, -0.8, 0.4, 1.1, -0.3, 0.8, -0.7]
def rock_ring(out, z, zj=0.0, k=1.0):
    pts = []
    for i, (x, y) in enumerate(TOP):
        dx, dy = x - CX, y - CY; L = math.hypot(dx, dy)
        o = out + k * JIT[i]
        pts.append(Vector((x + dx / L * o, y + dy / L * o, z + zj * JIT[(i + 5) % len(JIT)])))
    return pts
P.loft([rock_ring(1.8, 0.0), rock_ring(1.1, 1.4, zj=0.35), rock_ring(0.5, RH - 0.45, zj=0.12, k=0.4),
        rock_ring(0.0, RH, k=0.0)], ["metal", "metal", "armor"], cap_roles=("metal", "armor"))
# boulders on the plinth at the sides and the back (snow-capped), clear of the cabins' way in at the front
def boulder(cx, cy, rx, ry, h, seed):
    j = [0.85, 1.1, 0.95, 1.2, 0.9, 1.05, 0.8]
    def ring(z, k, dz=0.0):
        return [Vector((cx + rx * k * j[(i + seed) % 7] * math.cos(a), cy + ry * k * j[(i + seed + 3) % 7] * math.sin(a),
                        z + dz * (j[(i + seed + 1) % 7] - 1))) for i, a in enumerate(math.radians(20 + 60 * q) for q in range(6))]
    P.loft([ring(RH - 0.3, 1.0), ring(RH + h * 0.55, 0.8, dz=h * 0.5), ring(RH + h * 0.8, 0.5, dz=h * 0.3),
            [Vector((cx + 0.2 * rx, cy - 0.1 * ry, RH + h))]], ["metal", "armor", "armor"], cap_roles=("metal", "armor"))
boulder(-9.4, -6.0, 2.2, 3.0, 1.6, 0)
boulder(-9.8, 3.5, 2.0, 3.5, 2.3, 2)
boulder(-3.0, 10.6, 4.0, 1.6, 1.4, 4)
boulder(6.5, 10.8, 3.5, 1.5, 1.8, 1)
boulder(17.6, 8.5, 1.8, 2.4, 1.3, 5)
# --- main block
sbox(XL, YF, WL, YB, Z0, ZU, "primary")
sbox(WR, YF, XR, YB, Z0, ZU, "primary")
sbox(WL - 0.5, YBAY, WR + 0.4, YBAY + 0.4, Z0, ZU, "primary")          # bay back wall
sbox(WL - 0.5, YB - 0.6, WR + 0.4, YB - 0.01, Z0, ZU, "primary")       # back wall
cc_bays(Z0, YF, YBAY, ZU - Z0)
HOLE = (-4.3, YBAY + 0.4, 4.3, YB - 0.6)
roof(XL - 0.3, YF - 0.3, XR + 0.3, YB + 0.3, ZU, holes=[HOLE])
for y0 in (3.0, 5.0):
    window_x(y0, y0 + 1.3, Z0 + 8.4, Z0 + 9.5, XL, out=-1)
# --- drive room: dark floor, bull wheel on its post (hub at carriage height)
sbox(WL, YBAY + 0.4, WR, YB - 0.6, Z0, Z0 + 0.15, "dark")
WY = (YBAY + 0.4 + YB - 0.6) / 2
P.loft([P.rect((0, WY, Z0 + 0.1), 0.6, 0.6, 0.15), P.rect((0, WY, Z0 + CARR - 0.3), 0.45, 0.45, 0.12)], "secondary")
rim_wheel(0.0, WY, Z0 + CARR, BX, role="secondary")
# --- annex on +X with a monopitch roof, door and window
AX0, AX1, AY0, AY1 = XR, XR + 5.5, -1.0, 6.0
AT = lambda x, y: Z0 + 6.6 - 0.18 * (x - AX0)
sbox(AX0 - 0.2, AY0, AX1, AY1, Z0, AT, "primary")
sbox(AX0 - 0.2, AY0 - 0.35, AX1 + 0.35, AY1 + 0.35, AT, lambda x, y: AT(x, y) + 0.4, "primary")
sbox(AX0 - 0.15, AY0 - 0.3, AX1 + 0.3, AY1 + 0.3, lambda x, y: AT(x, y) + 0.39, lambda x, y: AT(x, y) + 0.75, "armor")
sbox(AX0 + 2.6, AY0 - 0.12, AX0 + 3.8, AY0 + 0.05, Z0 + 0.3, Z0 + 2.5, "leather")     # door
window_y(AX0 + 0.6, AX0 + 2.0, Z0 + 1.3, Z0 + 2.4, AY0)
window_x(1.0, 3.0, Z0 + 1.3, Z0 + 2.6, AX1, out=1)
# --- terrace: timber deck (L round the annex's front and +X side), steel railing with timber hand rail
DZ = Z0 + 0.3
DX1, DY0 = AX1 + 3.5, AY0 - 2.6
sbox(AX0, DY0, DX1, AY0, Z0, DZ, "leather")
sbox(AX1 - 0.01, AY0 - 0.01, DX1, AY1, Z0, DZ, "leather")
GAP = (AX0 + 2.4, AX0 + 4.0)                    # opening in the front railing (in front of the door)
steel_rail_x(AX0 + 0.1, GAP[0], DY0 + 0.1, DZ)
steel_rail_x(GAP[1], DX1 - 0.1, DY0 + 0.1, DZ)
steel_rail_y(DY0 + 0.25, AY1 - 0.1, DX1 - 0.1, DZ)
steel_rail_x(AX1 + 0.1, DX1 - 0.25, AY1 - 0.1, DZ)
sbox(GAP[0] + 0.1, DY0 - 0.45, GAP[1] - 0.1, DY0, Z0, Z0 + 0.15, "leather")             # step
for i, c in enumerate((-BX, BX)):
    side = "left" if i == 0 else "right"
    P.anchor(f"rope_{side}", (c, YF, Z0 + CARR))
    P.anchor(f"platform_{side}", (c, -3.8, Z0 + CARR))
P.anchor("start", ((GAP[0] + GAP[1]) / 2, DY0 - 1.2, Z0))
