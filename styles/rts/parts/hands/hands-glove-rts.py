# Big leather gloves (rts, soldier-m), measured on specs/man-at-arms/reference: a wide flared cuff over the forearm,
# a broad mitten fist with a closed rounded tip and a thumb forward. Oversized on purpose (readable at 50 px).
wr = lm["wrist.l"]
z = wr.z - 0.004
hand = [(-0.01, 0.06, 0.042, 0.025), (0.02, 0.07, 0.046, 0.028), (0.11, 0.072, 0.046, 0.028),
        (0.15, 0.064, 0.04, 0.025), (0.172, 0.046, 0.03, 0.018), (0.184, 0.024, 0.017, 0.01)]
faces = P.loft([P.rrect((wr.x + dx, 0, z), sy, sz, rr, seg=1, axis="x") for dx, sy, sz, rr in hand], "leather")
tx, tz = wr.x + 0.04, z - 0.012
thumb = [(-0.03, 0.026, 0.024, 0.016), (-0.075, 0.026, 0.024, 0.016), (-0.095, 0.02, 0.019, 0.012),
         (-0.105, 0.01, 0.01, 0.006)]
faces += P.loft([P.rrect((tx, y, tz), sx, sz, rr, seg=1, axis="y") for y, sx, sz, rr in thumb], "leather")
faces += P.loft([P.ring((wr.x + dx, 0, z), a, b, n=8, axis="x") for dx, a, b in
                 ((-0.085, 0.075, 0.075), (-0.075, 0.078, 0.078), (-0.02, 0.06, 0.056), (0.005, 0.054, 0.046))],
                "leather", cap_roles=("dark", "leather"))
P.mirror_x(faces)
