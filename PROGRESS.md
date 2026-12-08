# PROGRESS.md

Living status of the project. **Read this first in every session; update it before ending one**
(what changed, decisions, next step). Keep it short (this file is loaded into every session; Claude Code's limit
is 150k chars, aim for < 40k): per-topic build notes go to `docs/progress-archive.md`, details to PLAN.md /
STYLE.md / git history.

_Last updated: 2026-12-08 — PROGRESS.md split: build history and older log moved to `docs/progress-archive.md`.
Last work (2026-12-03): **Line pistes batch 3 (spectators) built, awaiting Marcel's look.**_

---

## Where we are

| Phase (PLAN.md) | Status |
|---|---|
| 1 — Foundations: wrapper, QA, skeleton, proportions | ✅ done (`ea6705e`) |
| 2 — First static character (the mage) | ✅ done, mage approved 2026-11-15 (`21656d4`) |
| 3 — Skinning & animation | ✅ done, wizard approved 2026-11-16 (animated, GLB plays in three.js) |
| 4 — Parts library | **nearly done** (lowpoly: 3–5 parts per slot, 8 characters from specs, catalog grid; Marcel's look at the new parts) |
| 5 — Packs & batch | — |
| 6 — Integration & extensions (image route, props, …) | props started (prop mode §9b, Tinfox pistol) |

| Style | Status | Character |
|---|---|---|
| `clean` | in use | mage (approved 2026-11-15) |
| `painted` | draft; `auto` / `projection` / `ai` paint | knight v3 head, wizard head test |
| `lowpoly` | draft; flat shading, chibi; Phase 4 library | shaman v1 (awaiting Marcel), wizard (approved 2026-11-16), knight-lowpoly, rogue, villager (Marcel: "look alright"), dwarf, ranger, farmer, paladin (test mixes, not reviewed) |
| `rts` | draft; painted (soft auto paint, 512², unlit), ~6.5 heads (soldier-m) | man-at-arms v1 (awaiting Marcel) |
| `tinfox` | draft; flat shading, ~5 heads (hero-m, hero-f) | rider (Line, handed over 2026-12-02), snowboard prop, practice-dummy (handed over, not reviewed), player-1..4 (handed over), worker (handed over), guard (Marcel's viewer rounds, not formally approved), rifle-guard v1 (in the game), officer (Marcel OK'd 2026-11-17, handed over) |

## Next session: start here

Open items per project, newest first. Build notes for each are in `docs/progress-archive.md` (search the section
title); the long start-here list of 2026-12-03 is archived there too ("Start-here notes as of 2026-12-03").

**Line pistes** (Marcel's snowboard game, sheets + notes in `~/Desktop/line-pistes/assets/`, output in
`assets/generated/`): batches 1–3 built and written up (`PISTES-1.md`, `PISTES-2.md`, `PISTES-3.md`), **all
awaiting Marcel's look**. Sheets 07 (skiers) and 08 (groomer) not made yet. Batch 1–3 specs/props are uncommitted.

**Line rider** (`rider.web`): rider refined and OK'd by Marcel; handoff `rider.web/public/assets/models/RIDER-UPDATE-1.md`,
wait for `RIDER-UPDATE-1-REPLY.md`.

**AoE tower defense** (all communication in `~/Desktop/aoe-prompts/coms`): units are the Heerschar `lowpoly` bodies
on team cell 17 (`rts` units stopped, archived). Handed over: `lowpoly-1/LOWPOLY-1.md` (four bodies, spear/pike/
javelin/bundle/two bows, ram) and `lowpoly-2/LOWPOLY-2.md` + `RIDERS.md` (own horse, `ride_idle`/`ride_attack` on
four riders). Wait for `LOWPOLY-1-REPLY.md`, `LOWPOLY-2-REPLY.md`, `RIDERS-REPLY.md`. Open: `ride_shoot` for the
mangudai if wanted; an MCP tool for `rig_mount`; `carry_walk` / whether the game plays KayKit's bow/throw/stab/tool
clips raw or wants them baked.

**Heerschar** (`~/Desktop/kimiyu-lab/heerschar-characters`): everything handed over is confirmed by the game.
**Shaman v1 awaiting Marcel's look** (`workspace/knight-lowpoly/detail/detail_shaman.png`,
`workspace/shaman/renders/compare/compare_sheet.png`, `workspace/shaman/inhand/staff_in_kaykit_clips.png`,
`workspace/shaman/renders/pose_test/pose_test.png`). After his OK: `SHAMAN.md` (full sha256) +
`glb/character-shaman.glb`, `prop-staff-totem-shaman.glb`, previews; then bosses (normal height), skeletons.
Lessons: hair thin at its edge round the face; ears as flat plates; helmets/hoods cover the ears (`P.covers`); keep
under 4,000 tris (trim columns of shells first); hidden chin → scale from the eyes (eye centre z 0.965); every weapon
gets `grip` + `tip`/`muzzle` nodes.

