# Line spectator kid (cheer), sheet 13: static posed figure (figure prop), origin on the snow between the feet,
# facing -Y (glTF +Z). Jacket + beanie on role primary = the reserved white tint cell 48.
# --- Line spectators (sheet 13; pasted in by run.py). Static posed people, world props: metres, z up from the snow,
# front = -Y (glTF +Z), the figure's right hand at -X. Jacket + beanie = role primary (the reserved white tint cell).
# Roles: primary jacket/hat, skin, hair (also the beard), eyes (eyes, mouth, sunglasses, phone), secondary trousers,
# leather boots, dark gloves + soles, metal cowbell, accent strap / flag, special flag stick.

HEAD_ANG = [240, 300, 350, 35, 80, 100, 145, 190]   # 8 points, a wide flat front facet (240..300)


def _frames(pts, up0):
    """Parallel-transport frames (t, u, v) along a polyline; u starts as up0 made perpendicular."""
    out, u = [], None
    for i, p in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, len(pts) - 1)]
        if 0 < i < len(pts) - 1:
            t = ((p - a).normalized() + (b - p).normalized()).normalized()
        else:
            t = (b - a).normalized()
        if u is None:
            u = Vector(up0)
            if abs(u.dot(t)) > 0.95:
                u = Vector((0, -1, 0)) if abs(t.y) < 0.9 else Vector((0, 0, 1))
        u = (u - t * u.dot(t)).normalized()
        out.append((t, u, t.cross(u)))
    return out


def tube(pts, radii, role, n=6, up0=(0, -1, 0), phase=None):
    """Closed tube through pts; radii per point (r or (ru, rv)); ring point 0 faces +u (default: the front)."""
    pts = [Vector(p) for p in pts]
    ph = (180.0 / n) if phase is None else phase
    rings = []
    for p, (t, u, v), r in zip(pts, _frames(pts, up0), radii):
        ru, rv = (r, r) if not isinstance(r, (tuple, list)) else r
        ring = []
        for i in range(n):
            a = math.radians(ph + i * 360.0 / n)
            ring.append(p + u * (ru * math.cos(a)) + v * (rv * math.sin(a)))
        rings.append(ring)
    return P.loft(rings, role)


def head_ring(c, hx, hy, z, yo=0.0):
    return [Vector((c.x + hx * math.cos(math.radians(a)), c.y + yo + hy * math.sin(math.radians(a)), z))
            for a in HEAD_ANG]


def plate(c, w, h, d, role, tilt=0.0):
    """Small flat feature on the face: 4-point section (w x h half sizes) extruded d along +Y (into the head)."""
    c = Vector(c)
    ca, sa = math.cos(tilt), math.sin(tilt)
    q = [(-w, -h), (w, -h), (w, h), (-w, h)]
    ring = [Vector((c.x + x * ca - z * sa, c.y, c.z + x * sa + z * ca)) for x, z in q]
    return P.loft([ring, [p + Vector((0, d, 0)) for p in ring]], role)


def boot(x, B, lift=0.0, back=0.0):
    """Boot: three vertical 8-point sections heel -> toe; the lowest band all round is the sole (role dark)."""
    w, h, yf, yb = B["w"], B["h"], B["front"], B["back"]
    secs = [(yb + back, h, w * 0.95), (yf + back, h * 0.5, w)]
    rings = []
    for y, hh, ww in secs:
        s = 0.028
        q = [(-ww, 0), (ww, 0), (ww, s), (ww, hh * 0.6), (ww * 0.75, hh), (-ww * 0.75, hh), (-ww, hh * 0.6), (-ww, s)]
        rings.append([Vector((x + qx, y, lift + qz)) for qx, qz in q])
    roles = lambda b, i: "eyes" if i in (0, 1, 7) else "leather"
    f = P.loft(rings, roles, cap_roles=("leather", "leather"))
    return f


