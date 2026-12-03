# Small flat backpack (tinfox, hero-m; Line rider), from specs/rider/reference: sage body 0.40 m wide, 0.40 m tall
# (z 0.99-1.39), 13 cm deep, rounded top, sitting on the jacket's back; a flap over the top third, 1 cm proud.
# The shoulder straps belong to the jacket (torso part).
# (z, half width, y front, y back, chamfer)
secs = [(0.99, 0.17, 0.17, 0.29, 0.04), (1.03, 0.19, 0.165, 0.315, 0.05), (1.3, 0.2, 0.165, 0.315, 0.05),
        (1.365, 0.185, 0.17, 0.3, 0.045), (1.395, 0.14, 0.18, 0.26, 0.03)]
P.loft([P.rrect((0, (f + b) / 2, z), sx, (b - f) / 2, r, seg=1) for z, sx, f, b, r in secs], "special")
# flap: over the top back, its lower edge at 1.2
P.rbox((-0.18, 0.29, 1.2), (0.18, 0.328, 1.36), "special", r=0.012, bevel=0.008, seg=1, axis="y")
P.rbox((-0.15, 0.2, 1.36), (0.15, 0.31, 1.402), "special", r=0.02, bevel=0, seg=1, axis="y")