**Tinfox** (`~/Desktop/tinfox`): nothing open from the game. Possible next: REVIEW.md A5/A4/A6; a Tinfox "finished
look" checklist in `styles/tinfox/STYLE.md`; a `validate` rule "face/detail islands must touch or enter their base
shell"; worker polish (head group 2,362 tris, fringe, pouches in walk/run) only if asked.

**Workflow for a new Tinfox weapon** (as used for the pistol): copy the sheet to `specs/<name>/reference/sheet.png`;
`workspace/tinfox/weapons/sheetbox.py <sheet>` (view boxes) and `grid.py` (metric grid over one view, 1 cm lines) to
measure; write `workspace/tinfox/weapons/<part>.py` (lying along +X, top +Z, `P.anchor("grip"/"muzzle", …)`), spec
`specs/<name>/spec.json` (`kind: prop`, `type`, `part`, `colors`, `reference` with view boxes + `length_m`); loop
`.venv/bin/python workspace/tinfox/weapons/run.py <name> --build [--export]`; in-hand check:
`node node/testload.mjs workspace/guard/export/character-guard.glb $PWD/out.png aim_1h "cam=hand&camoff=-0.45,0.15,0.55" workspace/<name>/export/prop-<name>.glb`.

**Workflow for a new Tinfox character** (as used for the rifle guard): copy the sheet to
`specs/<name>/reference/turnaround.png`; spec from the guard's; measure the sheet (`workspace/lib4/measure_sheet.py`)
and set the scale from **two model heights** (floor + belt centre 0.962 m), not the figure top;
`add_reference(top_y = floor_y − 1.80 / m_per_px)`; new parts in `workspace/tinfox/parts/`; `run.py <name> --build …`;
`compare_reference`; fix parts where the fit would distort; then `fit_to_reference` and **copy `fit` +
`compare.arms_down_deg` into `specs/<name>/spec.json`**; then `--anim --export`.

**Lowpoly / painted (parked, Marcel 2026-11-18):** looks at rogue/villager/ranger/farmer/paladin, dwarf variants vs
Phase 5 (`build_pack`), boots/shins through skirts on kick-back, painted open points. Full list in the archived
start-here notes.

## Decisions (with reasons)

- **Prop type `figure`, origin as built** (2026-12-03): a footprint-centred origin moves with the arms (idle ↔ cheer
  would jump) and a floor origin would drop the jumping kid onto the snow.

- **Prop type `building`** (2026-12-03): the restaurant's brief budget (3,000) is over the prop hard limit (2,500);
  a separate budget row keeps small props strict.

- **Prop type `hanging`** (2026-12-03): cable-hung props (chairs, later T-bar hangers, gondola cabins) want their
  origin on the cable grip, which `world` (floor origin) can't give.

- **Own horse, not Quaternius** (Marcel, 2026-11-30): matches the Heerschar bodies and palette, no licence question. Procedural clips (gait phases) instead of a hand-keyed set: one config, any mount.
- **Riders sit via `seat` clips, hips on the origin** (2026-11-30): the game parents the rider root to the horse's `saddle` bone with no offset, like the hand-slot props.

