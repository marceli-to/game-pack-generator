# Long hose (rts, soldier-m), measured on specs/militia/reference: snug from the hips down to the ankle, into the shoe.
hip, kn = lm["hip.l"], lm["knee.l"]
rows = [(1.0, 0.06, 0.07, -0.02, 0.0), (hip.z, 0.075, 0.085, -0.01, 0.0), (0.75, 0.085, 0.09, 0.0, 0.0),
        (0.56, 0.075, 0.08, 0.008, -0.005), (0.46, 0.068, 0.072, 0.012, -0.008), (0.4, 0.062, 0.068, 0.014, -0.004),
        (0.28, 0.058, 0.064, 0.016, 0.006), (0.16, 0.046, 0.05, 0.018, 0.02), (0.09, 0.044, 0.048, 0.018, 0.03)]
P.mirror_x(P.loft([P.ring((hip.x + dx, dy, z), rx, ry, n=10) for z, rx, ry, dx, dy in rows], "accent"))
