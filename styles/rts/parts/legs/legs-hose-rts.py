# Padded hose (rts, soldier-m), measured on specs/man-at-arms/reference: beige, fuller above the knee (±0.08 at 0.45),
# narrowing into the boot shafts (top 0.36). Starts inside the mail skirt.
hip, kn = lm["hip.l"], lm["knee.l"]
rows = [(1.0, 0.06, 0.07, -0.02, 0.0), (hip.z, 0.075, 0.085, -0.01, 0.0), (0.75, 0.09, 0.095, 0.0, 0.0),
        (0.56, 0.088, 0.09, 0.012, -0.005), (0.47, 0.086, 0.088, 0.016, -0.01), (0.42, 0.074, 0.08, 0.018, -0.006),
        (0.36, 0.064, 0.07, 0.02, 0.0), (0.3, 0.058, 0.062, 0.02, 0.005)]
legs = P.loft([P.ring((hip.x + dx, dy, z), rx, ry, n=10) for z, rx, ry, dx, dy in rows], "secondary")
P.mirror_x(legs)