- **AoE weapons in chibi scale** (2026-11-30): spear 1.6, pike 2.4, longbow 1.4 m on 1.2 m bodies; the game's 2.2 / 3.5 m were for full-size figures. **Bows in `handslot.l`'s frame as KayKit's `Ranged_Bow_*` hold them** (slot +Z up, string towards the archer); new prop types `bow` and `back` (root STYLE.md §9b ↔ core.json).

- **Man-at-arms carries the round shield; pike capped at 3.5 m** (Marcel, 2026-11-30): shield as in the game's
  original; a real 4–5 m pike would sweep across neighbouring units at game size.

- **RTS units are 3D GLBs with the sheet painted on, not sprites** (Marcel + game, 2026-11-30): at game size they
  match the sprite; real shadows, smooth turning, ~1 MB instead of ~70 MB GPU, weapons swappable.
- **Team areas painted procedurally, not from the sheet** (2026-11-30): thin team bands projected muddy and spilled;
  one clean blue on exactly the masked faces recolours cleanly.

- **RTS units as pre-rendered sprites, buildings 3D** (game + Marcel, 2026-11-30): the sheet projected and rendered
  offline reads closest at game size, matches the late-90s look, and is cheaper to draw than 200 skinned meshes.

- **RTS units are painted + unlit** (2026-11-30, prompt.md §1.1): an RTS camera and light never move, so the soft
  top-left light can live in the texture, as in the pre-rendered originals.

- **Shaman robe on a fixed blue cell, not the team cell** (2026-11-20): README: enemy-only figures in blue; a fixed
  cell shows blue whether or not the game swaps cell 17.


- **Berserker's mane stays orange** (Marcel, 2026-11-20): a wild red-haired berserker is the point; he reads by
  silhouette, as on the sheet.
- **Hero marked by the game, not a palette cell** (Marcel, 2026-11-20): a third swappable cell would mean rebuilding
  and re-handing every gpg figure; a ring/banner in code works for all of them.
- **Knight crest on the team cell** (Marcel, 2026-11-20): it was the one red spot on the blue enemy knight.

- **Dual-wield axes as a right and a left GLB** (2026-11-20): KayKit's offhand axe has its blade on the slot's −X,
  the right one on +X; a single-bladed axe attached with no transform needs one file per hand.

- **Melee weapons and shields as their own GLBs in KayKit's hand-slot frame** (2026-11-20): the game already
  attaches KayKit's items that way (no transform); the crossbow's +X frame stays for ranged weapons.

- **Wizard robe + hat on the team cell** (Marcel, 2026-11-20): the game's enemy mage reuses the model; a trim-only
  team colour wouldn't read at game distance. The approved wizard is now red for the player.

- **Heerschar crossbow along the hand slot's +X, as its own GLB** (2026-11-19): KayKit's crossbow and its 2H ranged
  clips use +X forward; the README's +Y rule fits melee weapons and staffs. A separate node lets the game swap or hide
  it (README point 2).

- **Heerschar team colour = lowpoly cell 17 `#A8322A`** (2026-11-19): the README asks for team areas on a fixed
  cell so one model serves both sides; only cell 17 holds it.
- **Heerschar sheets scaled from the head** (2026-11-19): the healer is drawn taller than the wizard at the same
  pixel scale; one chibi template and head keep the cast consistent and the rig shared.

- **`export` fails on hard style violations** (2026-11-19, REVIEW.md B3): a GLB with them isn't finished;
  `allow_hard=True` for imported models and quick looks.

- **Tinfox figures get fewer, broader facets** (Marcel, 2026-11-19): the guard-8 test matched the sheet as well or
  better with 24 % fewer triangles; the sheet is drawn with few large planes.
