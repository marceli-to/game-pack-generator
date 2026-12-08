# Mountain restaurant (Line pistes sheet 05, building prop): ~22 x 14 m incl. the terrace, 10 m to the snow ridge
# (chimney 10.5). Two-storey chalet with its gable to the front (-Y, the terrace side): stone ground floor
# 18.2 x 8.5 m (role primary), dark timber upper floor (role dark) to 6.3 m at the sides and 8.6 m at the gable,
# light-wood roof boards with a deep overhang (role leather; front 2.1 m, back 1 m, sides 2 m) on purlins,
# thick lumpy snow (role secondary, nothing else on that cell), stone chimney (metal). Raised wooden terrace
# (deck at 1.2 m) along the front with railings, three picnic tables with closed red parasols (accent),
# three deckchairs, a ski rack with four skis (armor blue / accent red). Windows: light glass (special) with
# dark mullions, red shutters upstairs. Scale per axis from the sheet (x 34, y 30, z 27 mm/px): the brief's
# footprint and height, so it reads a little wider and lower than drawn.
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


def log_stack(x0, y0, face_dir, rows, L, r, ends="skin", bark="hair"):
    """Split firewood stacked against a wall: triangular prisms (ends = role `ends`, sides = `bark`), rows of
    counts from the bottom, logs of length L lying along the wall normal; x0 = left end of the bottom row,
    y0 = the wall face; face_dir = -1 when the stack is in front of a -Y wall. Along X."""
    for ri, cnt in enumerate(rows):
        for c in range(cnt):
            cx = x0 + r + 2 * r * c + ri * r
            cz = r * 0.9 + ri * r * 1.65
            tri = [(cx - r, cz - r * 0.85), (cx + r, cz - r * 0.85), (cx, cz + r * 0.95)]
            if ri % 2:
                tri = [(cx - r, cz + r * 0.85 - 0.01), (cx, cz - r * 0.95), (cx + r, cz + r * 0.85 - 0.01)][::-1]
            # offset each log a little so no vertices coincide
            ya, yb = y0 + face_dir * (0.004 * ((c + ri) % 3)), y0 + face_dir * (L + 0.01 * ((c * 7 + ri) % 3))
            P.loft([[Vector((x, ya, z)) for x, z in tri], [Vector((x, yb, z)) for x, z in tri]], bark,
                   cap_roles=(ends, ends))


def log_stack_y(x_wall, y0, out_dir, rows, L, r, ends="skin", bark="hair"):
    """As log_stack, but along Y against an X-facing wall (out_dir = -1 for the -X wall)."""
    for ri, cnt in enumerate(rows):
        for c in range(cnt):
            cy = y0 + r + 2 * r * c + ri * r
            cz = r * 0.9 + ri * r * 1.65
            tri = [(cy - r, cz - r * 0.85), (cy + r, cz - r * 0.85), (cy, cz + r * 0.95)]
            if ri % 2:
                tri = [(cy - r, cz + r * 0.85 - 0.01), (cy, cz - r * 0.95), (cy + r, cz + r * 0.85 - 0.01)][::-1]
            xa, xb = x_wall + out_dir * (0.004 * ((c + ri) % 3)), x_wall + out_dir * (L + 0.01 * ((c * 7 + ri) % 3))
            P.loft([[Vector((xa, y, z)) for y, z in tri], [Vector((xb, y, z)) for y, z in tri]], bark,
                   cap_roles=(ends, ends))
# --- end of hut helpers
GX, GY, GZ = 9.1, 4.23, 4.05          # stone ground floor half sizes, top
UY0 = -4.5                              # upper floor front (0.27 m proud of the stone)
RW, RZT, RZE, RTH = 11.1, 8.5, 5.85, 0.33
RY0, RY1 = -6.35, 5.25                  # roof front / back edge
k = (RZT - RZE) / RW
rbot = lambda x: (RZT - RTH * 1.05) - (RZT - RTH * 1.05 - (RZE - RTH)) / RW * abs(x)

# ground floor (stone) and timber band
wall_block(-GX, GX, -GY, GY, [0.0, GZ - 0.05, GZ + 0.02], "primary")
P.box((-GX - 0.12, UY0 - 0.1, GZ - 0.05), (GX + 0.12, GY + 0.12, GZ + 0.22), "dark")
# upper floor: pentagon prism (gable to the front), top 2 cm into the roof boards
UX = 9.0
uz = rbot(UX) + 0.03
pent = [(-UX, GZ + 0.2), (UX, GZ + 0.2), (UX, uz), (0.0, RZT - RTH * 1.05 + 0.03), (-UX, uz)]
P.loft([[Vector((x, y, z)) for x, z in pent] for y in (UY0, GY + 0.05)], "dark")
# roof boards, purlins, snow, chimney
gable_roof(RW, RZT, RZE, RTH, RY0, RY1, "leather")
for x in (-8.4, -4.2, 0.0, 4.2, 8.4):
    zb = rbot(x)
    P.box((x - 0.16, RY0 + 0.06, zb - 0.38), (x + 0.16, RY1 - 0.06, zb + 0.03), "leather")