def head_and_hat(D, face):
    """Head (8-point rings, flat front), beanie with a 4-sided bobble, hair/beard by face position, features."""
    c = Vector((0, D.get("head_y", 0.0), D["chin"]))
    k = D["hk"]
    rows = [(0.0, 0.075, 0.08, -0.005), (0.035, 0.108, 0.112, 0.0),
            (0.05, 0.12, 0.122, 0.0), (0.14, 0.12, 0.122, 0.0), (0.22, 0.10, 0.105, 0.01)]
    rings = [head_ring(c, hx * k, hy * k, c.z + dz * k, yo * k) for dz, hx, hy, yo in rows]
    hair = D.get("hair_style", "short")

    def role(b, i):
        a = HEAD_ANG[i]; a2 = HEAD_ANG[(i + 1) % 8]
        front = a == 240           # the front facet
        side = a in (190, 300)     # the facets either side of the front
        b += 1   # (band numbers from before the neck ring was dropped)
        if D.get("beard") and b <= 2 and (front or side or a in (145, 350)):
            return "hair"
        if b >= 3 and hair == "short" and not front and not (side and b == 3):
            return "hair"
        if b == 4 and hair == "bob":
            return "hair"
        return "skin"
    P.loft(rings, role, cap_roles=("skin", "hair"))
    fy = c.y - 0.122 * k * math.sin(math.radians(60)) - 0.003   # the front facet's plane (rows 3-4)
    ex = 0.045 * k
    ez = c.z + 0.10 * k
    if face.get("glasses"):
        plate((0, fy - 0.006, ez), 0.085 * k, 0.022 * k, 0.03, "eyes")
    elif face.get("eyes") == "closed":
        for sx in (-1, 1):
            plate((sx * ex, fy, ez), 0.018 * k, 0.005 * k, 0.012, "eyes")
    else:
        for sx in (-1, 1):
            plate((sx * ex, fy, ez), 0.011 * k, 0.017 * k, 0.012, "eyes")
    if D.get("brows"):
        for sx in (-1, 1):
            plate((sx * ex, fy - 0.001, ez + 0.032 * k), 0.022 * k, 0.006 * k, 0.012, "hair",
                  tilt=sx * (0.3 if face.get("angry") else 0.12))
    mz = c.z + 0.058 * k
    my = fy
    if face.get("mouth") == "open":
        plate((0, my, mz - 0.006 * k), 0.032 * k, 0.022 * k, 0.02, "eyes")
    else:
        plate((0, my, mz), 0.026 * k, 0.005 * k, 0.015, "eyes")
    # beanie: cuff tilted back, crown, bobble
    hz = c.z + D.get("hat_z", 0.15) * k
    tilt = 0.03 * k
    def hat_ring(hx, hy, dz):
        return [Vector((p.x, p.y, p.z + dz + tilt * (p.y - c.y) / (0.13 * k))) for p in head_ring(c, hx, hy, hz)]
    hr = [hat_ring(0.133 * k, 0.137 * k, 0.0), hat_ring(0.137 * k, 0.141 * k, 0.06 * k),
          hat_ring(0.118 * k, 0.122 * k, 0.06 * k + 0.002), hat_ring(0.105 * k, 0.11 * k, 0.11 * k),
          hat_ring(0.055 * k, 0.06 * k, 0.15 * k)]
    P.loft(hr, "primary")
    bz = hz + 0.15 * k + tilt * 0.1
    bc = Vector((0, c.y + 0.01 * k, bz + 0.03 * k)); br = 0.036 * k
    sq = lambda dz, r: [bc + Vector((r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), dz)) for a in (45, 135, 225, 315)]
    P.loft([sq(-br * 0.8, br * 0.6), sq(0, br), sq(br * 0.75, br * 0.6)], "primary")
    if hair == "bob":   # shoulder-length bob round the back of the head, open at the face
        cols = [-50, 10, 90, 170, 230]   # angles (0 = +X, 270 = front)
        grid = []
        low = D.get("bob_low", -0.03)   # the bob's lower edge, from the chin
        for dz, rx, ry, out in ((0.16, 0.126, 0.13, 0.0), ((0.16 + low) / 2, 0.128, 0.134, 0.006), (low, 0.122, 0.128, 0.012)):
            row = []
            for a in cols:
                t = math.radians(a)
                row.append(Vector((c.x + (rx + out) * k * math.cos(t), c.y + 0.012 * k + (ry + out) * k * math.sin(t),
                                   c.z + dz * k)))
            grid.append(row)
        P.shell(grid, 0.025 * k, "hair")


