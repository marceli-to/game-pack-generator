# Padded gambeson sleeves (rts, soldier-m), measured on specs/militia/reference: full sleeves to the wrist with a team
# cuff, a team armband round the wearer's left upper arm. 10-point rings.
sh, el, wr = lm["shoulder.l"], lm["elbow.l"], lm["wrist.l"]
zc = sh.z
def r(x, a, b, n=10):
    return P.ring((x, 0, zc), a, b, n=n, axis="x")
sl = P.loft([r(0.07, 0.06, 0.064), r(0.13, 0.08, 0.085), r(sh.x + 0.03, 0.08, 0.084), r(el.x - 0.02, 0.07, 0.072), r(el.x + 0.04, 0.064, 0.066),
             r(wr.x - 0.07, 0.056, 0.058), r(wr.x - 0.045, 0.056, 0.058)], "secondary", cap_roles=("secondary", "dark"))
cuff = P.loft([r(wr.x - 0.05, 0.058, 0.06), r(wr.x - 0.045, 0.062, 0.064), r(wr.x - 0.005, 0.06, 0.062), r(wr.x, 0.054, 0.056)],
              "primary", cap_roles=("primary", "dark"))
P.mirror_x(sl + cuff)
xb = (sh.x + el.x) / 2 + 0.02
P.loft([r(xb - 0.045, 0.074, 0.077), r(xb - 0.04, 0.081, 0.084), r(xb + 0.04, 0.078, 0.081), r(xb + 0.045, 0.071, 0.074)], "primary")