snow_roof(RW, RZT, RZE, [RY0 - 0.2, RY0 + 0.25, -4.1, -1.8, 0.6, 3.0, RY1 - 0.25, RY1 + 0.2], 1.55, 0.95,
          [-1.0, -0.84, -0.62, -0.4, -0.18, 0.0, 0.18, 0.4, 0.62, 0.84, 1.0], lip=0.3, amp=0.5, shrink=0.9)
P.box((2.2, -2.3, 7.2), (3.4, -1.1, 10.35), "metal")
P.box((2.08, -2.42, 10.35), (3.52, -0.98, 10.6), "metal")

# stones: slightly proud blocks on the stone walls (same colour; they read by the light), placed off the windows
STONES = {"-y": [(-8.6, 0.4), (-6.1, 1.0), (-3.3, 0.5), (-1.2, 1.4), (4.6, 0.3), (6.6, 1.1), (8.5, 0.6), (-8.3, 2.6),
                 (0.6, 3.75), (4.5, 2.4), (8.7, 3.0), (4.4, 3.6)],
          "-x": [(-3.2, 0.6), (-1.2, 1.2), (1.6, 0.5), (3.4, 1.3), (-3.4, 2.6), (3.6, 3.1), (-2.2, 3.7)],
          "+x": [(3.2, 0.6), (1.2, 1.2), (-1.6, 0.5), (-3.4, 1.3), (3.4, 2.6), (-3.6, 3.1), (2.2, 3.7)],
          "+y": [(-6.5, 0.7), (-3.0, 1.4), (3.4, 0.6), (6.8, 1.5), (-7.6, 3.0), (5.0, 3.2)]}
PLANES = {"-y": -GY, "+y": GY, "-x": -GX, "+x": GX}
for face, lst in STONES.items():
    for i, (u, z) in enumerate(lst):
        w, h = 0.55 + 0.25 * ((i * 5) % 3), 0.32 + 0.1 * ((i * 7) % 2)
        fbox(face, PLANES[face], u - w / 2, u + w / 2, z, z + h, -0.03, 0.035, "primary")

# windows and door, front (-Y)
window("-y", UY0, -6.25, -4.75, 4.9, 6.05, 2, 2, shutters="accent")
window("-y", UY0, 4.75, 6.25, 4.9, 6.05, 2, 2, shutters="accent")
window("-y", UY0, -2.9, 3.1, 4.75, 6.35, 5, 2)
fbox("-y", UY0, -3.05, 3.25, 4.5, 4.66, -0.02, 0.16, "dark")      # sill
window("-y", -GY, -7.5, -0.3, 2.05, 3.5, 4, 1, frame="dark", lintel="primary")
window("-y", -GY, 5.95, 8.0, 2.05, 3.5, 2, 1, frame="dark", lintel="primary")
fbox("-y", -GY, 1.45, 3.45, 1.2, 3.45, -0.03, 0.06, "dark")       # door
for u0, u1 in ((1.65, 2.37), (2.53, 3.25)):
    fbox("-y", -GY, u0, u1, 2.15, 3.25, -0.03, 0.09, "special")
fbox("-y", -GY, 1.2, 3.7, 3.55, 3.75, -0.03, 0.14, "primary")     # lintel
# sides (both) and back
for face, xu, xg in (("-x", -UX, -GX), ("+x", UX, GX)):
    window(face, xu, -3.2, -2.05, 4.6, 5.6, 2, 2, shutters="accent")
    window(face, xu, 0.95, 2.1, 4.6, 5.6, 2, 2, shutters="accent")
    window(face, xg, -1.1, 2.5, 1.9, 3.35, 3, 1, frame="dark", lintel="primary")
window("+y", GY + 0.05, -1.6, 1.6, 4.8, 6.0, 3, 2)
window("+y", GY, -1.0, 1.0, 1.9, 3.35, 2, 1, frame="dark", lintel="primary")

