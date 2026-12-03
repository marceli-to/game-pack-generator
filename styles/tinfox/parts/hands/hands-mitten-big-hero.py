# Big ski mittens (tinfox, hero-m; Line rider), from specs/rider/reference: the guard's mitten (two-step corners,
# closed rounded tip) 1.3 x longer and 1.5 x thicker, its cuff tucked into the sleeve, the thumb on the palm side
# towards the body and a little forward, pointing down along the hand (front view: thumb on the inside).
wr = lm["wrist.l"]
z = wr.z - 0.004
L, T = 1.3, 1.5
hand = [(-0.06, 0.062, 0.05, 0.035), (0.02, 0.07, 0.056, 0.04), (0.11, 0.07, 0.056, 0.04),
        (0.14, 0.062, 0.05, 0.036), (0.16, 0.047, 0.038, 0.028), (0.17, 0.026, 0.021, 0.015)]
faces = P.loft([P.rrect((wr.x + dx * L, 0, z), sy * T, sz * T, r * T, seg=2, axis="x") for dx, sy, sz, r in hand],
               "leather")
# thumb: a short loft from the palm side (-z, a little -y) curving towards the tip
base = Vector((wr.x + 0.06, -0.02, z - 0.06))
pts = [(base, 0.034), (base + Vector((0.04, -0.012, -0.03)), 0.034), (base + Vector((0.085, -0.018, -0.045)), 0.03),
       (base + Vector((0.115, -0.018, -0.048)), 0.022), (base + Vector((0.13, -0.016, -0.046)), 0.012)]
faces += P.loft([P.rrect(c, 0.028 * r / 0.034, r, r * 0.6, seg=2, axis="x") for c, r in pts], "leather")
P.mirror_x(faces)