- **Figure shading is the game's light, not our AO** (Marcel, 2026-11-19): halving the AO barely moved the dark end;
  the game gets a brief (`FIGURE-LIGHTING.md`).

- **Leave unplayed clips out of a style's GLBs** (2026-11-19, game's report point 6): the game plays 13 of 18; the
  other clips are still built (pose test, viewer). Static channels pruned for every style: lossless, ~10 % of a figure.

- **Snowfort props built to the game's boxes and `SNOWFORT.md`, not the drawings** (2026-11-18): pine's lowest tier at
  1.0 m, a wider tower, the tractor's blade at +X; named in `SNOWFORT-KIT.md`.

- **`hero-f` scaled from the head, not a fixed height** (2026-11-18): the sheets have no common scale; the guard's
  and the worker's faces are drawn the same width, so one head size keeps heads interchangeable between the bodies
  and makes her ~10 cm shorter than the guard (the game rescales figures anyway).
- **hero-f heads/hair reuse the hero-m scripts with a transform** (2026-11-18): same head size, so the guard's head
  geometry is moved down to the hero-f head joint instead of re-modelling it.

- **Exact-size pickups are built to the game's box, not the drawing** (2026-11-18): the game loads them at scale 1;
  deviations (flat medkit, thin vest, tall dish) are named in the handoff for the game/Marcel to call.
- **`M_Bubble` as a split palette material** (2026-11-18): the brief's only allowed second material; an opaque
  bubble would hide the emblem.

- **New role `armor`** (2026-11-18, core.json ↔ STYLE.md §4): the rifle guard's vest needed its own colour, and every
  existing role was taken on him (`secondary` is the black visor and knee pads). Appended as index 10, so stored
  role values stay valid; parts that don't use it need no spec entry.
- **Officer coat dark olive 30, rifle-guard vest grey 12** (Marcel, 2026-11-18): both read as the guard at 7 m.

- **Yellow player's suit = cell 42, not the slot colour 25** (Marcel, 2026-11-18): `#8F7F2F` read as the guards'
  olive; the other three slot colours match their sheets.
- **Player suit variants** (Marcel, 2026-11-18): the yellow sheet's centre stripe / white cuffs / thigh stripes are a
  variant (3 parts), not added to the shared female suit.
- **Hair may blend into `chest`** (2026-11-18, `part_blend_bones.hair`): a waist-long braid rigid on `head` would cut
  through the back whenever the body leans.

- **Weapon sizes = 1.2 × the sheet prompts** (2026-11-17): the pistol's factor (0.30 m = its Kenney size in the
  hand); one rule keeps the guns in proportion to each other. The sniper comes out longer than Kenney's.
- **Guns keep silver magazines, pickups grey** (2026-11-17, open to Marcel): both as drawn; role `leather` makes it
  one spec colour to unify.
- **Weapon sheets go in the repo** (Marcel, 2026-11-17), like the character sheets (`specs/<name>/reference/`).
- **Weapons export in the hand's frame, origin at the grip** (2026-11-17): the game parents the GLB to `handslot.r`
  with no transform and reads `muzzle` as a node; guessing grip and muzzle from the mesh (today) breaks on every new
  gun shape. Weapons are modelled at in-game size next to the figures (pistol 0.30 m, as the Kenney blaster in hand).
