# Leather pouch hung from the belt on the wearer's left side-front (as on the shaman sheet): a chamfered box lying on
# the robe at ~55 deg from the front, a flap over its top with a small tan clasp (`accent`). Ends at z 0.385, at the
# side, where a skirt front lifted by the thigh in run passes in front of it.
a = math.radians(55)
n = Vector((math.sin(a), -math.cos(a), 0))
t = Vector((math.cos(a), math.sin(a), 0))
c = Vector((0, 0, 0)) + n * 0.215 + Vector((0, 0.004, 0.46))
def box(c, w, d, h0, h1, role, r):
    lo = Vector((-w / 2, -d / 2, h0))
    hi = Vector((w / 2, d / 2, h1))
    f = P.rbox(lo, hi, role, r=r, bevel=0, seg=1)
    M = Matrix(((t.x, n.x, 0, c.x), (t.y, n.y, 0, c.y), (0, 0, 1, c.z), (0, 0, 0, 1)))
    P.transform(f, M)
    return f
box(c, 0.105, 0.055, -0.075, 0.035, "leather", 0.014)
box(c + n * 0.006, 0.115, 0.058, 0.0, 0.048, "leather", 0.01)
box(c + n * 0.034, 0.024, 0.012, -0.012, 0.012, "accent", 0.003)
