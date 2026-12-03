# Low leather shoes (rts, soldier-m), measured on specs/militia/reference: a rounded shoe to just above the ankle
# (0.15), toe 0.19 in front of the ankle, a darker sole.
a, t = lm["ankle.l"], lm["toes.l"]
x = a.x + 0.02
top = P.loft([P.ring((x, a.y + 0.01, z), rx, ry, n=8) for z, rx, ry in ((0.05, 0.062, 0.068), (0.13, 0.056, 0.06),
                                                                           (0.155, 0.058, 0.062))],
             "leather", cap_roles=("leather", "dark"))
heel, toe = a.y + 0.07, t.y - 0.015
foot = P.loft([P.rrect((x, heel, 0.06), 0.06, 0.045, 0.026, seg=1, axis="y"),
               P.rrect((x, a.y - 0.02, 0.065), 0.066, 0.052, 0.028, seg=1, axis="y"),
               P.rrect((x, toe + 0.08, 0.052), 0.066, 0.04, 0.026, seg=1, axis="y"),
               P.rrect((x, toe + 0.022, 0.04), 0.056, 0.028, 0.02, seg=1, axis="y"),
               P.rrect((x, toe, 0.034), 0.03, 0.018, 0.012, seg=1, axis="y")], "leather")
sole = P.loft([P.rrect((x, y, 0.01), w, 0.01, 0.005, seg=1, axis="y") for y, w in
               ((heel + 0.003, 0.062), (toe + 0.08, 0.068), (toe + 0.02, 0.058), (toe - 0.002, 0.034))], "dark")
P.mirror_x(top + foot + sole)
