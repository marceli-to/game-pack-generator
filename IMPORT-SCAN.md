# Prompt: `import_scan` — an image-to-3D character onto the standard skeleton

Queued 2026-12-04 (Marcel, from the **Line** snowboard game, repo `line.web`). Not started. This is PLAN.md
Phase 6, "image route: `image_to_3d` + `cleanup_mesh`", narrowed to the cleanup half: the 3D comes from outside
(Meshy for now; Tripo, TRELLIS or Hunyuan3D later), this tool makes it a game character.

## Why

Line's rider (`character-rider.glb`, tinfox, `hero-m`, 3,316 tris) is ours, but Marcel wants **more detail**
(folds, seams, a shaped face and goggles) and a **faster way to new riders**: skiers, a female rider,
later spectators. Plan: draw a sheet → Meshy image-to-3D (low-poly mode, multi-view) → this job → GLB. Every
character must come out on **the same KayKit skeleton** the game already drives, so `RiderModel.ts` loads it
without code changes.

The game poses the bones itself every frame (no clips while riding), so **deformation is the point**:
deep crouch (knees ~100°, hips −0.4 m, chest 40° forward), lean ±35° with a 25° chest twist, arms out 80°, head
turned 80°. Details: `line.web/art/GENERATOR.md` §1 and `line.web/public/assets/models/RIDER-AND-BOARD.md`.

## Input

- A rigged or unrigged GLB from Meshy (rigged ones use **Mixamo bone names**: `mixamorig:Hips`, `Spine`,
  `Spine1`, `Spine2`, `Neck`, `Head`, `LeftShoulder`, `LeftArm`, `LeftForeArm`, `LeftHand`, `LeftUpLeg`,
  `LeftLeg`, `LeftFoot`, `LeftToeBase`, … ; check the real names in the file, the prefix varies).
- Its sheet (`add_reference`) for `compare_reference` / `fit_to_reference`.
- A spec naming style (`tinfox`) and archetype (`hero-m` / `hero-f`).

## What the job does (one job, `jobs/import_scan.py`, MCP tool `import_scan(name, path, spec?)`)

1. **Import + normalise:** reuse `import_glb(normalize=true)`. Weld by distance first (image-to-3D meshes are
   split at every UV seam; the Hunyuan spike had 462 shells and 10k open edges before welding). Scale to the
   archetype height, origin on the floor between the feet, facing per STYLE.md §2. A-pose/T-pose as delivered.
2. **Reduce:** decimate to the style budget (`hero-m` ~3,000–6,000 tris; decide with Marcel), keeping edge
   density at knees, hips, shoulders, elbows (protect those regions or decimate them last). Flat shading if the
   style says so.
3. **Skeleton:** put the standard skeleton (`library/skeleton.blend`) in, with its joints moved to the model's
   joints. With a Meshy rig: take the joint positions from its bones. Without one: from the mesh
   (`fit_to_reference` / proportion templates). Bone names, hierarchy and roll stay ours (core.json §7).
4. **Weights** (the hard part; today's skinning is rigid per part, `weight_nearest` in `jobs/lib/parts.py`, which
   creases a fused mesh):
   - A, preferred: **keep Meshy's weights.** Rename/merge its vertex groups onto our bones (Mixamo has more
     spine/neck/shoulder/toe bones: e.g. `Spine1`+`Spine2` → `chest`, `Neck` → `head` or `chest`,
     `Shoulder` → `upperarm` or `chest`, `ToeBase` → `foot`; write the map into core.json, not code),
     normalise, limit to 4 influences.
   - B, fallback: Blender automatic (heat) weights, then smooth.
   - Compare A vs B on the pose test below; pick per model if needed.
5. **Surface:** two modes, chosen in the spec:
   - `texture` (default for this use): keep the baked texture, one material, resized (1024 or 512), the game
     patches the material in `onBeforeCompile`, so standard `MeshStandardMaterial`, no unlit extension.
   - `palette`: snap to the style's palette per face (the Hunyuan spike's method: roles by hue/saturation,
     area-weighted majority smoothing, roles → palette UVs, AO into `COLOR_0`). Flatter, matches the
     pistes and spectators.
6. **Clips:** `apply_animations` (KayKit set) as for every character.
7. **Checks + export:** `stats`, `validate` (imported models have no parts/roles: give them an exemption flag
   instead of failing the role rules), `pose_test`, `render_preview`, `compare_reference`, `export`.

## Ride check (add as a pose set, reusable for every Line character)

The four held poses from `GENERATOR.md`, rendered front / side / ¾ / back, legs by two-bone IK onto ankles
0.52 m apart (the board's bindings), knees toward the toe side:
1. crouch: hips −0.4 m, spine + chest 40° forward, arms down and forward;
2. / 3. lean 35° left / right with a 25° chest twist, arms out;
4. arms out 80°, head turned 80°.
Plus penetration numbers (jacket hem vs thighs, boots vs trouser cuffs, sleeves vs jacket). This replaces the
ad-hoc `ride_check` from the first rider.

## Done when

- The Meshy rider (green jacket, no pack; sheet prompt `~/Desktop/rider-sheet-prompt.md` on Marcel's machine)
  comes out as `character-rider.glb` with our bone names, passes the glTF validator and the three.js test load,
  and holds the four ride poses without visible creases or poke-through.
- Side by side with the current rider (`line.web/public/assets/models/character-rider-preview.png`), in the
  rest pose and the ride check, Marcel judges it better.
- A second character (a skier) goes through the same job with only a new spec.
- Tests for the weight-map step (fixture: a small Mixamo-named mesh built at run time, like the mannequin).

## Hand-over to Line

As for the rider: GLB + `-preview.png` + `-vs-sheet.png` + `-ride-check.png` and a short `.md` (sha256, size,
tris, the numbers table: skull/helmet top, `hips` head, hip joints, thigh, shin, ankle height, foot and boot length,
stance at rest). Licence: check Meshy's terms (paid plan: user owns the output; free plan: CC BY 4.0, only for
tests) and write the line for `line.web/public/assets/LICENSES.md`. Not CC0: keep these out of `packs/`.

## Already known (PROGRESS.md "Hunyuan3D image-to-3D spike", 2026-11-17)

- Body detail survives a cut to ~5,600 tris + flat shading; faces from image-to-3D can be bad (the guard's was
  smeared), so be ready to swap in our head (the spike's hybrid) if Meshy's face doesn't hold.
- Weld before decimating; import with absolute texture paths; AO bake only with nothing else in the scene.
- The spike's scripts (`workspace/hunyuan/hybrid.py`, `go.sh`) are gitignored and live on the office machine.
