# Riding horse (lowpoly chibi, AoE mounts), from ~/Desktop/aoe-prompts/lowpoly/03-horse.png (side, front, back, top),
# read at 2.7 mm/px: saddle seat ~0.84 m (a chibi rider's boots reach the stirrups at ~0.36 m), ears 1.34 m,
# 1.4 m nose to tail. MOUNT prop (root STYLE.md §9c): front -Y, faces tagged per bone with P.piece, joints named
# with P.anchor. Colours: coat `secondary`, mane/tail/hooves `hair`, muzzle `skin`, eyes `eyes`, saddle + bridle
# `leather`, saddle cloth `primary` (team cell 17), buckles `accent`, stirrups `metal`.
V = Vector


def sec_y(y, cz, hx, hz, k=0.4):
    """Section across the body (plane y), chamfered rectangle (8 points)."""
    return P.rrect((0, y, cz), hx, hz, min(hx, hz) * k, seg=1, axis="y")


def sec_z(z, cy, hx, hy, k=0.4, cx=0.0):
    return P.rrect((cx, cy, z), hx, hy, min(hx, hy) * k, seg=1)


def plate(c, n, w, h, t, role):
    """Small flat oval plate centred at c facing n (eyes)."""
    n = V(n).normalized()
    up = V((0, 0, 1))
    v = up.cross(n).normalized()
    ring = lambda o: [c + n * o + v * (w * math.cos(2 * math.pi * k / 6)) + up * (h * math.sin(2 * math.pi * k / 6))
                      for k in range(6)]
    P.loft([ring(-t), ring(t)], role)


def strap(pts, r, role, n=4):
    for a, b in zip(pts, pts[1:]):
        P.cylinder(V(a), V(b), r, n=n, role=role)


# ---- body (untagged faces = the body; blended body -> chest along its length) -------------------------------
P.loft([[V((0, -0.395, 0.58))],
        sec_y(-0.385, 0.58, 0.12, 0.15),
        sec_y(-0.35, 0.565, 0.185, 0.235),
        sec_y(-0.2, 0.545, 0.21, 0.265),
        sec_y(0.1, 0.535, 0.21, 0.26),
        sec_y(0.33, 0.54, 0.205, 0.245),
        sec_y(0.45, 0.56, 0.165, 0.19),
        sec_y(0.5, 0.58, 0.09, 0.1),
        [V((0, 0.515, 0.59))]], "secondary")
# saddle cloth: over the back, hanging down both sides
P.loft([sec_y(-0.08, 0.6, 0.245, 0.215, 0.25), sec_y(0.38, 0.6, 0.245, 0.215, 0.25)], "primary")
# saddle: seat with raised pommel and cantle, skirt flaps
P.loft([sec_y(-0.13, 0.84, 0.1, 0.05, 0.5), sec_y(-0.07, 0.825, 0.19, 0.055, 0.5), sec_y(0.15, 0.81, 0.21, 0.05, 0.5),
        sec_y(0.32, 0.83, 0.2, 0.05, 0.5), sec_y(0.38, 0.86, 0.12, 0.05, 0.5)], "leather")
for s in (1, -1):
    # girth strap + stirrup leather, stirrup
    P.box((0.24, 0.13, 0.43) if s > 0 else (-0.262, 0.13, 0.43),
          (0.262, 0.18, 0.80) if s > 0 else (-0.24, 0.18, 0.80), "leather")
    x = s * 0.27
    strap([(x, 0.10, 0.43), (x, 0.085, 0.31), (x, 0.235, 0.31), (x, 0.22, 0.43), (x, 0.10, 0.43)], 0.013, "metal")
    P.box((x - 0.035, 0.08, 0.295), (x + 0.035, 0.24, 0.315), "metal")

# ---- legs: upper on the body/chest, lower from knee/hock to the hoof ------------------------------------------
LEGS = {"fl": (0.115, -0.2, 0.5, 0.22), "fr": (-0.115, -0.2, 0.5, 0.22),
        "bl": (0.115, 0.32, 0.52, 0.24), "br": (-0.115, 0.32, 0.52, 0.24)}
for k, (x, y, top, mid) in LEGS.items():
    hind = k[0] == "b"
    P.anchor(f"j_{k}_top", (x, y, top))
    P.anchor(f"j_{k}_mid", (x, y, mid))
    P.anchor(f"j_{k}_hoof", (x, y, 0.03))
    P.piece(f"leg_{k}_upper")
    wt = 0.1 if hind else 0.085
    dt = 0.12 if hind else 0.085
    P.loft([sec_z(top + 0.06, y, wt * 0.9, dt * 0.9, cx=x), sec_z(top - 0.08, y, wt, dt, cx=x),
            sec_z(mid + 0.02, y, 0.08, 0.077, cx=x), [V((x, y, mid - 0.035))]], "secondary")
    P.piece(f"leg_{k}_lower")
    P.loft([[V((x, y, mid + 0.04))], sec_z(mid + 0.02, y, 0.078, 0.075, cx=x), sec_z(0.12, y, 0.074, 0.07, cx=x),
            sec_z(0.1, y, 0.074, 0.07, cx=x)], "secondary")
    P.loft([sec_z(0.115, y - 0.005, 0.085, 0.08, cx=x), sec_z(0.0, y - 0.01, 0.092, 0.09, cx=x)], "hair")

