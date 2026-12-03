# Round shield (rts, soldier-m), from specs/weapons/reference/sheet.png (item 10), 0.65 m: strapped over the back of
# the left fist: in the T-pose the face looks up (+Z), so with the arm down it faces outward. Team face (role
# primary), a thick steel rim, a steel boss; wooden back (role special) with a leather strap round the forearm.
hs = lm["handslot.l"]
c = Vector((hs.x - 0.03, 0.0, 0.0))
z0 = hs.z + 0.045
def ring(dz, r, n=14):
    return P.ring((c.x, c.y, z0 + dz), r, n=n)
P.loft([ring(0.0, 0.3), ring(0.0, 0.325), ring(0.022, 0.325), ring(0.03, 0.302), ring(0.034, 0.25), ring(0.04, 0.06),
        [Vector((c.x, c.y, z0 + 0.042))]], ["special", "metal", "metal", "metal", "primary", "primary"],
       cap_roles=("special", None))
P.loft([ring(0.036, 0.066, 10), ring(0.06, 0.06, 10), ring(0.08, 0.04, 10), ring(0.088, 0.016, 10),
        [Vector((c.x, c.y, z0 + 0.09))]], "metal")
P.rbox((hs.x - 0.09, -0.03, hs.z + 0.03), (hs.x - 0.05, 0.03, z0 + 0.004), "leather", r=0.006, bevel=0, seg=1)
P.rbox((hs.x + 0.02, -0.025, hs.z + 0.02), (hs.x + 0.05, 0.025, z0 + 0.004), "leather", r=0.006, bevel=0, seg=1)
# KayKit's clips turn the left hand so the back of the fist faces the body: the shield goes on the palm side
# (mirrored below the hand in the T-pose), so its face looks outward with the arm down.
faces = list(P.bm.faces)
P.transform(faces, Matrix.Translation((0, 0, hs.z)) @ Matrix.Diagonal((1, 1, -1, 1)) @ Matrix.Translation((0, 0, -hs.z)))
bmesh.ops.reverse_faces(P.bm, faces=faces)
