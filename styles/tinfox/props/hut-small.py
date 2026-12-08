# Small hut (Line pistes sheet 05, world prop): ~5 x 4 m under the roof, 4.5 m to the snow. One-room log hut,
# gable to the front (-Y): dark timber walls 3.7 x 2.9 m (role dark) with log lines, light-wood corner posts,
# roof boards and door (role leather), a stone plinth and door step (primary), a steep (34 deg) roof with thick
# lumpy snow (secondary, nothing else on that cell), a window with red shutters (accent, glass special), and
# split firewood stacked against the front and the left (-X) wall (ends skin, bark hair).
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
# --- Line pistes hut helpers (sheet 05; pasted in by run.py; metres, z up, front = -Y)
FACES = {"-y": ("y", -1), "+y": ("y", 1), "-x": ("x", -1), "+x": ("x", 1)}


def fbox(face, plane, u0, u1, z0, z1, d0, d1, role):
    """Box on a wall face: u along the face (x for y-faces, y for x-faces), z up, depth d0..d1 out of the wall
    (positive = proud of the plane, along the face normal)."""
    ax, s = FACES[face]
    a, b = plane + s * d0, plane + s * d1
    if ax == "y":
        lo, hi = (min(u0, u1), min(a, b), z0), (max(u0, u1), max(a, b), z1)
    else:
        lo, hi = (min(a, b), min(u0, u1), z0), (max(a, b), max(u0, u1), z1)
    return P.box(lo, hi, role)


def window(face, plane, u0, u1, z0, z1, nu=2, nz=2, frame=None, shutters=None, mull=0.05, lintel=None):
    """Glass plate (role special) with mullions (role dark); optional frame plate, shutters, lintel."""
    if frame:
        fbox(face, plane, u0 - 0.1, u1 + 0.1, z0 - 0.1, z1 + 0.1, -0.03, 0.05, frame)
    fbox(face, plane, u0, u1, z0, z1, -0.03, 0.08, "special")
    for i in range(1, nu):
        u = u0 + (u1 - u0) * i / nu
        fbox(face, plane, u - mull, u + mull, z0 - 0.004, z1 + 0.004, -0.04, 0.12, "dark")
    for k in range(1, nz):
        z = z0 + (z1 - z0) * k / nz
        fbox(face, plane, u0 - 0.004, u1 + 0.004, z - mull, z + mull, -0.045, 0.115, "dark")
    if shutters:
        w = (u1 - u0) / 2
        g = 0.08 if not frame else 0.16
        fbox(face, plane, u0 - g - w, u0 - g, z0, z1, -0.03, 0.1, shutters)
        fbox(face, plane, u1 + g, u1 + g + w, z0, z1, -0.03, 0.1, shutters)
    if lintel:
        fbox(face, plane, u0 - 0.25, u1 + 0.25, z1 + 0.12, z1 + 0.3, -0.03, 0.14, lintel)


def wall_block(x0, x1, y0, y1, zs, role):
    """Box walls as a loft through the heights zs (extra rings keep vertex AO near the edges it belongs to)."""
    return P.loft([P.rect(((x0 + x1) / 2, (y0 + y1) / 2, z), (x1 - x0) / 2, (y1 - y0) / 2) for z in zs], role)


def prism_y_star(poly, ys, role, apex):
    """XZ polygon (star-shaped from `apex` = (x, z)) lofted through ys; the ends close in a fan to the apex.
    poly may be a function y -> list of (x, z) for per-ring variation (lumps)."""
    rings = []
    for y in ys:
        pts = poly(y) if callable(poly) else poly
        rings.append([Vector((x, y, z)) for x, z in pts])
    a0 = [Vector((apex[0], ys[0] - 0.01 * (1 if ys[0] < ys[-1] else -1), apex[1]))]
    a1 = [Vector((apex[0], ys[-1] + 0.01 * (1 if ys[0] < ys[-1] else -1), apex[1]))]
    return P.loft([a0] + rings + [a1], role)


def jit(i, k, amp):
    return amp * (((i * 73 + k * 151 + 11) % 17) / 16.0 - 0.5)


def gable_roof(W, zr_top, ze_top, th, y0, y1, role):
    """Roof boards: a thick inverted V along Y; top line from (+/-W, ze_top) to (0, zr_top), thickness th."""
    k = (zr_top - ze_top) / W
    poly = [(-W, ze_top), (0.0, zr_top), (W, ze_top), (W, ze_top - th), (0.0, zr_top - th * 1.05), (-W, ze_top - th)]
    return prism_y_star(poly, [y0, y1], role, (0.0, zr_top - th * 0.5)), k


def snow_roof(W, zr_top, ze_top, ys, t_ridge, t_eave, xs_frac, lip=0.12, amp=0.25, shrink=0.88, role="secondary"):
    """Thick lumpy snow on a gable roof (ridge along Y). The section's top runs over the slope with
    thickness t_eave .. t_ridge plus lumps (jit); its bottom lies 3 cm into the roof boards. The first and
    last ring are pulled in (rounded ends), the ends close to an apex inside the snow."""
    k = (zr_top - ze_top) / W
    top_of_roof = lambda x: zr_top - k * abs(x)
    Wl = W + lip

    def sec(i, s):
        pts = [(-Wl * s, ze_top - 0.12 - k * lip)]
        for j, f in enumerate(xs_frac):
            x = f * Wl * s
            t = t_eave + (t_ridge - t_eave) * (1 - abs(f)) ** 0.8
            pts.append((x, top_of_roof(min(abs(x), W)) + t + (jit(i, j, amp) if 0 < abs(f) < 1 else 0)))
        pts.append((Wl * s, ze_top - 0.12 - k * lip))
        for x in (0.8 * W, 0.0, -0.8 * W):
            pts.append((x * s, top_of_roof(x) - 0.03))
        return pts
    n = len(ys)
    rings = []
    for i, y in enumerate(ys):
        s = shrink if i in (0, n - 1) else 1.0
        pts = sec(i, s)
        if s != 1.0:   # ends sit a little lower too
            pts = [(x, z - (0.08 if z > top_of_roof(x) + 0.01 else 0)) for x, z in pts]
        rings.append([Vector((x, y, z)) for x, z in pts])
    zc = zr_top + t_ridge * 0.35
    a0 = [Vector((0, ys[0] - 0.01 * (1 if ys[0] < ys[-1] else -1), zc))]
    a1 = [Vector((0, ys[-1] + 0.01 * (1 if ys[0] < ys[-1] else -1), zc))]
    return P.loft([a0] + rings + [a1], role)


