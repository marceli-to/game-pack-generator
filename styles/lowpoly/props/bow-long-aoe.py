# Longbow (lowpoly chibi, AoE longbowman), from ~/Desktop/aoe-prompts/lowpoly/01-weapons.png (items 10-11).
# BOW prop (root STYLE.md §9b): in handslot.l's frame as KayKit's Ranged_Bow clips hold it (slot +Z up = -Y here,
# string towards the archer = +X), 1.4 m tip to tip (a little taller than the unit). `grip` = the handle's middle (origin), `nock` = the string's
# middle (arrow spawn). Wood `secondary`, wraps + tip caps `leather`, string `special`.
def bow(H, d, w0, w1, t0, t1, n=14):
    """Bow in handslot.l's frame (STYLE.md §9b `bow`): limbs along Y (half-length H), the limbs curving towards +X
    (the archer) so the tips sit d behind the handle; width across Z, thickness in the XY plane. Handle at the
    origin with three leather wraps, octagonal dark caps on the tips, a cream string tip to tip at x = d."""
    def pt(t):
        a = abs(t)
        x = d * (max(0.0, a - 0.1) / 0.9) ** 1.6
        return Vector((x, -t * H, 0))
    ts = [-1 + 2 * k / (2 * n) for k in range(2 * n + 1)]
    rings = []
    for t in ts:
        c = pt(t)
        tan = (pt(min(1, t + 0.02)) - pt(max(-1, t - 0.02))).normalized()
        nrm = Vector((0, 0, 1)).cross(tan).normalized()
        f = abs(t)
        w, th = w0 + (w1 - w0) * f, t0 + (t1 - t0) * f
        rings.append([c + Vector((0, 0, w * a)) + nrm * (th * b) for a, b in
                      ((1, 0), (0.6, 0.55), (-0.6, 0.55), (-1, 0), (-0.6, -0.55), (0.6, -0.55))])
    P.loft(rings, "secondary")
    # leather wraps round the handle
    for y0 in (-0.075, -0.025, 0.025):
        P.loft([P.ring((-0.002, y0, 0), t0 * 0.62, w0 * 1.15, n=6, axis="y"),
                P.ring((-0.002, y0 + 0.045, 0), t0 * 0.62, w0 * 1.15, n=6, axis="y")], "leather")
    # tip caps + string
    for s in (1, -1):
        c = pt(s * 1.0)
        P.loft([P.ring(c + Vector((0, s * 0.02, 0)), 0.016, n=8, axis="y"),
                P.ring(c - Vector((0, s * 0.03, 0)), 0.016, n=8, axis="y")], "leather")
    a, b = pt(-0.97), pt(0.97)
    P.cylinder(a, b, 0.0035, n=4, role="special")
    return pt(0)
bow(0.70, 0.21, 0.034, 0.019, 0.036, 0.018)
P.anchor("grip", (0, 0, 0))
P.anchor("nock", (0.21 * (0.97 - 0.1) ** 1.6 / 0.9 ** 1.6, 0, 0))
