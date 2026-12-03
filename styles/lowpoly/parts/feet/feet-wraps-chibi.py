# Cloth-wrapped feet (lowpoly chibi), from specs/shaman/reference: the low boots' chunky rounded foot and a short
# shaft to z 0.13 (the trousers end inside it), all cream cloth (`secondary`); raised wrap bands lie round it at a
# slant (one round the shaft, one across the instep), so the facets read as layered bandages.
a, t = lm["ankle.l"], lm["toes.l"]
x = a.x + 0.01
cy = a.y + 0.012
shaft = P.loft([P.rrect((x, cy, z), sx, sy, r, seg=1) for z, sx, sy, r in
                ((0.06, 0.092, 0.106, 0.04), (0.13, 0.086, 0.1, 0.04))], "secondary")
foot = P.loft([P.rrect((x, a.y + 0.142, 0.05), 0.094, 0.05, 0.03, seg=1, axis="y"),
               P.rrect((x, a.y + 0.13, 0.055), 0.098, 0.055, 0.035, seg=1, axis="y"),
               P.rrect((x, a.y - 0.07, 0.055), 0.098, 0.055, 0.035, seg=1, axis="y"),
               P.rrect((x, t.y + 0.05, 0.05), 0.095, 0.05, 0.035, seg=1, axis="y"),
               P.rrect((x, t.y + 0.025, 0.04), 0.08, 0.04, 0.03, seg=1, axis="y")], "secondary")
def band(c, sx, sy, r, tilt, axis="z", w=0.014, o=0.007):
    rings = [P.rrect(c, sx + o * k, sy + o * k, r, seg=1, axis=axis) for k in (0, 1)]
    rot = Matrix.Rotation(math.radians(tilt), 4, "X" if axis == "z" else "Z")
    c = Vector(c)
    out = []
    for dz, k in ((-w / 2, 0), (0.0, 1), (w / 2, 0)):
        sh = Vector((0, 0, dz)) if axis == "z" else Vector((0, dz, 0))
        out.append([c + rot @ (p - c) + sh for p in rings[k]])
    return P.loft(out, "secondary")
bands = []
bands += band((x, cy, 0.112), 0.086, 0.1, 0.04, 12)
bands += band((x, a.y - 0.03, 0.055), 0.098, 0.055, 0.035, 14, axis="y")
P.mirror_x(shaft + foot + bands)