def torso(D):
    k = D["tk"]
    rows = D["torso"]
    rings = [P.rrect((0, yo, z), hx, hy, min(hx, hy) * 0.45, seg=1) for z, hx, hy, yo in rows]
    P.loft(rings, "primary")


def leg(D, sx, knee=None, ankle=None, lift=0.0, back=0.0):
    hip = Vector((sx * D["hip_x"], 0, D["hip"] + lift))
    kn = Vector(knee) if knee else Vector((sx * D["hip_x"], -0.005, D["knee"] + lift))
    an = Vector(ankle) if ankle else Vector((sx * D["foot_x"], 0.0, D["ankle"] + lift))
    if knee:
        tube([hip, kn, an], D["leg_r"], "secondary", n=6)
    else:
        tube([hip, an], [D["leg_r"][0], D["leg_r"][2]], "secondary", n=6)
    boot(sx * D["foot_x"], D["boot"], lift=an.z - D["ankle"], back=an.y)


def arm(D, sx, elbow, wrist, hand_dir=None, glove=True, hand_len=None):
    sh = Vector((sx * D["sh_x"], D.get("sh_y", 0.0), D["sh_z"]))
    el, wr = Vector(elbow), Vector(wrist)
    tube([sh, el, wr], D["arm_r"], "primary", n=6)
    if glove:
        d = Vector(hand_dir).normalized() if hand_dir else (wr - el).normalized()
        L = hand_len or D["hand_len"]
        g = D["glove_r"]
        a = wr - d * 0.03
        tube([a, wr + d * L], [g * 1.0, g * 0.95], "dark", n=4, phase=45)
        return wr + d * L
    return wr