# ---- neck + mane + reins --------------------------------------------------------------------------------------
P.piece("neck")
P.loft([sec_z(0.58, -0.22, 0.15, 0.17), sec_z(0.74, -0.3, 0.15, 0.21), sec_z(0.92, -0.35, 0.14, 0.18),
        sec_z(1.08, -0.37, 0.125, 0.13)], "secondary")
mane = [((0, -0.33, 1.2), (0, -0.17, 1.0)), ((0, -0.23, 1.06), (0, -0.08, 0.88)),
        ((0, -0.13, 0.94), (0, 0.0, 0.79))]
for (a, b) in mane:
    a, b = V(a), V(b)
    d = (b - a).normalized()
    back = V((0, 1, 0.55)).normalized()
    ring = lambda c, w, o: [c + V((w, 0, 0)), c + back * o + V((w * 0.6, 0, 0)), c + back * o - V((w * 0.6, 0, 0)),
                            c - V((w, 0, 0))]
    P.loft([ring(a - d * 0.03, 0.1, 0.17), ring(a + (b - a) * 0.5, 0.11, 0.2), ring(b, 0.07, 0.07),
            [b + d * 0.04]], "hair")
for s in (1, -1):   # reins: bit -> loop down the neck -> pommel
    strap([(s * 0.165, -0.6, 0.78), (s * 0.19, -0.5, 0.62), (s * 0.17, -0.34, 0.56), (s * 0.14, -0.16, 0.68),
           (s * 0.1, -0.12, 0.82)], 0.012, "leather")

# ---- head: skull block, muzzle, eyes, ears, forelock, bridle --------------------------------------------------
P.piece("head")
P.loft([[V((0, -0.42, 0.8))], sec_z(0.83, -0.42, 0.15, 0.14), sec_z(0.95, -0.43, 0.2, 0.17),
        sec_z(1.1, -0.41, 0.2, 0.165), sec_z(1.19, -0.39, 0.16, 0.13), [V((0, -0.38, 1.22))]], "secondary")
P.loft([sec_y(-0.47, 0.8, 0.15, 0.1), sec_y(-0.6, 0.8, 0.165, 0.12), sec_y(-0.69, 0.795, 0.15, 0.105),
        sec_y(-0.725, 0.79, 0.105, 0.07)], "skin")
for s in (1, -1):
    plate(V((s * 0.168, -0.556, 1.01)), (s * 0.707, -0.707, 0), 0.02, 0.04, 0.012, "eyes")
    base = V((s * 0.115, -0.4, 1.16))
    tip = V((s * 0.16, -0.43, 1.36))
    P.loft([[base + V((s * 0.045, -0.03, 0)), base + V((-s * 0.04, -0.03, 0)), base + V((-s * 0.04, 0.035, 0)),
             base + V((s * 0.045, 0.035, 0))],
            [base.lerp(tip, 0.5) + V((s * 0.04, -0.03, 0)), base.lerp(tip, 0.5) + V((-s * 0.035, -0.03, 0)),
             base.lerp(tip, 0.5) + V((-s * 0.035, 0.02, 0)), base.lerp(tip, 0.5) + V((s * 0.04, 0.02, 0))],
            [tip]], "secondary")
    # cheek strap with a gold buckle, buckle at the noseband
    strap([(s * 0.172, -0.585, 0.85), (s * 0.205, -0.47, 0.98), (s * 0.185, -0.36, 1.15)], 0.014, "leather")
    P.box((s * 0.2 - 0.025, -0.47, 0.935), (s * 0.2 + 0.025, -0.42, 0.985), "accent")
    P.box((s * 0.172 - 0.025, -0.6, 0.76), (s * 0.172 + 0.025, -0.555, 0.81), "accent")
P.loft([sec_y(-0.565, 0.8, 0.178, 0.13), sec_y(-0.595, 0.8, 0.178, 0.13)], "leather")   # noseband
P.loft([sec_z(1.1, -0.37, 0.205, 0.17), sec_z(1.13, -0.37, 0.205, 0.17)], "leather")      # browband round the head
fl = V((0, -0.47, 1.12))   # forelock between the ears, falling over the brow
P.loft([[V((-0.07, -0.36, 1.24)), V((0.07, -0.36, 1.24)), V((0.07, -0.47, 1.22)), V((-0.07, -0.47, 1.22))],
        [V((-0.09, -0.52, 1.14)), V((0.09, -0.52, 1.14)), V((0.08, -0.6, 1.12)), V((-0.08, -0.6, 1.12))],
        [V((0, -0.58, 1.04))]], "hair")

# ---- tail -------------------------------------------------------------------------------------------------------
P.piece("tail")
P.loft([sec_z(0.76, 0.47, 0.06, 0.06), sec_z(0.66, 0.57, 0.1, 0.1), sec_z(0.46, 0.63, 0.115, 0.1),
        sec_z(0.28, 0.62, 0.08, 0.07), [V((0, 0.6, 0.2))]], "hair")

# ---- joints --------------------------------------------------------------------------------------------------
P.anchor("j_body", (0, 0.3, 0.58))
P.anchor("j_chest", (0, -0.18, 0.6))
P.anchor("j_neck", (0, -0.26, 0.7))
P.anchor("j_head", (0, -0.37, 1.04))
P.anchor("j_nose", (0, -0.7, 0.82))
P.anchor("j_tail", (0, 0.48, 0.74))
P.anchor("j_tail_end", (0, 0.61, 0.22))
P.anchor("saddle", (0, 0.12, 0.84))
