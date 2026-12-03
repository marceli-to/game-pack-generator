# Chunky snowboard boots (tinfox, hero-m; Line rider), from specs/rider/reference (2.11 mm/px): 0.30 m wide,
# 0.45 m long (toe 0.29 m in front of the leg, heel 0.17 behind), centred at x 0.20 (under the wide trousers);
# a tall shaft hidden in the trouser leg, a boxy foot sloping down to a blunt toe, a thick sole 1 cm proud all round.
a = lm["ankle.l"]
x = 0.2
cy = a.y - 0.03
shaft = P.loft([P.rrect((x, cy, z), sx, sy, r, seg=1) for z, sx, sy, r in
                ((0.08, 0.13, 0.13, 0.05), (0.32, 0.12, 0.12, 0.045))], "leather")
heel, toe = cy + 0.2, cy - 0.265
# (y, half width, z centre, half height)
fs = [(heel, 0.128, 0.115, 0.075), (heel - 0.03, 0.142, 0.125, 0.085), (cy - 0.06, 0.15, 0.12, 0.08),
      (toe + 0.1, 0.148, 0.1, 0.06), (toe + 0.03, 0.135, 0.09, 0.048), (toe, 0.11, 0.085, 0.035)]
foot = P.loft([P.rrect((x, y, zc), sx, sz, 0.35 * min(sx, sz), seg=1, axis="y") for y, sx, zc, sz in fs], "leather")
ss = [(heel + 0.012, 0.13), (heel - 0.03, 0.152), (cy - 0.06, 0.16), (toe + 0.1, 0.158), (toe + 0.025, 0.142),
      (toe - 0.012, 0.11)]
sole = P.loft([P.rrect((x, y, 0.03), w, 0.03, 0.012, seg=1, axis="y") for y, w in ss], "dark")
P.mirror_x(shaft + foot + sole)