PEOPLE = {
    # adult man, ~1.78 m to the bobble (sheet 13 at 4.75 mm/px)
    "a": dict(head_y=-0.012, chin=1.38, hk=1.1, tk=1.0, beard=True, brows=True, hair_style="short",
              torso=[(0.84, 0.195, 0.18, 0.0), (1.06, 0.19, 0.175, 0.0), (1.2, 0.21, 0.18, -0.005),
                     (1.3, 0.195, 0.155, 0.0), (1.335, 0.11, 0.1, 0.0), (1.372, 0.1, 0.095, 0.005)],
              hip=0.90, hip_x=0.10, knee=0.50, ankle=0.14, foot_x=0.105, leg_r=[(0.10, 0.10), (0.08, 0.085), (0.078, 0.078)],
              boot=dict(w=0.068, h=0.18, front=-0.19, back=0.085),
              sh_x=0.19, sh_z=1.25, arm_r=[0.082, 0.074, 0.06], glove_r=0.048, hand_len=0.10),
    # adult woman, ~1.72 m
    "b": dict(head_y=-0.012, chin=1.335, hk=1.05, tk=0.95, hair_style="bob",
              torso=[(0.82, 0.185, 0.17, 0.0), (1.02, 0.17, 0.16, 0.0), (1.16, 0.185, 0.165, -0.005),
                     (1.255, 0.18, 0.145, 0.0), (1.29, 0.1, 0.092, 0.0), (1.327, 0.095, 0.088, 0.005)],
              hip=0.88, hip_x=0.09, knee=0.49, ankle=0.14, foot_x=0.095, leg_r=[(0.09, 0.092), (0.07, 0.075), (0.068, 0.068)],
              boot=dict(w=0.064, h=0.17, front=-0.17, back=0.08),
              sh_x=0.175, sh_z=1.205, arm_r=[0.076, 0.068, 0.056], glove_r=0.045, hand_len=0.095),
    # young man, ~1.77 m
    "c": dict(head_y=-0.012, chin=1.375, hk=1.08, tk=1.0, hair_style="short",
              torso=[(0.84, 0.19, 0.175, 0.0), (1.06, 0.185, 0.17, 0.0), (1.2, 0.2, 0.175, -0.005),
                     (1.295, 0.19, 0.15, 0.0), (1.33, 0.105, 0.097, 0.0), (1.367, 0.098, 0.092, 0.005)],
              hip=0.90, hip_x=0.095, knee=0.50, ankle=0.14, foot_x=0.10, leg_r=[(0.095, 0.098), (0.078, 0.082), (0.075, 0.075)],
              boot=dict(w=0.068, h=0.17, front=-0.19, back=0.085),
              sh_x=0.185, sh_z=1.245, arm_r=[0.08, 0.072, 0.058], glove_r=0.048, hand_len=0.10),
    # child about 8, 1.25 m to the bobble
    "kid": dict(chin=0.87, hk=1.04, head_y=-0.01, bob_low=0.05, tk=0.75, hair_style="bob",
              torso=[(0.54, 0.155, 0.15, 0.0), (0.66, 0.15, 0.145, 0.0), (0.75, 0.16, 0.145, -0.005),
                     (0.82, 0.15, 0.13, 0.0), (0.84, 0.085, 0.08, 0.0), (0.862, 0.08, 0.077, 0.005)],
              hip=0.57, hip_x=0.075, knee=0.33, ankle=0.10, foot_x=0.08, leg_r=[(0.082, 0.082), (0.068, 0.07), (0.066, 0.066)],
              boot=dict(w=0.058, h=0.13, front=-0.14, back=0.065),
              sh_x=0.15, sh_z=0.775, arm_r=[0.066, 0.06, 0.05], glove_r=0.045, hand_len=0.08),
}


