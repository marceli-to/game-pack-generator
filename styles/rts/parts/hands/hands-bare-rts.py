# Bare hands (rts, soldier-m), measured on specs/militia/reference: a broad mitten fist with a thumb, slightly large.
wr = lm["wrist.l"]
z = wr.z - 0.004
hand = [(-0.03, 0.04, 0.036, 0.022), (0.0, 0.048, 0.034, 0.022), (0.03, 0.056, 0.032, 0.02), (0.1, 0.056, 0.03, 0.019),
        (0.13, 0.05, 0.027, 0.017), (0.148, 0.036, 0.021, 0.013), (0.158, 0.018, 0.012, 0.007)]
faces = P.loft([P.rrect((wr.x + dx, 0, z), sy, sz, rr, seg=1, axis="x") for dx, sy, sz, rr in hand], "skin")
tx, tz = wr.x + 0.035, z - 0.01
faces += P.loft([P.rrect((tx, y, tz), sx, sz, rr, seg=1, axis="y") for y, sx, sz, rr in
                 ((-0.02, 0.02, 0.018, 0.012), (-0.065, 0.02, 0.018, 0.012), (-0.082, 0.015, 0.014, 0.009),
                  (-0.09, 0.008, 0.008, 0.005))], "skin")
P.mirror_x(faces)
