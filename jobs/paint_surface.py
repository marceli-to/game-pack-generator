"""Painted surface (styles/painted, STYLE.md §4, SPIKE): UV-unwrap the open character, fill a
base-colour texture with one approach and render previews.

args: { approach: "auto" | "projection" | "ai", colors: {role: palette index}, out_dir, out_blend?,
        ref?: <reference.json dict>, ref_image?: path (projection; ai: the generated sheet), seed?: int,
        frame?: {center, extent} (preview framing), projection?: {overrides of paint.projection},
        auto?: {overrides of paint.auto; sub-dicts (light, brush, …) merged key by key},
        arms_down_deg?: float (projection onto the arms-down comparison pose),
        keep_roles?: [role, …] (projection/ai: these roles keep the auto paint, plus paint.ai.keep_margin m
        around them), keep_margin?: m }
Outputs <out_dir>/<approach>.png (texture), previews lit (STUDIO) and unlit (FLAT). The texture is packed
into the material `paint.material` (unlit if `paint.unlit`); stats.texture_sha256 binds an approval (§14).
"""
import hashlib
from pathlib import Path

import bpy
import numpy as np

from lib import paint as PT
from lib import render as RD
from lib import style as S


def _down(img, ss):
    """Box-filter a (size*ss)^2 x 4 image down by ss."""
    if ss == 1:
        return img
    h, w = img.shape[0] // ss, img.shape[1] // ss
    return img.reshape(h, ss, w, ss, img.shape[2]).mean((1, 3)).astype(np.float32)


def _slot_mask(obj, tm, style, slots):
    a = obj.data.attributes.get("slot")
    if a is None:
        return np.zeros(tm.n, dtype=bool)
    sv = np.empty(len(obj.data.polygons), dtype=np.int64)
    a.data.foreach_get("value", sv)
    return np.isin(sv[tm.poly], [style["slots"].index(n) for n in slots])