def build(who, pose):
    D = PEOPLE[who]
    lift = 0.0
    face = {}
    if pose == "cheer":
        face["mouth"] = "open"
    torso_lift = 0.0
    if who == "kid" and pose == "cheer":   # jumping: the whole body 0.12 m up, knees bent, feet kicked back a little
        lift = 0.12
        D = dict(D, chin=D["chin"] + lift, torso=[(z + lift, a, b, c) for z, a, b, c in D["torso"]],
                 hip=D["hip"] + lift, sh_z=D["sh_z"] + lift)
        face["eyes"] = "closed"
    if who == "b" and pose == "cheer":
        face["eyes"] = "closed"
    if who == "a" and pose == "cheer":
        face["angry"] = True
    if who == "c":
        face["glasses"] = True
    head_and_hat(D, face)
    torso(D)
    for sx in (-1, 1):
        if who == "kid" and pose == "cheer":
            leg(D, sx, knee=(sx * D["hip_x"], -0.10, 0.40), ankle=(sx * D["foot_x"], 0.10, lift + D["ankle"] + 0.03))
        else:
            leg(D, sx)
    z = D["sh_z"]
    if who == "a" and pose == "idle":      # arms crossed: right forearm in front, left behind it
        arm(D, -1, (-0.215, -0.06, z - 0.24), (0.10, -0.2, z - 0.15), hand_dir=(1, 0.3, 0.15))
        arm(D, 1, (0.215, -0.05, z - 0.26), (-0.09, -0.16, z - 0.20), hand_dir=(-1, 0.25, 0.25))
    elif who == "a":                       # both arms straight up, fists
        for sx in (-1, 1):
            arm(D, sx, (sx * 0.25, 0.01, z + 0.25), (sx * 0.27, 0.0, z + 0.47), hand_dir=(sx * 0.05, 0, 1))
    elif who == "b" and pose == "idle":    # hands in the jacket pockets
        for sx in (-1, 1):
            arm(D, sx, (sx * 0.215, 0.02, z - 0.25), (sx * 0.15, -0.10, z - 0.40), glove=False)
    elif who == "b":                       # right hand rings the cowbell up high, left fist pumped at the chest
        tip = arm(D, -1, (-0.25, 0.0, z + 0.22), (-0.25, 0.0, z + 0.45), hand_dir=(0, 0, 1))
        arm(D, 1, (0.23, 0.0, z - 0.25), (0.19, -0.13, z - 0.06), hand_dir=(-0.1, -0.2, 1))
        cowbell(Vector((-0.27, -0.005, z + 0.48)), D["hk"])
    elif who == "c" and pose == "idle":    # filming: phone held up in both hands in front of the chest
        for sx in (-1, 1):
            arm(D, sx, (sx * 0.215, 0.0, z - 0.24), (sx * 0.085, -0.25, z - 0.17), hand_dir=(-sx * 0.4, -0.2, 0.7),
                hand_len=0.09)
        P.loft([P.rect((0, -0.31, z - 0.10), 0.085, 0.045, axis="y"),
                [p + Vector((0, 0.014, 0)) for p in P.rect((0, -0.31, z - 0.10), 0.085, 0.045, axis="y")]], "eyes")
    elif who == "c":                       # clapping above the head
        for sx in (-1, 1):
            arm(D, sx, (sx * 0.28, 0.0, z + 0.22), (sx * 0.05, -0.02, z + 0.50), hand_dir=(-sx * 0.15, 0, 1),
                hand_len=0.11)
    elif pose == "idle":                   # kid: arms down, mittens
        for sx in (-1, 1):
            arm(D, sx, (sx * 0.18, 0.01, z - 0.18), (sx * 0.20, -0.01, z - 0.33), hand_dir=(sx * 0.1, 0, -1))
    else:                                  # kid jumping, arms up in a V, flag in the right hand
        for sx in (-1, 1):
            t = arm(D, sx, (sx * 0.26, 0.0, z + 0.14), (sx * 0.32, -0.02, z + 0.29), hand_dir=(sx * 0.3, 0, 1))
            if sx == -1:
                flag(Vector((-0.33, -0.03, z + 0.29)))


def cowbell(top, k):
    """Big Swiss cowbell hanging under the fist on a dark leather strap (accent), brass bell (metal)."""
    # strap: a flat loop from above the fist down to the bell's crown
    tube([top + Vector((0, 0, 0.09)), top + Vector((0, 0, -0.20))],
         [(0.012, 0.03), (0.012, 0.028)], "accent", n=4, up0=(0, -1, 0), phase=45)
    c = top + Vector((-0.01, 0, -0.20))
    secs = [(0.0, 0.035, 0.03), (-0.05, 0.065, 0.05), (-0.19, 0.095, 0.075), (-0.2, 0.08, 0.06)]
    rings = [P.ring(c + Vector((0, 0, dz)), rx, ry, n=6) for dz, rx, ry in secs]
    P.loft(rings, "metal")


def flag(grip):
    """Small hand flag: a stick (special) through the mitten, plain red cloth (accent) at the top, flying in over the head (+X)."""
    top = grip + Vector((-0.04, 0, 0.36))
    tube([grip + Vector((0.012, 0, -0.08)), top], [0.011, 0.01], "special", n=4)
    a = top + Vector((0, 0, -0.005))
    q = [a, a + Vector((0.22, 0.01, 0.01)), a + Vector((0.22, 0.01, -0.14)), a + Vector((0, 0, -0.15))]
    P.loft([q, [p + Vector((0, 0.012, 0)) for p in q]], "accent")
# --- end of spectators helpers
build('kid', 'cheer')
