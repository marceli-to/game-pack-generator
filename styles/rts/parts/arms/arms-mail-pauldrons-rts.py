# Full mail sleeves with steel pauldrons (rts, soldier-m), measured on specs/long-swordsman/reference: mail to the
# wrist (into the glove), a rounded steel plate over each shoulder (x 0.14-0.36 along the arm) with a team-coloured
# edge band. The plate rides on the upper arm.
sh, el, wr = lm["shoulder.l"], lm["elbow.l"], lm["wrist.l"]
zc = sh.z
def r(x, a, b, n=8):
    return P.ring((x, 0, zc), a, b, n=n, axis="x")
sl = P.loft([r(0.07, 0.06, 0.064), r(0.13, 0.08, 0.085), r(sh.x + 0.03, 0.082, 0.086), r(el.x - 0.02, 0.072, 0.074),
             r(el.x + 0.04, 0.066, 0.068), r(wr.x - 0.07, 0.058, 0.06), r(wr.x - 0.01, 0.052, 0.054)], "armor",
            cap_roles=("armor", "dark"))
# pauldron: a shell round the top half of the arm, dome-shaped along x
def pt(x, phi, rad):   # phi 0 = top, +-110 = front/back down the sides
    t = math.radians(phi)
    return (x, rad * math.sin(t), zc + rad * math.cos(t))
PH = [-115, -60, 0, 60, 115]
XS = [(0.14, 0.1), (0.19, 0.122), (0.25, 0.128), (0.31, 0.122), (0.345, 0.112)]
plate = P.shell([[pt(x, ph, rad) for ph in PH] for x, rad in XS], -0.012, "metal", bone="upperarm.l")
trim = P.shell([[pt(x, ph, rad) for ph in PH] for x, rad in ((0.338, 0.117), (0.355, 0.116), (0.37, 0.104))], -0.014,
               "primary", bone="upperarm.l")
P.mirror_x(sl + plate + trim)
