# Spear (lowpoly chibi, AoE units), from ~/Desktop/aoe-prompts/lowpoly/01-weapons.png (items 1-2: side + front).
# MELEE prop (root STYLE.md §9b): upright in handslot.r's frame (tip +Z = glTF +Y = slot +Y, KayKit's 2H stab
# thrusts along it), the blade's flat facing -Y. 1.6 m: a chibi unit is 1.2 m tall (the sheet draws it ~1.3 x).
# Grip (origin) 0.5 m above the butt; wooden shaft (`secondary`), iron socket + leaf head (`metal`).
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
shaft(-0.5, 0.82, 0.017)
band(0.80, 0.86, 0.025, "metal")
leaf(0.86, 1.10, 0.05, 0.012, widest=0.3)
P.anchor("grip", (0, 0, 0))
P.anchor("tip", (0, 0, 1.10))
