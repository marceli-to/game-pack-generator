# Short hair under a cap (rts, soldier-m), measured on specs/militia/reference: a thin shell round the sides and back
# of the head from the temples (sideburns to 1.60) to the nape (1.555), tucked under the cap's band.
# shared: the plain head's profile (head-plain-rts), for parts that sit on it
HP = [(1.44, 0.055, 0.05, 0.055, 0.02), (1.50, 0.06, 0.055, 0.06, 0.015), (1.525, 0.07, 0.075, 0.075, 0.01),
      (1.545, 0.082, 0.095, 0.09, 0.01), (1.58, 0.09, 0.1, 0.105, 0.012), (1.62, 0.094, 0.1, 0.112, 0.012),
      (1.665, 0.098, 0.1, 0.118, 0.012), (1.70, 0.098, 0.1, 0.12, 0.012), (1.74, 0.09, 0.092, 0.112, 0.014),
      (1.775, 0.07, 0.07, 0.09, 0.016), (1.797, 0.035, 0.035, 0.045, 0.018)]
def hprof(z):
    for a, b in zip(HP, HP[1:]):
        if a[0] <= z <= b[0]:
            t = (z - a[0]) / (b[0] - a[0])
            return [a[k] + (b[k] - a[k]) * t for k in range(1, 5)]
    return list(HP[0][1:]) if z < HP[0][0] else list(HP[-1][1:])
def hpt(ang, z, d=0.0, p=2.4):
    """point on the head surface at angle ang (deg; 0 = +x, 90 = back, 270 = front), height z, d metres out"""
    rx, rf, rb, cy = hprof(z)
    t = math.radians(ang); c, s = math.cos(t), math.sin(t)
    x = (rx + d) * math.copysign(abs(c) ** (2 / p), c)
    y = ((rb if s > 0 else rf) + d) * math.copysign(abs(s) ** (2 / p), s)
    return (x, cy + y, z)
cols = [a for a in range(-50, 231, 20)]
rows = []
for k, z in enumerate((1.555, 1.6, 1.65, 1.7)):
    row = []
    for a in cols:
        side = abs(math.sin(math.radians(a)))   # front temples (a near -50/230) end higher
        zz = max(z, 1.6) if math.sin(math.radians(a)) < -0.3 else z
        row.append(hpt(a, zz, 0.012))
    rows.append(row)
P.shell(rows, -0.014, "hair")