- **Fidelity brief (Marcel's `blender_character_fidelity_brief.md`) checked, not adopted** (2026-11-17): most of it
  is already in place (ortho comparison, region fit, approval gate); the new parts (landmark error, contour distance,
  per-region scores) would measure better but not model better; the gap to the sheets is form. Weapons first.

- **Crouch aim as separate baked clips** (2026-11-17, game's preferred option): the aim layer keys arm rotations
  relative to the chest, so one clip can't be level over both an upright and a leaning chest; an upright-chest
  crouch (option 2) would have looked stiff.

- **Fit by region scale curves, not by editing part scripts** (2026-11-17): works for every character and part
  combination, is stored in the spec (hash-covered, reversible), and can't break a part's topology. Deliberate
  deviations from the sheet are protected by `fit_exclude`, not guessed.

- **Tinfox surface: palette + AO in vertex colours, lit** (Marcel, 2026-11-17): the shooter's levels must light
  the characters (an unlit baked look glowed in dusk/dark scenes); vertex AO keeps palette recolours (player colours)
  and needs no texture per character. Subdivision and painted textures were tested and dropped (see the test above).
- **Tinfox budget 3,000–7,000, hard 8,000** (Marcel, 2026-11-17; first 3,000–4,500 / 5,000); **mitten + thumb hands** (Marcel: fingers tried, not worth the tris); **sheets committed** (Marcel).

- **Arms-only clips are baked, not just filtered** (2026-11-17): the KayKit aim clips get their aim from the whole
  body's stance; arm rotations alone point the gun sideways on a forward-facing body.
- **1H clips key the right arm only** (2026-11-17, Tinfox report): the source clip's left arm stood out
  sideways on the upright torso; the base clip's left arm (hanging, swinging) reads better.
- **Arms-only clips export only arm channels** (2026-11-17): the game layers them over walk/run; sampled rest keys on
  the other bones would freeze the legs.

- **Covered features are declared, not inferred** (2026-11-17): whether ears should show depends on the part (the
  knight's guard hides them, the rogue's hood and the villager's hair show them); a geometric rule flagged
  approved looks.
- **Pose-test findings only for visible overlaps** (2026-11-17): hidden ones (boots inside skirts) drowned the real
  problems; the report keeps all of them.

- **Palette cells changed for the sheets** (2026-11-17): lowpoly 29 dark green → olive `#566539` (rogue tunic),
  23 raspberry → dusty rose `#BE5F68` (villager dress); both were used only by those characters (the wizard's
  approval binds spec + part hashes, not the palette).

- **Lowpoly budget 1,500–3,500 tris, hard 4,000** (Marcel, 2026-11-16; was 2,500 / 3,000): the knight read as work in
  progress next to the wizard in Heerschar; the detail that makes it read finished costs ~4,000 tris.

- **Wizard keeps 9 colours** (Marcel, 2026-11-16): the dark robe purple (lowpoly cell 37) for the robe/sleeve insides
  instead of black; `validate`'s soft `colours` warning (max 8) is accepted for this character.
- **Floor clamp on the body, not just the feet** (2026-11-16): feet-only lifted `die` 15 cm (the lying body's head
  is lowest there); hand accessories excluded so a staff touching the floor doesn't lift the character.
- **Upright staff is held in `die`** (2026-11-16): standing upright beside a lying character looked wrong; following
  the hand freely snapped it sideways at frame 0 (it's modelled upright in the T-pose).
- **Skirt weights instead of rigid robes** (2026-11-16): rigid on `hips`, the legs swung out through the robe front
  in walk/run (boots 13 cm through). Extended to short tabards over legs (Phase 4, same failure on the knight).

- **AI texture model: full SDXL, not Lightning** (Marcel, 2026-11-16): 27 s per image is fine; Lightning (6 s) looks flatter and less painterly.
- **Auto paint look** (Marcel, 2026-11-15: "looks ok"): hue-shifted ramps, per-piece light gradient, brush dabs/bands, rim light/shadow, rust from edges, glow halo; tuned on the knight against the sheet's per-material colour stats.
- **Painted export unlit** (Marcel, 2026-11-15): the light is painted into the texture; scene lights would light it twice and flatten the painted contrast.
- **AI texturing runs locally** (Marcel, 2026-11-15): no hosted service; heavy runs on the office Mac Studio.
- **Painted head budget 3,000 / 3,500** (Marcel, 2026-11-15; was 1,800 / 2,500): the v3 knight head needs ~3,000 for
  bevelled bands, rivets and a sculpted face; tris cost skinning time with many characters, not file size (texture
  ~85 % of the GLB); the character total stays 4,000–6,000.
- **Painted approval binds the texture hash** too (STYLE.md §14): the paint code can change the texture without any spec or part change.
- **Painted surface = `auto` paint** (Marcel, 2026-11-15): works for any part combination and needs no art per character; projection looked closer to the art only from the drawn views and only after fitting the parts to that one sheet (¾ smears, fitted parts not reusable). Projection stays optional for hero characters.
- **Procedural route first**; image-to-3D postponed (SPIKE.md archived until Phase 6).
- **three.js / GLB only**; tool code MIT, packs CC0.
- **Animations: KayKit Character Animations 1.1, `Rig_Medium`** (CC0). Chosen after a retarget test over Quaternius (site licence since 2026-08-28 forbids redistribution in asset packs) and Kenney (too few clips). Its rig is the standard skeleton.
- **T-pose rest** (matches the library rig; clips play unchanged).
- **Clip lengths from the source clip**; location keys kept and scaled per segment (STYLE.md §7a).
- **Colour = per-face `role`** (+ `slot` attribute after assembly); spec maps roles → palette indices. 8-colour rule counts indices actually used.
- **Body height** = floor to top of the head mesh, without hair/headwear; ranges per archetype.
- **`human` template** calibrated on the blue-wizard reference: 1.80 m, 4.4 heads; hips (0.82) and ankles (0.12) estimated (hidden by the robe). Approved by Marcel 2026-11-15.
- **Approval** binds to the spec hash **and each part's script hash** (STYLE.md §14): parts are referenced by name, so a rebuilt part must void the approval too.
- **Staff: upright grip** (Marcel): modelled along world +Z through the hand; Phase 3 keeps the slot upright in clips. `weapon` grip (KayKit axis) stays the default for swords/tools.
- **Beard = `face` slot**, robe = one long `torso` part (`legs` empty), pouch = new slot **`accessory_waist`** (appended, so slot indices stay stable): keeps base parts symmetric.
- **Rigid weights by nearest allowed bone** (`skeleton.part_bones`) at assembly; parts may set bones explicitly.
- **Caps** of rings with > 6 points are quad fans (n−2 tris), not centre fans.
- Preview renders: specular highlight off (washed-out robe fronts).
- **Budget raised** (Marcel, 2026-11-15) from 600–1,000 (Kenney-chunky, looked too edgy) to **1,500–2,500, hard 3,000**; head group ≤ 700 / 1,000; accessories ≤ 300 / 500. Segment & bevel guide in STYLE.md §3.
- **Smooth by angle, 40°** replaces flat shading (Marcel, 2026-11-15): flat shading was what read as 'hard', not the triangle count (tested: same GLB, smoothed normals looked soft). Applied at assembly (`jobs/lib/shading.py`), split normals go into the GLB; `validate` warns on flat faces / unmarked creases. Round things use < 40° steps (heads/beards: 30° corner steps).
- Reference images in the repo only when Marcel says they're his to publish (the mage, the knight, the wizard, and the
  Phase 4 sheets for knight-lowpoly, rogue, villager and dwarf are: Marcel, 2026-11-16).
- **Wizard approval after the pose test** (Marcel, 2026-11-16): the static look is accepted, but approval follows STYLE.md §14 (comparison + pose test sheet), so it waits for Phase 3.
- **Simple faces stay procedural under `ai`** (Marcel, 2026-11-16): `keep_roles`; the image model redraws them (nose, lost smile).
- **Preview light per style** (2026-11-16): `preview.studio_light` (lowpoly: `paint.sl`); the default Workbench studio light made flat palettes look dark and dull, and raising the exposure washed them out.
- **New style `lowpoly`** (Marcel, 2026-11-16): the wizard sheet is a different look (flat facets, chibi, few segments), so it gets its own style instead of changing `clean` (whose smooth-by-angle shading Marcel chose for the mage).
- **Style profiles** (Marcel, 2026-11-15): packs may need different looks (clean now, painted next, others later). The shared pipeline (skeleton, roles, parts mechanics, QA, export) stays one; the look is a folder. Roles are the bridge: palette colour in `clean`, material treatment in `painted`.
- The mage spec has no `style` key (adding one would change its hash and void the approval) → it relies on `default_style = clean`. Add `"style": "clean"` at the next re-approval.

## Environment & gotchas

- **Machine (since 2026-11-16):** M4 Max, 64 GB. Two Homebrews: `/usr/local` (Intel) and `/opt/homebrew` (arm64).
- **Blender 5.2.4 LTS** at `/Applications/Blender.app/Contents/MacOS/Blender` (macos-arm64 .dmg from download.blender.org, checksum verified). Override with `BLENDER_BIN`.
- **Python:** use `/opt/homebrew/bin/python3.13` (arm64, `brew install python@3.13`) for every venv (`.venv`, `ai/.venv`, `spikes/ai-texture/.venv`). The Intel `/usr/local` Pythons can't build the MCP SDK's `cryptography`.
- **MCP SDK is 2.x:** `from mcp.server.mcpserver import MCPServer` (FastMCP was renamed).
- **Blender 5 actions are layered** (slots/channelbags): use `jobs/lib/scene.py` helpers (`action_fcurves`, `assign_action`), not `action.fcurves`.
- **glTF importer** adds bone display shapes (icosphere) → `import_glb` removes them; glTF can't carry face attributes, so imported GLBs always fail `no_role`.
- **Export** unparents the mesh from the armature for the session (validator: `NODE_SKINNED_MESH_NON_ROOT`).
- **Repo location:** `/Users/marceli.to/Jamon.digital/Webroot/game-pack-generator` (moved from a scratch folder on 2026-11-15; venvs recreated). Old scratch files (animation comparison report, retarget tests) are in `workspace/_archive/` (local only).
- **`ai` approach** runs `ai/gen.py` in `ai/.venv` (torch + diffusers + peft; `GPG_AI_PYTHON` overrides); models shared with the spike via the Hugging Face cache. On this M4 Max: model load ~4 s, generation ~27 s.
- **AI spike** has its own venv (`spikes/ai-texture/.venv`, torch + diffusers); models (~13 GB) are cached in `~/.cache/huggingface`. 16 GB RAM is not enough to run it without swapping.
- **Fit lives in the workspace spec:** `fit_to_reference` writes `workspace/<name>/spec.json`; `run.py` re-inits from
  `specs/<name>/spec.json`, so copy `fit` + `compare.arms_down_deg` there or the next rebuild drops them.
- **AO bake on objects loaded from a library:** `bpy.ops.object.bake` fails with "No valid selected objects" until
  `view_layer.update()` (now in `SH.bake_ao`).
- **`run.py <name> --build` with no part names rebuilds every spec part that has a workspace script**, shared ones
  included, and rewrites their committed `.blend/.json/.png` (same script, different bytes). For a test figure, name
  the parts: `--build part-a part-b`.
- **Playwright scripts outside `node/`** (e.g. `workspace/tinfox/smooth/shots.mjs`) can't resolve `playwright`:
  copy them into `node/` to run, delete afterwards.
- **Tests and `GPG_STYLE`:** don't run pytest in a shell where `GPG_STYLE` is exported (e.g. after `export
  GPG_STYLE=tinfox` for the detail renders): the tests then default to that style and ~9 fail. Use a subshell.
- **Detail renders for Tinfox:** `ARMS=72 GPG_STYLE=tinfox REG='{...}' workspace/knight-lowpoly/detail/body.sh guard [part ...]`.
  `head.sh` frames a chibi head (z 1.02): for hero-m heads use `body.sh` with
  `REG='{"h":[[0,0,1.66],0.42,["front","side","three_quarter"]]}'`.
- **KayKit source** is not in the repo (only the built `.blend`s). A local copy is in `workspace/_sources/KayKit_Character_Animations_1.1` (gitignored); else download "Free 1.1" from https://kaylousberg.itch.io/kaykit-character-animations to rebuild the library. Animations only: `run_job_checked("build_animations", {"source_dir": ...})` (the full `build_library` also regenerates templates and palettes).

## Commands

```sh
.venv/bin/python -m pytest -q                       # all tests (95, ~100 s; 1 skipped: the AI end-to-end test)
GPG_AI_TESTS=1 .venv/bin/python -m pytest -q        # + AI end-to-end (~100 s; needs ai/.venv + cached models)
.venv/bin/python -m server.build_library --source <KayKit_Character_Animations_1.1>
.venv/bin/python -m server.main                     # MCP server (stdio); Claude Code uses .mcp.json
npm install --prefix node && npx --prefix node playwright install chromium
.venv/bin/python workspace/lib4/run.py <name> [--build [part ...]] [--anim] [--export]   # Phase 4 dev loop
.venv/bin/python -m http.server 8000   # then http://localhost:8000/viewer/viewer.html?model=/workspace/<name>/export/character-<name>.glb&anim=walk
```
Viewer: `viewer/viewer.html` (drop a GLB on it, or `?model=<url>&anim=<clip>`; needs internet for three.js).
Parts catalog: `render_parts_catalog(style="lowpoly")` → `workspace/_catalog/lowpoly/all/catalog.png` + `catalog.html`.

## Log

- **2026-12-04** — `import_scan` dropped (Marcel): a Meshy rider tried in Line, the generated rider stays (from the chase camera the detail doesn't show, legs bend worse); `IMPORT-SCAN.md` removed.
- **2026-12-04** — `IMPORT-SCAN.md` queued (Phase 6 image route, cleanup half: Meshy GLB → standard skeleton, weights, texture or palette, ride check) for Line's rider and skiers.
- **2026-12-03** — Line spectators (sheet 13): 8 posed figures, `figure` prop type, compare `flip`; `PISTES-3.md`. 103 tests pass.
- **2026-12-03** — Line pistes batch 2: stations, T-bar, huts, gondola, snow guns, nets/fences, start/finish (17 GLBs) + icon SVG; `building` prop type, cell 25 glass. 103 tests pass.

- **2026-12-03** — Line pistes batch 1: poles ×3, run signs ×3, junction, danger, closed rope, chairlift tower + chair; `hanging` prop type, cell 44 piste blue. 103 tests pass.

- **2026-12-03** — Line rider: no pack, green jacket, helmet + goggles rebuilt from the sheet (two rounds); re-sent.
- **2026-12-02** — Line rider (10 new tinfox parts, IoU ~0.92) + snowboard prop built, ride poses checked, handed over to `rider.web`. 103 tests pass.
- **2026-11-30** — Own horse (mount type, `rig_mount` job, 5 clips) + `ride_idle`/`ride_attack` on four riders; handed over in `coms/lowpoly-2/`. 103 tests pass.
- **2026-11-30** — AoE lowpoly batch 1: four bodies on cell 17, spear/pike/javelin/bundle/two bows, battering ram; handed over in `coms/lowpoly-1/`. 100 tests pass.
- **2026-11-30** — Game switched the AoE units to Heerschar lowpoly bodies; sheet prompts for weapons, ram and horse in `~/Desktop/aoe-prompts/lowpoly/`.
- **2026-11-30** — Weapons from sheet 16 (arming sword, longsword, round shield, spear), exported as hand nodes; batch 1 re-sent (`UNITS-2.md`). 100 tests pass.
- **2026-11-30** — RTS batch 1 (man-at-arms + mask, militia, long swordsman) as 3D GLBs + team masks, handed over in `coms/units/`. 100 tests pass.
- **2026-11-30** — Game chose sprites; man-at-arms sprite atlas (8 dirs × idle/walk/attack/die, mask, JSON, portrait) built and handed over.
- **2026-11-30** — Sprite test (4 looks × 8 directions, Cycles): sheet projection closest; parked with the rest of `rts`.

Older entries: `docs/progress-archive.md` ("Log until 2026-11-30").
