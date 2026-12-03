"""Rig and animate a mount prop (STYLE.md §9c): armature from the joint anchors, weights from the face pieces,
procedural clips (idle, walk, run, attack, die) from core.json `mount`.

args: { out: <character.blend> }   (opened: the assembled mount prop)
"""
import json
import math

import bpy
from mathutils import Quaternion, Vector

from lib import scene as SC
from lib import style as S


def smooth(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def build_armature(M, anchors):
    data = bpy.data.armatures.new(S.load()["skeleton"]["armature_object"])
    arm = bpy.data.objects.new(data.name, data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    pos = lambda v: Vector(v) if isinstance(v, list) else anchors[v].copy()
    for b in M["bones"]:
        eb = data.edit_bones.new(b["name"])
        eb.head = pos(b["head"])
        eb.tail = eb.head + Vector(b["tail"]) if isinstance(b["tail"], list) else anchors[b["tail"]].copy()
        y = (eb.tail - eb.head).normalized()
        z = Vector((1, 0, 0)).cross(y)          # roll: local X along the body's +X (STYLE.md §9c)
        eb.align_roll(z.normalized() if z.length > 1e-6 else Vector((0, 0, 1)))
        eb.use_deform = b.get("deform", True)
        if b["parent"]:
            eb.parent = data.edit_bones[b["parent"]]
    bpy.ops.object.mode_set(mode="OBJECT")
    for pb in arm.pose.bones:
        pb.rotation_mode = "QUATERNION"
    return arm


def skin(obj, arm, M, anchors):
    mesh = obj.data
    pieces = list(json.loads(obj["pieces"]))
    attr = mesh.attributes["piece"]
    vpiece = {}
    for poly in mesh.polygons:
        for v in poly.vertices:
            vpiece[v] = attr.data[poly.index].value
    bones = {b["name"]: b for b in M["bones"]}
    groups = {b["name"]: obj.vertex_groups.new(name=b["name"]) for b in M["bones"] if b.get("deform", True)}
    rear, front = M["body_split"]
    ya, yb = anchors[bones[rear]["head"]].y, anchors[bones[front]["head"]].y
    blend = M["joint_blend_m"]
    for v in mesh.vertices:
        idx = vpiece.get(v.index, 0)
        if idx == 0:   # the body: rump -> chest along its length
            t = smooth((v.co.y - yb) / (ya - yb))
            groups[rear].add([v.index], t, "REPLACE")
            groups[front].add([v.index], 1 - t, "REPLACE")
            continue
        name = pieces[idx - 1]
        b = arm.data.bones[name]
        par = b.parent
        h = arm.matrix_world @ b.head_local
        d = (arm.matrix_world @ b.tail_local - h).normalized()
        w = smooth(((v.co - h).dot(d) + blend) / (2 * blend)) if par is not None and par.use_deform else 1.0
        groups[name].add([v.index], w, "REPLACE")
        if w < 1.0:
            groups[par.name].add([v.index], 1 - w, "REPLACE")
    lay = mesh.attributes.get("piece")
    mesh.attributes.remove(lay)
    del obj["pieces"]
    obj.parent = arm
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm


def q(axis, deg):
    return Quaternion(Vector(axis), math.radians(deg))


def legs_pose(c, t, T):
    """Gait: per leg, stance from forward (-swing) to back (+swing), swing back to the front with the knee bent."""
    out = {}
    A, K, duty = c["swing_deg"], c["knee_deg"], c["duty"]
    for leg, ph in c["phase"].items():
        f = (t / T + ph) % 1.0
        if f < duty:
            up, lo = -A + 2 * A * (f / duty), 0.0
        else:
            u = (f - duty) / (1 - duty)
            up, lo = A - 2 * A * smooth(u), K * math.sin(math.pi * u)
        out[f"leg_{leg}_upper"] = q((1, 0, 0), up)
        out[f"leg_{leg}_lower"] = q((1, 0, 0), lo)
    return out


def pose_at(name, c, t, T):
    """Rotations (bone -> quaternion in the bone's local frame; +X turns a bone towards its local Z) at time t."""
    w = 2 * math.pi * t / T
    P = {}
    if name == "idle":
        P["body"] = q((1, 0, 0), c["pitch_deg"] * math.sin(w))
        P["neck"] = q((1, 0, 0), c["neck_deg"] * math.sin(w + 1.0))
        P["head"] = q((1, 0, 0), -0.6 * c["neck_deg"] * math.sin(w + 1.0))
        P["tail"] = q((0, 0, 1), c["tail_deg"] * math.sin(w * 0.5 * 2))
    elif name in ("walk", "run"):
        P.update(legs_pose(c, t, T))
        k = 2 if name == "walk" else 1
        P["body"] = q((1, 0, 0), c["pitch_deg"] * math.sin(k * w))
        P["neck"] = q((1, 0, 0), c["neck_deg"] * math.sin(k * w + 0.8))
        P["tail"] = q((0, 0, 1), c["tail_deg"] * math.sin(w)) @ q((1, 0, 0), 10 if name == "run" else 0)
    elif name == "attack":
        r = smooth(t / (c["rear_at"] * T)) if t < c["hold_until"] * T else 1 - smooth(
            (t - c["hold_until"] * T) / ((1 - c["hold_until"]) * T))
        R = c["rear_deg"] * r
        P["body"] = q((1, 0, 0), -R)
        for leg in ("bl", "br"):
            P[f"leg_{leg}_upper"] = q((1, 0, 0), R)
        for i, leg in enumerate(("fl", "fr")):
            paddle = c["paddle_deg"] * r * (0.6 + 0.4 * math.sin(4 * w + i * math.pi))
            P[f"leg_{leg}_upper"] = q((1, 0, 0), -paddle)
            P[f"leg_{leg}_lower"] = q((1, 0, 0), c["knee_deg"] * r)
        P["neck"] = q((1, 0, 0), c["neck_deg"] * r)
        P["tail"] = q((1, 0, 0), 15 * r)
    elif name == "die":
        b = smooth(t / (c["buckle_until"] * T))
        roll = smooth((t - c["buckle_until"] * T) / (0.7 * T - c["buckle_until"] * T))
        F = c["fold_deg"]
        for leg in ("fl", "fr"):
            P[f"leg_{leg}_upper"] = q((1, 0, 0), 0.5 * F * b)
            P[f"leg_{leg}_lower"] = q((1, 0, 0), 1.5 * F * b)
        for leg in ("bl", "br"):
            P[f"leg_{leg}_upper"] = q((1, 0, 0), -0.5 * F * b)
            P[f"leg_{leg}_lower"] = q((1, 0, 0), 1.2 * F * b)
        P["neck"] = q((1, 0, 0), 25 * roll)
        P["root"] = q((0, -1, 0), c["roll_deg"] * roll)   # root's local -Y = world +Y: falls onto its left (+X) side
        P["_lift"] = c["lift_m"] * roll
    return P


def lowest(obj):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = obj.evaluated_get(dg)
    m = ev.to_mesh()
    z = min((ev.matrix_world @ v.co).z for v in m.vertices)
    ev.to_mesh_clear()
    return z


def key_clip(arm, obj, name, c, fps):
    T = c["seconds"]
    n = max(2, round(T * fps))
    act = bpy.data.actions.new(name)
    SC.assign_action(arm, act)
    root = arm.pose.bones["root"]
    up_local = root.bone.matrix_local.to_3x3().inverted() @ Vector((0, 0, 1))
    cyclic = name in ("idle", "walk", "run")
    lifts = []
    hoof_y = {leg: [] for leg in ("fl", "fr", "bl", "br")}
    for f in range(n + 1):
        t = (f % n if cyclic else f) / fps
        P = pose_at(name, c, t, T)
        for pb in arm.pose.bones:
            pb.rotation_quaternion = P.get(pb.name, Quaternion())
            pb.location = Vector()
        bpy.context.view_layer.update()
        dz = P.get("_lift", 0.0)
        root.location = up_local * dz
        bpy.context.view_layer.update()
        z = lowest(obj)
        if c.get("ground") == "plant" or z < 0:
            dz -= z
        root.location = up_local * dz
        bpy.context.view_layer.update()
        lifts.append(dz)
        for leg in hoof_y:
            pb = arm.pose.bones[f"leg_{leg}_lower"]
            hoof_y[leg].append((arm.matrix_world @ pb.tail).copy())
        for pb in arm.pose.bones:
            pb.keyframe_insert("rotation_quaternion", frame=f)
            pb.keyframe_insert("location", frame=f)
    rep = {"frames": n + 1, "seconds": T, "root_dz_m": [round(min(lifts), 4), round(max(lifts), 4)]}
    if "duty" in c:   # ground speed of the planted hooves (the game matches its move speed to it)
        sp = []
        for leg, pts in hoof_y.items():
            for a, b in zip(pts, pts[1:]):
                if min(a.z, b.z) < 0.035:
                    sp.append(abs(b.y - a.y) * fps)
        rep["ground_speed_mps"] = round(sorted(sp)[len(sp) // 2], 3) if sp else None
    return act, rep


def run(args):
    st = S.load()
    M = st["mount"]
    fps = st["animations"]["fps"]
    bpy.context.scene.render.fps = fps
    obj = next(o for o in SC.meshes() if "pieces" in o)
    anchors = {e.name: e.matrix_world.translation.copy() for e in bpy.context.scene.objects if e.type == "EMPTY"}
    need = {b[k] for b in M["bones"] for k in ("head", "tail") if isinstance(b[k], str)}
    missing = sorted(need - set(anchors))
    if missing:
        raise RuntimeError(f"mount joint anchors missing: {missing} (STYLE.md §9c)")
    arm = build_armature(M, anchors)
    skin(obj, arm, M, anchors)
    for e in [o for o in bpy.context.scene.objects if o.type == "EMPTY"]:
        bpy.data.objects.remove(e, do_unlink=True)
    clips = {}
    for name, c in M["clips"].items():
        act, rep = key_clip(arm, obj, name, c, fps)
        act.use_fake_user = True
        clips[name] = rep
    SC.assign_action(arm, bpy.data.actions["idle"])
    bpy.context.scene.frame_set(0)
    SC.save(args["out"])
    return {"outputs": [args["out"]], "stats": {"bones": len(arm.data.bones), "clips": clips,
                                               "tris": sum(len(p.vertices) - 2 for p in obj.data.polygons)}}
