# Chairlift 4-seat chair (Line pistes sheet 02, hanging prop): 2.4 m wide, origin at the cable grip (anchor grip),
# the chair hanging 2.95 m below it. Light grey grip block (role metal) with two dark rollers (role secondary),
# a charcoal hanger arm (role dark) curving back to a yoke behind the seat, a hoop frame down to the seat,
# four deep-blue seat and back cushions (role primary), a fold-down safety bar with orange pads (role accent) and
# four foot rests. The rider faces -Y (glTF +Z); the cable runs along Y.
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
D = "dark"
P.anchor("grip", (0, 0, 0))
# grip on the cable
P.box((-0.13, -0.24, -0.16), (0.13, 0.24, 0.1), "metal", chamfer=0.04)
for s in (-1, 1):
    disc_x((s * 0.2, 0, -0.03), 0.11, 0.08, "secondary", n=6)
    P.box((s * 0.13 - 0.0 if s > 0 else -0.165, -0.04, -0.07), (0.165 if s > 0 else -0.13, 0.04, 0.01), "metal")
# hanger: S-curve in front view, back towards the yoke in the side view
YB = 0.28
bar([(0, 0, -0.12), (0.06, 0.02, -0.4), (0.16, 0.08, -0.72), (0.12, 0.18, -1.0), (0, YB, -1.17)], 0.06, 0.05, D,
    up=Vector((0, 1, 0)))
P.box((-0.24, YB - 0.09, -1.36), (0.24, YB + 0.09, -1.1), D, chamfer=0.04)
# hoop frame behind the seat
HX, HT, HB = 1.13, -1.25, -2.5
bar([(-HX, YB, HB), (-HX, YB, -1.62), (-HX + 0.07, YB, -1.43), (-HX + 0.22, YB, -1.3), (-HX + 0.42, YB, HT),
     (HX - 0.42, YB, HT), (HX - 0.22, YB, -1.3), (HX - 0.07, YB, -1.43), (HX, YB, -1.62), (HX, YB, HB)],
    0.05, 0.05, D, up=Vector((0, 1, 0)))
# seat frame: rails forward under the seat sides + a cross bar at the front
for s in (-1, 1):
    P.box((s * HX - 0.05, -0.5, HB - 0.08), (s * HX + 0.05, YB + 0.05, HB + 0.02), D)
P.box((-HX, -0.5, HB - 0.06), (HX, -0.42, HB + 0.0), D)
P.box((-HX + 0.05, -0.42, HB - 0.03), (HX - 0.05, YB, HB + 0.0), D)   # seat pan
# cushions: 4 seats + 4 backs, prisms along X with a chamfered section
SW = (2 * HX - 0.1) / 4
def cushion(x0, x1, sec, role="primary"):
    P.loft([[Vector((x0, y, z)) for y, z in sec], [Vector((x1, y, z)) for y, z in sec]], role)
for k in range(4):
    x0 = -HX + 0.05 + k * SW + 0.012
    x1 = x0 + SW - 0.024
    cushion(x0, x1, [(-0.48, HB), (0.2, HB), (0.2, HB + 0.13), (-0.42, HB + 0.15), (-0.5, HB + 0.09)])
    # back: leans back 12 deg from the seat's rear
    cushion(x0, x1, [(0.12, HB + 0.12), (0.26, HB + 0.1), (0.33, -1.78), (0.28, -1.72), (0.2, -1.74)])
# safety bar (down): arms from the hoop sides forward at armrest height, a front bar, orange pads
BZ, BY = -2.22, -0.62
bar([(-HX, YB - 0.05, BZ), (-HX, BY, BZ), (HX, BY, BZ), (HX, YB - 0.05, BZ)], 0.035, 0.035, D)
for x in (-0.57, 0.0, 0.57):
    P.box((x - 0.12, BY - 0.05, BZ - 0.04), (x + 0.12, BY + 0.05, BZ + 0.05), "accent")
# foot rests: drops from the front bar to a footplate
for x in (-0.84, -0.28, 0.28, 0.84):
    bar([(x, BY, BZ - 0.03), (x, BY - 0.06, -2.9)], 0.03, 0.03, D, up=Vector((1, 0, 0)))
    P.box((x - 0.15, BY - 0.16, -2.95), (x + 0.15, BY + 0.06, -2.9), D)