def log_stack(u0, w0, axis, out_dir, rows, L, r, ends="skin", bark="hair"):
    """Split firewood against a wall, as on the sheet: each row is a band of triangles alternating point-up /
    point-down (step r, width 2r, row height 1.7 r), rows getting shorter towards the top; logs L long along the
    wall normal. axis "y": a -Y/+Y wall at y = w0, the stack running along X from u0; axis "x": an X wall at
    x = w0, running along Y. out_dir = the wall normal's sign. Triangles are shrunk 4 mm so none share vertices."""
    h = 1.7 * r
    for ri, cnt in enumerate(rows):
        z0 = ri * (h + 0.006)
        start = u0 + ri * r
        for c in range(cnt):
            cu = start + r + c * r
            up = (c % 2 == 0)
            e = 0.004
            if up:
                tri = [(cu - r + 2 * e, z0 + e), (cu + r - 2 * e, z0 + e), (cu, z0 + h - e)]
            else:
                tri = [(cu - r + 2 * e, z0 + h - e), (cu, z0 + e), (cu + r - 2 * e, z0 + h - e)]
            d0 = w0 + out_dir * (0.003 * ((c + ri) % 3))
            d1 = w0 + out_dir * (L + 0.012 * ((c * 7 + ri * 3) % 4))
            if axis == "y":
                rings = [[Vector((u, d, z)) for u, z in tri] for d in (d0, d1)]
            else:
                rings = [[Vector((d, u, z)) for u, z in tri] for d in (d0, d1)]
            P.loft(rings, bark, cap_roles=(ends, ends))
# --- end of hut helpers
WX, WY, PZ = 1.86, 1.47, 0.28
RW, RZT, RZE, RTH = 2.5, 3.75, 2.05, 0.22
RY0, RY1 = -2.0, 2.0
rbot = lambda x: (RZT - RTH * 1.05) - ((RZT - RTH * 1.05) - (RZE - RTH)) / RW * abs(x)
# plinth + walls (pentagon prism, gable front and back)
wall_block(-WX - 0.09, WX + 0.09, -WY - 0.09, WY + 0.09, [0.0, PZ - 0.04, PZ + 0.01], "primary")
uz = rbot(WX) + 0.03
pent = [(-WX, PZ), (WX, PZ), (WX, uz), (0.0, RZT - RTH * 1.05 + 0.03), (-WX, uz)]
P.loft([[Vector((x, y, z)) for x, z in pent] for y in (-WY, WY)], "dark")
# log lines (thin proud strips), corner posts
for z in (0.72, 1.17, 1.62, 2.07):
    for face, plane, half in (("-y", -WY, WX), ("+y", WY, WX), ("-x", -WX, WY), ("+x", WX, WY)):
        if z > uz - 0.1 and face in ("-x", "+x"):
            continue
        fbox(face, plane, -half + 0.08, half - 0.08, z, z + 0.05, -0.02, 0.025, "dark")
for sx in (-1, 1):
    for sy in (-1, 1):
        P.box((sx * WX - 0.08, sy * WY - 0.08, PZ), (sx * WX + 0.08, sy * WY + 0.08, uz - 0.01), "leather")
# roof boards, purlins, snow
gable_roof(RW, RZT, RZE, RTH, RY0, RY1, "leather")
for x in (-1.95, 0.0, 1.95):
    zb = rbot(x)
    P.box((x - 0.07, RY0 + 0.04, zb - 0.16), (x + 0.07, RY1 - 0.04, zb + 0.02), "leather")
snow_roof(RW, RZT, RZE, [RY0 - 0.12, RY0 + 0.12, -0.7, 0.6, RY1 - 0.12, RY1 + 0.12], 0.62, 0.42,
          [-1.0, -0.72, -0.45, -0.2, 0.0, 0.2, 0.45, 0.72, 1.0], lip=0.12, amp=0.22, shrink=0.92)
# window with shutters, sill
window("-y", -WY, -0.85, -0.17, 1.15, 1.95, 2, 2, shutters="accent")
fbox("-y", -WY, -0.95, -0.07, 1.06, 1.13, -0.02, 0.13, "leather")
# door with frame, handle, step
fbox("-y", -WY, 0.37, 1.5, PZ, 2.05, -0.03, 0.045, "leather")
fbox("-y", -WY, 0.47, 1.4, PZ, 1.94, -0.03, 0.075, "leather")
fbox("-y", -WY, 0.55, 0.72, 1.08, 1.13, -0.03, 0.12, "dark")
P.box((0.3, -WY - 0.38, 0.0), (1.57, -WY - 0.05, 0.2), "primary")
# firewood: front left, and along the left (-X) wall
log_stack(-1.47, -WY - 0.095, "y", -1, [9, 7, 5], 0.42, 0.13)
log_stack(-0.95, -WX - 0.095, "x", -1, [11, 9, 7], 0.42, 0.13)
