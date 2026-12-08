# PROGRESS.md

Living status of the project. **Read this first in every session; update it before ending one**
(what changed, decisions, next step). Keep it short (this file is loaded into every session; Claude Code's limit
is 150k chars, aim for < 40k): per-topic build notes go to `docs/progress-archive.md`, details to PLAN.md /
STYLE.md / git history.

_Last updated: 2026-12-08 — **Line pistes batch 4 (14 cable car, 15 funicular) built: 7 GLBs + `PISTES-4.md`,
awaiting Marcel's look.** New prop type `railcar` (origin `rail`)._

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
`assets/generated/`): batches 1–4 built and written up (`PISTES-1.md` … `PISTES-4.md`), **all awaiting Marcel's
look**. Batch 4 (2026-12-08): cable car cabin / tower / valley + mountain station, funicular car (tilted 22°) +
valley / mountain station; the funicular stations sit on the slope (14.5 / 15.4 m overall, ~6 m above the slope),
the cable-car tower uses the brief's 10 × 6 m footprint (sheet draws it ~16 × 12). Sheets 07 (skiers) and 08
(groomer) not made yet. Batch 4 is uncommitted.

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

Standing decisions, one line each. Full entries with dates and reasons: `docs/progress-archive.md` ("Decisions as of
2026-12-08"). Add new ones here in the long form, then shorten them when they settle.

**Pipeline (all styles)**
- Procedural route first; three.js / GLB only; tool code MIT, packs CC0. Image-to-3D postponed to Phase 6 (a Meshy
  rider was tried in Line 2026-12-04 and dropped).
- Animations: KayKit Character Animations 1.1, `Rig_Medium` (CC0); T-pose rest; clip lengths from the source;
  location keys scaled per segment (§7a).
- Colour = per-face `role` → spec maps roles to palette cells; the 8-colour rule counts cells used. New roles and
  slots are appended (indices stay stable); role `armor` exists for a second armour colour.
- Body height = floor to top of the head mesh, without hair/headwear; ranges per archetype.
- Approval binds the spec hash + every part's script hash (+ texture hash for painted). The mage has no `style` key
  (relies on `default_style = clean`); add it at its next re-approval.
- Rigid weights by nearest allowed bone; skirt weights for any torso reaching > 5 cm below the hips; hair may blend
  into `chest` (long braids); floor clamp on the whole body, hand items excluded; upright staff held in `die`.
- Fit by region scale curves stored in the spec, never by editing part scripts; deliberate deviations via
  `fit_exclude`.
- Covered features are declared (`P.covers`), not inferred; pose-test findings only for visible overlaps.
- `export` fails on hard style violations (`allow_hard=True` for imports and quick looks); unplayed clips may be
  left out of a style's GLBs; static channels always pruned.
- Arms-only clips are baked (not filtered), key only arm channels; 1H clips key the right arm only; crouch aim =
  separate clips baked over `crouch` (`over`).
- Reference sheets go in the repo only when Marcel says they're his to publish (all sheets so far are).
- Caps of rings > 6 points are quad fans; preview renders without specular; preview light per style.

**Props (§9b)**
- Held items in the hand slot's frame, origin at the grip, named anchor nodes (`grip`, `muzzle`/`tip`); the game
  parents them with no transform. Ranged weapons (crossbow, guns) along the slot's +X; melee and shields in KayKit's
  frame (+Y); dual-wield axes as separate right/left GLBs; bows in `handslot.l`'s frame.
- Types `hanging` (origin at the grip on the cable), `building` (own budget 3,000 / 4,000), `figure` (origin as
  built), `mount` (own rig), plus `world`/`pickup`/`target`/`back`.
- `railcar` (2026-12-08, funicular car): modelled tilted on its track, origin `rail` = middle of the car on the
  rail top, may go below z 0; anchors `bogie_up`/`bogie_down`. Reason: the brief wants the car as it sits on the
  slope, and no existing origin allowed geometry below the snow.
- Exact-size props are built to the game's box, not the drawing; deviations named in the handoff.
- Extra materials only via `spec.materials` (e.g. `M_Bubble`).

**Styles**
- One look = one style folder; shared pipeline. `clean`: smooth by angle 40°, budget 1,500–2,500 / 3,000.
- `painted`: `auto` paint (projection optional for hero characters), exported unlit; head budget 3,000 / 3,500; `ai`
  paint local, full SDXL, simple faces kept procedural (`keep_roles`).
- `lowpoly`: flat, chibi; budget 1,500–3,500 / 4,000. Heerschar sheets scaled from the head; team colour = cell 17
  `#A8322A`; hero marked in code by the game; enemy-only figures on fixed cells (shaman blue 35). Wizard keeps 9
  colours and its robe + hat on cell 17; knight crest on cell 17; berserker mane stays orange.
- `tinfox`: palette + vertex AO, lit; budget 3,000–7,000 / 8,000; mitten + thumb hands; fewer, broader facets
  (segment guide §3); figure shading is the game's light. `hero-f` scaled from the head, reusing hero-m head scripts.
  Weapon sizes 1.2 × the sheet prompts. Yellow player suit = cell 42; player suit variants as separate parts;
  officer coat 30, rifle-guard vest grey 12.
- `rts`: parked (AoE units moved to lowpoly bodies). AoE weapons in chibi scale (spear 1.6, pike 2.4, longbow 1.4 m);
  own horse (not Quaternius), riders sit via `seat` clips with the hips on the origin.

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

- **2026-12-08** — Line pistes batch 4: cable car (cabin 1,044, tower 1,404, stations 852 / 1,438) + funicular (car 1,160, stations 1,464 / 1,684) built by four parallel forks; prop type `railcar`; `PISTES-4.md`. 103 tests pass.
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
