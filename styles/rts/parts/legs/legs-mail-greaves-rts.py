# Mail chausses with knee plates and greaves (rts, soldier-m), measured on specs/long-swordsman/reference: mail thighs
# to the knee, a round steel knee plate, steel greaves from 0.40 down over the shoe top (0.10).
hip, kn = lm["hip.l"], lm["knee.l"]
X = lambda dx: hip.x + dx
thigh = P.loft([P.ring((X(dx), dy, z), rx, ry, n=8) for z, rx, ry, dx, dy in
                ((1.0, 0.06, 0.07, -0.02, 0.0), (hip.z, 0.078, 0.088, -0.01, 0.0), (0.75, 0.088, 0.092, 0.0, 0.0),
                 (0.44, 0.068, 0.072, 0.012, -0.004), (0.3, 0.056, 0.06, 0.014, 0.004))],
               "armor")
knee = P.loft([P.ring((X(0.013), kn.y - 0.052 - k, z), rx, rz, n=8, axis="y") for k, z, rx, rz in
               ((0.0, 0.44, 0.05, 0.055), (0.018, 0.44, 0.045, 0.05), (0.028, 0.44, 0.024, 0.028))], "metal")
greave = P.loft([P.ring((X(0.016), 0.008, z), rx, ry, n=8) for z, rx, ry in
                 ((0.095, 0.068, 0.072), (0.3, 0.07, 0.076), (0.39, 0.068, 0.072), (0.405, 0.06, 0.064))],
                "metal", cap_roles=("metal", "dark"))
P.mirror_x(thigh + knee + greave)
