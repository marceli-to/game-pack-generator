# Mail coif + nasal helmet (rts, soldier-m), measured on specs/man-at-arms/reference: conical steel helmet to 1.86 m
# with a team band (z 1.69-1.735, half width 0.118) and a nasal bar down to the nose tip; the mail coif frames the
# face (opening ±0.085) and flares onto the shoulders as a short mantle over the tabard's top (bottom edge 1.44).
P.covers = ["ears"]
N = 12
def ell(z, rx, rf, rb, cy=0.012, p=2.4, a0=0.0, a1=360.0, n=N, closed=True):
    pts = []
    m = n if closed else n + 1
    for i in range(m):
        t = math.radians(a0 + (a1 - a0) * i / n)
        c, s = math.cos(t), math.sin(t)
        x = rx * math.copysign(abs(c) ** (2 / p), c)
        y = (rb if s > 0 else rf) * math.copysign(abs(s) ** (2 / p), s)
        pts.append((x, cy + y, z))
    return pts
# --- coif, lower part: a closed cone round the neck and over the shoulders (front sits under the chin)
low = [(1.435, 0.165, 0.13, 0.13, 0.0), (1.47, 0.14, 0.115, 0.12, 0.004), (1.51, 0.098, 0.085, 0.1, 0.01),
       (1.545, 0.1, 0.078, 0.115, 0.014)]
P.loft([ell(*r) for r in low], "armor", cap_start=True, cap_end=True, cap_roles=("armor", "dark"))
# --- coif, upper part: an open hood round the sides and back, leaving the face free (front ±60°)
rows = [(1.53, 0.098, 0.1, 0.108), (1.59, 0.1, 0.108, 0.118), (1.65, 0.106, 0.11, 0.126),
        (1.71, 0.106, 0.108, 0.126)]
grid = [ell(z, rx, rf, rb, a0=-72, a1=252, n=10, closed=False) for z, rx, rf, rb in rows]
P.shell(grid, -0.012, "armor")
# --- helmet: band + cone
band = [ell(z, rx, rf, rb, p=2.2) for z, rx, rf, rb in
        ((1.685, 0.113, 0.118, 0.13), (1.69, 0.12, 0.125, 0.137), (1.735, 0.12, 0.125, 0.137), (1.74, 0.113, 0.118, 0.13))]
P.loft(band, "primary", cap_roles=("dark", "metal"))
cone = [(1.735, 0.112, 0.117, 0.129), (1.77, 0.104, 0.108, 0.12), (1.81, 0.08, 0.082, 0.092),
        (1.845, 0.04, 0.04, 0.046)]
P.loft([ell(*r, p=2.2) for r in cone] + [[(0, 0.012, 1.866)]], "metal")
# nasal: a flat bar from the band down to the nose tip, standing just off the face
P.loft([P.rrect((0, -0.112, z), 0.012, 0.007, 0.004, seg=1) for z in (1.74, 1.70)] +
       [P.rrect((0, -0.122, 1.66), 0.011, 0.006, 0.004, seg=1), P.rrect((0, -0.128, 1.615), 0.01, 0.006, 0.004, seg=1)],
       "metal")
