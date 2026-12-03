# Mail short sleeves over padded gambeson forearms (rts, soldier-m), measured on specs/man-at-arms/reference: mail
# sleeve to just past the elbow with a slight flare, beige gambeson forearm into the glove cuff. 10-point rings.
sh, el, wr = lm["shoulder.l"], lm["elbow.l"], lm["wrist.l"]
zc = sh.z
def r(x, a, b, n=9):
    return P.ring((x, 0, zc), a, b, n=n, axis="x")
mail = P.loft([r(0.14, 0.085, 0.09), r(sh.x + 0.03, 0.09, 0.095), r(0.31, 0.085, 0.088), r(el.x - 0.02, 0.08, 0.082),
               r(el.x + 0.035, 0.086, 0.086)], "armor", cap_roles=("armor", "dark"))
fore = P.loft([r(el.x - 0.04, 0.06, 0.062), r(el.x + 0.04, 0.058, 0.06), r(wr.x - 0.14, 0.056, 0.057),
               r(wr.x - 0.05, 0.05, 0.05), r(wr.x - 0.01, 0.046, 0.046)], "secondary")
P.mirror_x(mail + fore)
