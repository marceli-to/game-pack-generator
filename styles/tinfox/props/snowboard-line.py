# Snowboard (tinfox, world prop; Line rider), from specs/snowboard/reference (top / side / bottom / nose views):
# 1.55 x 0.29 m twin tip, nose +X, heel edge +Y, toe edge -Y, base at z 0. Deck 1.6 cm thick, a slight waist,
# rounded faceted tips rising 5 cm over their last 0.2 m (rocker). Top sheet teal with a bold diagonal orange stripe
# and a thinner off-white one beside it (thin decal plates), a charcoal bevel all round, charcoal base with a teal
# stripe along the length. Two charcoal bindings set across the board at x -/+0.26 (the game's stance), the front
# one turned 13 deg as drawn: a frame with a recessed footbed, a tall highback at the heel edge leaning back, two
# thick teal straps (ankle, toe). Anchors binding_back / binding_front at the centre of each footbed.
L, T = 1.55, 0.016
HL = L / 2
def half_w(x):
    a = abs(x)
    if a <= 0.6:
        return 0.133 + 0.012 * (a / 0.6) ** 2          # waist 0.266 -> 0.29 at the contact points
    u = (a - 0.6) / (HL - 0.6)
    return max(0.03, 0.145 * math.sqrt(max(0.0, 1 - u ** 2.2)))
def rise(x):
    d = HL - abs(x)
    return 0.0 if d >= 0.2 else 0.05 * ((0.2 - d) / 0.2) ** 2.2
E1 = 0.007   # charcoal bevel seen from above
SW = 0.018   # half width of the base stripe
def section(x):
    w, z0 = half_w(x), rise(x)
    sw = min(SW, w * 0.4)
    # deck top (teal), right bevel, base right, base stripe, base left, left bevel
    return [Vector((x, -w + E1, z0 + T)), Vector((x, w - E1, z0 + T)), Vector((x, w, z0 + T * 0.45)),
            Vector((x, w - E1, z0)), Vector((x, sw, z0)), Vector((x, -sw, z0)), Vector((x, -w + E1, z0)),
            Vector((x, -w, z0 + T * 0.45))]
ROLE = ["primary", "dark", "dark", "dark", "accent", "dark", "dark", "dark"]
xs = [-HL + 0.004, -0.765, -0.745, -0.715, -0.675, -0.625, -0.575, -0.5, -0.38, -0.2, 0.0,
      0.2, 0.38, 0.5, 0.575, 0.625, 0.675, 0.715, 0.745, 0.765, HL - 0.004]
rings = [section(x) for x in xs]
tail = [Vector((-HL, 0, rise(-HL) + T * 0.5))]
nose = [Vector((HL, 0, rise(HL) + T * 0.5))]
P.loft([tail] + rings + [nose], lambda b, i: "dark" if b in (0, len(rings)) else ROLE[i])
# top graphic: decal plates 1.5 mm proud on the flat middle; stripes slant toward the nose on the heel side
TOP = T
def stripe(x0, x1, role, y_in=0.012):
    k = 1.05                                   # x shift per metre of y (the sheet's slant)
    ylim = 0.133 - E1 - y_in
    pts = [(x0 - k * ylim, -ylim), (x1 - k * ylim, -ylim), (x1 + k * ylim, ylim), (x0 + k * ylim, ylim)]
    lo = [Vector((x, y, TOP - 0.0005)) for x, y in pts]
    hi = [Vector((x, y, TOP + 0.0015)) for x, y in pts]
    P.loft([lo, hi], role)
stripe(-0.145, -0.093, "special")
stripe(-0.088, 0.105, "secondary")
# bindings
def binding(cx, ang, name):
    R = Matrix.Translation((cx, 0, 0)) @ Matrix.Rotation(math.radians(ang), 4, "Z")
    faces = []
    # frame: outline 0.36 long across the board (heel +u = +Y), 0.17 wide; walls 4-5 cm, footbed recessed
    def outline(z, inset, u0=-0.17, u1=0.19, v=0.085):
        r = 0.07 - inset
        return P.rrect(((u0 + u1) / 2, 0, z), v - inset, (u1 - u0) / 2 - inset, r, seg=2)
    def wall(ring, h_heel, h_toe):
        out = []
        for p in ring:
            t = (p.y + 0.17) / 0.36
            out.append(Vector((p.x, p.y, TOP + h_toe + (h_heel - h_toe) * t)))
        return out
    o0 = outline(TOP - 0.002, 0.0)
    rings = [[Vector((p.y * 0 + p.x, p.y, p.z)) for p in o0], wall(outline(0, 0.0), 0.05, 0.034),
             wall(outline(0, 0.016), 0.05, 0.034), [Vector((p.x, p.y, TOP + 0.02)) for p in outline(0, 0.016)]]
    # rrect is in (x, y): x = v (along the board), y = u (across)
    faces += P.loft(rings, "dark")
    # highback: a curved plate at the heel end, leaning back 4 cm, rounded top
    cols = [-0.065, -0.045, -0.015, 0.015, 0.045, 0.065]
    def hb(v, z):
        lean = 0.045 * (z - TOP) / 0.2
        curve = 0.03 * (v / 0.065) ** 2
        return Vector((v, 0.15 - curve + lean, z))
    grid = []
    for z, wv in ((TOP + 0.02, 1.0), (TOP + 0.09, 1.0), (TOP + 0.16, 0.95), (TOP + 0.2, 0.75), (TOP + 0.218, 0.4)):
        grid.append([hb(v * wv, z) for v in cols])
    faces += P.shell(grid, -0.026, "dark")
    # straps: thick teal arches across the foot (ankle strap high, toe strap lower)
    for u, h, tilt in ((0.02, 0.14, 0.03), (-0.095, 0.09, 0.015)):
        prof = [(-0.095, 0.035), (-0.097, h - 0.035), (-0.06, h), (0.06, h), (0.097, h - 0.035), (0.095, 0.035)]
        path = [Vector((v, u - tilt * (z - 0.035) / h, TOP + z)) for v, z in prof]
        nrm = [Vector((-1, 0, 0)), Vector((-1, 0, 0.6)).normalized(), Vector((0, 0, 1)), Vector((0, 0, 1)),
               Vector((1, 0, 0.6)).normalized(), Vector((1, 0, 0))]
        faces += P.sweep(path, P.strap_profile(0.05, 0.022, 0.006, inset=0.004), "accent", nrm)
    P.transform(faces, R)
    P.anchor(name, R @ Vector((0, 0, TOP + 0.02)))
binding(-0.26, 0.0, "binding_back")
binding(0.26, -13.0, "binding_front")