def _project_posed(obj, arm, tm, args, ref_img, auto, pcfg):
    """Project the sheet onto the comparison pose (arms lowered by arms_down_deg, as compare_reference does):
    a posed copy of the mesh gives positions/normals for the same texels (its triangulation may differ)."""
    import copy
    import compare_reference as CR
    act = arm.animation_data.action if arm.animation_data else None
    if act is not None:
        arm.animation_data.action = None   # a clip would override the pose
    arm.data.pose_position = "POSE"
    for pb in arm.pose.bones:
        pb.matrix_basis.identity()
    bpy.context.view_layer.update()
    CR.pose_arms(arm, args["arms_down_deg"])
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(obj.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    cp = bpy.data.objects.new("_posed", me)
    bpy.context.scene.collection.objects.link(cp)
    cp.matrix_world = obj.matrix_world
    M = np.array(cp.matrix_world)
    co = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    vn = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("normal", vn)
    vn = vn.reshape(-1, 3) @ M[:3, :3].T
    tp = copy.copy(tm)
    tp.P = (co[tm.loop_verts] * tm.bw[..., None]).sum(1)
    n = (vn[tm.loop_verts] * tm.bw[..., None]).sum(1)
    tp.N = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    try:
        return PT.project_paint(cp, tp, args["ref"], ref_img, auto, pcfg)
    finally:
        bpy.data.objects.remove(cp)
        bpy.data.meshes.remove(me)
        for pb in arm.pose.bones:
            pb.matrix_basis.identity()
        arm.data.pose_position = "REST"
        if act is not None:
            arm.animation_data.action = act
        bpy.context.view_layer.update()


def _fill_nearest(P, trole, rgb, w, good, need, k=6, stride=3):
    """Texels in `need` take the mean colour of their k nearest `good` texels of the same role (every `stride`-th
    good texel as a source), blended by their own weight `w` (0 = replaced)."""
    from mathutils.kdtree import KDTree
    out = rgb.copy()
    n = 0
    for r in np.unique(trole[need]):
        src = np.nonzero(good & (trole == r))[0][::stride]
        dst = np.nonzero(need & (trole == r))[0]
        if len(src) == 0 or len(dst) == 0:
            continue
        kd = KDTree(len(src))
        for i, j in enumerate(src):
            kd.insert(P[j], i)
        kd.balance()
        for j in dst:
            hits = kd.find_n(P[j], k)
            c = np.mean([rgb[src[h[1]]] for h in hits], axis=0)
            out[j] = rgb[j] * w[j] + c * (1 - w[j])
        n += len(dst)
    return out, n


def run(args):
    style = S.load()
    cfg = style["paint"]
    obj = bpy.context.scene.objects.get(style["skeleton"]["mesh_object"])
    if obj is None:
        raise RuntimeError("no Character mesh; run assemble_from_parts first")
    arm = bpy.context.scene.objects.get(style["skeleton"]["armature_object"])
    if arm is not None:
        arm.data.pose_position = "REST"
    size = args.get("size", cfg["texture_size"])
    out_dir = Path(args["out_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    approach = args["approach"]

    _, uv_fixed = PT.unwrap(obj, margin=cfg["uv_margin_px"] * 2 / size, check_size=size)
    # projection may be computed at a multiple of the texture size and box-filtered down (sharper sheet detail)
    ss = int(cfg.get("projection", {}).get("supersample", 1)) if approach == "projection" else 1
    tm = PT.TexelMap(obj, size * ss)
    acfg = {k: ({**cfg["auto"][k], **v} if isinstance(v, dict) and isinstance(cfg["auto"].get(k), dict) else v)
            for k, v in args.get("auto", {}).items()}
    acfg = {**cfg["auto"], **acfg}
    auto, stats = PT.auto_paint(obj, tm, args["colors"], acfg, seed=args.get("seed", 1))
    stats["uv_overlap_faces_fixed"] = uv_fixed
    rgb = auto
    if approach in ("projection", "ai"):   # ai: the generated 4-view sheet, same projection code
        ref_img = RD.load_rgba(args["ref_image"])
        pcfg = {**cfg["projection"], **(cfg["ai"]["projection"] if approach == "ai" else {}),
                **args.get("projection", {})}
        if approach == "projection" and args.get("arms_down_deg") and arm is not None:
            # the sheet draws the arms down: project onto that pose (same texels, posed positions)
            rgb, cov, pst = _project_posed(obj, arm, tm, args, ref_img, auto, pcfg)
        else:
            rgb, cov, pst = PT.project_paint(obj, tm, args["ref"], ref_img, auto, pcfg)
        stats["projection"] = pst
        # hand items (weapons have their own sheet) keep the auto paint
        hand = _slot_mask(obj, tm, style, ("accessory_hand_r", "accessory_hand_l"))
        roles, prole = PT.role_names(obj)
        trole = prole[tm.poly]
        # the sheet's own colour per texel (project_paint mixed in the fallback by coverage)
        pure = np.clip(np.where(cov[:, None] > 1e-6, (rgb - auto * (1 - cov[:, None])) / np.maximum(cov, 1e-6)[:, None],
                                auto), 0, 1)
        bad = np.zeros(tm.n, dtype=bool)
        lo, hi = pcfg.get("fill_cov", [0.2, 0.6])
        keep_auto = hand.copy()
        tmc = cfg.get("team_mask")
        if tmc:   # team faces: the procedural paint (one clean team colour exactly on the mask); the sheet's team
            # colour that spills onto other faces (fit is never exact) is refilled from their neighbours
            ri = [roles.index(r) for r in tmc["roles"] if r in roles]
            if ri:
                team = np.isin(trole, ri)
                keep_auto |= team
                hsv = PT.rgb2hsv(pure)
                th = PT.rgb2hsv(PT.hexrgb(style["palette"]["colors"][args["colors"][tmc["roles"][0]]])[None])[0, 0]
                dh = np.abs((hsv[:, 0] - th + 180.0) % 360.0 - 180.0)   # rgb2hsv: hue in degrees
                bluish = (dh < tmc.get("hue_deg", 25)) & (hsv[:, 1] > tmc.get("min_sat", 0.2)) & (hsv[:, 2] > 0.08)
                bad = (~team) & bluish & (cov > 1e-3)
                stats["team_spill_texels"] = int(bad.sum())
        if pcfg.get("fill_hidden"):   # what no view saw well: nearest well-seen texel of the same role (3D)
            w = np.where(bad, 0.0, np.clip((cov - lo) / (hi - lo), 0, 1))
            good = (w >= 1.0) & ~keep_auto
            need = (w < 1.0) & ~keep_auto
            rgb, nfill = _fill_nearest(tm.P, trole, pure, w, good, need)
            stats["filled_texels"] = nfill
        else:
            rgb = np.where(bad[:, None], auto, rgb)
        rgb = np.where(keep_auto[:, None], auto, rgb)
        if args.get("keep_roles"):   # e.g. a simple cartoon face: keep the procedural paint there
            roles, prole = PT.role_names(obj)
            keep = np.isin(prole[tm.poly], [roles.index(r) for r in args["keep_roles"]])
            margin = args.get("keep_margin", cfg["ai"]["keep_margin"])
            if margin > 0:   # the model's version of the kept part spills onto its neighbours (a mouth on the beard)
                keep |= PT.near_mask(tm.P, keep, margin)
            rgb = np.where(keep[:, None], auto, rgb)
            stats["kept_texels"] = int(keep.sum())
    elif approach != "auto":
        raise ValueError(f"unknown approach {approach!r}")

    img = _down(tm.dilate(tm.image(rgb), cfg["uv_margin_px"] * 2 * ss), ss)
    tex_path = out_dir / f"{approach}.png"
    RD.save_rgba(img[::-1], tex_path)            # TexelMap rows are bottom-up
    tmc = cfg.get("team_mask")
    if tmc:   # team areas (role) as a greyscale mask in the texture's UV layout (the game recolours them)
        roles, prole = PT.role_names(obj)
        team = np.isin(prole[tm.poly], [roles.index(r) for r in tmc["roles"] if r in roles]).astype(np.float64)
        m = _down(tm.dilate(tm.image(np.repeat(team[:, None], 3, 1)), cfg["uv_margin_px"] * 2 * ss), ss)
        m[..., 3] = 1.0
        mask_path = out_dir / f"{approach}_mask.png"
        RD.save_rgba(m[::-1], mask_path)
        stats["team_mask"] = str(mask_path)
        stats["team_texels"] = int(team.sum())
    old = bpy.data.images.get("paint.png")
    if old is not None:
        bpy.data.images.remove(old)
    image = bpy.data.images.load(str(tex_path))
    image.name = "paint.png"
    image.pack()
    PT.painted_material(obj, image, cfg["material"], unlit=cfg.get("unlit", False))
    pal = bpy.data.materials.get(style["palette"]["material"])
    if pal is not None and pal.users == 0:
        bpy.data.materials.remove(pal)
    if args.get("out_blend"):
        bpy.ops.wm.save_as_mainfile(filepath=str(args["out_blend"]))

    previews = []
    for light in ("STUDIO", "FLAT"):
        _, sheet = RD.render_views(out_dir, prefix=f"{approach}_{light.lower()}", frame=args.get("frame"), light=light)
        previews.append(sheet)
    stats["texture"] = str(tex_path)
    stats["texture_sha256"] = "sha256:" + hashlib.sha256(tex_path.read_bytes()).hexdigest()
    stats["approach"] = approach
    stats["unlit"] = bool(cfg.get("unlit", False))
    return {"outputs": [str(tex_path)] + previews, "previews": previews, "stats": stats}
