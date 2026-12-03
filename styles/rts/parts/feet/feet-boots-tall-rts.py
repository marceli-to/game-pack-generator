# Tall leather boots (rts, soldier-m), measured on specs/man-at-arms/reference: straight wide shaft to 0.36 with a
# slightly flared top, a long rounded foot (toe 0.20 in front of the ankle) on a darker sole.
a, t = lm["ankle.l"], lm["toes.l"]
x = a.x + 0.02
shaft = P.loft([P.ring((x, a.y + 0.005, z), rx, ry, n=10) for z, rx, ry in
                ((0.06, 0.07, 0.075), (0.15, 0.068, 0.072), (0.3, 0.074, 0.076), (0.355, 0.08, 0.082),
                 (0.365, 0.076, 0.078))], "leather", cap_roles=("leather", "dark"))
heel, toe = a.y + 0.075, t.y - 0.025
foot = P.loft([P.rrect((x, heel, 0.07), 0.068, 0.05, 0.03, seg=1, axis="y"),
               P.rrect((x, a.y - 0.02, 0.075), 0.072, 0.06, 0.032, seg=1, axis="y"),
               P.rrect((x, toe + 0.09, 0.062), 0.074, 0.048, 0.03, seg=1, axis="y"),
               P.rrect((x, toe + 0.025, 0.048), 0.064, 0.034, 0.024, seg=1, axis="y"),
               P.rrect((x, toe, 0.04), 0.035, 0.022, 0.014, seg=1, axis="y")], "leather")
sole = P.loft([P.rrect((x, y, 0.012), w, 0.012, 0.006, seg=1, axis="y") for y, w in
               ((heel + 0.003, 0.07), (toe + 0.09, 0.076), (toe + 0.02, 0.066), (toe - 0.004, 0.04))], "dark")
P.mirror_x(shaft + foot + sole)
