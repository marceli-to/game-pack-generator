# Wide robe sleeves with shoulder feathers (lowpoly chibi), from specs/shaman/reference: the wizard's wide sleeves
# (8 sides along the T-pose arm, starting inside the robe at x 0.06) widening to a plain bell end, all `primary`,
# dark inside; five rust feathers (`leather`) round the top of each shoulder, each lying flat on the sleeve and
# splaying out from it along the arm, so with the arms hanging they spread out and down over the shoulder.
sh, el, wr = lm["shoulder.l"], lm["elbow.l"], lm["wrist.l"]
zc = sh.z
xs = [0.06, sh.x + 0.01, el.x - 0.03, el.x + 0.03, wr.x - 0.09, wr.x - 0.045, wr.x - 0.005]
rs = [0.075, 0.08, 0.08, 0.084, 0.098, 0.108, 0.112]
left = P.loft([P.ring((x, 0, zc), r, n=8, axis="x") for x, r in zip(xs, rs)], "primary",
              cap_roles=("primary", "dark"))
def feather(root, d, t, w, L):
    """flat leaf lying with its face along t x d: a ridge along d, broad in the middle, pointed at the tip"""
    d = d.normalized()
    t = (t - d * t.dot(d)).normalized()
    n = d.cross(t).normalized()
    def ring(c, s):
        return [c + t * w * s, c + n * w * 0.25 * s, c - t * w * s, c - n * w * 0.25 * s]
    return P.loft([ring(root, 0.4), ring(root + d * L * 0.45, 1.0), ring(root + d * L * 0.8, 0.6),
                   [root + d * L]], "leather")
# feathers: a fan on top of the shoulder, faces towards the front (-Y), each turned +-40 deg, so they read broad from the front and back
# with the arms hanging (the hanging arm turns about Y); directions from out along the arm (5 deg up in the T-pose)
# to 65 deg up, layered front to back, so with the arm down they spread from down to out over the shoulder
for i, (el, dy, L) in enumerate(((5, -0.042, 0.17), (25, -0.014, 0.19), (45, 0.014, 0.19), (65, 0.042, 0.16))):
    e = math.radians(el)
    d = Vector((math.cos(e), 0, math.sin(e)))
    root = Vector((sh.x - 0.005, dy - 0.015, zc + 0.088))
    tw = math.radians(40 if i % 2 else -40)          # faces turned +-40 deg, so they also read from the side
    t = Vector((0, 1, 0)).cross(d) * math.cos(tw) + Vector((0, 1, 0)) * math.sin(tw)
    f = feather(root, d, t, 0.056, L)
    P.set_bone(f, "upperarm.l")   # outside the shoulder's joint blend, so the fan turns with the arm
    left += f
P.mirror_x(left)
