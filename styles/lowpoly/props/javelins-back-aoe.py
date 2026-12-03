# Bundle of three javelins for the back (lowpoly chibi, AoE skirmisher), from ~/Desktop/aoe-prompts/lowpoly/
# 01-weapons.png (item 7). BACK prop (root STYLE.md §9b): modelled in the body's frame round the backslot point
# (0, 0.092, 0.702 on the chibi rig), slung across the back with the heads up over the wearer's left shoulder (+X),
# then turned +90 deg about X into backslot's frame. The javelins at 0.8 x the hand javelin, a leather band round
# the middle.
def shaft(z0, z1, r, role="secondary", n=6):
    """Wooden shaft along Z with a slightly narrower, capped butt."""
    P.loft([[Vector((0, 0, z0 - 0.006))], P.ring((0, 0, z0), r * 0.8, n=n), P.ring((0, 0, z0 + 0.02), r, n=n),
            P.ring((0, 0, z1), r, n=n), [Vector((0, 0, z1 + 0.004))]], role)
def band(z0, z1, r, role, n=6):
    """A wrap or ferrule: a ring a little proud of the shaft, chamfered at both ends."""
    h = min(0.006, (z1 - z0) / 4)
    P.loft([P.ring((0, 0, z0), r * 0.85, n=n), P.ring((0, 0, z0 + h), r, n=n), P.ring((0, 0, z1 - h), r, n=n),
            P.ring((0, 0, z1), r * 0.85, n=n)], role)
def leaf(z0, z1, w, t, widest=0.3, barb=0.0):
    """Flat blade from z0 (socket) to the point z1: edges across X (w), flat facing -Y (thickness t, ridge along Y).
    `widest` = where along the blade it is widest (0..1); `barb` > 0 makes an arrowhead: the edge steps back in."""
    L = z1 - z0
    def sec(z, hw, ht):
        return [Vector((hw, 0, z)), Vector((hw * 0.5, -ht, z)), Vector((0, -ht * 1.15, z)), Vector((-hw * 0.5, -ht, z)),
                Vector((-hw, 0, z)), Vector((-hw * 0.5, ht, z)), Vector((0, ht * 1.15, z)), Vector((hw * 0.5, ht, z))]
    rings = [sec(z0, w * 0.32, t * 0.9)]
    if barb:
        rings += [sec(z0 + L * 0.04, w * 0.36, t), sec(z0 + L * widest - 0.004, w * 0.42, t),
                  sec(z0 + L * widest, w, t)]
    else:
        rings += [sec(z0 + L * widest, w, t)]
    rings += [sec(z0 + L * (widest + (1 - widest) * 0.55), w * 0.55, t * 0.75), [Vector((0, 0, z1))]]
    P.loft(rings, "metal")
BS = Vector((0.0, 0.092, 0.702))
d = Vector((0.55, 0.0, 1.0)).normalized()          # along the bundle, heads up and to the wearer's left
c = Vector((0.0, 0.222, 0.60))                      # bundle centre over the mantle
u = Vector((0, 1, 0)); side = d.cross(u).normalized()
def javelin(off, along):
    before = set(P.bm.faces)
    shaft(-0.3, 0.26, 0.011)
    band(0.245, 0.28, 0.016, "metal")
    leaf(0.28, 0.42, 0.034, 0.008, widest=0.45, barb=1)
    new = [f for f in P.bm.faces if f not in before]
    rot = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
    P.transform(new, Matrix.Translation(c + off + d * along - BS) @ rot)
javelin(side * 0.024 + u * 0.01, 0.0)
javelin(-side * 0.024 + u * 0.01, -0.03)
javelin(u * 0.03, 0.03)
before = set(P.bm.faces)
P.loft([P.ring((0, 0, -0.035), 0.048, 0.04, n=8), P.ring((0, 0, 0.035), 0.048, 0.04, n=8)], "leather")
new = [f for f in P.bm.faces if f not in before]
P.transform(new, Matrix.Translation(c + u * 0.018 - BS) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4())
P.transform(list(P.bm.faces), Matrix.Rotation(math.pi / 2, 4, "X"))
P.anchor("grip", (0, 0, 0))
