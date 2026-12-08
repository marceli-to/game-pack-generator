# T-bar hanger (Line pistes sheet 04, hanging prop): origin at the cable grip (anchor grip, the top of the clevis);
# cable along Y. A light grey clevis with its pin (role metal), a red spring box (role primary) tapering down, the
# silver spring showing in its front (-Y), a charcoal rod (role dark) hanging to 4.0 m and an upside-down T bar
# 1.0 m wide across X with yellow end caps (role accent). Nothing animated (the rod retracts in the real thing).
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
P.anchor("grip", (0, 0, 0))
for s in (-1, 1):                                   # clevis cheeks
    P.box((s * 0.035 - 0.012, -0.05, -0.26), (s * 0.035 + 0.012, 0.05, 0.0), "metal")
P.box((-0.05, -0.04, -0.3), (0.05, 0.04, -0.25), "metal")
# spring box: a trapezoid (wide top) along X/Z, 0.12 deep
box = [(-0.13, -0.3), (0.13, -0.3), (0.07, -0.66), (-0.07, -0.66)]
P.loft([[Vector((x, -0.06, z)) for x, z in box], [Vector((x, 0.06, z)) for x, z in box]], "primary")
P.loft([[Vector((0, -0.04, -0.36)) + p for p in P.ring((0, 0, 0), 0.055, n=6)],
        [Vector((0, -0.04, -0.56)) + p for p in P.ring((0, 0, 0), 0.055, n=6)]], "metal")   # spring, proud of the front
P.box((-0.045, -0.045, -0.74), (0.045, 0.045, -0.655), "primary")
# rod
P.loft([[Vector((0, 0, -0.73)) + p for p in P.ring((0, 0, 0), 0.016, n=4)],
        [Vector((0, 0, -3.94)) + p for p in P.ring((0, 0, 0), 0.016, n=4)]], "dark")
P.loft([[Vector((-0.13, -0.02, -3.955)), Vector((0, -0.02, -3.82)), Vector((0.13, -0.02, -3.955))],
        [Vector((-0.13, 0.02, -3.955)), Vector((0, 0.02, -3.82)), Vector((0.13, 0.02, -3.955))]], "dark")
# T bar: yellow ends, charcoal middle, along X
def sq(x, r=0.03):
    return [Vector((x, 0, -3.97)) + p for p in P.ring((0, 0, 0), r, n=4, axis="x", phase=45)]
P.loft([sq(-0.5, 0.034), sq(-0.42, 0.034), sq(-0.42), sq(0.42), sq(0.42, 0.034), sq(0.5, 0.034)],
       ["accent", "accent", "dark", "accent", "accent"])