# terrace: deck on posts, railings
DZ0, DZ = 0.82, 1.22
TY0, TX0, TX1 = -8.75, -10.6, 10.4
P.box((TX0, TY0, DZ0), (TX1, -GY + 0.05, DZ), "leather")
for x in (-10.3, -6.8, -3.4, 0.6, 4.4, 7.4, 10.1):
    P.box((x - 0.13, TY0 + 0.15, 0.0), (x + 0.13, TY0 + 0.41, DZ0 + 0.01), "leather")
RT, RM = 2.1, 1.68
for x in (-10.45, -7.7, -5.0, -2.3, 0.75):           # front railing, left of the door
    P.box((x - 0.07, TY0 + 0.05, DZ), (x + 0.07, TY0 + 0.19, RT + 0.08), "leather")
for z0, z1 in ((RT, RT + 0.1), (RM, RM + 0.08)):
    P.box((-10.5, TY0 + 0.07, z0), (0.8, TY0 + 0.17, z1), "leather")
for xs in (TX0 + 0.1, TX1 - 0.1):                     # end railings
    for y in (TY0 + 0.12 + 0.002, -6.5, -GY - 0.12):
        P.box((xs - 0.07, y - 0.07, DZ), (xs + 0.07, y + 0.07, RT + 0.06), "leather")
    for z0, z1 in ((RT - 0.02, RT + 0.07), (RM, RM + 0.08)):
        P.box((xs - 0.05, TY0 + 0.2, z0), (xs + 0.05, -GY - 0.05, z1), "leather")

# picnic tables with closed parasols
for cx in (-7.7, -4.8, -1.4):
    cy = -6.6
    P.box((cx - 0.9, cy - 0.42, DZ + 0.72), (cx + 0.9, cy + 0.42, DZ + 0.79), "leather")
    for s in (-1, 1):
        P.box((cx - 0.9, cy + s * 0.68 - 0.15, DZ + 0.42), (cx + 0.9, cy + s * 0.68 + 0.15, DZ + 0.48), "leather")
        P.box((cx + s * 0.62 - 0.04, cy - 0.78, DZ), (cx + s * 0.62 + 0.04, cy + 0.78, DZ + 0.725), "leather")
    P.box((cx - 0.03, cy - 0.03, DZ + 0.79), (cx + 0.03, cy + 0.03, DZ + 3.0), "leather")
    ring = lambda r, z: [Vector((cx, cy, z)) + p for p in P.ring((0, 0, 0), r, n=6)]
    P.loft([[Vector((cx, cy, DZ + 3.18))], ring(0.12, DZ + 3.0), ring(0.44, DZ + 2.0), ring(0.08, DZ + 1.32),
            [Vector((cx, cy, DZ + 1.26))]], "accent")

# deckchairs (facing the front)
for cx in (6.7, 7.85, 9.0):
    y0, y1, z0, z1 = -7.6, -6.75, DZ + 0.3, DZ + 0.95
    P.shell([[Vector((cx - 0.27, y0, z0)), Vector((cx + 0.27, y0, z0))],
             [Vector((cx - 0.27, y1, z1)), Vector((cx + 0.27, y1, z1))]], 0.04, "accent")
    for s in (-1, 1):
        x = cx + s * 0.31
        bar([(x, y0 - 0.12, DZ), (x, y1 + 0.08, z1 + 0.08)], 0.025, 0.03, "leather", up=Vector((1, 0, 0)))
        bar([(x + s * 0.002, y1 + 0.02, DZ), (x + s * 0.002, y0 + 0.3, z0 + 0.25)], 0.022, 0.028, "leather",
            up=Vector((1, 0, 0)))

# ski rack against the wall right of the door, four skis
RX0, RX1, RY = 3.85, 5.6, -GY - 0.35
for x in (RX0, RX1):
    P.box((x - 0.05, RY - 0.05, DZ), (x + 0.05, RY + 0.05, DZ + 1.15), "leather")
P.box((RX0 - 0.05, RY - 0.06, DZ + 1.05), (RX1 + 0.05, RY + 0.06, DZ + 1.15), "leather")
P.box((RX0 - 0.05, RY - 0.06, DZ + 0.15), (RX1 + 0.05, RY + 0.06, DZ + 0.23), "leather")
for i, (x, role) in enumerate(((4.15, "armor"), (4.52, "secondary_ski"), (4.89, "accent"), (5.26, "armor"))):
    role = "armor" if role == "secondary_ski" else role
    y = RY - 0.1 - 0.003 * i
    P.loft([P.rect((x, y, DZ + 0.05), 0.055, 0.02), P.rect((x, y, DZ + 1.62), 0.055, 0.02),
            P.rect((x, y + 0.04, DZ + 1.75), 0.035, 0.015)], role)
