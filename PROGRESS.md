# PROGRESS.md

Living status of the project. **Read this first in every session; update it before ending one**
(what changed, decisions, next step). Keep it short: details belong in PLAN.md / STYLE.md / git history.

_Last updated: 2026-12-03 — **Line rider refined and OK'd by Marcel (no pack, green jacket, helmet + round tall goggles); handoff `rider.web/public/assets/models/RIDER-UPDATE-1.md`, wait for `RIDER-UPDATE-1-REPLY.md`.** Before: 2026-12-02 — **Line (`rider.web`) rider + snowboard built and handed over** (`rider.web/public/assets/models/RIDER-AND-BOARD.md`; brief was `rider.web/art/GENERATOR.md`; wait for the game's reply). Before: **AoE horse + riders handed over (`coms/lowpoly-2/`, `coms/RIDERS.md`)**: Marcel chose our own horse. Before: **AoE horse + riders handed over (2026-11-30, `coms/lowpoly-2/LOWPOLY-2.md`, `coms/RIDERS.md`; wait for `LOWPOLY-2-REPLY.md` / `RIDERS-REPLY.md`):** Marcel: our own horse from `03-horse.png` (not Quaternius). New: prop type `mount` + root STYLE.md §9c ↔ core.json `mount` (bones from `j_*` joint anchors, faces tagged with `P.piece(<bone>)`, body blended body→chest, `joint_blend_m`, procedural clips idle/walk/run/attack/die with `ground` plant/clamp), job `jobs/rig_mount.py` (no MCP tool yet; loop `workspace/horse/run.py`), lowpoly budget row `mount` 3,000/4,000; `validate` reads armature bones as anchors for mounts. Horse `workspace/lib4/props/horse-lowpoly.py` (1,482 tris, 2.7 mm/px from the sheet, saddle 0.84 m, walk 0.68 / run 3.3 m/s). Riders: extra clips `ride_idle` (Idle_A) / `ride_attack` (Melee_1H_Attack_Chop) with `seat` (§8b: hips joint at the origin, thighs/shins baked to directions, no floor clamp, pose test skips floor findings); knight-lowpoly, paladin, rogue, archer opted in. three.js rider check `node/ridecheck.mjs` (PLAN "horseclip+riderclip"). Open: `ride_shoot` for the mangudai if the game wants it; an MCP tool for `rig_mount`; carry_walk / KayKit clip question from `ROSTER-LOWPOLY-REPLY.md`.

**AoE lowpoly batch 1 handed over (team cell on 4 bodies, 6 weapon props, ram)**. Before: **New style `rts` (AoE-like RTS, Marcel's tower-defense game) + man-at-arms v1 built, awaiting Marcel's look** (see "RTS: style + man-at-arms"; prompts for all 15 units + weapons in `~/Desktop/aoe-prompts/`). Before: **Heerschar shaman v1 built (awaiting Marcel's look, not handed over)**: 6 new parts + totem staff GLB, fitted IoU ~0.78, 8 clips, exported (see "Heerschar: shaman"). Before: **All Heerschar handoffs confirmed by the game, nothing open; next: the shaman (sheet 05)**. Before: **Knight update handed over** (`KNIGHT-UPDATE.md`: crest on team cell 17, sword + round shield as their own GLBs, hero marked in code by the game) after the knight/wizard and shieldbearer replies (both fine). Before: **Berserker done and handed over** (Marcel: OK; `BERSERKER.md` + body and right/left axe GLBs); next: the shaman (05). Built: 5 new parts (mane, fierce grin head, braided beard, bare chest + team kilt + fur mantle, bare arms with bracers, fur-cuffed boots), two axe GLBs (right/left: KayKit's offhand axe has its blade the other way), fitted IoU ~0.88, 8 clips, exported; not handed over yet. Before: **Shieldbearer done and handed over** (Marcel: "looks good"; `SHIELDBEARER.md` + body, sword and tower shield GLBs; new prop types `melee`/`shield` in KayKit's hand-slot frame); next: berserker (sheet 04), then shaman. Before: **Knight + wizard on team cell 17, handed over** (`~/Desktop/kimiyu-lab/heerschar-characters/KNIGHT-AND-WIZARD-TEAM.md`; the folder moved under `kimiyu-lab/`); game confirmed the healer + archer (`HEALER-AND-ARCHER-REPLY.md`, nothing to change). Before: **Healer + archer handed to the Heerschar agent** (`~/Desktop/heerschar-characters/HEALER-AND-ARCHER.md` + `glb/`); wait for its reply. Before: **Heerschar archer done (Marcel: "perfect"; body + crossbow as its own GLB)** (see "Heerschar: archer"). Before: **Heerschar healer done (Marcel: "can live with that", committed `fff234a`); next: the archer.** Before: **Game confirmed the facet rebuild and did the figure lighting on its side (both replies archived): nothing to change, nothing open from the game.** Before: **Facet rebuild of all nine Tinfox figures done and handed over (`FIGURES-FACETS.md`): −23 % tris, −19 % bytes, single-sided material, current palette.** Before: **Guard-8 test done (see "Guard-8 test"): awaiting Marcel's look at
`workspace/tinfox/guard8/compare_game.png`.** Before: **Code review written (`REVIEW.md`, nothing changed yet): how to get closer to the sheets + optimisation; first step is a cheap test on the guard (8-sided rings, softer AO).** Before: **Game confirmed the smaller figures and the Pelican; nothing missing** (`~/Desktop/tinfox` md files archived). Before: **Figures 41 % smaller** (`FILE-SIZE.md`: 5 unused clips out, static channels pruned, vertex data packed; all nine re-sent, wait for the game). Before: **Grenade launcher "Pelican" (orb blaster, 07) + refill (08) built and handed over** (`ORB-BLASTER.md`); wait for the game's report. Players and practice dummy are in the game; Marcel decided against first-person arms. Before that: 2026-11-18 (evening) — **Tinfox** (Marcel's FPS, sheets in `~/Desktop/tinfox`, handoff `GENERATOR.md`
there). **Everything in `MISSING.md` now has a model:** guard, rifle guard, officer, worker, four players, all seven
weapons, props 01–32, and today the **Snowfort kit 33–39** (`SNOWFORT-KIT.md`) and the **practice dummy**
(`DUMMY.md`, `characters/glb/practice-dummy.glb`). Not yet looked at by Marcel; wait for his look and the game's
report. Lowpoly Phase 4 items below still wait for Marcel._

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

**Queued, later (Marcel, 2026-12-04): `import_scan`** for Line (`line.web`, was `rider.web`): an image-to-3D (Meshy)
character cleaned up onto our skeleton, weights kept from Meshy's Mixamo rig, texture or palette, ride check. For a
more detailed rider and quicker skiers. Prompt: `IMPORT-SCAN.md`. Not started.

**AoE lowpoly batch 1 handed over (2026-11-30, `coms/lowpoly-1/LOWPOLY-1.md` + `coms/ROSTER-LOWPOLY-REPLY.md`; wait for `LOWPOLY-1-REPLY.md`):** farmer (tunic), villager (dress, insides), rogue (hood; daggers out of the mesh), paladin (tabard; sword + book out) on cell 17, re-exported; props `spear-aoe` 1.6 m / `pike-aoe` 2.4 m / `javelin-aoe` 0.9 m (melee, `handslot.r`), `javelins-back-aoe` (new type `back`, backslot), `bow-short-aoe` 0.9 / `bow-long-aoe` 1.4 m (new type `bow`, `handslot.l`, `grip` + `nock`); `ram-aoe` (world, 1,480 tris, pieces `wheel_*` under `axle_*`, `log` under `log_pivot`, hides cell 17). Scripts `workspace/lib4/props/{_pole,_bow}.py` + `*-aoe.py` (run.py now pastes any `# @include`). In-hand check: `node/aoecheck.mjs` (ITEMS/PLAN/VIEWS/TAG env; KayKit gltf clips). Sheets in `specs/{spear-aoe,ram-aoe}/reference/sheet.png`, `specs/horse/reference/turnaround.png`. No quiver (archer has one in its mesh). Asked the game whether it plays KayKit's bow/throw/stab/tool clips raw or wants them baked. **Next:** `coms/RIDERS.md` (horse proposal: Quaternius vs own quadruped rig from `03-horse.png`; Marcel decides), then `carry_walk`/baked clips per the game's answer.

**AoE tower defense: change of course (2026-11-30, `coms/ROSTER-LOWPOLY.md`): units use the Heerschar `lowpoly`
bodies (one body per line, gear swaps), team colour = lowpoly cell 17; `rts` units stopped and archived in
`coms/archive/`.** Open asks, in the game's order: (1) team-cell check on farmer, villager, rogue, paladin; (2) weapon
props spear, pike, javelin, short bow, longbow (+ quiver); (3) the ram; (4) clips `attack_bow`, `attack_throw`,
`attack_thrust`, villager work clips; (5) horse proposal in `coms/RIDERS.md`. Reply goes in
`coms/ROSTER-LOWPOLY-REPLY.md`. Sheet prompts for the new props/ram/horse: `~/Desktop/aoe-prompts/lowpoly/`
(sizes in chibi scale: spear 1.6, pike 2.4, longbow 1.4 m). Earlier: **RTS / AoE-style tower defense** (Marcel, 2026-11-30; his `prompt.md`, game side). Prompts for units 01–15 + the
weapons sheet in `~/Desktop/aoe-prompts/` (simplified after the first sheet: "about 1,500 polygons", flat colour
areas, no fine patterns). Man-at-arms v1 built from sheet 01 (see "RTS: style + man-at-arms"); **Marcel (2026-11-30): not
sure it works; parked until the game's first version is done, then he asks the game for instructions.** He asked about
sprites: suggested pre-rendered sprites from our 3D models (8 directions, rendered offline, team mask per frame) as
the authentic route; undecided. **Sprite test done** (2026-11-30, see "RTS: sprite test"): the sheet projected
onto the model and rendered offline reads closest; renderer lighting on plain colours did not help.
**Superseded (2026-11-30): units are 3D GLBs with the sheet painted on** (Marcel picked
`man-at-arms-3d-sheet.glb`; game's `~/Desktop/aoe-prompts/coms/UNITS-3D-DECISION.md`; all communication now in
`~/Desktop/aoe-prompts/coms`). **Batch 1 handed over** (`coms/units/UNITS-1.md`: man-at-arms with mask, militia,
long swordsman), **then updated with sheet-16 weapons as `weapon_r`/`weapon_l` nodes** (`coms/units/UNITS-2.md`;
man-at-arms got the round shield, Marcel; pike capped at 3.5 m, Marcel); wait for `UNITS-1-REPLY.md` / `UNITS-2-REPLY.md`. then 04 spearman … in sheet order; villagers need work clips; riders need a horse
proposal. Before: **Game replied: sprites for units, 3D for the rest** (`~/Desktop/aoe-prompts/SPRITES-QUESTION-REPLY.md`: 30° pitch,
40 px/m, 8 directions, atlas + mask + JSON + portrait). **Man-at-arms sprites handed over**
(`~/Desktop/aoe-prompts/sprites/SPRITES-MAN-AT-ARMS.md` + `units/`); wait for the game's reply before more units. Open: team colour on a
painted texture (second texture per team vs a shader hue swap: the game's call), the game's clip names
(`attack_melee`, villager clips, `ride_*`), the horse (prompt.md §1.6), villager archetypes.

**Heerschar characters** (Marcel, 2026-11-19: build the missing cast from
`~/Desktop/kimiyu-lab/heerschar-characters` (moved there 2026-11-20), sheets 01–13 + README with the game's
conventions). Done and handed over: healer, archer (+ crossbow), shieldbearer (+ sword, tower shield), knight and
wizard on team cell 17; replies read (2026-11-20): knight/wizard and shieldbearer drop in on both teams, swing
trail hooked to `tip`, shield clears the floor (0.25–0.32 m). Knight update handed over (`KNIGHT-UPDATE.md`, see
"Heerschar: knight update"). Berserker confirmed by the game (`BERSERKER-REPLY.md`: kilt + paint blue, axes in
the right hands, edges lead, trail from the right axe's `tip`, axes ≥ 0.40 m above the floor); its note that the
mane outshouts the blue kilt at game distance: **Marcel: leave as is**. Knight update confirmed
(`KNIGHT-UPDATE-REPLY.md`: crest blue on the enemy, sword/shield attached with no transform, swing trail back from
`tip`, hero ring in code). **Nothing open from the game.**
Folder tidied (2026-11-20): finished briefs and replies are in `_archive/` there; only `README.md`, `all-prompts.md`
and open handoffs stay at the top.
Handoff notes give **full** sha256 now (the shieldbearer note's short hash was wrong).
**Berserker done and handed over** (Marcel OK'd, `BERSERKER.md` + `glb/character-berserker.glb` (`fb0a8724…`),
`prop-axe-berserker-r.glb` (`0d2c4a37…`), `prop-axe-berserker-l.glb` (`fca4fb95…`) + previews), confirmed.
**Shaman (05) v1 built, awaiting Marcel's look** (see "Heerschar: shaman"; look at
`workspace/knight-lowpoly/detail/detail_shaman.png`, `workspace/shaman/renders/compare/compare_sheet.png`,
`workspace/shaman/inhand/staff_in_kaykit_clips.png`, `workspace/shaman/renders/pose_test/pose_test.png`). After his OK:
handoff `SHAMAN.md` (full sha256) + `glb/character-shaman.glb`, `prop-staff-totem-shaman.glb`, previews; then bosses
(built at normal height), skeletons. Lessons: hair thin at its edge round the face; ears as flat plates;
helmets/hoods cover the ears (`P.covers`); keep under 4,000 tris (trim columns of shells first); when the chin is
hidden, scale from the eyes (eye centre z 0.965); every weapon gets `grip` + `tip`/`muzzle` nodes (the game uses
them).


**Tinfox** (Marcel, 2026-11-17: replace the Kenney pack in his shooter with his own sheets; order of work in
`~/Desktop/tinfox/GENERATOR.md`). Done: shooter clips (+ crouch-aim clips), style `tinfox` + `hero-m`, the
**guard** (fitted, in the game; see "Tinfox: guard"), the **rifle guard v1** (see "Tinfox: rifle guard"),
the stride fix (see "Tinfox: stride"), the **officer** (see "Tinfox: officer").

0000. **Facet rebuild confirmed by the game** (2026-11-19, `_archive/FIGURES-FACETS-REPLY.md`, `characters/report/fc-*`):
   all nine in, no code change; nothing see-through single-sided (coat skirt, collars, beard), bent knees fine at game
   distance, three enemies and four slot colours still read at 7 m. Worker and dummy not looked at on screen (same
   kind of change). **Figure lighting done game-side** (`_archive/FIGURE-LIGHTING-REPLY.md`): a shadow floor in the
   figures' material (`FIGURE_LIGHT = { color: 0.75, floor: 0.22 }` in `tin-wolf/src/render/modelCharacter.ts`), guard
   olive darkest/brightest 26–30 % → 62–69 % (sheet ~75 %); **no lower AO needed from us**. First-person sleeves keep
   their own light rig. Next: nothing open from the game; REVIEW.md A5/A4/A6 or whatever Marcel picks. Old plan, for reference (Marcel 2026-11-19, after the guard-8 test): (1) tinfox STYLE.md §3 ↔ style.json segment guide first
   (limbs/torso chamfered rectangles `rrect seg=1`, heads 12 points with a flat front face, single chamfers);
   (2) hero-m body parts: heads square/grin/dummy, torsos jacket/suit/vest/coat/dummy, sleeves padded/dummy,
   trousers ×5, boots big/tall; (3) hero-f: heads f/f-grin, torsos suit/stripe/overalls, sleeves ×3, legs ×3, boots;
   hair/headwear/hands/belts only where they float over the new facets; (4) refit + anim + pose test + export each,
   with REVIEW.md B2 (single-sided palette material) and B3 (palette reloaded at export) in the same pass;
   (5) one handoff `FIGURES-FACETS.md`. Watch the back of bent knees (8 sides show a jagged wedge). Lighting brief
   `FIGURE-LIGHTING.md` is out; its reply may ask for lower AO in the same pass.
000. **Smaller figures + grenade launcher confirmed by the game (2026-11-19, `_archive/FILE-SIZE-REPLY.md`,
   `_archive/ORB-BLASTER-REPLY.md`, screenshots `weapons/report/p1-*`):** nothing to change. Figures 5.5 MB in the
   game, unused clips stay out, shared animation file / `KHR_mesh_quantization` not needed. Pelican: 3,344 tris fine,
   first person shifted on the game's side, no orb mesh (code-built). `MISSING.md`: nothing missing right now.
0. **Snowfort kit + practice dummy in the game** (game's `art/MISSING.md`, reply `_archive/SNOWFORT-KIT-REPLY.md`):
   nothing in the game uses Kenney props or figures any more. `~/Desktop/tinfox` cleaned up (2026-11-19): only
   `README.md`, `MISSING.md` (copy of the game's) and open handoffs at the top; finished briefs/handoffs in `_archive/`.
1. **Props done (01–31), all confirmed by the game** (`_archive/PICKUPS-REPLY.md`, `props/report/b5-*`: nothing to
   change; vest stays 0.16 deep, dish keeps the tall box; power-ups drawn 1.4×, `M_Bubble` at 40 %). Every prop and
   pickup under `?art=tinfox` is ours now; left in code: catwalks, stairs, railings, pillars, alarm panels. Workflow for props: `workspace/tinfox/props/run.py <name> --build --export`; hand over per batch
   with a short `.md` (file, sha256, size check from the GLB, `-preview.png`, `-vs-sheet.png`).
2. **Worker confirmed by the game** (`_archive/WORKER-REPLY.md`, `characters/report/wk1-*`): in as `looks.worker`,
   reads as a worker, nothing pokes through (the game uses idle/walk/run/aim/shoot/die, not interact/hit). **The game
   does not scale every figure to 1.9 m:** each body shape has its own height; new shape `tinfox_f` at 1.86 m (her
   bbox), head zone from the head bone (0.737 of her height). Next wanted by the game: players (+ first-person arms)
   and the practice dummy. Open polish (only if asked): head group 2,362 tris (target 2,000), 9
   colours, fringe reads a bit heavy over the right eye, pouches still 4–6 cm into the lifted thigh in walk/run.
   Alarm panel (32) built and handed over (see "Tinfox: cover kit"); the practice dummy (09) still needs a sheet.
3. **Officer + rifle guard colours sent** (`COLOURS-UPDATE.md`, 2026-11-18; wait for the game's reply): officer
   `primary` 29 → 30 dark olive (sha `ff2a94d7…`); rifle guard vest grey via the new role `armor` → cell 12
   `#8E8E8E` (lighter than the gun grey 52, so held rifles still show; sha `18bf5348…`; 10 colours, soft).
   Sheet `workspace/tinfox/colours/guard_officer_rifle.png`. Possible polish: fringe more visible from the front, tris under 7,000.
4. **Game replied to update 3 + rifle guard** (`GUARD-UPDATE-3-REPLY.md`, 2026-11-17): both in the game; walk/run
   feet planted (game now has `groundSpeed` per profile, Tin Fox 1.6 / 4.0); rifle guard is a drop-in
   (`PROFILES.tinfox.archetypes.guard_rifle`), crouch/firing clean. Vest colour: done (grey, item 3).
   Possible later polish (not asked for): rounder shoulder pads, puffier plates.
5. Still open from the guard rounds: a Tinfox "finished look" checklist in `styles/tinfox/STYLE.md` and a
   `validate` rule "face/detail islands must touch or enter their base shell".
6. **Players handed over** (`~/Desktop/tinfox/PLAYERS.md`, 2026-11-18; GLBs `characters/glb/player-1..4.glb`, sha
   `0b7939d2…`, `7d3b97c0…`, `2f79ee98…`, `ded39c54…` after the hip fix); wait for the game's report. Asks: readability vs the guards,
   heights after scaling, the braid, first person; the yellow suit is brighter than its slot colour (game's call).
   History: player 1 OK'd by Marcel (2026-11-18, not handed
   over yet); players 2 and 3 OK'd (2026-11-18); player 4 v1 awaiting Marcel's look (`workspace/knight-lowpoly/detail/
   detail_player-4.png`, colour choice `workspace/tinfox/player-4/colour_choice.png`: sheet | slot 25 | cell 42).
   Then hand all four over (`PLAYERS.md`: GLBs, sha256, previews, vs-sheet; note the slot-colour question).
   Earlier: player 2 v1 (`workspace/knight-lowpoly/detail/
   detail_player-2.png`, `workspace/player-2/renders/compare/compare_sheet.png`, GLB `workspace/player-2/export/`).
   Then player 4: hero-f suit + `hair-curls-hero-f` + goggles (headwear) + grin; her suit has a white centre stripe
   and white cuff bands (decide: suit variant or shared). Old plan text: a `hero-f` suit (`torso-suit-hero-f`, stripe trousers) for players 2 (red 17, braid)
   and 4 (yellow 25, curls + goggles; her suit has a white centre stripe and white cuff bands). Hand over as one
   `PLAYERS.md` (or per player if Marcel wants them sooner).

**Workflow for a new Tinfox weapon** (as used for the pistol): copy the sheet to `specs/<name>/reference/sheet.png`;
`workspace/tinfox/weapons/sheetbox.py <sheet>` (view boxes) and `grid.py` (metric grid over one view, 1 cm lines) to
measure; write `workspace/tinfox/weapons/<part>.py` (lying along +X, top +Z, `P.anchor("grip"/"muzzle", …)`), spec
`specs/<name>/spec.json` (`kind: prop`, `type`, `part`, `colors`, `reference` with view boxes + `length_m`); loop
`.venv/bin/python workspace/tinfox/weapons/run.py <name> --build [--export]` (build_prop → init → assemble →
validate → preview → compare [→ export]); in-hand check: `node node/testload.mjs workspace/guard/export/character-guard.glb
$PWD/out.png aim_1h "cam=hand&camoff=-0.45,0.15,0.55" workspace/<name>/export/prop-<name>.glb`.

**Workflow for a new Tinfox character** (as used for the rifle guard): copy the sheet to
`specs/<name>/reference/turnaround.png`; spec from the guard's (parts, colours, `extra_clips`,
`compare.fit_exclude: ["feet"]`); measure the sheet (`workspace/lib4/measure_sheet.py` for floor/columns) and set the
scale from **two model heights** (floor + belt centre 0.962 m), not the figure top (headwear sits above the 1.80 m
skull); `add_reference(top_y = floor_y − 1.80 / m_per_px)`; new parts in `workspace/tinfox/parts/`; `run.py <name>
--build …`; `compare_reference`; fix parts where the fit would have to distort (e.g. too-tall helmet); then
`fit_to_reference` and **copy `fit` + `compare.arms_down_deg` from `workspace/<name>/spec.json` into
`specs/<name>/spec.json`** (`run.py` re-inits from `specs/` and drops it otherwise); then `--anim --export`.

**Lowpoly (parked; Marcel 2026-11-18: ignore the open looks below for now):**

0. **Marcel's look at the rogue and villager after their detail pass** (viewer / Heerschar; GLBs in
   `workspace/<name>/export/`). Comparison sheets: `workspace/knight-lowpoly/detail/detail_<name>.png` (rows head /
   body / legs: sheet | render per view), `head_<name>.png`, `full4.png` (rogue, villager, ranger, farmer).
   Paladin rebuilt with the new knight parts (3,530 tris, soft over the 3,500 target; animates, exports); metal
   41 → 51 like the knight (Marcel, 2026-11-17).
   Scripts (local, gitignored) in `workspace/knight-lowpoly/detail/`: `body.sh <name> [part ...]` (any character:
   rebuild parts, head/body/legs rows vs its sheet), `head.sh <name> [part ...]` (head close-ups), `loop.sh` +
   `shoulder.sh` (knight only); edit parts in `workspace/lib4/parts/`. Marcel's in-game eye catches things the
   sheets don't: have him look in Heerschar after each character.
1. **Marcel's look at the new parts** (catalog `workspace/_catalog/lowpoly/all/catalog.png` + `catalog.html`) and the
   three test mixes `ranger` (elf head, short hair, gloves, cuffed boots, potions), `farmer` (short hair + beard,
   baggy trousers), `paladin` (stern head, armoured legs, sabatons, book): `workspace/<name>/renders/preview/view_sheet.png`,
   `pose_test/pose_test.png`, GLBs in `export/`. Paladin/ranger not rebuilt since the knight parts changed.
2. **Cast sheet for the Heerschar agent** (Marcel, 2026-11-17: to see which characters the game still needs):
   `workspace/_catalog/lowpoly/cast.png` (8 characters, front + 3/4, status, carried items). Rebuild:
   `ai/.venv/bin/python -I workspace/lib4/cast.py "$PWD" "$PWD/workspace/_catalog/lowpoly/cast.png"` after
   `run.py <name>` + `render_preview` per character (PIL lives only in `ai/.venv`). Wait for its list of missing
   characters.
3. **Heerschar in-game test** (Marcel has the wizard and the knight in the game now; wizard "finished", knight fixed
   after his round). Earlier agent brief (Marcel's game, `/Users/marceli.to/Jamon.digital/Webroot/heerschar`): brief handed to
   another agent (knight-lowpoly as the player `krieger`, driven by the game's KayKit Knight clips: same bone names;
   hips track × 0.689; `swaps: []`). Wait for its report; likely generator follow-ups: export with KayKit clip names
   (floor clamp / hand damping baked in), a recolour mapping for the palette texture, separate weapon nodes for the
   swing trail.
4. Phase 4 wrap-up: dwarf slots still have one part each (dwarf parts only fit the dwarf template); decide whether
   Phase 4 needs dwarf variants or moves on to Phase 5 (`build_pack`, 10-character pack).
5. Open from the earlier sheets: all sheets: boots closer together, arms hanging steeper. Dwarf: head group 1,248
   tris (> 1,000); the left shoulder pad pushes 3.5–5 cm into the side of the beard in `attack`/`die` (the beard is
   as wide as the shoulders: narrow it where it meets the shoulders, if Marcel minds).
   **What the visible pose test now shows on every robed/tunic character** (real, was hidden in the noise):
   boots/shins come out through the back of skirts and tunics when the foot kicks back in walk/run/jump
   (villager 12 cm, rogue 10 cm, wizard, ranger, farmer); collars/mantles touch the head in `die`. Fix idea: the
   skirt weights' back hem following the shin, or shorter kick-back via per-clip `clip_offsets` on `lowerleg`.
6. Phase 3 leftovers (optional): kicked-back shins pierce the back of the wizard's robe in walk/run; in `die` the
   held staff lies across the wizard's face; knight `hit` 14 cm torso into helmet (probably the C-shaped guard
   shell fooling the parity test; not among the visible findings any more).
7. Painted/`ai` open points (lower priority): lighter skin treatment in auto paint, mouth spilling onto the beard,
   iron too light/even, 512 px per view thin for a full body; the knight body.

### Phase 1 delivered
- MCP server `server/main.py` (stdio, registered in `.mcp.json`): `get_style`, `init_character`, `import_glb`, `stats`, `render_preview`, `validate`, `export`.
- One headless Blender process per job (`server/blender.py` → `jobs/_entry.py` → `jobs/<job>.py`); JSON args/result files; refuses any Blender other than the pinned version.
- `validate` implements the STYLE.md §12 rules (hard/soft/info). Not yet checked: edge loops at joints, foot contact (both Phase 3, `pose_test`).
- `export`: GLB + Khronos glTF validator + headless three.js test load (Playwright, `viewer/viewer.html`).
- `library/`: `palette.png`, `skeleton.blend` (KayKit Rig_Medium + `headslot`/`backslot`), `animations.blend` (8 clips), `proportions/human.json` (+ preview), `CREDITS.md`. Rebuilt by `python -m server.build_library --source <KayKit folder>`.
- 33 pytest tests; fixtures (mannequin + planted defects) are generated at run time by `jobs/make_mannequin.py`.

### Phase 2 delivered
- New MCP tools: `add_reference`, `build_part`, `list_parts`, `render_parts_catalog`, `assemble_from_parts`, `apply_palette`, `recolor`, `compare_reference` (15 tools total).
- Part builder API (`jobs/lib/parts.py`, `P.loft/ring/rect/rrect/box/rbox/cylinder/shell/mirror_x/transform/set_role/set_bone`) + part checks (STYLE.md §9a). Parts (now in `styles/<style>/parts/<slot>/`) with their build script (`.py` = source of truth), meta and preview.
- `compare_reference`: reference crops / same-scale renders / silhouette overlay + IoU per view; arms lowered for A-pose drawings (`spec.compare.arms_down_deg`), staff hidden (`hide_slots`).
- Mage: `specs/mage/spec.json`, 10 parts, **2,380 tris** (v2, rounder: 12–19-sided rings, bevelled boxes via `P.rbox`; smooth by angle 40°), 8 colours, height 1.80 m, `validate` clean (no hard, no soft), IoU front 0.84 / side 0.85 / back 0.81, GLB passes glTF validator (0/0) and three.js test load (no clips yet).
- 46 pytest tests (incl. `test_mage_approval_still_valid`).
- Viewer default look: soft room lighting + neutral tone mapping (`?look=basic` for the old one); `testload.mjs` takes an extra viewer query.

### Style profiles (committed after `21656d4`, see git log)
- One look = one **style**: `styles/<name>/` with `STYLE.md` ↔ `style.json` (archetypes, budget, shading, surface, palette, parts, previews), `proportions/`, `parts/`, `palette.png`. Shared rules: root `STYLE.md` ↔ `core.json` (skeleton, roles, slots, topology, animations, export, approval). Section numbers are the same in both.
- Loader merges core + style (`server/style.py`, `jobs/lib/style.py`); `run_job(..., style=)` → env `GPG_STYLE`. `spec.style` picks it; specs without one use `core.json` `default_style` (`clean`). Part tools and `get_style` take `style=`.
- Current look moved to `styles/clean` (mage unchanged, approval still valid). 49 tests.

## Painted-style spike (2026-11-15, `4b8d8b7`; decided: auto)

- **`styles/painted/`** (draft): STYLE.md ↔ style.json; surface `painted`; archetype **`chibi`** (1.0–1.4 m, ≈ 3 skull-heights);
  budget 4,000–6,000 (hard 8,000), head ≤ 1,800 / 2,500 (raised to 3,000 / 3,500, see decisions); mid-tone palette (base colours per role); `paint` config
  (`auto` light/AO/crease/noise + per-role treatments, `projection` weights). Root STYLE.md table lists it as "draft".
- **`chibi` template** (`styles/painted/proportions/chibi.json`), calibrated on the knight sheet at 0.00177 m/px
  (1.2 m body, skull top and hips estimated). Mannequin vs sheet IoU 0.77 / 0.73 / 0.80 (arms_down 67°); fits well.
  Factors vs KayKit: leg 0.71, torso 0.61, arm 0.52, head 1.63 (short limbs: watch the clips in Phase 3).
- **Parts** `head-skull` (884 tris) + `headwear-helmet-kettle` (1,276 after the fitting pass) in `styles/painted/parts/`; head group 2,160.
  New builder primitive **`P.shell(grid, thickness, role, cyclic=…)`**: thick sheet from a point grid (plates, guards,
  bands; later capes/tunics).
- **`paint_surface` job** (`jobs/paint_surface.py`, `jobs/lib/paint.py`; a Blender job only, no MCP tool yet): smart-UV unwrap → numpy texel map
  (position/normal/face per texel) → texture. `auto`: analytic light + shadow tint, Cycles AO bake, edge wear /
  dirt by distance to convex / concave creases, value noise, role treatments (mottle, rust, scratches, Voronoi
  cracks, glow). `projection`: sheet views projected with z-buffer visibility + facing weights, falls back to auto.
  `render_views(..., light="FLAT")` for unlit previews.
- **Bug fixes after the first look:** (1) smart UV project can fold a chart onto itself (the outer dome front
  overlapped the hidden inner dome → black bars at the band); `unwrap` now detects texel overlaps, gives those faces
  their own island and repacks (24 faces on the knight), and fails if any overlap is left. (2) Conservative
  rasterisation so faces thinner than a texel still get paint. (3) Projection depth buffer supersampled 3×
  (`zbuffer_scale`), facing power 2 → 4 (less ghosting where views overlap).
- **Fitting pass (v2 parts):** overlay of the model outline on the sheet (`workspace/knight-spike/scripts/overlay.py`,
  output `workspace/knight-spike/overlay.png`; spike scripts are local only, `workspace/` is gitignored) → band 5 cm tall with front/back V points and a 4.8 cm tilt, cheek-guard gold
  frame ~5 cm, slimmer skirt, teeth/nose raised. Helmet 1,276 tris, head group 2,160. v1 scripts kept in
  `workspace/knight-spike/parts/*.v1.py`. Projection now loses the double band and ghost cheek guards in front/side/back;
  ¾ still smears (teeth, stray band line across the eyes) and the skull's edge-on faces in the side view fall back to auto.
- **Knight test character:** `workspace/knight/`; spec in `specs/knight/spec.json`, reference in `specs/knight/reference/` (Marcel's own work, may be published).
  Comparison sheet: `workspace/knight/paint/compare_paint.png` (rows: reference, auto flat, projection flat,
  auto lit, projection lit).
- **Findings:** projection looks like the art from the 3 drawn views, but needs geometry that matches the drawing
  closely (double gold band, ghost cheek guards, stretched teeth in ¾, seams where views meet) and needs a
  turnaround per character, so it can't reuse parts across a pack. Auto works for any part combination and is
  deterministic, but still looks cleaner and flatter than the art (needs stronger, larger-scale painterly
  treatments). Recommendation: auto as the surface mode; projection optional, only for one-off hero characters.
- **Decided (Marcel, 2026-11-15):** `auto` is the painted surface; `projection` stays optional for hero characters.
- **Decided (Marcel, 2026-11-15):** knight sheet is his own work → `specs/knight/reference/`.
- **Decided (Marcel, 2026-11-15):** painted characters export **unlit** (`KHR_materials_unlit`, light lives in the
  texture; `paint.unlit` in style.json); a lit export (less painted light) later as a per-pack option. Not in `export` yet.

## Auto-paint tuning (2026-11-15; Marcel: direction OK)

- **Measured first:** per-material colour stats of the sheet vs the render (`workspace/knight-spike/scripts/colstats.py`:
  hue/sat buckets for metal, gold, bone → value p5/50/95 and dark/mid/light colours). Old auto: metal value range
  half the art's (std 0.08 vs 0.19), gold ochre instead of orange, bone grey (#C1AF8D vs #F6CDA2).
- **New `auto` model** (`jobs/lib/paint.py`, styles/painted STYLE.md §4): signed light value (wrapped key light +
  top-to-bottom gradient **per connected piece** + AO) → brush dabs (random value per Voronoi cell) + soft value
  bands → **hue-shifted ramp** per role (shadows darker/more saturated/towards red, lights brighter/towards
  yellow; `ramp` overrides per role) → treatments: rim light on lit convex edges + rim shadow on the others
  (`edge_width` per role), rust driven by edges/creases/lower part of each piece, fewer longer cracks with a lit
  lip, glow core + **glow halo** spilling onto nearby faces (eye sockets).
- Draft palette cells nudged to the art's mid-tones: 6 bone `#F0C99C`, 40 painted iron `#74566B`, 42 gold `#DE8C30`.
- **Bug fixed:** AO bake had `margin=0`, so the conservative-raster border texels read AO 0 → dashed dark lines
  along every UV seam (also in the old renders). Bake margin 4 px (extend).
- After tuning, stats are close to the art: metal V p5/50/95 0.24/0.44/0.75 (art 0.18/0.44/0.81), gold mid
  #C57A2E (art #D57A2F), bone mid #E7C59C (art #F6CDA2). Sheet: `workspace/knight/paint/compare_auto_tuned.png`
  (rows: reference, old auto, new auto unlit, new auto lit). Tuning loop: `workspace/knight-spike/scripts/tune_auto.py <tag>` (~9 s).
- Remaining gap is mostly **geometry**, not paint: rivet domes, the skull's sculpted cheeks/jaw/teeth, the
  dome's hole; the art's crisp gold top rim needs a bevel on the band to catch the rim light.
- New test `test_auto_paint_on_mannequin` (53 tests).

## Painted surface tool (2026-11-15)

- **MCP tool `paint_surface(name, approach?, seed?)`** (`server/tools/paint.py`, 16 tools): painted styles only;
  bakes into `character.blend`, texture in `workspace/<name>/paint/<approach>.png`, lit + unlit sheets;
  approach/seed default to `spec.paint` (stored there when passed, so the spec hash covers them); projection
  uses the character's `add_reference` sheet. Returns `texture_sha256` (painting is deterministic per seed, tested).
- **Material** (`paint.painted_material`): texture → **Background** shader when `paint.unlit` (Blender's glTF
  exporter writes that as `KHR_materials_unlit`; an Emission shader exports as emissive), backface culling on
  (`doubleSided: false`), palette UV layer removed (the GLB had two TEXCOORDs, the paint on `TEXCOORD_1`).
- **validate** is surface-aware (`_palette_rules` / `_painted_rules` in `jobs/lib/measure.py`): hard
  `not_painted` (still the palette material, e.g. after re-assembly), `texture`, `texture_size`, `uv_outside`
  (0..1), `uv_overlap` (shared texels), `not_unlit`; soft `uv_layers`, `material_name`, `colours` (base colours).
- **export**: report gets `gltf` (extensions, unlit/doubleSided per material, samplers, TEXCOORD count); fails if
  an unlit style's GLB lacks `KHR_materials_unlit`. Viewer only forces nearest filtering on NEAREST textures, so
  painted textures stay linear. `apply_palette` refuses painted styles.
- **Knight (head only)**: `paint_surface` → `validate` 0 hard (soft: head 2,160 > 1,800 target; floor, no body yet)
  → `export` ok: unlit, 1 UV set, linear sampler, glTF validator 0/0, three.js load ok
  (`workspace/knight/export/character-knight-testload.png`).
- Docs: root STYLE.md §10/§12/§14 (approval of painted characters also records `texture`), painted STYLE.md §4,
  PLAN.md tool table + workflow. New test `test_painted_character_paints_validates_and_exports_unlit` (54 tests).

## Knight v3 test: how far can procedural go? (2026-11-15)

Marcel found the painted knight "very mid". Time-boxed test: rebuild only the head, one paint round, compare.
- **Builder:** `P.sweep(path, profile, role, normals, cyclic)` (bevelled straps/bands/rims/frames),
  `P.strap_profile(width, height, bevel)`, `P.dome(center, normal, r, height)` (rivets).
- **Parts (new, old ones kept):** `headwear-helmet-bell` (1,982 tris: bevelled band + wide crest, cheek-guard gold
  frames, dome rivets, broken-hole plate), `head-skull-grin` (1,028: deep slanted sockets, cheekbones, heart nose,
  arched jaws with teeth on the arc, chin). Head group 3,010 (was over the old hard 2,500; budget raised to 3,000 / 3,500).
- **Paint:** `light.facet` (part of the key light from flat face normals: painted planes), `light.shadow`
  (ray-cast key-light shadows: under the band, cheekbones, teeth), bigger dabs, darker metal; special → cell 33.
- Test character `workspace/knight-v3/`, loop `workspace/knight-v3-test/run.py`, sheets in
  `workspace/knight-v3-test/tune/v3*/compare.png` (rows: reference, old head, v3).
- **Result:** clearly better than v2 (silhouette, band, crest, rivets, grin, shadows) but still reads as procedural:
  pastel even iron, the hole reads as a decal, the face is stiff. Ceiling of this route for the look, as predicted.

Decided: keep these parts, head budget raised (3,000 / 3,500). Marcel: "better", but asked whether AI texturing
could close the gap → AI-texture spike below.

## AI-texture spike (2026-11-15; `spikes/ai-texture/`, details in its README)

- **Idea:** geometry, UVs, rig and export stay ours; an image model paints the views, our `projection` paint bakes
  them. Unlike projecting Marcel's hand-drawn sheet, the views are generated *from our renders*, so they match
  the mesh by construction.
- **Setup (Marcel: local, no hosted service):** SDXL base + depth ControlNet + IP-Adapter (style reference = crop
  of the knight sheet, style blocks only) via `diffusers` on MPS; all licences allow commercial use of outputs.
  4 views (front, side, back, side_mirror) in one 2×2 1024² image → one style across views; img2img from the
  auto-paint render. `projection` now takes a real `side_mirror` view (asymmetric details like the helmet hole).
- **Result (run `a1`):** clearly better than auto paint: glowing eyes in dark sockets, shaded teeth, gold with real
  light/shade, the hole reads as torn metal; the ¾ view (never generated, only projected) holds up. Issues:
  vertical "plank" lines on the dome (the model reads the 16 faceted segments of the start image as panels), iron
  still a bit light. Sheet: `spikes/ai-texture/runs/a1/compare.png` (local, gitignored).
- **Cost:** ~18 min per image on the 16 GB M1 Pro: SDXL + ControlNet + encoders don't fit, it swaps (~55 s/step).
  `gen.py` already loads in stages (encoders freed before the UNet). Expected on the Mac Studio: ~1 min (Max)
  or less (Ultra); a few-step SDXL variant (SDXL-Lightning) should cut it ~3× more.

- **Timing on the M4 Max / 64 GB (2026-11-16):** `gen.py a1` loads in 6 s (models cached) and generates in 27–29 s
  (18 steps at ~1.4 s/step, no swapping); ~35 s total. Knight build ~10 s, guides ~2 s, projection ~8 s → one full
  round in under a minute. Result looks like the M1 run (glowing eyes, shaded teeth, torn hole; plank lines on the
  dome still there).

- **Plank lines fixed (2026-11-16):** cause is the depth ControlNet reading the 16 flat dome segments as panels
  (isolated: `--cn 0` → gone; smooth start image, blurred depth, lower `--cn`, prompt words, no style ref → still
  there). Fix: `guides.py` renders depth from a subdivided copy (subsurf 2, edges > 40° creased). Runs `f1`/`f2`
  clean with detail kept. Spike knobs added: `gen.py --guides/--init-blur/--depth-blur/--helmet/--neg-extra`,
  `knight_v3.py --facet/--smooth`, `paint_surface` job arg `auto` (overrides of `paint.auto`, not used by the tools).

- **SDXL-Lightning tested (2026-11-16):** `gen.py --lightning 8 --steps 13` → 6 s instead of 27 s (LoRA, Euler
  trailing, no CFG; `peft` added to the spike requirements). Cleaner and flatter than full SDXL, closer to the
  start image; strength/ip/cfg tweaks change little. Both are fast enough here (a full round < 1 min).
- Flux / image-to-3D notes added to SPIKE.md (Phase 6; FLUX.1 [schnell] for turnarounds, licence caveat, local TRELLIS).

- **Decided (Marcel, 2026-11-16):** full SDXL (30 steps, ~27 s) is the default; Lightning stays an option (`--lightning 8`).

## `ai` paint approach (2026-11-16)

- **`paint_surface(name, approach="ai", subject=…)`**: auto paint (start image + fallback) → `ai_guides` job
  (`jobs/ai_guides.py`, `jobs/lib/aiguides.py`: framing from the bounding box, smoothed depth, real-outline mask,
  reference.json) → `ai/gen.py` in its own env `ai/.venv` (`server/ai.py` runs it; `GPG_AI_PYTHON` overrides) →
  projection (`paint_surface` job, approach `ai`, `paint.ai.projection` overrides). `subject` stored in
  `spec.paint` (required for `ai`); prompt = subject + `paint.ai.style_prompt`.
- Settings in `styles/painted/style.json` `paint.ai` (↔ STYLE.md §4); style reference moved to
  `styles/painted/style_ref.png` (crop of Marcel's knight sheet).
- Knight v3 head via the tool: ~49 s total (auto 4 s, guides 6 s, generation 33 s, projection 5 s); validate 0 hard;
  export ok.
- Tests: `test_ai_guides_on_painted_mannequin`, `test_ai_paint_needs_subject_and_environment`,
  `test_paint_approaches_documented`, and `test_ai_paint_end_to_end` (only with `GPG_AI_TESTS=1`). 58 pass.

- **Second head: wizard (2026-11-16)**, from Marcel's wizard sheet (his own work; later committed as
  `specs/wizard/reference/turnaround.webp`). Parts `head-round-chibi`, `face-beard-wizard`, `hair-white-sides`,
  `headwear-wizard-hat-chibi` (painted, chibi; 1,474 tris), scripts in `workspace/wizard-head/parts/`, built into
  `styles/painted/parts/`. `ai` paint ~50 s, works on hat/band/star/beard, but **reinterprets the face**: adds a
  nose, drops the smile (knight style ref worse than the wizard sheet as ref; strength 0.45 + "nose" in the
  negative prompt doesn't help). Hat colour: painted palette has no mid magenta-purple (cell 15 reads pink).
  Sheets: `workspace/wizard-head/cmp_ai.png`, `cmp_ai2.png`.

- **Decided (Marcel, 2026-11-16):** keep simple faces procedural; add a purple to the painted palette.
  → `spec.paint.keep_roles` (projection/ai; tool arg `keep_roles`, validated against the roles) keeps the auto
  paint on those roles + `paint.ai.keep_margin` (2 cm, voxel-hash `near_mask`) around them; painted palette cell
  38 `#3A2672` (unused deep indigo) → `#8A45AC` magenta-purple, `palette.png` regenerated. Wizard: primary 38,
  skin 0, keep `["skin", "eyes", "dark"]` → face stays (dot eyes, smile, no nose), hat reads purple. Left: the
  model's mouth still spills a few cm onto the beard top (smaller); the kept skin is tan (auto paint puts the face
  in the brim's shadow; the sheet keeps faces light). Sheets `workspace/wizard-head/cmp_ai3.png`, `cmp_ai4.png`
  (H = wizard sheet as style ref looks closest).

Open (painted, parked): lighter skin treatment in auto paint (less shadow/AO on faces), bigger keep margin or
"mouth" in the negative prompt; iron lighter/more even than the sheet; 512 px per view may be thin for a full body
(try 768 or per-region passes); the knight body.

## `lowpoly` style (2026-11-16)

- Marcel's wizard sheet (his own work, now `specs/wizard/reference/turnaround.webp`) is a new look → style
  **`lowpoly`** (draft): palette surface, **flat shading** (new `shading.mode: flat` in `jobs/lib/shading.py`;
  `validate` warns on smooth faces instead), chibi archetype (painted chibi targets, checked against the sheet at
  2.18 mm/px), clean palette with cell 38 → a magenta-purple (now `#9A5BBA`, see round 1), low segment counts (8–10 sides, single chamfers).
  `styles/lowpoly/` (STYLE.md ↔ style.json, palette.png, proportions/chibi.json + preview), root STYLE.md table.
- **Wizard** (`specs/wizard/spec.json`, style lowpoly): 10 parts (scripts in `workspace/wizard/parts/`, built into
  `styles/lowpoly/parts/`), first pass **1,784 tris**, 8 colours; IoU front 0.73 / side 0.76 / back 0.76 (arms_down 50°, staff
  hidden); validate 0 hard (soft: asymmetry from hat tip + pouch); export ok (glTF validator, three.js load:
  `workspace/wizard/export/character-wizard-testload.png`, colours match the sheet). Not approved yet.
- Marcel's round 1 (rounder hands/feet, gap at the shoulders, colours too dark): hands and boots with two chamfer
  steps (`seg=2`); sleeves start inside the robe (x 0.06) and the robe shoulders are broader (gap under the beard
  closed); colours: lowpoly cell 38 → `#9A5BBA` (lighter, softer), skin 0; the dark look was mostly the Blender
  preview (Workbench studio light) → new optional `preview.exposure` (lowpoly: +1.0, background compensated).
  Now 1,992 tris, IoU 0.73 / 0.76 / 0.75. Sheet: `workspace/wizard/preview_bright.png`.
- Round 2 (mittens ended in a flat cut, colours not saturated enough): mittens and thumbs are lofts of rounded
  rectangles that taper and close at the tip; previews use Blender's `paint.sl` studio light (`preview.studio_light`)
  instead of the exposure boost (exposure clipped the lit faces towards white); skin back to cell 1. 2,280 tris,
  IoU 0.73 / 0.75 / 0.76. Sheet: `workspace/wizard/preview_r2.png`.
- Marcel: "perfect" → committed + pushed `035a557` (everything from 2026-11-16). Final: 2,280 tris, 8 colours
  (primary 38, accent 42, skin 1, hair 13, leather 46, secondary 45, eyes/dark 9, special 58).
- Rebuild loop: `.venv/bin/python workspace/wizard/run.py [part ...]` (builds the named parts from
  `workspace/wizard/parts/*.py` into the library, re-inits from `specs/wizard/spec.json`, assembles); then
  `compare_reference("wizard")`, `validate`, `export`. `workspace/` is gitignored: the committed source of truth
  is `styles/lowpoly/parts/<slot>/<part>.py`.
- 62 tests.

## Phase 3: skinning & animation (2026-11-16)

- **`apply_animations(name)`** (job `jobs/apply_animations.py`, `jobs/lib/anim.py`, tool `server/tools/animate.py`):
  appends the 8 §8 clips from `library/animations.blend` (replacing earlier copies), scales location keys by the
  template's `offset_factors`, then a **floor clamp** (hips raised per frame by the depth of the body's lowest point
  under the floor: wizard walk 5.2 cm at heel strike/toe-off, run 2.7 cm, die 16 cm for the 1.6× head), then bakes
  **upright grips** (`spec.grip`): the slot bone keeps its rest orientation and follows the hand's position;
  in `die` (`skinning.upright_held_clips`) upright at frame 0, then held in the hand.
- **Assembly:** upright items weighted 100 % to their slot bone, which deforms (validate allows it); **skirt
  weights** for a torso part below the hips with `legs` empty (blend hips → thigh, 0 at the hips to `follow` 0.85 at
  the hem, faded out within 8 cm of the centre; core.json `skinning`).
- **`pose_test(name, clips?)`** (`jobs/pose_test.py`): every clip sampled every 2 frames: penetration of parts into
  other parts' closed shells vs the rest pose (ray parity per shell, > 1 cm), anything below the floor, foot contact
  on walk/run, upright tilt; sheet one row per clip (4 frames front + side, framed per clip). ~2.5 s for the wizard.
- STYLE.md §7a (floor clamp), new **§8a** (pose test), §9a (skirt, upright weights, held clips) ↔ core.json
  `skinning` / `pose_test`. `pytest.ini` (`testpaths = tests`: `jobs/pose_test.py` was collected as a test).
- **Wizard:** feet on the floor in walk/run (0 cm), nothing below the floor, staff tilt 0° (except die), validate
  0 hard; export: 8 animations, glTF validator 0/0, three.js plays all clips (walk checked: staff upright).
  Remaining penetrations are mostly hidden (boots inside the robe, sleeve tops vs beard 4 cm, staff through the
  sleeve 4–7 cm).
- **Mage** (cross-check, not re-approved; its approval binds spec + part scripts, both unchanged): same rules work;
  robe stretches a lot in run; staff 10 cm below the floor on `jump` landing.
- **Joint blends** (Marcel in the viewer: the sleeve's inner end showed at the shoulder in `run`, boots too):
  rigid parts crossing a joint swing their inner end out of the body. Now vertices on the body side go to the
  parent bone with a linear blend (`skinning.joint_blends`: sleeves upperarm → chest 5 cm, boot shafts foot →
  lowerleg 4 cm). Sleeve-into-beard/head findings dropped from 4–5 cm in every clip to one vertex in die/interact.
  Left: a dark wedge under the hem in `walk` when a leg lifts (robe inside).
- **Round 2** (Marcel in the viewer: robe and feet weird in `run`, black robe inside): the skirt's hard fade to the
  hips at the centre line sheared the hem open at the front → leg share now split between both thighs across
  ±12 cm, full follow from halfway down (`skirt.follow` 1.0, `full_at` 0.5); centre vertices use 3 bones, so the
  soft weight rule is now `skinning.max_bones_per_vertex` = 3. Lowpoly palette cell 37 (blue violet) → dark robe
  purple `#5A3473`; wizard `dark` 9 → 37 (robe/sleeve insides; eyes stay 9) → **9 colours** (soft warning, max 8).
  Left: a bit of boot shows between the legs when the robe front parts in `walk`.
- **Round 3** (Marcel: thumb through the sleeve, staff should be behind the hat in `run`): KayKit bends the hands
  50–76° against the forearm; chibi mittens in wide cuffs swing their thumb through the cuff → per-archetype
  **`clip_damping`** (lowpoly `chibi`: `hand.l/r` rotations at 50 %, slerp to rest). Staff: **hat clearance**
  in the upright bake: the hat's radial profile in head-bone space vs the staff's per-height radius; the staff leans
  outward around the grip just enough (`skinning.upright_clearance` 1.5 cm; 10° in idle, ≤ 18°), and slides up in
  the hand where its foot would go below the floor; quaternion keys kept on one hemisphere (no flips).
  `pose_test` upright tilt now a finding only above `max_upright_tilt_deg` 30°. Left: in `die` (held) the staff
  ends up 2–3 cm across the face when he lies down.
- **Round 4** (Marcel: robe not overlapping the boots in `attack`): the hem (z 0.19) sits at the knee (0.199) and the
  boot shafts ended at 0.2, so a bent knee swung the shaft top out over the hem or opened a gap. Boot shafts now reach
  0.25 (loft with a ring at the knee; boots 320 → 512 tris, character 2,472) + a knee joint blend `lowerleg` →
  `upperleg` (4 cm): the shaft above the knee moves with the thigh and the robe. `attack` from behind is clean now.
  Tried and dropped: shins sharing the skirt below the knee (no effect, the hem is at the knee) and the back hem
  following the shin (hem twisted, still pierced). **Left:** in `walk`/`run` a shin kicked back comes out through
  the back of the robe instead of lifting it; a cloth-like fix (simulation or per-clip corrective) is out of scope
  for now.
- Tests: `tests/test_animate.py` (docs sync, wizard end-to-end incl. export); 63 pass, 1 skipped.

## Phase 4: parts library, lowpoly (2026-11-16, started)

- Marcel: **lowpoly first**, cast = fantasy RPG mix (wizard, knight, rogue, dwarf warrior, villager).
- Dev loop: `.venv/bin/python workspace/lib4/run.py <name> [--build [part ...]] [--anim] [--export]` builds parts
  from `workspace/lib4/parts/<part>.py` (gitignored; the library `.py` is the source of truth), re-inits from
  `specs/<name>/spec.json`, assembles, validates.
- **New parts** (lowpoly, chibi): `headwear-helmet-knight-block` (dome, gold rim, cheek/neck guard shell, red crest),
  `headwear-hood-block`, `hair-bun-block`, `face-scarf-block`, `torso-armor-tabard-chibi`, `torso-tunic-chibi`
  (diagonal bandolier), `torso-dress-chibi` (apron, hem set back so boots stay inside), `arms-armored-chibi`
  (pauldron shells), `arms-sleeves-slim-chibi` (bracers), `hands-gauntlet-block`, `legs-pants-chibi` (first
  `legs` part), `accessory_hand_r-sword-block`, `accessory_hand_r/l-dagger-block`,
  `accessory_hand_l-shield-round-block` (first `weapon`-grip items and first left-hand slot).
- **Characters** (specs only, all `validate` 0 hard, 8 clips, export ok): `knight-lowpoly` 2,646 tris (name: `knight`
  is the painted head test), `rogue` 2,644, `villager` 2,028.
- **Weapon grip works as specified:** blade along the handslot axis (−Y in the T-pose), edges along the forearm;
  swings correctly in `attack`. Shield: face +Z in the T-pose (over the back of the fist) → faces outward with
  the arms down.
- **Skirt weights now for any torso reaching > 5 cm below the hips**, legs or not (STYLE.md §9a, core.json comment,
  `jobs/assemble.py`): the knight's rigid tabard let the thighs/boots swing out through it; with the blend the
  tabard front follows the lifted thigh. Wizard/mage unchanged (both have `legs` empty).

- **Turnaround sheets from Marcel** (generated with the wizard sheet as reference) for knight, rogue, villager, dwarf:
  `specs/<name>/reference/turnaround.png`, wired into the specs (`reference`, `compare.arms_down_deg` 62, hand
  items hidden). All sheets share the wizard's scale (boot widths 96–102 px) → `add_reference` with
  `top_y = floor_y − 550` (2.18 mm/px, 1.2 m); measuring scale from the boots alone put the knight's chin 3–4 cm low.
  Silhouette profiles in metres: `ai/.venv/bin/python workspace/lib4/profile.py <sheet> <floor_y> 0.00218 <x0> <x1>
  <centre_x> <z_from> <z_to> [step]` (`measure_sheet.py` for floor/figure columns).
- **Fitting round 1:** knight helmet wider/lower (dome to 1.245, brow band ±0.276 with a V point, front ridge, cheek
  guards to 0.8, brush crest sweeping back to y 0.31 / z 1.43), smaller pauldrons; villager big hair mass (±0.33),
  cheek locks, big top bun, wider A-line hem (±0.318); rogue big pointed hood (open shell + cone whose tip curls back
  and to the left; ring orientation = bisector tangent, spine checked so no ring dips under the previous one's
  plane: the first try folded and showed a see-through patch), scarf hanging to a point, bandolier right shoulder →
  left hip, satchel (`accessory_waist-pouch-block`). IoU front/side/back: knight 0.81/0.87/0.79, rogue
  0.79/0.77/0.79, villager 0.72/0.84/0.82 (front low because the white apron reads as background in the sheet mask).
  All animate (no floor/contact findings; left: satchel/pouch vs skirt 3–4 cm in walk/run) and export.

- **Second archetype `dwarf`** (lowpoly; STYLE.md §2a/§7a ↔ style.json, `proportions/dwarf.json` + preview): read off
  Marcel's dwarf sheet at the shared 2.18 mm/px with a metric grid overlay (`workspace/lib4/grid.py`): head top 0.95,
  head joint 0.58, shoulders ±0.26, arm 0.24, hips 0.24 (±0.15), ankle 0.075. **foot_length 0.175** (not the sheet's
  0.26: the foot bone slopes down from the low ankle, 0.26 put the toe joint at z −0.035). Template regenerated
  with the `make_template` + `make_mannequin` jobs (what `build_library` does per archetype).
- **Dwarf parts** (`-dwarf`, built against the dwarf template): `head-dwarf-block` (wide head, same face features),
  `headwear-helmet-horned-dwarf` (dome tilted back 14°, ridge, horns as bisector-oriented lofts, fold-checked),
  `face-beard-braided-dwarf` (deep beard shell, moustache, brows, braids with gold rings), `hair-back-dwarf`,
  `torso-jerkin-dwarf` (jerkin over a steel front plate, big buckle), `arms-sleeves-dwarf` (bare forearms, bracers,
  pads), `hands-mitten-dwarf` (1.2×, single chamfers), `legs-pants-dwarf`, `feet-boots-dwarf` (0.27 × 0.39,
  single chamfers to stay under the 3,000 hard limit), `accessory_hand_r-axe-dwarf` (blade along the forearm).
  Dwarf: 2,888 tris, 8 colours (hair cell 43; trousers share the eyes' dark brown 9), IoU 0.85 / 0.84 / 0.83; walk/run
  floor clamp lifts up to 8.7 cm (long boots on short legs), feet contact ok, export ok.

- **Marcel (viewer, 2026-11-16):** dwarf "looks good, best of the new ones"; knight/rogue/villager "very low in
  details/quality compared to the wizard". First point, the rogue's hood (two pieces: flaps flared out at the front,
  the cone's dark underside showed as a black band over the face). Rebuilt as **one closed loft** from the cowl to
  the curled tip, 12 points per ring with the same angles all the way up; on the rings round the face the 3 front
  points are pulled back into the head (lip at the opening, recess at y −0.06 hidden inside the head), so the strip
  between face and rim reads as the hood's dark interior (role `dark` → rogue cell 9, dark brown like the sheet).
  310 tris, IoU 0.81 / 0.77 / 0.81, max 4 cm hood/arm overlap in attack/die. Marcel: "much better". Knight and
  villager: he tests them in the viewer later.

- **Knight round 2** (Marcel in the viewer: helmet too far from the face, chest, shoulders): helmet gets an inner
  flange ring (band sits on the brow, its underside no longer shows above the face), plain steel cheek guards from
  46° (close round the face, no gold edges), brush crest narrow at the base and wide at the top; torso gets a dark
  gorget, a gold collar with a V point and a breastplate; arms get rounded pauldron caps (4 × 7 shell) with a raised
  gold strap swept along their edges, wide gold forearm bands. (A first pauldron edit silently did not apply: a
  text replace missed after round 1 had changed the numbers; check the built tris after script edits.) Knight
  2,986 tris (hard 3,000: pauldrons trimmed from 5 × 9 + 6-sided strap, collar 12 columns), IoU 0.81 / 0.87 / 0.79;
  pose test clean except `hit` reports torso 14 cm into the helmet with nothing visible in the frames (probably
  the C-shaped guard shell confusing the parity test; to check).

- **Villager round 2** (Marcel in the viewer: hair, shoulders/neck): hair rebuilt as one closed loft like the rogue's
  hood (opening reaches behind the ears, front points pulled into the head, fringe ring dipping to a point at the
  centre), tapered locks moved in beside the cheeks so the ears show, 10 × 5 ball bun on top at the back (406
  tris); dress gets a round white collar (cyclic 3-row sheet following the bodice, two rounded points at the front).
  2,422 tris, IoU 0.72 / 0.81 / 0.82 (front held down by the apron mask), animates, export ok.
  Marcel: skirt inside black ("same issue as the wizard"): `dark` faces (skirt underside, sleeve insides) face
  down and only get light from below, so even a dark shade reads black → villager `dark` = 23 (the dress colour).
  Same for the wizard would be `dark` 37 → 38, but that changes its spec hash (re-approval): asked Marcel.
  Marcel (viewer, `run`): skirt front passes through the pouch. The skirt front follows a lifted thigh up to
  z ≈ 0.42 at the pouch, the pouch (`accessory_waist-pouch-block`, rigid on `hips`) hung down to 0.38. Tried and
  dropped: (1) pouch copies the nearest torso vertex's weights (no effect: it hangs above the hip joint, where the
  torso is hips-only); (2) pouch rigid with the skirt weights 5 cm below the hip (worse, 12–14 cm: rotating with
  the thigh swings its top, above the pivot, back into the body). Fix: new `accessory_waist-pouch-small-block`
  hung high on the belt (0.435–0.54) for villager and rogue; ≤ 2.6 cm left. The wizard keeps his approved pouch
  (same overlap, 3–4 cm in walk/run) and his dark-purple insides: **Marcel: leave the wizard as is** (2026-11-16).

- **Marcel (2026-11-16):** knight and villager "look alright" after round 2 (not formally approved).
- **Variants round (2026-11-16):** 11 new lowpoly parts so every slot has ≥ 3: `head-chibi-elf` (pointed ears swept
  back), `head-chibi-stern` (slanted brows, down-turned mouth), `hair-short-chibi` (closed loft 2 cm over the head's
  facets, 12 columns, fringe tufts at the brow, tucked into the head; 142 tris), `face-beard-short-block`,
  `feet-boots-cuffed-chibi` (turned-down cuff, sole; 560), `feet-sabatons-chibi` (stepped toe plates, gold band; each
  plate ring 4 mm higher than the one behind, else the step faces are zero-area at the sole), `legs-pants-baggy-chibi`
  (bloused over the boot tops), `legs-armored-chibi` (cuisses flaring over the greave tops), `hands-glove-chibi`
  (leather mitten + flared cuff), `accessory_hand_l-book-block` (pinched in the fist, covers ±Z like the shield),
  `accessory_waist-potions-block` (wearer's right front, `special` liquid). All shafts keep the 0.25 top so the knee
  blend and robes work with any boot. Test specs `specs/ranger|farmer|paladin` (no reference): validate 0 hard,
  8 clips, foot contact ok, export ok.
- **`render_parts_catalog` is a grid** now: one row per slot, one 3/4 tile per part, mirrored pairs (arms, hands,
  legs, feet) framed on the +X side; `catalog.html` labels the tiles (name, archetypes, tris), since Blender's Python
  has no image library for text; `stats.rows` = `{slot: [parts]}`. The old one-row-per-part sheet was 12,000 px tall.

- **Knight detail pass (2026-11-16, after Marcel's Heerschar test):** part by part against close-ups of the sheet.
  Helmet v3 (736): 12-point dome flaring into a neck guard, thick bevelled gold chevron brow band over the front half
  only (rim + band raised 2.5 cm so the eyes show), raised nose ridge, slanted cheek guards, crest as an arc of
  chamfered sections. Torso (966): breastplate with chest ridge/crease, thick belt, bevelled buckle frame + prong,
  tabard split at the front with gold trim up the slit and round the hem, gold tab behind the slit. Pauldrons
  rounder and standing off the arm, rim from the collar; gauntlets 1.15–1.28×; new `feet-boots-low-chibi` (ankle
  boots with cuff; the wizard's tall boots stay as they are); sword 0.57 m (pommel, ferrule, flared guard, ridged
  blade), shield Ø 0.42 (12 sides, bevelled rim, boss with gold ring). Steel → cell 51 (neutral mid grey, was
  bluish 41). IoU 0.78 / 0.86 / 0.76, animates (no floor/contact findings), export ok. Sword, shield, arms, hands and
  tabard are shared with the paladin/ranger test mixes, which change too.
  **Headwear closer to the head** (Marcel: knight ears visible, rogue hood loose): knight dome 1–1.5 cm tighter, cheek/
  neck guard's inner surface now follows the head 1.2 cm out (`hug()`: ray to the head-chibi-block profile, clears
  the ears at x 0.235) and blends into the dome rim at the top and the flared neck guard at the back. Rogue hood
  from 0.35 to ~0.265 wide at ear level (2.5–3 cm outside head + ears), cone scaled with it; same 310 tris. No head
  pokes through in any clip; hood vs shoulders 2–3.5 cm in attack/die (was up to 4). Head close-ups for any
  character: `workspace/knight-lowpoly/detail/head.sh <name> [part ...]`.
  Round 2 (Marcel in the viewer: right ear through the helmet, gold band between the legs): the guard's angles run
  46..314 deg and the ear clearance used `abs(a)`, so the right ear (270 deg) got none → angle normalised, clearance
  60–120 deg + 6 mm; ray check from every ear vertex (scratch `ear.py`) now escapes only at the face's cheek corner.
  Gold tab behind the slit removed (read as a band hanging between the legs). Knight 3,964 tris.
  Gotcha: running `jobs/lib/render` directly needs `GPG_STYLE=lowpoly`, else it uses `clean`'s light (dark faces).
  Gotcha: `workspace/lib4/run.py` does not refresh `workspace/<name>/renders/preview/` (those stay from the last
  `render_preview`); for current looks use the detail scripts or `render_preview`.

- **Rogue + villager detail pass (2026-11-17)**, rules written into lowpoly STYLE.md §1a ("finished look").
  Rogue: `torso-tunic-chibi` v2 (leather mantle as a closed 5-ring loft: front/back hang onto the chest below the
  hood rim, sides stay above the T-pose sleeve tops at z 0.78; thick stepped hem band; dark slit wedge; buckle
  frame + prong), `face-scarf-block` longer and tapering to a point, `headwear-hood-block` v3 (opening reaches
  behind the ears, a0 100–118° at ear level, lip pulled 24 % inwards there so the inner strip stays in the head:
  ears show from the front, face + ear from the side), leaf daggers (ferrule, flared guard, 8-point leaf blade),
  `feet-boots-low-chibi` instead of the wizard's tall boots, tunic olive (lowpoly cell 29 → `#566539`). 3,094
  tris, IoU 0.77 / 0.75 / 0.78 (was 0.81 / 0.77 / 0.81: wider hood opening + mantle). Villager: `hair-bun-block` v2
  (front sits back, overhang ~4 cm instead of 10; seven flat pointed fringe locks), `torso-dress-chibi` v2 (small
  Peter-Pan collar on the shoulder top, apron ending 9 cm above the hem with chamfered corners, raised wide belt),
  colours from the sheet: dress cell 23 → `#BE5F68`, hair 45, apron 13, hem 24. 2,804 tris, IoU 0.77 / 0.82 / 0.83.
  Shared `arms-sleeves-slim-chibi`: thick two-step leather cuff (rogue, villager, ranger, farmer). Ranger and farmer
  get the mantle too (shared tunic; reads as a capelet). All four animate (no floor/contact findings; overlaps are
  the known hidden ones: boots inside skirts/tunics, mantle vs hood in attack/interact) and export.
  First mantle try was a 1.8 cm shell: seen edge-on from the side it read as flaps/spikes → closed loft.

- **QA: visible overlaps, covered ears, dwarf `interact` (2026-11-17).** New `jobs/lib/overlap.py` (shells,
  inside tests, crossing points, visibility; shared by `pose_test` and `validate`).
  `pose_test`: where a part goes into another shell, the crossing points are *visible* if a ring of view
  directions 10–75° above the horizon (+ straight above) reaches them with a 4° cone of rays (`visible_cone_deg`;
  a few-mm slit doesn't count). Not from below: under a hem every boot "enters" the skirt's underside (first try,
  −10°, flagged them all). Every penetration gets `visible` (+ `visible_depth_m` = depth of the vertices next to
  the visible crossings, so an armpit seam is shallow); findings only for visible ones deeper than
  `visible_tolerance` = 3 cm. Wizard 70 pairs → 23 findings; what is left is real (see Next item 5).
  `validate`: parts declare features they hide, `P.covers = ["ears"]` (core.json `part_covers`, stored in the part
  .json); soft `covered_visible` when ≥ 3 ear vertices are visible in the rest pose (`covers_check`). Ears = the
  head's islands out at the sides (> 70 % of the skull's half-width; the eyes and mouth are islands too).
  Knight helmet declares it (clean; fires when the ears are pushed out 1 cm). First idea dropped: "head vertex
  visible on the outer side of headwear/hair" also flagged the approved wizard (ears on his side hair) and the
  dwarf (ear tips under the rim): only the part knows whether ears should show, hence the declaration.
  Dwarf: per-archetype, per-clip `clip_offsets` (`{clip: {bone: [axis, deg]}}`, q' = q @ offset); `dwarf`
  `interact` turns `hand.r` 60° about local y: the axe stands up beside his head instead of crossing his face
  (6.1 cm into the head → none). Local z −40° swung the blade across his nose. 67 tests (new `tests/test_overlap.py`:
  synthetic head/ears/helmet in Blender, doc sync).

## Tinfox: shooter clips (2026-11-17)

- KayKit's free pack already has them (`Rig_Medium_CombatRanged`, `Rig_Medium_MovementAdvanced`); the pack is now
  kept locally in `workspace/_sources/KayKit_Character_Animations_1.1` (gitignored). `library/animations.blend`
  rebuilt with only the `build_animations` job (the base clips came out with the same lengths).
- **`animations.extra_clips`** in core.json ↔ STYLE.md §8b, opt-in per spec (`spec.extra_clips`, checked by
  `init_character` and `apply_animations`). `range` cuts source frames, `hold` holds one frame (no crouch idle in
  the pack: `crouch` = frame 8 of `Crouching`, a staggered crouch). Measured first (gun direction per frame): the
  1H/2H `Shooting` clips are 12/8-frame shots that start and end in the held aim pose → `shoot_*` = one shot.
- **Arms-only bake** (`anim.bake_arms_only`, per character in `apply_animations`): the source clips turn the whole
  body (2H: root 25°, chest 46°), so their raw arm rotations layered over walk point the gun sideways (sheet
  `workspace/tinfox/clips/raw_clips.png`, last two rows). Bake: hands keep the clip's orientation and their offset
  from the shoulder midpoint, torso at rest, two-bone IK to the wrist with the clip's elbow as pole; out of reach →
  both hands move in together (2H: 3.6–3.9 cm). Gun axis = handslot local +X. Human mannequin: gun yaw ≤ 1.3°
  (shoot_1h 3.9°), aim pitch ≤ 3.2°, hand spacing kept (2H left hand stays on the gun). Report in the
  `apply_animations` stats (`clips.<name>.arms_only`). Sheet with the clips layered over idle/walk/run:
  `workspace/tinfox/clips/baked_layered.png` (scripts next to it).
- **Export:** the glTF exporter samples every bone for every action (force sampling), which would pin legs and
  torso at rest when the game layers an arms-only clip → `export_glb` drops the other channels and repacks the GLB
  (`jobs/lib/glb.py`); validator 0/0/0, three.js loads all 14 clips.
- Gotcha (measuring scripts): bones an action doesn't key keep the previous action's pose in Blender; reset the
  pose before evaluating an arms-only clip on its own (cost me a false 10 cm "grip error").
- 71 tests (new `tests/test_extra_clips.py`).

## Tinfox: style (2026-11-17)

- **`styles/tinfox/`** (draft): STYLE.md ↔ style.json, palette.png, `proportions/hero-m.json` + preview; root
  STYLE.md table. Look as `lowpoly` (palette surface, flat shading) but ~5 heads. Budget (Marcel): character
  3,000–4,500, hard 5,000; head 1,200 / 1,600; hand items 400 / 700. Hands: mitten + thumb first (Marcel).
- **Palette:** lowpoly's layout, cells from the guard sheet's lit flat areas (1 skin, 8 hair, 19 orange, 29 olive,
  43 brass, 53/54/55 belt grey / glove-boot black / cap peak) + the four player slot colours (33, 17, 28, 25).
- **`hero-m` template** from the guard sheet (`specs/guard/reference/turnaround.png`, committed: Marcel's, OK to
  publish) with a metric grid at 2.055 mm/px (skull top under the cap = 1.80 m; floor y 926, no floor line):
  head joint 1.47, shoulders ±0.30, arm 0.49, hips 0.86 (±0.12), ankles 0.13, foot bone 0.26; head 0.30 × 0.30,
  torso 0.44 × 0.32, boots 0.30 × 0.45 m. Segment factors vs KayKit: leg 1.95, torso 1.0, arm 0.85, head 1.32.
  Mannequin vs sheet IoU 0.66 / 0.78 / 0.65 at arms_down 72° (joints line up; the gap is the guard's bulk:
  pads, sleeves, boots). Measuring files: `workspace/tinfox/guard/grid_front.png`, `grid_side.png`.
- `guard` character: spec (style tinfox, archetype hero-m, reference, compare arms_down 72°), `add_reference`
  top_y 50 / floor_y 926 / 1.80 m, views front 321 / side 795 / back 1343. 75 tests.

## Tinfox: guard (2026-11-17)

- 9 parts (`styles/tinfox/parts/`, dev scripts in `workspace/tinfox/parts/`; `workspace/lib4/run.py` now takes the
  style from the spec): `head-hero-square` (square jaw, neck; eyes, brows, nose wedge, smile, ears as geometry),
  `hair-short-hero` (closed loft 1.6 cm over the head, tucked in; sideburns), `headwear-cap-antenna-hero` (crown
  sloping to the back, black peak, orange earpiece + antenna on the left), `torso-jacket-hero` (stand-up collar,
  placket, name patch, down over the crotch), `arms-sleeves-padded-hero` (bulky sleeves, rolled cuff, bare wrist,
  shoulder pad on the upper arm with a flush orange stripe), `hands-mitten-hero`, `legs-trousers-hero`,
  `feet-boots-big-hero` (cuffed shaft, long foot, grey sole sticking out), `accessory_waist-belt-buckle-hero`.
  Colours (8): skin 1, eyes 9, hair 8, olive 29, orange 19, black 54 (gloves, boots, cap peak), brass 43, grey 53
  (belt, soles).
- 3,746 tris, validate 0 hard; IoU 0.69 / 0.75 / 0.67 (arms_down 72°); all 14 clips (`extra_clips`: the six
  shooter clips) animate, feet on the floor, contact ok in walk/run; export ok. Pose test: visible findings are
  joint seams in one colour (thigh into the jacket's lower edge in crouch/run up to 10 cm, trousers into boots
  4–6 cm, arms into the torso in the aim clips ~3.6 cm); they read as one jumpsuit in the frames.
- Fixes on the way: `hip_x` 0.12 → 0.16 (misread the grid: the guard stands with legs apart); boot soles merged at
  x 0 (non-manifold) → boots 3 cm further out; crown tilted down to the back, antenna shortened; crotch closed
  lower; thighs/boots thicker; shoulder stripe stood 1–2 cm proud and read as orange fins with the arms down →
  flush. Left vs the sheet: the guard reads slimmer (sheet: rounder pads sitting higher on the shoulders,
  rounder and wider cap, arms hanging closer to the body).
- **v2** (Marcel: "chest, hips and shoulders need some refinement, also the plate (foot)"): shoulder pads moved
  from the arms to the torso (caps over the shoulder joints, rigid on the chest: the arm hangs and aims from under
  them, as on the sheet; on the upper arm they tipped outward with the arms down), bigger and lower on the
  outside, wider flush stripes; broader chest with a crease under it, higher shoulders; wide hips, upside-down V
  at the crotch, trousers narrower at the top (they stuck out under the belt); one thick sole (7 cm) following the
  boot's width section by section, underside rising under the arch (the v1 sole was a plate sticking out all
  round; a three-piece sole read as stacked steps from the front). 3,826 tris, IoU 0.70 / 0.76 / 0.68, 14 clips,
  floor/contact ok, export ok. New pose-test findings "torso inside arms" (5–7 cm) are the pad over the sleeve
  top: renders show the arm coming out from under the pad (idle, aim_2h), as intended.
- **v3** (Marcel: chest more V-shaped, bulky): chest 0.28 half-width × 0.40 deep at 1.30 (was 0.235 × 0.37), tapering
  to 0.18 at the waist under the belt (was 0.19); pads bigger (0.18 × 0.135 radii) and reaching further out
  (≈ ±0.43 with the arms down, like the sheet); upper sleeves thicker (0.095–0.1); placket and name patch moved
  out with the chest. 3,834 tris.
- **Budget raised** (Marcel, 2026-11-17: "try 8000"): tinfox character 3,000–7,000, hard 8,000; head 2,000 / 2,600.
  Performance: ~20 characters × 8,000 ≈ 160,000 triangles per frame, small for any current GPU; one mesh and one
  material per character either way (no extra draw calls); flat shading makes ~2–3 vertices per triangle, skinned on
  the GPU. **v4** spends some of it on more sides (torso 16, sleeves/legs 14, pads 16, head and boots two chamfers
  per corner, cap three): 4,746 tris. Side by side with v3 (`workspace/tinfox/guard/v3_vs_v4.png`) the difference
  is small (a little rounder head and pads): more sides barely show at this size; the extra budget is better spent
  on details (fingers, pockets, seams, straps) than on rounding. v3 scripts kept in `workspace/tinfox/parts_v3/`.
- **v5: face + fingers** (Marcel: details, the face first). `head-hero-square` rebuilt: rounded-square rings
  (16 points, superellipse) with a centre-front profile (brow ridge, nose base, mouth recess, chin jutting 3 cm);
  bigger tall eyes, thick stern brows, a nose wedge with a bridge, a slight smirk, ears as rounded plates with a
  raised rim, angled out 15° at the back (flat-shaded skin on skin vanished from the side; angled they catch their
  own light; at 25° they looked like handles) (812 tris). New `hands-glove-fingers-hero` (palm block, four thick
  fingers in three faceted segments curling into a half fist, little finger shorter, thumb, cuff; 936 tris) replaces
  the mitten in the guard's spec (the mitten stays in the library). In the comparison pose the fingers look like an
  outward hook (the tool's arm rotation); in the clips they curl in towards the thigh. 5,474 tris, 14 clips, floor/
  contact ok, export ok; hands vs arms/torso 3.3–3.8 cm in the 1H/2H shoot clips. Sheets
  `workspace/tinfox/guard/guard_v5.png`, `face_hands_v5.png`.
  **Marcel: mittens are OK, fingers not worth the tris** → the guard is back on `hands-mitten-hero` (552 tris
  instead of 936); `hands-glove-fingers-hero` stays in the library. Guard 5,090 tris.
- **v6: more on the face** (Marcel: rather spend on ears, nose, chin). Ears: a rim swept round a C open at the
  front over a recessed bowl, an earlobe, still angled out 15°; nose: a rounded 8-sided loft from the bridge to a
  broad tip (≈ 3 cm in front of the face; a 4.5 cm tip read as a beak in ¾) + nostril wings; chin/jaw: 20 points per
  head ring and extra chin rings (square chin jutting ≈ 3.6 cm), lower face 5 mm wider each side. Head 1,452 tris
  (head group within 2,000), guard 5,730. Sheet `workspace/tinfox/guard/face_v6.png`.
  Fixes (Marcel: ears detached, hole in the nose): angling the ears out swung their back edge off the head → bowl
  and rim now root 3.5–4 cm inside the skull (rim: strap `inset` 0.04); the nose was a tube of round rings whose
  back edge floated up to 9 mm in front of the face → every ring now spans from the nose's front to 1 cm inside the
  face. Check for loose face pieces: each head island's vertex count inside the skull (scratch `/tmp/claude-ear4.py`
  idea: worth a `validate` rule "part islands must touch/enter their base shell").
- **Boots smaller** (Marcel: too big, in the viewer): foot 0.39 × 0.24 m (was 0.47 × 0.30, the sheet's size),
  shaft/cuff 15 % slimmer, sole 6 cm (was 7), boots 1 cm closer in. Deliberately smaller than the sheet.
- **Ears 30 % smaller** (Marcel: massive): whole ear scaled to 70 % about where it meets the head (still rooted).
- **Nose:** nostril wings removed, tip ~20 % wider (Marcel). Head 1,364 tris, guard 5,642.
- **Mouth:** thin warm-brown line (Marcel: thinner and brown), wider and flatter like the sheet (±0.07 m). Colour:
  the sheet's `#A75D35` ≈ palette cell 45 `#A0673A`, on the guard's unused role `special` → **9 colours** (soft
  `colours` warning, like the wizard); within 8 it would have had to be the hair's dark brown. Guard 5,654 tris.
- **Shins back into the boots** (Marcel): the boot shaft is centred 3.5 cm behind the lower-leg bone (the foot reaches
  forward), the trousers followed the bone and entered the boot's front → lower trouser rings run back to the shaft
  centre and end slimmer inside the shaft; v3 (Marcel: a little more to the back/corner): y 0.004 → 0.05 and
  x +2 cm from the knee down (the shaft also sits 2 cm further out than the leg), end 0.082 × 0.08.
- **2H aim/shoot fixed** (Marcel: shoot_2h weird, arms should point forward). Cause: the source 2H stance turns the
  body 46°, so on the wide guard (shoulders ±0.30) the clip's hands were 0.6–0.9 m apart; the bake kept that
  spacing, so the hands ended at the chest centre with the elbows out (and the out-of-reach fix pulled the right
  hand behind the shoulder). Fix: `stance` in the 2H clip configs (core.json ↔ STYLE.md §8b, `anim.bake_arms_only`):
  right wrist placed forward 0.62 / inward 0.5 / down 0.28 arm-lengths from the right shoulder (+ the clip's sway/
  recoil), left wrist 0.15 arm-lengths along the gun from it, elbows bend down; report `stance.hands_forward_m` /
  `hand_spacing_m` (test updated). Reach on the guard needed narrower shoulder joints: `hero-m` shoulder_x 0.30 →
  0.25 (under the pads), arm_length 0.49 → 0.53; all parts rebuilt (no script changes). Hands now 0.34–0.43 m in
  front, both arms forward. 1H unchanged (reach error ≤ 1.4 cm). Sheet `workspace/tinfox/guard/guard_v6.png`.
- **Shoulders move** (Marcel: still weird with the shoulders not moving): pads rigid on the chest stayed put while
  the arm swung forward. Now blended weights: new `P.set_weights(verts, {bone: w})` + core.json
  `skeleton.part_blend_bones` (`torso` may blend into `upperarm.l/r`; never used for nearest-bone weighting;
  STYLE.md §9a). Each pad vertex shares chest/upper arm by its position along the pad (smoothstep, 0 at the collar
  → `follow` 0.6 at the outer end). Plain blending dropped the pads ~40° with the arms hanging (sloping shoulders) →
  in the rest pose each pad vertex is pre-tilted up by its arm share × 72° (the arms-down angle) about the shoulder
  joint, so with the arms down the pads sit as modelled and roll forward when aiming. Sheets
  `workspace/tinfox/guard/shoulders_idle_aim_walk.png`, `guard_v7.png`.
- **2H arms through the chest** (Marcel, after the pads followed the arms): upper arms from the joints at ±0.25
  crossed the deep chest front. Fix in the stance: hands further forward and less inward (forward 0.85, inward
  0.25), elbows out/forward (`stance.elbow`), and **shoulder joints moved forward 12 cm / in 3 cm** during 2H
  (`stance.shoulder`, a location key on `upperarm` in the arms-only clip; stands in for the missing collarbone);
  chest front-outer corners rounder (corner radius 0.09 → 0.15). The arms now reach out in front of the chest.
  Pose-test depths for arms/torso stay 4–10 cm: they include the sleeve's inner end inside the jacket (hidden by
  the pad); judge by the frames.
  Sheet: `workspace/tinfox/guard/guard_v3.png`.
- Close-up renderer (`workspace/knight-lowpoly/detail/render.py`) takes `ARMS=<deg>`; `body.sh`/`head.sh` take
  `GPG_STYLE` and `REG` (regions) from the environment.

## Tinfox: how close to the sheet? (2026-11-17)

Marcel: our characters differ a lot from the sheet (detail, "less smooth"); can we get to 90 %? Estimate given:
procedural tops out ~75–80 %. Two tests on the guard (scripts + renders local in `workspace/tinfox/smooth/`;
sheets `summary_full.png`, `summary_head.png`, details `cmp_*.png` / `paint_*.png`):
- **The sheet is flat-shaded low-poly itself** (facets on thighs, gloves, cap, boots). "Smoother" there means
  **few, large, deliberate planes** with small angles between them + soft light; ours has many small facets
  (20-point head rings band the face into stripes).
- **A. Subdivision** (subsurf 1 → 22,688 tris, decimate to 8,000, smooth by angle 40°; roles survive, UVs fine):
  reads as a soft vinyl toy, *further* from the sheet; thin pieces shrink (antenna → pill, nose → blob, stripes
  thinner). Smooth by angle alone: similar, softer. Dropped.
- **B. Paint** (test style `tinfox-painted` = tinfox + painted surface, 2048² `auto`): the knight-tuned auto
  paint adds camo blotches, a dirty face and a glowing mouth (worse); a soft config (light + AO + cast shadow,
  no brush/rust) adds the shadow under the peak and a little depth but also seam lines along the limbs. Close to
  flat. `ai` not run: the sheet carries no painted detail to transfer, and it can't change the silhouette.
  The temp style/spec are parked in `workspace/tinfox/smooth/temp/` (copy back to `styles/` and `specs/` to rerun;
  they break nothing but don't belong in the repo).
- **Marcel likes the soft paint best** (2026-11-17). Before it becomes the tinfox surface: fix the seam lines
  along the limbs, decide unlit (baked light) vs lit, and solve player colours (a texture can't be recoloured by
  moving palette UVs).
- **Lit vs unlit in three.js** (recommended to Marcel: lit, the shooter's levels light the characters). Viewer
  page `workspace/tinfox/smooth/compare.html` (serve the repo root; `?light=room|game|dusk|dark&cam=front|q|headq`),
  shots in `workspace/tinfox/smooth/vc/`. Four guards side by side: A flat; B flat + AO baked into vertex colours
  (`bake_ao.py`, Cycles AO → corner `COLOR_0` × palette texture: palette swaps keep working; GLB valid) → **barely
  visible** under real light, vertex density too coarse; C soft paint (unlit) → nicest in neutral light but
  **glows in dusk/dark** scenes; D texture with only AO + edge highlights, lit (`paint.py litsoft`, temp style
  with `unlit: false`) → keeps C's soft edges and reacts to the light, but the edge highlight also hits the shallow
  ring edges (pinstripes along arms/legs, cap grid) and it's darker than C. If D: highlight only edges sharper than
  ~35°, lift the base a little; costs a texture per character and a recolour scheme for player colours.
  Test copies (gitignored): `workspace/guard-ao/`, `guard-soft/`, `guard-litsoft/`.
- **Built (Marcel picked B):** `shading.ao` (tinfox: 0.3 m, power 2, strength 1, floor 0.2, 128 samples; tuned
  in three.js: 0.25 m / power 1 barely visible, 0.4 m / power 3 dirty). `SH.bake_ao` at the end of `assemble`
  (rest pose, Cycles AO → corner attribute `AO` → remap → multiply node in the character's palette material; parts
  untouched), export `export_vertex_color: MATERIAL` (→ `COLOR_0` only where a material uses it) + fails without
  `COLOR_0` on an AO style, `validate` soft `vertex_colors` / `no_ao`. Test `tests/test_ao.py` (guard end-to-end,
  ~5 s). Sheets `workspace/tinfox/smooth/vc/ao_*.png` (strengths), `final_*.png` (pipeline guard).
- **Rough % (by eye):** v7 flat ~65 %, soft paint ~65–70 %, subdivided ~55–60 %, knight auto paint ~50 %.
- **What is left is form:** cap (sheet: rounder, fuller crown bulging forward over the peak), head (wider jaw,
  bigger round ears, fewer face planes), bulk (bigger pads sitting higher, thicker sleeves with elbow folds,
  wide cuffs, bulkier thighs with knee planes), gloves with fingers. Soft light can be the game's job (lighting /
  AO in three.js) rather than baked.

## Hunyuan3D image-to-3D spike (2026-11-17, Marcel: "see how far we can get"; licence parked, prototype only)

- **Cleaned up (2026-11-17):** weights, venv and the dinov2-giant HF cache deleted (~25 GB); to rerun, reinstall
  (`install.sh` in the port, ~22 GB download). Kept in `workspace/hunyuan/`: scripts, `run2/` (raw output),
  `hyb10/` (best hybrid), the comparison PNGs.
- Port `hunyuan3d-2.1-mac` (MPS, shape + PBR paint) in `workspace/_sources/hunyuan3d-2.1-mac` (gitignored; venv on
  arm64 Python 3.12 from /opt/homebrew, weights ~14 GB in its `weights/`, dinov2 in the HF cache). Run:
  `venv/bin/python tests/e2e_visual.py --image <png> --out <dir> --octree 256 --tex-preset safe --tex-views 6
  --tex-resolution 256` (`--tex-resolution` = multiview size, not texture size; > 256 needs flash attention, refused
  on MPS). Outputs land in its `outputs/`. ~4 min per character (shape 172 s, texture 54 s).
- Guard from the sheet's front view: `workspace/hunyuan/` (`cmp_guard.png`: sheet / v7 / raw / cut to 5,600 flat;
  `cmp_heads.png`; `render_cmp.py` Blender renders, `compose.py`). **Use the OBJ export**: the port's GLB has
  flipped UVs (camo look in Blender).
- Result: **body much closer to the sheet than v7** (bulk, pads, cuffs, fingered gloves, boots), survives a cut to
  5,600 tris + flat shading. **Head is bad**: smeared orange face, no hair at the back, smudged cap. Texture darker
  and slightly mottled. One fused mesh, no roles, no rig.
- **Palette snap + our head** (`workspace/hunyuan/hybrid.py`, loop `go.sh <abs obj> <tag>` → `cmp_<tag>.png`; best
  so far `cmp_hyb10.png`, GLBs `hyb10/snap.glb`, `hyb10/hybrid.glb`): import the textured OBJ (absolute path, else
  Blender loses the texture), **weld** (the textured OBJ is split at every UV seam: 462 shells, 10k open edges →
  crinkled decimation, AO leaking), scale/align to guard v7 (height at the centre column, belt depth), roles per
  face on the 40k mesh by **hue/saturation** (texture is ~2× darker and over-saturated; brightness gain from the
  olive), 8 rounds of area-weighted majority smoothing, roles → materials → collapse to 4,500 tris → palette UVs,
  flat, AO baked (only with our guard removed from the scene: it overlapped and darkened the back). Hybrid = body
  cut at our collar height (+ Hunyuan's chin skin) + our head/hair/cap (1,914) = 6,412 tris, 6 palette colours.
  Tried and dropped: planar dissolve (no gain), Laplacian smoothing before decimation (spiky).
  Left: orange stripes are zigzag blobs (the texture's own blotches), buckle and a belt patch read as skin, jagged
  glove cuffs, skin wedge at the back of the neck. Not tried yet: rig + pose test, three-view input.

## Tinfox: crouch aim + guard update 2 (2026-11-17)

- Game reply (`GUARD-UPDATE-1-REPLY.md`): the 1H left-arm fix and the breathing crouch work; new problem: aim clips
  layered over `crouch` point the gun ~40° at the floor (the crouch leans the chest forward). Fix (their option 1):
  **`over`** in an arms-only clip's config (core.json ↔ STYLE.md §8b): `bake_arms_only(arm, action, over)` solves
  the arms on the base clip's first-frame torso (shoulders, parent poses) instead of the rest pose; hands keep their
  world orientation. New clips `crouch_aim_1h`, `crouch_shoot_1h`, `crouch_aim_2h`, `crouch_shoot_2h` (same sources,
  cuts, sides, stances; `over: crouch`); a spec listing one must list its `over` clip (checked). Library animations
  rebuilt. Measured in the layered pose: standing clips over `crouch` −37…−45°, crouch clips −5…+3° (1H shot kicks
  to +19° as standing), also over `crouch_walk`. Sheet `workspace/tinfox/clips/crouch/clips_sheet.png`.
- Export: palette samplers get `minFilter` NEAREST (9728; Blender wrote NEAREST_MIPMAP_NEAREST), `glb.nearest_samplers`
  (STYLE.md §10). Test checks it.
- Guard rebuilt (fitted, 18 clips) and sent: `~/Desktop/tinfox/characters/glb/guard.glb` (sha `74a0fec5…`),
  `GUARD-UPDATE-2.md`, `characters/glb/guard-crouch-aim.png`.
- **Bug fixed:** `compare_reference` on an animated character lowered the arms from the idle clip's pose (rifle guard
  IoU 0.86 → 0.77 after `--anim`); the job now clears the action and resets the pose first.

## Tinfox: rifle guard (2026-11-17)

- Sheet `specs/rifle-guard/reference/turnaround.png` (Marcel's set, same as the guard's). Scale 1.913 mm/px from
  floor (y 1004) + belt centre (y 501 ↔ 0.962 m): `top_y` 63; the first try put the helmet top at 1.80 m and the
  whole model came out too tall at the top.
- Guard parts reused (head, hair, sleeves, mittens, boots, belt) + 3 new: `headwear-helmet-earcups-hero` (dome low
  at the back, black visor strip, orange centre stripe, earcups, `P.covers = ["ears"]`, earpiece + antenna on the
  left; 744 tris), `torso-vest-armored-hero` (guard jacket with the hidden middle dropped, vest 2.8 cm proud, rolled
  collar rising at the back to the helmet, three pillow plates front and back via `P.shell`, orange tabs and
  straps, guard pads × 1.1; 1,968), `legs-trousers-kneepads-hero` (guard trousers + octagonal pads, black rim, grey
  face, weights half thigh / half shin; 672).
- First fit squeezed the head to 0.79 at the top to match a too-tall helmet → dome lowered (top 1.84) and narrowed in
  the part. The fit's remaining head narrowing (0.92 → 0.89) is real: the sheet's face is narrower than the guard
  sheet's (cheeks ±0.104 vs ±0.126 m).
- Fit: torso width 1.06–1.08, depth 1.17–1.25 (vest), sleeves 1.15, gloves 1.17–1.22, thighs 1.04 deeper, shins a
  little narrower; arms_down 72°. Score 0.718 → 0.742; IoU 0.86 / 0.84 / 0.86 (unfitted 0.80 / 0.78 / 0.81).
- 7,058 tris, 9 colours (as the guard), validate 0 hard; 18 clips, floor/contact ok; pose-test findings are the
  guard's categories (73 vs the guard's 77; pads over the sleeve tops, thighs into the jacket hem in crouch, belt).
  Export ok (validator, three.js load).

## Tinfox: weapons (2026-11-17)

- **Prop mode** (root STYLE.md §9b ↔ core.json `props`): spec `kind: "prop"` + `type` (`weapon` grip + muzzle, origin
  at the grip; `thrown` grip; `pickup` origin on the floor) + `part` + `colors` + `reference`. `build_prop` (job
  `build_prop`, same builder `P`, no template; `P.anchor(name, point)`; `PT.check_prop`: roles, shells, the type's
  budget, anchors, muzzle in front of the grip) → `styles/<style>/props/<prop>.{py,blend,json,png}`;
  `assemble_from_parts` dispatches to job `assemble_prop` (origin, palette, shading, AO over
  `shading.ao.prop_distance`, one empty per anchor); `validate` → `measure.prop_violations` (common §12 rules split
  out of `violations` into `_common_rules`); `render_preview` uses `props.views` (`item_side/top/front/three_quarter`,
  new in `render.VIEWS`); `compare_reference` → job `compare_prop` (crops from `spec.reference`, scale from the side
  view's width = `length_m`, aligned by outline centres); `export` → `prop-<name>.glb`, checks the anchor nodes,
  test load with `cam=fit`. Animation/fit tools refuse props (`C.require_character`). MCP tools `build_prop`,
  `list_props`.
- **Frame:** held items lie along +X, top +Z (Blender) = glTF +X forward, +Y up, +Z right side = `handslot.r` in
  `aim_1h` (measured on the guard: slot local X → forward, Y → up). The game parents the GLB with no transform.
- **Tinfox:** budget `weapon` 2,500 / 4,000 (`prop` 1,500 / 2,500); palette cell 52 `#6E6E6E` → gun grey `#565656`
  (sampled off the pistol sheet; unused by the characters, but their workspace .blends carry the old palette.png
  packed: re-assemble before re-validating them); prop AO 0.015 m (median corner AO 0.66 at 0.3 m, 0.83 at 0.03 m,
  0.95 at 0.015 m).
- **Pistol** (`specs/pistol`, part `pistol-kestrel`): 0.30 m long (the in-hand size of the Kenney blaster today:
  0.46 × grip scale 0.65), 924 tris, 6 colours (52 body, 54 grip, 51 silver, 19 orange, 39 window, 55 bore). IoU
  vs sheet front / side / top 0.91 / 0.87 / 0.88. glTF validator 0/0; nodes `pistol`, `grip` (0, 0, 0), `muzzle`
  (0.244, 0.110, 0). In three.js on the guard's `handslot.r` (no offset) the gun is level and forward in `aim_1h`,
  the handle inside the mitten. Fixes on the way: top-view camera rolled 180° (straight down has no up reference
  in `to_track_quat`), barrel and recessed glass baked dark (vertex AO at buried vertices: open ring added, glass
  flush), AO bake failed on a library-loaded object ("No valid selected objects": view layer not updated).
- Viewer: `?cam=fit` (frame the model), `?held=<glb>&hand=<bone>` (prop on a bone, no transform), `?cam=hand&camoff=`;
  `testload.mjs` takes a 5th argument (held GLB).
- Marcel's round: sight post removed, trigger guard loop smaller (IoU 0.90 / 0.88 / 0.88). OK'd.
- Handed over: `~/Desktop/tinfox/PISTOL.md`, `weapons/glb/pistol.glb` (sha `cf2b3a25…`) + previews.
- Tests: `tests/test_props.py` (names/types, missing anchor, end-to-end incl. GLB nodes and frame), style sync for
  the props table and the weapon budget row. 87 pass, 1 skipped.
- **The other six** (specs `pistol-sd`, `smg`, `sniper`, `grenade`, `ammo-pistol`, `ammo-smg`; parts
  `pistol-kestrel-sd`, `smg-vireo`, `sniper-heron`, `grenade-pulse`, `ammo-cell-small`, `ammo-mag-large`): sizes =
  1.2 × the sheet prompt (the pistol's factor): 0.49 / 0.60 / 1.32 / 0.15 (grenade × 1.3 more, Marcel) / 0.14 / 0.24 m; tris 1,172 / 1,752 /
  1,832 / 476 / 428 / 664; IoU per view 0.81–0.90 (grenade top/bottom 0.74: drawn ~10 % larger than its side view).
  Shared helpers in `workspace/tinfox/weapons/_lib.py`, pasted into each script by `run.py` (`# @include _lib.py`;
  the library script stays self-contained); the SD script is the pistol's with a suppressor instead of the ring.
  New: optional anchor `grip_l` (SMG front grip, sniper fore-end; the 2H clips keep the left hand ~10 cm in front of
  the right); `item_bottom` view; `reference.views` boxes can blank areas (`{"box", "blank"}`: the sniper's top view
  reaches under its side view). Grenade grip moved 3.5 cm beside the ball (centred on the slot it vanished in the
  mitten; §9b rule for thrown items). Magazines: guns silver (role `leather`), pickups grey.
- Handed over: `~/Desktop/tinfox/WEAPONS.md` + six GLBs and previews.

## Tinfox: props (2026-11-17)

- Sheets `~/Desktop/tinfox/props/sheets/01–04` → `specs/{barrel,surprise-box,ammo-crate,target}/reference/sheet.png`;
  sizes from `props/README.txt`. Dev loop `workspace/tinfox/props/run.py <name> [--build] [--export]` (skips
  compare without a reference); scripts `workspace/tinfox/props/<part>.py`.
- Prop mode extended (STYLE.md §9b ↔ core.json): types `world` (level props, floor origin) and `target` (anchors
  `hinge`, `board_centre`, piece `board`); **pieces** (`P.piece(name, parent=<anchor>)`, face attribute `piece`, one
  mesh through assembly/validate, split by `export_glb`: piece = child node of its anchor, origin there;
  `P.anchor(..., piece=)` follows a piece); view `item_back`; level props face −Y, sheet front = `item_side`.
  Test `test_prop_pieces_export_as_child_nodes`. Palette cells for props: 16 red, 24 yellow, 42 gold, 38/37
  purples, 13 cream, 35 navy (tinfox STYLE.md §4).
- **Barrel** (`barrel-red`, world): 0.90 × 0.55 m, 1,260 tris, 5 colours, IoU 0.98/0.96/0.86 (top drawn smaller).
  Flame's inner red is a blob vs the sheet. Game collider 0.72 × 0.62 across (Marcel: scale or shrink collider).
- **Surprise box** (`box-surprise`, world): 0.80 × 0.80 × 0.83 m, 2,004 tris (soft: > 1,500), 5 colours, IoU
  0.93/0.93/0.91. Recessed panels needed an inner vertex ring (vertex AO darkened them whole).
- **Ammo crate** (`crate-ammo`, pickup): sheet proportions 0.75 × 0.45 × 0.35 m (prompt 0.28 high × 0.57 deep),
  1,490 tris, 5 colours, IoU 0.96/0.95/0.89.
- **Ammo crate v2** (Marcel: check the handles and locks): end handles = two mount blocks under the lid + a thick
  square-section U hanging from them, leaning out (bar at 12.9 cm, ~4 cm past the lid; first try sloped 6 cm out
  and read as thin diagonal legs from the long side); latches = hinge plate starting on the lid band + clasp with
  chamfered bottom corners, ~2 cm proud of the lid (show from above as on the sheet). 1,578 tris (soft > 1,500),
  IoU 0.93/0.92/0.85. Sheet `workspace/tinfox/props/ammo-crate-v2-compare.png`.
- **Handed over (2026-11-18, Marcel OK'd):** `~/Desktop/tinfox/PROPS.md`, `props/glb/{barrel,surprise-box,
  ammo-crate,target}.glb` (+ `-preview.png`, `-vs-sheet.png`). The ammo crate copy carries a 90° turn about +Y on its
  root node (the game's box is long along Z); the others are the workspace exports. Brief covers modelFit (`scale` vs
  `footprint`), the barrel's Kenney `colors` override (no effect), the target nodes (tip back `hinge.rotation.x = −π/2`,
  small = board × 0.578, front +Z vs the game's −Z). Wait for `props/report/`.
- **Range target** (`target-range`, target): board Ø 0.90 (16 sides, ring edges at 90/68/48/28 %), hinge on the
  board's bottom back edge at 0.90 m, board 10 cm thick (prompt 5, sheet ~15); 992 tris, 8 colours, IoU 0.95 /
  0.76 side / 0.92. GLB: `hinge` → `board` → `board_centre`; tipping −90° checked clear of the post.

## Tinfox: officer (2026-11-17)

- Sheet `specs/officer/reference/turnaround.png` (Marcel's set), 2.043 mm/px, `add_reference` top_y 45 / floor 926,
  views front 309 / side 797 / back 1339. Guard parts reused (head, hair, sleeves, mittens, belt) + 5 new:
  `torso-coat-hero` (guard jacket chest/collar, brass trim along the collar top + front V, six brass buttons, name
  patch, coat flaring to a 0.55 m hem with a thick lip and an olive inside; epaulettes = smaller olive shoulder caps
  under an orange board shell with a pleated fringe curtain and a brass button, guard pad weights/pre-tilt; 2,336),
  `headwear-cap-peaked-hero` (black band, saucer crown sheared up at the front only, so its back stays over the
  hair; black peak; brass badge on the crown front, leaning forward with it (Marcel: lower, other angle); 416), `face-moustache-hero` (handlebar: tapering sweep with a callable profile,
  tips curling up; 248), `legs-trousers-slim-hero` (slim inside the coat so the thighs clear the skirt; 552),
  `feet-boots-tall-hero` (guard foot + sole, straight shaft to 0.395 with a rim, just under the knee; 936).
- Colours: as the guard but `dark` → 54 (black belt and soles, like the sheet). 9 colours (mouth `special`).
- 7,322 tris (soft: > 7,000; head group 2,214 > 2,000), validate 0 hard. IoU unfitted 0.82/0.85/0.83 → fitted
  0.84/0.86/0.84 (score 0.778; torso narrower 0.92 → 0.82 at the top, sleeves 1.15–1.2, gloves 1.22–1.32, head a
  little narrower at the top). 18 clips, floor/contact ok (stride walk 1.58–1.70 m/s), export ok (validator 0/0).
- Pose test: the coat front follows the lifted thigh (skirt weights) and opens like a vent in walk/run/crouch;
  findings are the guard's seam categories plus coat hem vs boot tops 6–7 cm (walk/run/jump/crouch_walk) and coat
  vs thighs in crouch 6.7 cm; in the frames it reads as a coat.

## Tinfox: stride (2026-11-17)

- Marcel (in the game): run takes very big steps, walk looks like moonwalking. Measured: KayKit's run on hero-m legs
  (1.95× KayKit's) = planted foot 6.4 m/s, 2.6 m steps (a sprint; the game plays run at `speed / 5` → 0.76× at
  3.8 m/s); walk 1.5 m/s on average but 2.5 m/s after heel strike, 1.1 m/s before toe-off.
- **`archetypes.<name>.clip_stride`** (`{clip: m/s}`, root STYLE.md §8 ↔ core.json `animations.stride`; tinfox
  `hero-m`: walk 1.6, run 4.0, the game's guard speeds): `anim.bake_stride`, run in `apply_animations` after the
  floor clamp. Stance = ankle or toe joint within 3 cm of its lowest (the longest run); the planted ankle moves
  linearly at the speed, the swing is scaled about the stance centre by the same factor (run 0.62, walk ≈ 1.0),
  hips raised where the planted leg would fold (run up to 8 cm; without it the shorter run stride squatted),
  two-bone IK towards the clip's knee, foot orientation kept. Report `clips.<clip>.stride` incl. the measured
  planted speed after baking (walk 1.58–1.70, run 4.00–4.03 m/s). Contact first read on the raw clip: the left heel
  dips below the floor at heel strike (before the clamp) → asymmetric stances; hence after the clamp.
- Gotcha: after resetting the pose, `frame_set(f)` on the current frame doesn't re-evaluate the action (frame 0 read
  as the rest pose) → `frame_set(f0 - 1)` first.
- Test `tests/test_stride.py` (doc sync, guard end-to-end). 84 tests. Sent: `GUARD-UPDATE-3.md` (guard sha
  `56189789…`, rifle guard `291836f8…`, side views `characters/glb/stride-old-new.png`).

## Fit to the reference (2026-11-17, Marcel: "go ahead with the automatic fitting loop")

- **`fit_to_reference(name, apply=True)`** (MCP tool; `server/tools/qa.py`, job `jobs/fit_reference.py`, numpy core
  `jobs/lib/fit.py`, core.json `fit` ↔ STYLE.md §7b): no part script changes. Body regions (`head`, `torso`, `arms`,
  `hands`, `legs`, `feet`) get a width and a depth scale curve (factors at start/middle/end of the region's axis,
  bounds 0.75–1.35) → `spec.fit`, applied by `assemble` to the joined rest mesh (stats `fit_verts`). Score per
  view over the union of outlines: 0.4 × silhouette IoU + 0.6 × colour-class agreement (sheet pixels → nearest
  palette colour of the character in Lab, lightness ×0.5; colours < 14 apart merge) − smoothness penalty.
  Coordinate descent on log factors (0.08/0.04/0.02) + the comparison arm angle (→ `spec.compare.arms_down_deg`).
  The tool assembles without `fit` into a temp blend, fits, saves, re-assembles, runs `compare_reference`.
  ~300 evaluations, ~20 s (Workbench, flat ID colours via a byte colour attribute written with `color_srgb`:
  plain `color` is treated as linear and the IDs drift).
- **Kept as modelled:** `spec.compare.fit_exclude` (guard: `["feet"]`, the boots are smaller than the sheet on
  purpose); a region end that `meets` an excluded region stays at 1.0 (first run: trousers widened past the
  locked boot cuffs).
- **Guard:** score 0.689 → 0.705; IoU front/side/back 0.69/0.75/0.68 → 0.80/0.77/0.79. Fit: torso width
  1.04 → 1.17 upwards (V), depth 1.13 → 1.04; sleeves 1.2× thicker; gloves 1.2×; thighs 1.13× deeper; head
  slightly narrower at the top; arms_down 69°. Animates (floor/contact ok), validate 0 hard, export ok.
- **Other characters (report only):** knight 0.643 → 0.663, rogue 0.600 → 0.642 (would widen the hood 30 %: Marcel
  had it pulled in), villager 0.682 → 0.721, dwarf 0.679 → 0.724.
- Tests `tests/test_fit.py` (units in a Blender subprocess: the server venv has no numpy; doc sync; guard
  end-to-end). 80 tests pass.

## Tinfox: game replies (read 2026-11-18)

- **Pistol** (`PISTOL-REPLY.md`): in the game (`ArtSet.weapons`); `grip` → hand origin (Tin Fox figures: `native`,
  no transform), `muzzle` = flash position (0.0000 m off). First person converts our frame to Kenney's. Nothing to
  do; its wish (an SD pistol) was already delivered with weapons 2.
- **Weapons 2** (`WEAPONS-REPLY.md`): all six in, unchanged; guns sit right standing/crouched, flashes on the
  rings, sniper stock clears the face. Pickups spin 0.45 m up and are scaled in the game (clips 1.6, grenade 2,
  SD 0.8, SMG 0.9, sniper 0.75). `grip_l` not used (left hand lands 0.35 / 0.48 m from it; per-weapon 2H clips
  possible, no priority). Magazine colours: fine as they are (closes that open point). Nothing to do.
- **Officer** (`OFFICER-REPORT.md`, `characters/report/ofc-*`): firing standing/crouched fine. **Needs work: the
  coat front in `run`** (and `crouch_walk`, low priority: the game never plays it): with skirt `follow` 1.0 the
  front panels lift level with the thigh as a rigid plank, the other panel shows through it, and the thigh cuts
  through the coat (diagonal tear across the buttons). Their suggestion: front panels follow the thigh about half
  (vent opening, hem stays below the knee), coat surface pushed out over the thigh's widest point, panels never in
  the same space. **Design call for Marcel:** at 7 m he reads as a guard variant (suggested: darker coat or cap
  crown, brighter/larger brass, orange in collar or cap band). Note: the game scales every figure to 1.9 m by its
  bounding box (officer 1.856 m with cap → drawn 2 % larger). Corrected by the worker reply (2026-11-19): heights are per body shape.

- **Officer update 1 sent (2026-11-18, Marcel: fix the coat + what makes sense of the colour ideas):**
  `torso-coat-hero` v2: closed body down to the belt, the skirt an open `P.shell` with a 1.2 cm front slit; new
  `P.skirt` part override of `skinning.skirt` (+ `centre_width_front`, front vertices only) → coat
  `{"follow": 0.6, "full_at": 1.0, "centre_width_front": 0.01}`: each front panel follows its own thigh, ramping to
  0.6 at the hem. Skirt weights now treat small separate pieces (< 12 cm diagonal: buttons) as one (their centre's
  weights); first try at 8 cm missed the buttons (8.6 cm) and they smeared. Lower buttons moved onto the left panel
  (x 0.022). Colours: kept the sheet (coat/cap olive, black band): tinfox palette cell 10 → bright brass `#DAA645`
  (sampled off the officer sheet's buttons), officer `metal` 43 → 10 (8 colours now), buttons r 0.026 → 0.03, cap
  badge 15 % larger. 7,526 tris, IoU 0.84/0.86/0.84, 18 clips, export ok. `OFFICER-UPDATE-1.md` + GLB (sha
  `d4ee1b26…`) + `officer-run.png`, `officer-crouch-walk.png`, `officer-preview.png`. Replies archived.

- **Props 1 confirmed by the game (2026-11-18, `_archive/PROPS-REPLY.md`, `props/report/p1-*`):** all four in
  (`ArtSet.props`, checksums match). Barrel and surprise box `scale` 1, crate `footprint` (× 0.87); the barrel's
  collider was fitted to the model with `?art=tinfox` (0.56 × 0.90 × 0.56; Marcel's choice). Target: the game turns it
  180°, moves `hinge` to the sim's height (0.89–0.90 m), scales `board` by radius / 0.45, tips it with
  `hinge.rotation.x`; `board_centre` unused. Explosion, breaking, pop-back and tipping all fine. Nothing to change.
  Next from the game: the cover and depot kit (`COVER-AND-DEPOT.md`) as Marcel's sheets 05–20 come in.

- **Officer update 1 confirmed (2026-11-18, `_archive/OFFICER-UPDATE-1-REPLY.md`, `characters/report/ofc-u1-*`):**
  drop-in, no code change. In `run` the panels follow the thigh part way, the slit opens like a coat, no tear, buttons
  whole; crouch walk fine on our strip. At 7 m the brass reads as gold points, he reads as a different figure but
  still "an olive enemy" at a glance: darker coat left to Marcel after playing. No clipping vs pistol/arms/epaulettes.

- **Console + colours confirmed (2026-11-18, `_archive/CONSOLE-AND-COLOURS-REPLY.md`, `props/report/b3-*`,
  `characters/report/col-*`):** all three GLBs in (checksums match). Console `scale` 1 on its box; the game turned the
  depot's console and the lab terminal 180° in the level (both faced the wall; Kenney's hid it); reads at 3.5 m,
  destroyed = debris burst, no broken version needed. At 7 m guard / officer / rifle guard read as three enemies
  (grey vest strongest; the two olives moderate but clear); at 3 m the guns still show on the grey vest. Nothing to
  change; the game waits for 10, 11, 16–20. New on the Desktop (unread here yet): `MISSING.md` (what still uses
  Kenney/code boxes, in the game's order) and `PICKUPS-AND-POWERUPS.md` (batch 3: pickups/power-ups 21–29 + the last
  two depot props, sheets via prompts 21–31).

## Tinfox: cover kit (2026-11-18)

- Sheets 05–20 copied to `specs/<name>/reference/sheet.png`. View boxes per sheet: scratch `boxes.py` idea (non-
  background columns); sizes from the game's box, not the sheet: per-axis cm/px (across from the width, up from the height).
- **Kit helpers** `workspace/tinfox/props/_kit.py` (`run.py` now pastes any `# @include <file>.py`): `pbox` = one closed
  box with recessed chamfered panels per face (34 tris a face; `ch=0` plain rectangle, 18), `cap` = bevelled corner
  cap (4-point ring; `wedge=True` a 3-point ring whose diagonal is buried in the box, ends read as 45° cuts).
  The ≤ 400 budget rules out chamfered lofts per detail: details are boxes/frustums, panels are recesses in the body.
- Palette (tinfox STYLE.md §4 ↔ style.json): 30 dark olive `#4D5130`, 7 kit dark grey `#464646`, 26 khaki `#78723A`.
- Built: `crate` (376 tris, IoU 0.93–0.95), `crate-tall` (384; 2 × 2 panels + latches front/back/top, ends plain
  recess; 0.88–0.95), `cargo` (388; doors on −X only, as the sheet's top view; 0.91/0.93/top 0.74), `barrel-storage`
  (388, round Ø 0.65, 12 sides; 0.93–0.96). Bounding boxes exact, validator 0/0. Handed over: `COVER.md` + GLBs,
  previews, vs-sheet in `props/glb/`.
- **Depot batch 2** (09, 12, 13, 15): helpers `workspace/tinfox/props/_depot.py` (`slab` = chamfered prism along an
  axis with bevelled ends, `bx` box in cm, `prism_x2`, `bolt` (hex or square), `annulus_y`). Scale per axis from the
  game box (grid tool: scratch `grid2.py`, a cm grid over one view box). `locker` (644 tris; raised doors with
  dark-olive walls as the groove line, vents, plates, handles, rivets; IoU 0.80/0.86/0.85), `desk` (596; pedestal +X,
  panel leg −X, details off the long sides' middle for the stretched uses; 0.78/0.92/0.68), `terminal` (1,352; cheeks
  flaring to ±45 beside the slanted desk give the 0.90 box width, buttons placed in the desk's slope frame `on_desk`;
  0.82/0.94/0.76), `bunk-bed` (780 after trimming from 916: square bolts, plain bottom caps, cheaper blankets;
  head end −Y = glTF +Z, ladder −X, frame shifted 2.75 cm +X so the ladder fits the 0.99 box; 0.66/0.86/0.71).
  Lower IoU than the cover: the sheets aren't drawn at the box proportions. Palette: 32 → screen blue `#47C3F1`,
  57 → screen highlight `#B1FAFD` (both unused). Handed over: `DEPOT.md` + GLBs, previews, vs-sheet.
- **Console** (14, `console-depot`, 1,488 tris after trimming from 1,948: no screws, two-ring keys, 5-sided cables,
  fewer ring segments): base with grooved panels, slanted desk across the full width (`on_desk` keys, levers,
  big button), housing overhanging the desk's back edge (first try sat it at the desk's middle and hid the back
  key row), radar screen in a striped hazard frame, side screens, corner caps, vents, antenna light, three cables
  into a floor plate at +X. Terminal colours, no new cells. IoU 0.52/0.73/0.60 (sheet drawn taller than the box).
  Measuring grids `workspace/tinfox/props/console/grid_*.png`. Handed over: `CONSOLE.md`.
- **Depot rest** (10, 11, 16–20; parts `shelf-depot`, `cabinet-depot`, `chair-office-depot`, `chair-depot`,
  `table-mess-depot`, `armchair-depot`, `drawers-depot`; specs `shelf`, `cabinet`, `office-chair`, `chair`,
  `mess-table`, `armchair`, `side-table`): 788 / 564 / 644 / 616 / 780 / 536 / 664 tris, boxes exact, validator 0/0.
  Palette cell 6 → cabinet grey `#A5A5A8` (sampled off sheet 11). Shelf: supplies on the shelves are part of the
  mesh, bolts on the deck fronts only (the ends' bolts cost 240 tris). Office chair: five-star base, olive wings stand
  forward of the black backrest core (front view wins over the side view, which draws them behind). Mess table: the
  sheet is drawn ~1.0 m tall at 2.5 m, the box is 0.74 incl. the mug → top at 0.63 m (asked the game whether to drop
  the mug and tray); its sheet's top view is turned 90°, so the spec compares only front and side. Sheet views here
  are mostly not at box proportions: per-axis cm/px (across from the width, up from the height, deep from the side
  view's width). Handed over: `DEPOT-REST.md` (game file names from `MISSING.md`, e.g. `storage-cabinet.glb`).

- **Alarm panel** (32, `panel-alarm`, spec `alarm-panel`, world): 0.50 × 0.70 × 0.16 m exact, 392 tris (limit 400).
  Pieces without a parent anchor give the game's named nodes `button` and `lamp` (root nodes, origin at the prop
  origin), `spec.materials` gives them `M_Button` / `M_Lamp`. The sheet's clear dome is left out (opaque it would hide
  the flashing lamp; offered as `M_Dome`); beacon elliptical to fit the 16 cm depth; yellow = cell 42. Sheet drawn
  2.4× deeper than the box (IoU front 0.79, side/top ~0.4). Handed over: `ALARM-PANEL.md`.

## Tinfox: pickups, power-ups, chest, dish (batch 3, 2026-11-18)

- Sheets 21–31 → `specs/<name>/reference/sheet.png` (keycard sheet in `keycard-red`, shared by `keycard-blue`). Parts
  in `workspace/tinfox/props/`: `powerup-boots|shield|blast|spring|refill|potion`, `pickup-medkit|vest|keycard`,
  `chest-depot`, `dish-depot`. Pickups ≤ 600 tris (436–588), chest 564, dish 860. Measuring: scratch grid tool
  (cm grid over a view box) as before.
- Where the game gives an exact size (medkit, vest, keycard, chest, dish) the script builds in the sheet's
  proportions and ends with a per-axis scale to the box (exact bbox); power-ups are uniform at ~0.40 m.
  Medkit comes out flatter (0.22 incl. handle), vest half the drawn depth (0.16; offered 0.22), dish built to the
  tall 1.38 × 4.34 × 2.08 box (tall mast, 1.38 m dish, deep pad) instead of the sheet's stubby proportions (offered).
- **`spec.materials`** (new, root STYLE.md §9b ↔ core.json `props.split_materials`): `{name: [roles]}` → those faces
  get a named copy of the palette material in `assemble_prop` (`split_materials`), `validate` allows exactly those
  extra materials. Used by the bubble shield (`{"M_Bubble": ["special"]}`, the game makes it translucent).
- Viewer `?translucent=<material>` (35 % opacity) for previews of such props.
- Palette (tinfox STYLE.md §4 ↔ style.json, all unused before): 11 keycard red, 14 keycard blue, 15 purple,
  27 green, 31 sky blue, 34 vest steel blue, 36 lilac.
- Facet-following decals: the shrink ray's arrow puts every vertex 0.8 cm off the 12-gon belly (pieces split where
  facets fold); a flat plate stuck out 2–3 cm at its ends. Concave shapes (hearts, stars, bursts) are two overlapping
  convex prisms or centre-fan caps; overlapping halves must not share a vertex (merge → non-manifold).

## Tinfox: hero-f + worker (2026-11-18)

- **`hero-f` template** (tinfox STYLE.md §2a/§7a ↔ style.json, `proportions/hero-f.json` + preview, via the
  `make_template` + `make_mannequin` jobs): read off the worker sheet with `workspace/lib4/grid.py` (grids in
  `workspace/tinfox/worker/`). Scale from the head: the worker's face is drawn as wide as the guard's, so the head
  stays the guard's size and she comes out at 1.70 m to the skull (1.803 mm/px, top_y 105, floor 1048). Chin 1.37,
  hips 0.84 (±0.14), shoulders ±0.22, arm 0.48, ankles 0.12, foot bone 0.24, head 0.28, torso 0.36 × 0.30. Height
  range 1.55–1.85; same `clip_stride` as hero-m.
- **Worker** (`specs/worker`, sheet copied to `specs/worker/reference/turnaround.png`), 9 new parts with suffix
  `-hero-f` (scripts in `workspace/tinfox/parts/`): `head-hero-f` (guard head, softer face: narrower jaw, smaller
  nose, thin arched brows, symmetric smile; built in hero-m coordinates and moved onto the hero-f head joint, 5 %
  narrower), `hair-ponytail-hero-f` (same transform; hair cap, fringe sweeping over the right brow, locks in front of
  the ears, grey band + ponytail), `headwear-hardhat-hero-f` (white dome + crest + wide brim, longer at the front),
  `torso-overalls-hero-f` (shirt collar, placket, breast pocket with flap, name patch with a wrench),
  `arms-sleeves-rolled-hero-f` (rolled cuff at the elbow, bare forearms), `hands-glove-work-hero-f` (bigger mitten,
  flared gauntlet cuff), `legs-overalls-hero-f`, `feet-boots-big-hero-f` (guard boots, sole role `accent` → its own
  brown-grey), `accessory_waist-belt-utility-hero-f` (square silver buckle, two pouches high on the belt at the
  front corners; first placement hung to 0.845 m and cut 8 cm into the lifted thigh).
- Colours: tinfox cell 58 (unused glow cyan) → overall teal `#1B8A85`; skin 1, eyes 9, hair 8 (+ mouth via
  `special`), teal 58, white 49 (hat, patch), brown 46 (gloves, boots), soles 47, belt/pouches 53, metal 51 →
  9 colours (soft, as the guard).
- 5,630 tris (head group 2,362 > 2,000 target), validate 0 hard. IoU unfitted 0.75/0.76/0.75 → fitted
  0.79/0.76/0.78 (score 0.620 → 0.648; torso 1.06–1.1 wider, sleeves/gloves bigger, thighs deeper, head 0.92 at
  the top, arms_down 76°; `fit` copied into `specs/worker/spec.json`). 18 clips, floor/contact ok (walk 1.60–1.67
  m/s planted); pose findings are the guard's seam categories plus pouch vs thigh 4–6 cm in walk/run. Export ok
  (validator 0/0, three.js loads 18 clips, 1.0 MB).

## Tinfox: players (2026-11-18)

- Sheets 05–08 (`~/Desktop/tinfox/characters/sheets/`); prompts say "two bodies, four heads, recoloured suits"
  (slot colours = tinfox cells 33 blue, 17 red, 28 green, 25 yellow; suit = role `primary`).
- **Player 1** (`specs/player-1`, sheet → `specs/player-1/reference/turnaround.png`): the blue sheet is drawn at
  the guard sheet's exact scale and layout (floor 926, centres 321/795/1343, same belt/shoulders/boots) →
  `add_reference` top_y 50 / floor 926 / 1.80 m, guard body parts reused (sleeves, mittens, boots, belt). 4 new
  parts (scripts `workspace/tinfox/parts/`): `head-hero-grin` (guard head with a big open grin: dark D-plate,
  role `eyes`, + white teeth plate, role `secondary`, pushed out over the chin's centre bump), `hair-spiky-hero`
  (short-hair cap made fuller, top 1.835, + 17 broad four-sided tufts: fringe up/forward, crown, sides, nape),
  `torso-suit-hero` (guard jacket body; white pad stripes, white lines from under the pads to the belt front and
  back, white name patch), `legs-trousers-stripe-hero` (guard trousers + white stripe on the outer front thigh).
  Colours: skin 1, eyes 9, hair 8, primary 33, secondary 49 white, leather 7 dark grey (gloves, boots; sheet
  `#424343`), metal 51 silver buckle, dark 54 (belt). Wolf emblem on the left sleeve left out (GENERATOR.md: skip
  small details).
- 6,000 tris (head group > 2,000 as the guard's), validate 0 hard; IoU 0.75/0.78/0.76 → fitted 0.76/0.79/0.77
  (fit ≈ the guard's, copied into the spec). 18 clips, feet planted (walk 1.58–1.70, run 4.0 m/s); pose-test
  findings are the guard's seam categories. Export ok (validator, three.js loads 18 clips, 1.877 m with hair).
- Gotcha: the first grin's teeth were a 4 mm line: `max()` where the lower edge needed `min()`.
- **Round 1** (Marcel: forehead hair, mouth, neck): grin rebuilt to the sheet (top edge almost straight, corners
  just up, deep U of teeth, thin dark rim; placed with the face's centre-front bump so it doesn't sink into the
  chin); neck jaw-wide (0.09 × 0.085); suit collar a wide open funnel (±0.15, `P.shell` cyclic) with the body
  closed lower round the neck. Hair v2: the mass itself jagged (24 columns, every other one pushed out/up as a
  point, shifting a column per ring → twisted shards; fringe points dip over the forehead) + 4 wide locks on top;
  the cone spikes read as a crown/needles. Hair colour 8 → 46 `#7A4A28` (sheet `#6F3F26`). 6,246 tris (head group
  2,022, soft). Exported again.
- **Round 2** (Marcel: chin weird, suit may change): the guard's jutting chin poked through the front of the
  collar → `torso-suit-hero`: collar rim and the body's top round the neck slope down to the front (back 1.505,
  front 1.42); `head-hero-grin`: jaw narrows in straight planes to a flat chin (±0.06; the guard's round lower face
  showed once the collar opened). Round 3 (Marcel: the suit then covered the collar in front): the collar is a
  band all round again, front rim at 1.465 (above the chest's top edge at 1.43) and set forward to y −0.18 so the
  chin sits just behind it. Exported again. **Marcel: "good!"** (2026-11-18).
- **Player 3** (`specs/player-3`, sheet 07, same scale; views centred 318/789/1333): player 1's body and grin head +
  `hair-short-hero` (dark hair shows under the beanie at the back) + 2 new parts: `face-beard-full-hero` (one
  `P.shell` over the lower face from the head-hero-grin profile, top edge framing the grin and rising to the
  sideburns, tucked under the jaw; moustache strap over the upper lip into the beard; role `accent` → cell 5
  `#6E4630`, sheet `#654630`; 372 tris after thinning from 640: head group hit the 2,600 hard limit),
  `headwear-beanie-hero` (cuff + step + crown, 16 sides, tilted back 12°: cuff bottom 1.71 front / 1.635 back;
  `primary`, so it follows the slot colour; 286). Suit kept as player 1's (the green sheet has no chest lines and
  wider thigh panels: one shared suit, as the prompts intend). primary 28. 6,664 tris (head group 2,440 soft),
  9 colours (soft), validate 0 hard; IoU fitted 0.81/0.79/0.82 (fit narrows the head top to 0.85: the sheet's beanie
  sits lower; torso 1.2× deeper: "broad-shouldered"). 18 clips, nothing below the floor; beard vs collar ≤ 2.9 cm.
  Export ok. **Marcel: "good"** (2026-11-18).
- **Player 2** (`specs/player-2`, sheet 06, 1448 × 1086): same head and belt heights as the worker sheet at
  1.85 mm/px → `add_reference` top_y 78 / floor 997 / 1.70 m, views 250/688/1185; `hero-f` body. Reused: `head-hero-f`
  (mouth `special` 45), `hands-glove-work-hero-f`, `feet-boots-big-hero-f`. New: `torso-suit-hero-f` (fitted suit:
  bust, narrow waist, wide hips; open stand-up collar sloping 1.385 back / 1.345 front, set forward; front seam;
  white name patch; the suit pads at 0.92 × hero-m with white stripes, same weights/pre-tilt, 74°; no chest lines or
  thigh stripes, as the red sheet), `arms-sleeves-suit-hero-f` (cuff at mid-forearm), `legs-suit-hero-f` (slim),
  `accessory_waist-belt-buckle-hero-f` (round silver buckle), `hair-braid-hero-f` (16-column rounded mass,
  diagonal hairline high at the part on her left, a swept lock from the part to the right temple on the hair surface,
  short strands in front of the ears; braid of 7 plaits alternating side to side + white band + tail to ~0.93 m).
  **New rule:** `skeleton.part_blend_bones.hair = ["chest"]` (STYLE.md §9a ↔ core.json): the braid blends head →
  chest between final z 1.40 and 1.30 so it stays on the back (≤ 2.4 cm into back/belt in crouch). Colours: primary
  17, hair 46 (sheet `#753D24`), gloves/boots/soles 53 (sheet `#323232`), 9 colours. 6,042 tris (head group 2,330
  soft). IoU fitted 0.79/0.86/0.79 (fit: arms 85°, torso narrower at the top): the hero-f shoulders (±0.22, from
  the worker) are wider than this sheet's; not changed (worker handed over). 18 clips, export ok. **Marcel: "good"**.
- **Player 4** (`specs/player-4`, sheet 08, 1672 × 941, drawn at the guard's scale): scaled from the head (chin →
  hero-f 1.38): 1.94 mm/px → `add_reference` top_y 50 / floor 925 / 1.70 m, views 313/797/1338. **Suit variant**
  (Marcel: variant, not shared): `torso-suit-stripe-hero-f` (white centre stripe from the collar rim to the belt instead
  of the seam), `arms-sleeves-suit-cuffs-hero-f` (white band out of the cuff), `legs-suit-stripe-hero-f` (white
  outer-thigh stripes). New: `head-hero-f-grin` (head-hero-f + the grin, 9-column plates), `hair-curls-hero-f`
  (rounded mass + ~33 chunky five-sided double pyramids on an ellipsoid round the head, each turned differently),
  `headwear-goggles-hero-f` (two 8-sided cups tilted up 35° on the forehead, silver rim, grey lens = `special` 52,
  dark strap on a tilted ellipse round the curls, low at the back). Head group 2,590 (hard 2,600: curls and goggle
  sides trimmed, grin plates 13 → 9 columns). 6,690 tris, 9 colours. `fit_exclude` + `head` (the fit widened the
  head 1.17× for the curls, stretching the face; curls widened in the part instead). IoU fitted 0.74/0.74/0.76 (suit
  drawn bulkier: torso/arms ~1.2×). 18 clips; hair/torso contact ≤ 2.8 cm. **Colour question:** slot 25 `#8F7F2F`
  reads olive (guard-like); the sheet is `#E5A207` lit; cell 42 `#FBB40C` matches (preview above). **Marcel: the
  brighter one** → primary 42. All four handed over (`PLAYERS.md`).
- **Hip fix** (Marcel: legs should bend at the top to look connected; red and yellow): the suit top's lower front
  and seat stood out as a separate rounded shape over straight leg tubes → `legs-suit(-stripe)-hero-f` v2: upper
  thigh angles 2.6 cm in towards the crotch and a little forward, fuller front and back (ry 0.124 at the hip);
  suit top's hip rings tucked in (front −0.096/−0.088, back 0.124/0.11). Legs/torso overlap up to 7.7 cm in `run`
  (one colour, reads as one suit, like the guard's 10 cm). Both re-exported and re-copied.

## Tinfox: Snowfort kit + practice dummy (2026-11-18)

- Marcel left for the day ("build, commit and push"): built without his look, handed over to the game directly.
  The Desktop folder isn't synced, so the batch (GLBs, previews, both `.md`) is also in the repo: `packs/tinfox/`
  (same layout as `~/Desktop/tinfox`, README lists the batches).
- **Palette:** ten unused tinfox cells → 41 snow, 62 pine green, 60 dark green, 61 mid green, 40 granite, 59 straw,
  0 pale wood, 2 growth rings, 56 window glass, 3 dummy sand (STYLE.md §4 ↔ style.json, palette.png regenerated).
- **Props** (built by three parallel sub-agents; scripts `workspace/tinfox/props/`, specs `specs/<name>/`, measuring
  scripts `workspace/tinfox/snow/boxes.py` (view boxes), `cols.py` (sheet colours)): `pine-tree` (`tree-pine-snow`,
  398 tris), `snowy-bush` (`bush-snowy`, 292), `snowy-rocks` (`rocks-snowy`, 276), `log-pile` (`logs-pile-snow`, 592;
  logs along Y so their ends face the front, flat snow slab), `watchtower` (`tower-watch-snow`, 796; wider than drawn to
  fill the 2.4 m collider), `banner` (`banner-drone`, 200; end caps instead of a round pole in 5 cm), `snow-tractor`
  (`tractor-snow`, 980, blade at +X; 9 colours, soft). All boxes exact from the GLB, validator 0/0. IoU is low for
  snowy props: white snow drops out of the sheet mask against the light grey background (judge by the images).
  Sub-agent tips: big faces meeting a ledge go dark under vertex AO → an extra vertex ring ~3 cm from the edge;
  lofts with rings at the same position merge into non-manifold → offset ≥ 1 mm.
- **Practice dummy** (`specs/practice-dummy`, hero-m, guard rig and 18 clips): new parts `head-dummy-hero` (round
  canvas head, dot eyes, smile), `headwear-cap-hero` (guard cap without antenna, 12 % wider), `torso-dummy-padded-hero`
  (guard body, roll collar dark inside, guard shoulder pads, chest/back pads with stepped target discs, all 100 %
  `chest`; belly cushion), `arms-sleeves-dummy-hero` (elbow pads half/half), `legs-trousers-dummy-hero` (knee pads),
  `accessory_waist-belt-plain-hero`; guard mittens and boots. Suit uses role `armor` (the cap keeps `primary` olive).
  `add_reference` top_y 70 / floor 987 (belt centre 0.962 m at y 497), views 286/757/1247 **with x_range** (without it
  the crops overlap: IoU 0.51/0.21). Fitted (score 0.730 → 0.753, IoU ~0.82/0.85/0.82), 4,912 tris, 8 colours,
  validate clean, pose test = the guard's seam categories, pistol sits in the mitten. First head was a "can": collar
  as wide as the head → head bottom rounder, collar lower and narrower.

## Tinfox: orb blaster + orb refill (2026-11-19)

- Sizes from the game repo's prompts (`tin-wolf/art/weapons/prompts/07-orb-blaster.txt`, `08-orb-refill.txt`; the
  Desktop has only 01–06): "Pelican" ~75 cm → **0.90 m**, refill ~16 cm → **0.19 m** (1.2 × rule). The game calls it
  the grenade launcher: files `grenade-launcher.glb`, `ammo-grenade-launcher.glb` (`tin-wolf/art/MISSING.md` §6).
- Measured with `grid.py` (blaster side 1.233 mm/px, top 1.299 (drawn ~5 % shorter); refill 0.277 mm/px).
- **`launcher-orb`** (spec `orb-blaster`, weapon, scripts `workspace/tinfox/weapons/launcher-orb.py`): shoulder rest
  (orange plate, black pad, two silver rods), boxy body with `//` stripes, window, silver plate, black base + hinge +
  flip-up sight frame, **drum turning about Y** (the sheet's side view: six orbs in black sockets per side, silver
  hub, silver plates over its top; the sheet's front view disagrees, drawing the orbs round the nozzle), grey neck,
  wide orange nozzle (Ø 0.30) with a stepped dark bore, raked rear grip with ribs, trigger guard + orange trigger,
  front handle on a silver bracket. Anchors `grip` (rear handle), `grip_l` (front handle), `muzzle` (nozzle face).
  3,344 tris (soft > 2,500), 7 colours, IoU 0.82 / 0.87 / 0.85. In the guard's hand (`aim_2h`): grip in the mitten,
  shoulder rest just in front of the chin. Gotchas: touching sockets (adjacent orb discs at exactly 2 r) and
  coincident box corners merge into non-manifold edges; scratch finder `nm2.py` idea (run the script through
  `PartBuilder.to_object`, list edges with ≠ 2 faces).
- **`ammo-orb-pack`** (spec `orb-refill`, pickup, `workspace/tinfox/props/ammo-orb-pack.py`): octagonal tray with
  chamfered edges, black feet, three capsule orbs (silver collar, orange band, olive dome) in black sockets, `//`
  stripes on the front (−y), latch tab on the back. 930 tris, 5 colours, IoU 0.96 / 0.93 / 0.95.
- The two sheets draw different orbs (ball Ø 9.4 cm in the drum, capsule Ø 5.3 cm in the tray); asked the game
  whether it wants a separate projectile mesh.

## Export: smaller GLBs (2026-11-19)

- Measured on the guard (0.99 MB): animations ~27 % (121 KB binary + ~145 KB JSON for 18 clips × up to 75 channels),
  vertex data ~0.7 MB (floats: `WEIGHTS_0` 169 KB, `COLOR_0`/`POSITION`/`NORMAL` 127 KB each), palette PNG 1 KB.
- `jobs/lib/glb.py`: `drop_animations(path, keep)` and `prune_static(path)`: a (node, path) at the node's rest value in
  every clip loses its channel everywhere (all scales, most translations: 46 of 75 pairs on the guard); other
  constant channels keep two keys (first/last, so durations stay). Called by `export_glb` after the arms-only strip;
  stats `clips_dropped`, `static_channels`. Root STYLE.md §10 ↔ core.json `export.prune_static_channels`; tinfox
  STYLE.md §10 ↔ style.json `export_clips` (from `tin-wolf/src/render/modelCharacter.ts`). Tests
  `tests/test_glb_prune.py`, `test_export_clips_match`.
- `pack_vertices(path)` (core.json `export.pack_vertex_data`, root STYLE.md §10), skinned meshes only (the game's
  `StaticBatch` copies prop attributes as arrays): `WEIGHTS_0` → normalised ubyte summing to 255 (largest remainder;
  joints whose weight rounds to 0 set to 0, else the validator warns `ACCESSOR_JOINTS_USED_ZERO_WEIGHT`, seen on the
  officer), `COLOR_0` → normalised ubyte VEC3 with byteStride 4, `TEXCOORD_0` → normalised ushort (only inside 0..1).
  Guard 829 → 575 KB. Screenshot diffs can't verify it (the viewer always plays idle: same file twice differs as
  much); checked numerically (errors ≤ 1/510, UV cells unchanged) + side-by-side render. 94 pass.
- `workspace/player-3/character.blend` had been left un-animated (Nov 18 16:58): rebuilt with `run.py player-3 --anim`
  (mesh identical; palette image now the current one, only the unused Snowfort cells differ).

## Heerschar: healer (2026-11-19)

- Sheet `~/Desktop/heerschar-characters/sheets/02-healer.png` → `specs/healer/reference/turnaround.png` (same
  generator set as the wizard; Marcel's). Same pixel scale as the wizard sheet (boots 97 px, floor 920) but the
  figure is drawn ~15 % taller above the boots (chin at 0.93 m vs ~0.80) → **scaled from the head**: chin → chibi
  head joint 0.79 m, 1.853 mm/px, `add_reference` top_y 272 / floor 920 / 1.2 m, views 268 / 668 / 1076 with x ranges.
- Reused: `head-chibi-block`, `arms-sleeves-chibi` (wizard sleeves, gold cuff), `hands-mitten-block`,
  `feet-boots-chibi`. New (scripts `workspace/lib4/parts/`): `torso-robe-healer-chibi` (12 facets with a flat
  front facet, gold hem band, gold V; stole as two `P.shell` strips lying on the facets via a `surf(th, z, out)`
  helper, pointed ends with a gold band and gold crosses; hood as a shell over the shoulders and upper back; rope
  belt with knot and two ends; 980 tris), `hair-bob-block` (closed loft like the villager's bun hair, opening behind
  the ears from 0.925 to 0.995 so they show; swept fringe locks; temple locks over the head's front corners; 412),
  `accessory_waist-herb-pouch-block` (pouch with a gold leaf, round purple potion with a cream cork; 184).
- Palette (lowpoly STYLE.md §4 ↔ style.json): cell 12 → cream `#EFE3C8` (robe), cell 17 → **team red `#A8322A`**
  (the stole, role `secondary`): reserved for team-coloured areas so Heerschar can swap one cell (enemy `#35557D`).
  Colours (8): skin 1, eyes 9, hair 3, cream 12 (also `dark`), team red 17, gold 25, leather 46, potion 36. The leaf
  is gold, not green as drawn (keeps 8 colours).
- 3,012 tris, validate 0 hard (soft: asymmetry from the fringe). IoU 0.81/0.88/0.80 → fitted 0.86/0.90/0.86 (feet
  excluded; arms_down 73°, sleeves slimmer, robe narrower to the hem; `fit` copied into the spec). 8 clips; pose-test
  findings are the robe category (boots through the robe back when a leg kicks back in walk/run/jump, 7–9 cm, as on
  the wizard/villager), pouch vs robe 3.2 cm. Export ok (363 KB, three.js loads 8 clips).
- **Round 1 (Marcel: hair and ears closer to the sheet):** new head `head-chibi-small-ears` (head-chibi-block with
  smaller round ears, lower at z 0.93 between eye and mouth, an 8-sided disc with a shallow bowl, tilted 24° forward;
  the shared head stays as it is for the approved wizard). `hair-bob-block` v2: the hair covers the side of the head
  and the ear pokes through it (on the ear rows the hair's front-most side point hugs the head at 0.84, full width
  again at th 104), so the ear reads against brown hair as on the sheet; the middle rows share their back points
  (one band of big flat facets; staggering them looked knitted); rounder, tucked-under bottom; the fringe is one
  thick `P.shell` coming out of the mass with a zigzag edge of pointed locks + the big swept lock; narrow sideburn
  plates on the head's front corners, wider at the temple. Head group 948 tris, healer 3,304; IoU 0.86/0.90/0.86.
  Round 2 (Marcel: ears stand out way too much, just a hint): ear 2.2 cm deep past the head side (was 4.4), a
  little smaller, the hair hugs at 0.8 so it still shows from the side. Marcel: rest good.
  Round 3 (Marcel's sheet crops: "more like this"): the ear is a flat rounded D-shaped plate lying against the head
  side (y −0.03..+0.05, z 0.89–0.98, 3.5 cm thick, bevelled face with a shallow fold, tilted back 10°), its back edge
  against the hair; the hair opening at the ear rows reaches just behind it (a0 100–102, lip at (0.185, 0.055), so
  the hair wall behind is shallow). From the front only its edge shows; from the side a full ear before the hair.
  Round 4 (Marcel: side has a big gap): the hair is thin at its edge round the ear and bulges only behind it (front-most
  point of the rows 0.87–1.07 at 0.73–0.9 of the radius, full width again at th 112–114, behind the ear); the opening
  edge runs diagonally from the forehead (a0 36 at 1.065) to the ear (a0 72 / 90 / 78 at 0.985 / 0.94 / 0.905), so
  the temple is hair and only a cheek wedge shows in front of the ear; ear 20 % bigger, 1 cm proud of the hair.

## Heerschar: archer (2026-11-19)

- Sheet `~/Desktop/heerschar-characters/sheets/01-archer.png` → `specs/archer/reference/turnaround.png`. Boots 97 px
  as on the wizard/healer sheets, but the head sits lower (chin at y 533, floor 874) → **scaled from the head** (chin →
  0.79 m): 2.317 mm/px, `add_reference` top_y 356 / floor 874 / 1.2 m, views 232 / 590 / 971 with x ranges
  (0–440, 440–775, 775–1160).
- Reused: `head-chibi-small-ears`, `hands-mitten-block`, `legs-pants-chibi` (role `dark`), `feet-boots-low-chibi`,
  `accessory_waist-pouch-small-block`. New (scripts `workspace/lib4/parts/`): `headwear-hood-round-block` (one closed
  loft like the rogue's hood but a round roomy dome, ±0.35 at the cheeks, back 13 cm behind the head, all team red
  inside and out so the swap covers it; 262 tris), `hair-fringe-hood-block` (hair-short cap + a thick fringe sheet of
  nine chunky locks swept forward + side locks to the cheeks; 302), `torso-jerkin-cape-chibi` (green tunic with a short
  slit; leather jerkin as an open `P.shell` with a green strip down the front; belt + big square gold buckle; dark
  strap left shoulder → right hip; team-red capelet as a closed loft, higher at the front, gold clasp; 968),
  `arms-sleeves-cuffed-chibi` (slim sleeves with a wide two-step cloth cuff; 344), `accessory_back-quiver-bolts-block`
  (8-sided tube across the back over the cape, two leather bands, three bolts with crossed cream fins; 224).
- Palette (lowpoly STYLE.md §4 ↔ style.json): cell 26 → moss green `#A0A254` (tunic, sleeves). Colours: skin 1, eyes
  9, hair 46, green 26, team red 17 (`secondary`: hood + cape), dark brown 5 (`dark`: trousers, strap, quiver), leather
  46 (jerkin, belt, boots, pouch), gold 25, cream 12 (`special`: fletching) → 9 on the body (soft); crossbow adds
  metal 52.
- **Crossbow as its own GLB** (README point 2; spec `specs/crossbow`, prop `crossbow-archer` in
  `styles/lowpoly/props/`, script `workspace/lib4/props/crossbow-archer.py`): weapon prop, Blender +X forward / +Z up
  → glTF +X forward / +Y up, grip at the origin, `muzzle` at the bolt tip (0.49, 0, 0.05 Blender). 0.74 m, 326 tris.
  **Marcel (round 1): the hand holds it further towards the bow** → grip 15 cm in front of the gold band, the stock
  behind the band shortened (× 0.4) so the butt stays 0.25 m behind the hand.
  **Round 2 (Marcel: ears stand out too much, show ~half):** the hood's opening edge comes in to x 0.248 on the ear
  rows (z 0.92, 1.0; was ~0.262), so its rim covers the outer half of each ear; the shared head stays as it is. **Axis: the slot's +X, not +Y as the README says:** KayKit's own
  `2H_Crossbow` (measured on `heerschar/public/models/kaykit/Rogue_Hooded.glb`) lies along `handslot.r`'s +X (butt
  −0.38, bow +1.06, limbs ±Z, +Y up), and in KayKit's `Ranged_2H_Aiming`/`Shoot` the slot's +X points forward on our
  rig. Checked by rendering the archer in those raw clips with the crossbow on the slot
  (`workspace/archer/renders/crossbow_in_hand.png`: level and forward). **Known:** in idle/walk the crossbow hangs
  from the hand along the forearm like KayKit's; on the short chibi arms the bow tips reach 3–18 cm above the floor
  and the bolt tip 7 cm below it in `idle` (was 20 cm before round 1). In KayKit's 2H aim/shoot the butt sits 5–6 cm
  behind the right shoulder (the clip holds the hands close to the body); a full-length stock at the new grip came out
  15 cm. Measuring script idea: scratch `butt.py`, rendering `inhand.py` (crossbow on the slot in the raw KayKit clips). New lowpoly budget row `weapon` 500 / 800
  (STYLE.md §3 ↔ style.json); `tests/test_props.py` now checks the "no weapon budget" refusal on `clean`.
- 3,464 tris (target 3,500), validate 0 hard. IoU 0.88/0.85/0.88 → fitted 0.89/0.87/0.88 (score 0.748 → 0.768; feet
  excluded; head a little wider at the bottom, torso shallower towards the top, arms_down 68°; `fit` in the spec).
  8 clips; pose-test findings are the robe/tunic categories (boots through the tunic back in walk/run/jump 5–7 cm,
  hood vs cape in `die` 5 cm). Export ok (399 KB; crossbow 24 KB).
- **Handed over with the healer** (2026-11-19): `~/Desktop/heerschar-characters/HEALER-AND-ARCHER.md` + `glb/`
  (three GLBs, previews, vs-sheet). Checked in three.js the game's way (Heerschar's `Knight.glb` Adventurers clips,
  `gpgClips` filtering, crossbow GLB on `handslot.r`): level and forward in `2H_Ranged_Aiming`/`Shoot`, idle bolt tip
  4 cm below the floor. **Heerschar's `GPG_PROP_AXIS`** (turns `handslot.r` −90° about X in every gpg clip, for the
  wizard's in-mesh staff) rolls the crossbow onto its side: the brief asks to apply it to the wizard only. Also
  noted: `recolor.ts` assumes KayKit's 8 × 4 atlas; the gpg palette's cell 17 is `[1, 2]` with 8 rows.

## Heerschar: team colour on the knight and wizard (2026-11-20)

- Game reply (`HEALER-AND-ARCHER-REPLY.md`, branch `test/gpg-squad`): healer and archer in for both teams, cell
  `[1, 2]` swap with `rows: 8` works, crossbow on `handslot.r` level in aim (the shoot clip turns it ~40° right: the
  clip, KayKit's archer does the same), smoke from `muzzle`, `GPG_PROP_AXIS` only for `PROP_TURNED` (the wizard).
  Asked for the team cell on the wizard and the knight.
- **Knight:** `primary` 33 → 17 (tabard + shield face); crest stays red 16. **Wizard (Marcel: option A, robe + hat):**
  `primary` 38 → 17, `dark` 37 → 53 (insides dark grey, fits red and blue); re-approved by Marcel (new spec hash,
  part hashes unchanged). Option B (gold trim only) was too small to tell the teams apart. Options sheet
  `workspace/_team/team_options.png`, `wizard_team.png`.
- Handed over: `KNIGHT-AND-WIZARD-TEAM.md` + `glb/character-knight-lowpoly.glb` (`16c1dabb…`), `glb/character-wizard.glb`
  (`974629bc…`), `knight-team.png`, `wizard-team.png`. Wait for its reply.

## Heerschar: shieldbearer (2026-11-20)

- Sheet 03 → `specs/shieldbearer/reference/turnaround.png`; scaled from the head (chin y 540 → 0.79 m): 2.365 mm/px,
  `add_reference` top_y 367 / floor 874 / 1.2 m, views 222 / 534 / 857 (x ranges 0–415, 415–660, 660–1055).
- New parts (`workspace/lib4/parts/`): `head-chibi-flat-mouth` (small-ears head, short straight mouth),
  `headwear-helmet-sallet-block` (knight dome + cheek/neck guard, no gold/crest, ridge over the top, V brow lip, side
  discs; covers ears), `torso-tabard-panels-chibi` (dark padded body continuing as a skirt; team tabard as front and
  back `P.shell` panels ±62° with dark edges, front split below the belt; brown belt, square steel buckle),
  `arms-pauldrons-layered-chibi` (dark sleeves, steel bracer, two-plate pauldron), `feet-boots-greaves-chibi`.
  Reused: `hands-mitten-block`, `legs-pants-chibi`. Colours (6): skin 1, eyes 9, metal 51, team 17, dark 53, brown 5.
- 3,784 tris (target 3,500; head group 1,064). IoU fitted 0.905 / 0.88 / 0.904 (arms 1.2× thicker, torso 1.1×
  wider, head 0.9 narrower at the bottom; feet excluded; `fit` in the spec). 8 clips; pose findings = the robe
  category (boots through the tabard back in walk/run). Export 420 KB, validator 0/0.
- **Props in the hand slot's frame:** new prop types `melee` (`grip`, `tip`; tip above the grip) and `shield`
  (`grip`), root STYLE.md §9b ↔ core.json: modelled upright (+Z = glTF +Y), face −Y (glTF +Z), KayKit's convention
  measured on `Knight.glb` (`1H_Sword` along `handslot.r` +Y, `Rectangle_Shield` along `handslot.l` +Y facing +Z).
  `sword-shieldbearer` (0.64 m, 154 tris), `shield-tower-shieldbearer` (0.44 × 0.78 m, 476 tris, board on team cell
  17); both 0.8 × the sheet. Prop dev loop for lowpoly: `workspace/lib4/props/run.py <spec> [--build] [--export]`.
  In-hand check in KayKit's Idle / Walking_A / 1H_Melee_Attack_Chop / Block_Attack (scratch `inhand2.py` idea:
  props placed on the slot bones' matrices): shield outward in idle, in front in block, sword upright in the chop.
- Handed over: `SHIELDBEARER.md` + `glb/character-shieldbearer.glb` (`e4a0108b…`), `prop-sword-shieldbearer.glb`
  (`e1ff13b5…`), `prop-shield-tower.glb` (`3ad40814…`) + previews. Possible polish: back panel a bit narrower (sheet
  shows more dark grey at the sides from behind).

## Heerschar: berserker (2026-11-20)

- Sheet 04 → `specs/berserker/reference/turnaround.png`. Chin hidden by the beard → **scaled from the eyes** (eye
  centre z 0.965 on the chibi head, row 444; floor 887): 2.178 mm/px (≈ the wizard's), `add_reference` top_y 336 /
  floor 887 / 1.2 m, views 232 / 575 / 940 (x ranges 0–440, 440–745, 745–1135; side centre on the body, not the bbox).
- New parts (`workspace/lib4/parts/`): `head-chibi-grin-fierce` (flat-mouth head + angry hair-colour brows, open dark
  D grin with a white top row and two fangs, two war-paint stripes per cheek on team cell 17 running onto the cheek
  facet; 540), `hair-mane-wild-block` (core cap thin at the front, low at the nape + 27 broad flat 4-sided tufts
  flowing up/back, sides flaring out, a widow's-peak V; 548), `face-beard-braid-block` (shell framing the grin down to
  a point at 0.685, moustache strap, steel ring + braided tuft; ~330), `torso-bare-kilt-chibi` (bare chest with pec
  slabs, crossed straps front and back, steel ring, belt + G buckle, pouches with flaps, team kilt with a pleat-point
  hem, fur mantle with a jagged edge), `arms-bare-bracers-chibi` (bare arms, leather bracer + steel plate on the
  outside, fur tuft over each shoulder), `feet-boots-fur-chibi` (low-boot foot, 12-sided cream fur cuff with a jagged
  edge). Reused: `hands-mitten-block`, `legs-pants-chibi`.
- Palette: lowpoly cell 6 → grey-brown fur `#9A806C` (STYLE.md §4 ↔ style.json). Colours: skin 1, eyes 9, hair 20,
  team 17 (kilt + war paint), fur 6, cream 12 (teeth, boot fur), leather 46, dark brown 5 (straps, belt, trousers),
  steel 51 → 9 (soft, like the wizard/archer).
- 3,984 tris (hard 4,000; trimmed from 4,380: 4-point strap profile, plain pouch flaps, fewer kilt/cuff/arm rings,
  12-column mantle); head group 1,360 (soft > 1,000, hard 1,400). IoU fitted 0.89 / 0.86 / 0.88 (torso 0.85 narrower,
  head/mane 1.1 deeper, arms_down 68°; `fit` in the spec). 8 clips; pose findings = the robe category (fur cuff
  through the kilt when a leg kicks back in walk/run/jump; kilt hem raised 1.5 cm and cuff lowered 1 cm for the
  sheet's gap). Export ok.
- **Axes** (`axe-berserker-r`, `axe-berserker-l`, `melee`, `workspace/lib4/props/`): 0.67 m (0.8 × the sheet, like the
  sword), 300 tris each, grip below the leather wraps, `tip` at the blade's edge. **Measured on KayKit's
  `Barbarian.glb`:** `1H_Axe` on `handslot.r` and `1H_Axe_Offhand` on `handslot.l` both run along the slot's +Y,
  but the right blade points to the slot's +X and the offhand blade to −X → two files (left = right turned 180° about
  the haft; `SIDE` in the script). Checked in three.js with KayKit's raw `Idle_A` and `Melee_Dualwield_Attack_Chop`
  (hips × 0.7085): `workspace/berserker/inhand/dualcheck.mjs` (copy into `node/` to run; three.js strips dots from
  node names: `handslotr`).

## Heerschar: knight update (2026-11-20)

- Game's reply to the team cell (`KNIGHT-AND-WIZARD-TEAM-REPLY.md`): both drop in on both teams; asked about the red
  crest on the blue knight, a hero mark, and the knight's in-mesh sword (no swing trail).
- **Marcel:** crest → team cell (knight `secondary` 16 → 17; the crest is the only `secondary` face); hero marked in
  code by the game (no hero cell); sword + shield as separate props. Knight spec: hand slots empty, `hide_slots` [];
  3,490 tris, re-animated, exported.
- Props `sword-knight` (melee, 214 tris) and `shield-round-knight` (shield, 260, board on cell 17) in
  `workspace/lib4/props/`: the old part scripts' geometry with the chibi hand-slot position hard-coded (props get no
  landmarks) and one transform of all faces into the slot frame (sword: 180° about X; shield: T-pose face +Z → −Y,
  forearm X → +Z). Checked with KayKit's raw `Idle_A`, `Melee_1H_Attack_Chop`, `Melee_Block_Attack`
  (`workspace/berserker/inhand/inhandcheck.mjs`, `PLAN` env = clips and times; copy into `node/` to run):
  `workspace/knight-lowpoly/inhand/props_in_kaykit_clips.png`.

## Heerschar: shaman (2026-11-20, v1, awaiting Marcel)

- Sheet 05 → `specs/shaman/reference/turnaround.png`; scaled from the head (chin y 528 → 0.79 m): 2.073 mm/px (boots
  96 px = 0.20 m, as the chibi's), `add_reference` top_y 330 / floor 909 / 1.2 m, views 254 / 640 / 1050 (x ranges
  0–495, 495–815, 815–1265).
- New parts (`workspace/lib4/parts/`): `headwear-mask-antlers-block` (bone mask shell over the upper face following the
  head's facets, standing off the brow; oval dark eye holes; red paint stripe + two cheek stripes per side; corner
  sockets; antlers as 5-sided lofts, beam to a fork with inner/top/outer tines; 544), `hair-shaggy-mask-block` (big
  core ±0.31 / back 0.34, front hidden under the mask, + ~19 flat locks hanging down; 408),
  `torso-robe-shaman-chibi` (20 facets, ragged hem with points to 0.10, lapels, healer hood, cord with seven teeth,
  thick rope belt with knot and two knotted ends; 1,050), `arms-sleeves-feathers-chibi` (wide sleeves + a fan of four
  rust feathers per shoulder), `feet-wraps-chibi` (cream cloth foot with slanted wrap bands; 384),
  `accessory_waist-pouch-side-block` (pouch at 55° on the wearer's left). Reused: `head-chibi-flat-mouth`,
  `hands-mitten-block`, `legs-pants-chibi`.
- **Shoulder feathers:** faces towards ±Y (the hanging arm turns about Y, so they stay broad from the front; first
  try lay them round the arm → edge-on), turned ±40° so the side view shows them too, rooted at the shoulder joint and
  pinned to `upperarm.l` (`P.set_bone`); without the pin the shoulder joint blend gave them to the chest and they stood
  up beside the head.
- Palette (lowpoly STYLE.md §4 ↔ style.json, all unused before): 4 antler tan `#D4AF7E`, 8 hair grey-brown `#654D42`,
  35 robe dusk blue `#3E4A6E` (enemy-only, so a fixed cell, not team cell 17). Colours (8): skin 1, eyes 9, hair/
  trousers/insides 8, robe 35, bone/teeth/wraps 12, antlers/rope 4, paint 11, feathers/pouch 45.
- 3,846 tris (soft > 3,500), head group 1,288 (soft > 1,000). IoU fitted 0.78 / 0.79 / 0.77 (head narrower at the
  chin, wider at the antlers; `fit` in the spec). 8 clips, nothing below the floor. Pose findings: the robe category,
  deeper than the healer's (the hem hangs lower): foot wraps through the robe's back when a leg kicks back 14–15 cm in
  walk/run/jump; pouch 4 cm into thigh/robe in walk/run. Export 434 KB.
- **Totem staff** (`staff-totem-shaman`, `melee`, `workspace/lib4/props/`): 0.92 m (0.8 × sheet), 598 tris (soft >
  500), crooked 6-sided shaft, grip = the cream wrap (origin), tan wrap under the head, Y fork, skull facing −Y
  (glTF +Z) with dark sockets and teeth, cords + gold beads + rust feathers; `tip` at the skull centre (spell origin).
  Checked with Heerschar's `Knight.glb` clips (KayKit's 2H_Staff also runs along the slot's +Y): upright in
  `Spellcast_Raise`/`Spellcasting`, held forward in `Idle`/`Spellcast_Shoot`.

## RTS: style + man-at-arms (2026-11-30, v1, awaiting Marcel)

- Marcel's `prompt.md` (tower defense, late-90s RTS look): style `rts`, archetypes `soldier-m` (+ villagers later),
  KayKit rig, weapons as their own props, team areas on one cell. Prompts per unit written to `~/Desktop/aoe-prompts/`;
  the first sheet came back too detailed (mail rings, quilting) → prompts ask for a ~1,500-polygon look, flat colour
  areas, no patterns; second sheet → `specs/man-at-arms/reference/turnaround.png`.
- **`styles/rts/`** (STYLE.md ↔ style.json, palette.png, `proportions/soldier-m.json` + preview; root STYLE.md table):
  surface `painted`, texture 512², unlit, smooth by angle; budget 1,500–3,000 (hard 3,500), head 700 / 1,000.
  `soldier-m` from the sheet at 1.867 mm/px (floor 1036, skull 1.80 under the helmet; shoulders ±0.21, hips 0.93 ±0.13,
  arm 0.54). Auto paint tuned soft (key 0.6, bias −0.15, weak gradient, no dabs/bands/rust/cracks) + new **grain**
  treatment in `jobs/lib/paint.py` (`auto.grain`, per role `grain`/`grain_scale`; mail = strong fine grain). Palette
  cells tuned so the front view's blue/grey/beige medians match the sheet's (scratch `stats.py`: compare a three.js
  front render with the sheet's front view, not the texture: the texture includes the shaded back).
- **Man-at-arms** (`specs/man-at-arms`, parts in `styles/rts/parts/`, dev scripts `workspace/rts/parts/`, `run.py`
  knows `rts`): `head-plain-rts`, `headwear-coif-nasal-rts` (coif cone + open hood shell, conical helmet, team band,
  nasal; covers ears), `torso-mail-tabard-rts` (mail to a knee-length skirt, tabard as one sheet over the shoulders,
  belt), `arms-mail-gambeson-rts`, `hands-glove-rts`, `legs-hose-rts`, `feet-boots-tall-rts`. 3,324 tris (soft > 3,000;
  head group 920 > 700), 8 colours; IoU 0.80 / 0.86 / 0.80 → fitted (score 0.70 → 0.75, `fit` in the spec). 8 clips,
  pose test clean, export ok (unlit, ~640 KB). Soft: 4 ear vertices visible under the coif.
- Viewer: `?tone=none` (no tone mapping: baked colours as the game should show them) and `?cam=iso` (high RTS camera).
  Comparison image `workspace/man-at-arms/man_at_arms_v1.png` (sheet | front | RTS camera; 50/80 px views).

## RTS: sprite test (2026-11-30)

- Marcel asked whether sprites (pre-rendered, as the originals) would match the sheets better. Test on the man-at-arms,
  scripts in `workspace/rts/sprite/` (local): `make_textures.py` (2048² textures: soft auto paint, albedo without
  light, and the sheet projected onto the arms-down pose with the auto paint where no view sees), `render_sprites.py`
  (Cycles, orthographic camera 35° down, sun from the screen's top left, 8 headings of idle + a walk frame + the sheet's
  front/side; ~35 s for 4 variants), `compose.py` → `workspace/rts/sprite/sprite_test.png`.
- Result: **D (sheet projected, unlit) is closest** up close and at 64 px (face, mail, helmet, belt read as the sheet);
  B (plain colours lit by Cycles) and C (+ subdivision) look flatter and more plastic than today's baked paint.
  The remaining gap is form (sheet: chunkier shoulders/arms, thicker legs). Walk frame: the tabard hem opens and shows
  light patches (skirt weights; fix if pursued). Gotcha: the armature object uses quaternion rotation; set
  `rotation_mode = "XYZ"` before turning it per heading.

## RTS: man-at-arms sprites (2026-11-30)

- Spec from the game's reply. Pipeline (scripts local, `workspace/rts/sprite/`): `make_textures.py` (2048² sheet
  projection; hand items keep the auto paint; `TexelMap` now keeps `loop_verts`/`bw` so a posed copy reuses the rest
  raster: the posed mesh's triangulation can differ) → `render_frames.py` (Cycles emission, 4× supersampled, 256-px
  render cells so nothing clips, colour + team mask per frame (role `primary` via the `role` face attribute), events
  from the hand/hips heights, walk ground speed from the planted foot, portrait) → `pack.py` (premultiplied
  downscale, union footprint → one cell for all frames, atlas, L mask = team share of coverage, JSON) →
  `preview.py` (blue + red hue swap). ~45 s render + a few s packing.
- Man-at-arms: placeholder sword `accessory_hand_r-sword-arming-rts` (sheet 16 not made yet). Cell 184 × 136, anchor
  (91, 100) (the death pose doesn't fit 128), atlas 2944 × 2312, 272 frames; hit 7, fall 6; walk 1.79 m/s at 12 fps.
- Comparison for Marcel (`~/Desktop/aoe-prompts/sprites/compare/`): two GLBs (procedural paint v1; sheet projection at
  512 px, swapped into the blend with `workspace/rts/sprite/swap_texture.py`, then auto paint restored) + `compare.png`
  (viewer `?cam=rts`: 30° down, facing the camera, `tone=none`). At game size the three are close; the GLB with the
  sheet painted on is about as close to the sheet as the sprite and stays sharp when zoomed.
- Gotchas: the paint job saves the armature in REST (set `pose_position = "POSE"` before rendering clips); don't
  `rm -rf` output folders here (the permission rules refuse it), overwrite.

## RTS: 3D units, batch 1 (2026-11-30)

- `paint_surface` projection, now the `rts` default (`styles/rts` STYLE.md §4 ↔ style.json `paint.projection`,
  `paint.team_mask`): projected onto the arms-down comparison pose (`projection.posed`, job `_project_posed`: a posed
  copy reuses the rest raster via `TexelMap.loop_verts/bw`), at `supersample` 4 × 512 and box-filtered; hand items and
  **team faces keep the auto paint** (one clean team blue exactly on the mask; the sheet's team pixels on thin bands came
  out muddy); the sheet's blue spilling onto other faces (hue within `hue_deg` 40 of the team cell, sat > 0.08) and
  weakly seen texels (`fill_cov` 0.2–0.6) are refilled from the nearest well-seen texels of the same role in 3D
  (`fill_hidden`, `_fill_nearest`, mathutils KDTree); `erode_px` 4. Team mask = faces of `team_mask.roles` →
  `paint/projection_mask.png`; `export` copies it next to the GLB (`character-<name>.mask.png`).
  Tried and dropped: per-role colour outliers (the team role's median wasn't blue where the fit was off → blue lost).
- Units (dev loop: `workspace/lib4/run.py <name> --build …` (now pastes `# @include _x.py`), then
  `workspace/rts/finish.py <name> [--nofit]` = fit → copy fit → assemble → compare → anim → paint → validate → pose
  test → export; check image `workspace/rts/teams.sh <name>` → `workspace/<name>/teams.png` (sheet | blue | red)):
  - militia (sheet 02, 1.880 mm/px, top_y 71 / floor 1029): `headwear-cap-leather-rts`, `hair-short-cap-rts`,
    `torso-gambeson-tunic-rts`, `arms-gambeson-band-rts` (armband left only), `hands-bare-rts`, `legs-hose-long-rts`,
    `feet-shoes-rts`; 3,262 tris, IoU 0.83/0.86/0.83.
  - long swordsman (sheet 03, 1.861 mm/px, top_y 69 / floor 1036): `headwear-kettle-coif-rts` (tipped back 12°),
    `arms-mail-pauldrons-rts` (team edge band), `legs-mail-greaves-rts`; reuses torso/gloves/shoes; 3,486 tris (trimmed
    from 4,042: 8-point limbs, 12-point torso), IoU 0.86/0.84/0.86.
  - Shared helper `workspace/rts/parts/_head_prof.py` (the plain head's profile, `hpt(angle, z, d)`).
- Known: grey shadow lines from the sheet land on the militia's back near the armpits (the sheet's arms hang a little
  differently); the placeholder sword is in the mesh, not a node.

## RTS: weapons (2026-11-30)

- Sheet 16 → `specs/weapons/reference/sheet.png` (one side view, not to scale; real sizes instead). Hand parts in
  `workspace/rts/parts/`: `accessory_hand_r-sword-arming-rts` (0.90 m), `-longsword-rts` (1.10 m),
  `-spear-rts` (2.2 m, waits for the spearman), `accessory_hand_l-shield-round-rts` (0.65 m; built face-up then
  **mirrored to the palm side**: KayKit's clips turn the left fist's back towards the body, face-up showed the wooden
  back). Roles: metal, leather (grip), special (wood), primary (shield face → mask).
- Export: style key `hand_item_nodes` (rts STYLE.md §10): `export_glb.split_hand_items` cuts the hand-slot faces into
  unskinned `weapon_r` / `weapon_l` meshes parented to `handslot.r/l`, mesh in the bone's frame (node translation 0,
  a fixed 90° X rotation from Blender's bone axis).
- rts character hard limit 3,500 → 4,000 (includes the hand items).

## Line: rider + snowboard (2026-12-02)

- Game `rider.web` (Line, endless snowboard ride); brief `art/GENERATOR.md`, sheets `art/rider-turnaround.png`,
  `art/Snowboard Technisches Referenzblatt.png` → `specs/rider/reference/turnaround.png`, `specs/snowboard/reference/sheet.png`.
  Delivery: GLBs + previews + reply `RIDER-AND-BOARD.md` in `rider.web/public/assets/models/`.
- Rider (`specs/rider`, tinfox hero-m): sheet at 2.11 mm/px from the chin (1.48 m), `add_reference` top_y 67 / floor 920,
  views 320 / 817 / 1349 (script `workspace/rider-notes/ref.py`). New parts (`workspace/tinfox/parts/`): `head-hero-plain`
  (head-hero-square without eyes/brows/mouth), `face-smile-hero`, `hair-helmet-hero`, `headwear-helmet-goggles-hero`
  (goggle frame = one swept loop, lens recessed, strap only round the back), `torso-jacket-ski-hero` (straps in the
  torso), `arms-sleeves-puffy-hero`, `hands-mitten-big-hero`, `legs-trousers-baggy-hero`, `feet-boots-snow-hero`,
  `accessory_back-pack-flat-hero`; shared `_hero_head.py` (head rings + `face_y`). 4,306 tris, 9 colours; IoU fitted
  0.93 / 0.91 / 0.92. Tinfox cells 63/20/21/22/23/18 → rider colours.
- Game poses the bones itself: `workspace/rider-notes/ride_check.py` (Blender: IK onto ankles 0.52 apart, hips down,
  spine/chest lean/bend/twist, arms, head yaw; renders `ride_check.png`). Fixed: trouser waist through the jacket back.
- Snowboard (`specs/snowboard`, world prop, `workspace/tinfox/props/snowboard-line.py`): nose +X, heel −Z (glTF),
  anchors `binding_back/front` at ±0.26 (world props accept extra anchors); 1,048 tris. Sheet views not to one scale
  and side/nose views disagree with the top view (followed the top view).
- **Refinement (Marcel, 2026-12-03):** pack dropped (spec slot + the jacket's strap sweeps; `special` role gone);
  jacket green: tinfox cell 20 → `#3F9A4A`, 23 → `#2C6C36` (63 stays orange: the snowboard's stripe uses it);
  `headwear-helmet-goggles-hero` v2 from rows measured on the sheet (shell profile per z, per-column edge height
  1.722 front / 1.565 over the ear / 1.54 back, rolled front lip; goggles = one loft from a recessed lens apex out to
  the frame's outer contour on a curved front y = −0.207 + 1.3x², strap from inside the frame's sides). v1 scripts in
  `workspace/rider-notes/*.v1.py`. 3,800 tris, 8 colours, validate clean, IoU 0.93 / 0.87 (sheet has the pack) / 0.92;
  fit kept (refitting would fill the pack's outline). Re-sent GLB `86e36a10…`.
  **Round 2** (Marcel, his crop of the sheet next to the game: "not quite"): goggles v3 (narrower than the helmet,
  ±0.19; even frame round a bigger lens, 5 cm deep so the top tucks under the lip; 10 % taller), strap 0.5 cm proud,
  face 7 % narrower (`W` in `_hero_head.py`, rider-only), no ears on `head-hero-plain`. Then (Marcel: "too narrow" = too short) goggles 32 % taller than v3
  (frame 1.583–1.747, lens 1.61–1.723; width ±0.19, K 1.4), helmet front edge 1.738. Then (Marcel: rounder sides, rounder than the sheet) v4 contours: flat top,
  ends as near-circular arcs round (±0.115, 1.665). Re-sent GLB `0a881f6a…`
  (3,316 tris). v2 helmet script in `workspace/rider-notes/headwear-helmet-goggles-hero.v2.py`.

## Decisions (with reasons)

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

## Guard-8 test (REVIEW.md A1/A2, 2026-11-19; findings only, nothing shipped changed)

- **Built:** `guard-8` = the guard with five part copies `*-8` (head 12 points per ring with a flat front face and
  the features placed on the real facets; torso/pads/boots with single chamfers (8 sides); sleeves and trousers as
  chamfered rectangles placed after the sheet: a knee break at z 0.46, a narrower forearm and a 14 cm cuff step);
  hair, cap, mittens and belt shipped. Refitted. `guard-8-soft` = the same in a test style with AO strength 0.5 /
  floor 0.5.
- **Numbers:** shipped guard 5,654 tris / 10,816 verts / 576 KB; guard-8 4,310 / 8,234 / 467 KB (−24 % / −19 %).
  Fit score 0.705 → 0.712, IoU 0.80/0.77/0.79 → 0.80/0.79/0.79. GLB AO median 0.38 → 0.69 (soft).
- **Shading (A2): the light, not the AO.** Olive p5…p95 under `light=game`, ¾ view: shipped `#171E01…#555710`,
  guard-8 `#121300…#575A14`, soft `#100F00…#545812`; room light: soft lifts the darkest only a little
  (`#1E2002` → `#2C2F03`). Sheet `#525524…#6C722F`. The spread comes from directional light on flat faces → a
  brief for the game's figure lighting (more ambient/hemisphere) if Marcel wants the sheet's flat look; softer AO
  alone does not get there.
- **Pose:** clips fine; at the bent knee 8 sides show a coarser jagged wedge at the back than 14.
- **Images** (`workspace/tinfox/guard8/`): `compare_game.png` (sheet | shipped | guard-8 | soft; front, ¾, head),
  `compare_dark.png` (shipped vs soft, `light=dark`), `detail_guard-8.png` / `detail_guard.png` (close-ups vs the
  sheet), `pose_test_guard-8.png`. Test spec/style/parts parked in `workspace/tinfox/guard8/temp/` (copy back to
  `specs/`, `styles/` to rerun).
- **Marcel (2026-11-19): broader facets yes; lighting brief yes.** Brief `~/Desktop/tinfox/FIGURE-LIGHTING.md`
  (+ `characters/lighting/*.png`): the game's figures share the props' `HemisphereLight('#dfe8f0', '#4a443c', 1.5)`
  + sun 1.0 (`tin-wolf/src/render/gameRenderer.ts` ~l. 220), no env map / tone mapping, then `tintModel` by the
  baked light; the brown ground colour darkens side/under faces. Asked for darkest/brightest olive ~60–75 % (sheet
  ~75 %); options: own figure light rig, emissive shadow floor, or Lambert. Wait for `characters/report/light-*`.
- **Next: the facet rebuild** (plan in the start-here list).

## Tinfox: facet rebuild (2026-11-19)

- **Segment guide** in tinfox STYLE.md §3 ↔ style.json `segments` (test `test_segment_guide_matches`): limbs and torsos
  `P.rrect(..., seg=1)` sections (corner 0.38 × the smaller half-size on limbs), heads 12 points with a flat front face
  and features on the real facets, pads 8, small round things 6, boxy shapes one chamfer.
- **29 part scripts** (old versions in `workspace/tinfox/parts_v7/`): heads square/grin/dummy/f/f-grin, torsos
  jacket/suit/vest/coat/dummy/overalls-f/suit-f/stripe-f, sleeves padded/dummy/rolled/suit/suit-cuffs, trousers
  ×5 + hero-f legs ×3, boots big/tall/big-f. Guard parts = the guard-8 test copies. Thigh stripes now run down the
  front-outer chamfer facet; the suit's line helper uses a straight chamfer. Fixes on the way: the coat's slit skirt
  indexed 16-point rings (now `3 * len // 4`); the grin's dark plate went inside-out at its thin ends on the flat face
  (thickness 1.6 → 1.0 cm). Hair, headwear, hands, belts unchanged: nothing floats in the close-ups
  (`workspace/knight-lowpoly/detail/detail_<name>.png`).
- **Refit** all nine (`fit` + `arms_down_deg` copied into `specs/`), 18 clips, pose test clean (no floor findings),
  export ok. Tris: guard 4,310, rifle guard 5,522, officer 5,750, player-1 4,854, player-3 5,272, dummy 3,472, worker
  4,638, player-2 4,762, player-4 5,346 (−23 % on average); GLBs −19 %. IoU fitted e.g. guard 0.80/0.79/0.79.
- **REVIEW.md B2/B3** in the same pass: palette material `use_backface_culling` (→ `doubleSided: false`; `export`
  fails on a double-sided palette GLB); `palette_image()` reloads the packed palette from the style, `export_glb`
  refreshes it; `export` now fails on hard style violations (`allow_hard=True` to override; used by the
  import-GLB and painted-dummy tests). Root STYLE.md §10.
- Handed over: `~/Desktop/tinfox/FIGURES-FACETS.md` + nine GLBs, `-preview.png`, `-vs-sheet.png`; previous GLBs in
  `_archive/facets-before/`. Dummy also in `packs/tinfox/`.

## Log

- **2026-12-04** — `IMPORT-SCAN.md` queued (Phase 6 image route, cleanup half: Meshy GLB → standard skeleton, weights, texture or palette, ride check) for Line's rider and skiers.
- **2026-12-03** — Line rider: no pack, green jacket, helmet + goggles rebuilt from the sheet (two rounds); re-sent.
- **2026-12-02** — Line rider (10 new tinfox parts, IoU ~0.92) + snowboard prop built, ride poses checked, handed over to `rider.web`. 103 tests pass.
- **2026-11-30** — Own horse (mount type, `rig_mount` job, 5 clips) + `ride_idle`/`ride_attack` on four riders; handed over in `coms/lowpoly-2/`. 103 tests pass.
- **2026-11-30** — AoE lowpoly batch 1: four bodies on cell 17, spear/pike/javelin/bundle/two bows, battering ram; handed over in `coms/lowpoly-1/`. 100 tests pass.
- **2026-11-30** — Game switched the AoE units to Heerschar lowpoly bodies; sheet prompts for weapons, ram and horse in `~/Desktop/aoe-prompts/lowpoly/`.
- **2026-11-30** — Weapons from sheet 16 (arming sword, longsword, round shield, spear), exported as hand nodes; batch 1 re-sent (`UNITS-2.md`). 100 tests pass.
- **2026-11-30** — RTS batch 1 (man-at-arms + mask, militia, long swordsman) as 3D GLBs + team masks, handed over in `coms/units/`. 100 tests pass.
- **2026-11-30** — Game chose sprites; man-at-arms sprite atlas (8 dirs × idle/walk/attack/die, mask, JSON, portrait) built and handed over.
- **2026-11-30** — Sprite test (4 looks × 8 directions, Cycles): sheet projection closest; parked with the rest of `rts`.
- **2026-11-30** — AoE prompts (15 units + weapons) on the Desktop; new style `rts` + man-at-arms v1 (7 parts, painted, fitted, 8 clips, exported). 100 tests pass. Awaiting Marcel's look.
- **2026-11-20** — Heerschar shaman v1 (mask + antlers, shaggy mane, ragged robe with teeth necklace and rope, feather sleeves, foot wraps, side pouch) + totem staff GLB; lowpoly cells 4/8/35. 95 tests pass. Awaiting Marcel's look.
- **2026-11-20** — Game confirmed the knight update; all Heerschar handoffs archived, nothing open.
- **2026-11-20** — Game confirmed the berserker; mane colour left as is (Marcel).
- **2026-11-20** — Read the knight/wizard + shieldbearer replies; knight crest on cell 17, sword + round shield as own GLBs, handed over (`KNIGHT-UPDATE.md`).
- **2026-11-20** — Berserker OK'd by Marcel, handed over (`BERSERKER.md`).
- **2026-11-20** — Heerschar berserker v1 (5 new parts + reused hands/legs, two axe GLBs, lowpoly cell 6 fur), fitted IoU ~0.88, 8 clips, exported; checked in KayKit's dual-wield chop. 95 tests pass. Awaiting Marcel's look.

- **2026-11-20** — Heerschar shieldbearer (5 new parts, sword + tower shield as `melee`/`shield` props), fitted IoU ~0.9, handed over.

- **2026-11-20** — Knight + wizard on team cell 17 (wizard re-approved, insides grey), handed to the Heerschar agent.

- **2026-11-19** — Healer + archer handed to the Heerschar agent (`HEALER-AND-ARCHER.md`); crossbow checked in three.js
  with the game's clips.
- **2026-11-19** — Heerschar archer v1: 5 new parts (round hood, fringe, jerkin + capelet, cuffed sleeves, quiver),
  crossbow as its own prop GLB (slot +X like KayKit's; round 1: held further towards the bow; round 2: hood covers half the ears), lowpoly cell 26 moss green, `weapon` budget. Fitted IoU
  ~0.88, 8 clips, exported. 95 tests pass. Rounds: grip further towards the bow, hood covers half the ears.
  Marcel: "perfect".

- **2026-11-19** — Healer OK'd by Marcel (side gap closed: thin hair edge, diagonal hairline, flush ears); committed `fff234a`. Next: archer.

- **2026-11-19** — Healer round 1: hair covers the head side with the ears poking through, fringe as one zigzag sheet, new head `head-chibi-small-ears`. 95 tests pass.

- **2026-11-19** — Heerschar healer v1 (robe + team-red stole, bob, herb pouch; 3,012 tris, IoU ~0.87 fitted, 8
  clips, exported); lowpoly cells 12 cream / 17 team red. 95 tests pass. Awaiting Marcel's look.

- **2026-11-19** — Game confirmed the facet rebuild and did the figure lighting (shadow floor, no AO change); replies archived.

- **2026-11-19** — Facet rebuild of all nine Tinfox figures (29 parts, segment guide §3 ↔ `segments`), refit,
  animated, exported, handed over (`FIGURES-FACETS.md`); B2/B3 (single-sided, palette reload, export fails on hard
  violations). 95 tests pass.

- **2026-11-19** — Guard-8 test (REVIEW.md step 1): 8-sided parts −24 % tris, fit unchanged-to-better; softer AO
  barely visible, contrast comes from the light. Awaiting Marcel's look. 94 tests pass.

- **2026-11-19** — Review of the code and the guard vs its sheet → `REVIEW.md` (findings only, no changes). 94 tests pass.
- **2026-11-19** — Game confirmed smaller figures + Pelican (nothing to change); `~/Desktop/tinfox` handoffs and replies archived, `MISSING.md` all done.
- **2026-11-19** — Figure GLBs 41 % smaller (5 unused clips out, static channels pruned, vertex data packed); all
  nine re-exported and sent (`FILE-SIZE.md`). 94 tests pass.

- **2026-11-19** — `~/Desktop/tinfox` md files tidied (finished ones to `_archive/`); Snowfort kit confirmed in the game.
- **2026-11-19** — Grenade launcher "Pelican" (0.90 m, 3,344 tris) + refill (0.19 m) built, exported, handed over
  (`ORB-BLASTER.md`). Players and dummy in the game; no first-person arms (Marcel). 88 tests pass.
- **2026-11-19** — Game confirmed the worker (no changes; heights per body shape, not 1.9 m for all); reply archived.
- **2026-11-19** — Orb blaster (07) + orb refill (08) queued: sheets + draft specs (view boxes, estimated sizes) in
  the repo; to be built on the office machine.
- **2026-11-18** — Snowfort kit + dummy copied from `packs/tinfox/` to `~/Desktop/tinfox` on this machine (+ `palette/tinfox-palette.png`, same as the one in the GLBs) with `HANDOFF.md` for the game agent.
- **2026-11-18** — Snowfort kit 33–39 and the practice dummy built, exported, handed over (`SNOWFORT-KIT.md`,
  `DUMMY.md`); ten palette cells. 88 tests pass.
- **2026-11-18** — Red/yellow hip fix (thighs angle in at the top), re-sent.
- **2026-11-18** — Player 4 OK'd (suit cell 42); all four players handed over (`PLAYERS.md`).
- **2026-11-18** — Player 2 OK'd. Player 4 v1 (suit variant, curls, goggles), fitted, 18 clips, exported; colour question.
- **2026-11-18** — Player 3 OK'd. Player 2 v1 (hero-f suit, braid blended to the chest), fitted, 18 clips, exported.
- **2026-11-18** — Player 1 OK'd (Marcel). Player 3 v1 (beard, beanie, green), fitted, 18 clips, exported.
- **2026-11-18** — Player 1 round 3: collar band all round, set forward in front of the chin.
- **2026-11-18** — Player 1 round 2: collar slopes down at the front, narrower jaw.
- **2026-11-18** — Player 1 round 1: grin, neck, funnel collar, jagged hair, lighter hair colour.
- **2026-11-18** — Players started: player 1 (blue) v1 (grin head, spiky hair, squad suit + stripe trousers on the
  guard body), fitted, 18 clips, exported. 88 tests pass. Awaiting Marcel's look.

- **2026-11-18** — Alarm panel (32) built (392 tris, nodes `button`/`lamp`, `M_Button`/`M_Lamp`), handed over.
- **2026-11-18** — Marcel OK'd the worker; handed over (`WORKER.md`, GLB + preview + vs-sheet). Next: players.

- **2026-11-18** — `hero-f` template (worker sheet) + worker v1 (9 new parts, teal cell 58, fitted, 18 clips,
  exported). 88 tests pass. Awaiting Marcel's look before the handover.

- **2026-11-18** — Game confirmed batch 3 (nothing to change); reply archived. Next: `hero-f`, worker, players.

- **2026-11-18** — Batch 3 (power-ups 24–29, medkit, vest, keycards, chest, satellite dish) built, exported,
  handed over (`PICKUPS.md`); `spec.materials` split for `M_Bubble`; 7 palette cells. Depot-rest reply archived.

- **2026-11-18** — Depot rest (shelf, storage cabinet, office chair, chair, mess table, armchair, drawer cabinet)
  built, exported, handed over (`DEPOT-REST.md`); depot kit 05–20 complete. Committed + pushed `6eb129a`. Waiting for the
  game's report and Marcel's sheets 21–31.

- **2026-11-18** — Game confirmed the console and the officer/rifle-guard colours (nothing to change); reply archived.

- **2026-11-18** — Officer darker coat, rifle guard grey vest (role `armor`), console (14) built and handed over.

- **2026-11-18** — Marcel: officer darker coat and rifle-guard darker/grey vest both wanted; lowpoly looks
  parked. `COVER.md`/`DEPOT.md` moved to `~/Desktop/tinfox/_archive` (no game reply yet).

- **2026-11-18** — Depot batch 2 (locker, desk, terminal, bunk bed) built, exported, handed over (`DEPOT.md`).
  88 tests pass.

- **2026-11-18** — Cover batch (supply crate, large crate, cargo container, storage barrel; all < 400 tris) built,
  exported, handed over (`COVER.md`). 88 tests pass.

- **2026-11-18** — Game confirmed officer update 1 (coat fixed); reply archived. Darker coat: Marcel's call.

- **2026-11-18** — Game confirmed props 1 (nothing to change); replies archived.

- **2026-11-18** — Officer coat split + half follow, brighter brass; `OFFICER-UPDATE-1.md` sent. 88 tests pass.

- **2026-11-18** — Read the game's pistol/weapons replies (nothing to do) and the officer report (coat in run).

- **2026-11-18** — Ammo crate handles + latches (Marcel: perfect); 4 props handed to the game (`PROPS.md`).

- **2026-11-17** — Tinfox props: pieces/`world`/`target` in prop mode, barrel, surprise box, ammo crate, range
  target built + exported. 88 tests pass. Awaiting Marcel's look.
- **2026-11-17** — Grenade 1.3 × bigger (Marcel), re-sent.
- **2026-11-17** — Silenced pistol, SMG, sniper, grenade, ammo pickups built, checked in the guard's hands,
  exported; `WEAPONS.md` + GLBs in `~/Desktop/tinfox`. Awaiting Marcel's look.
- **2026-11-17** — Pistol: Marcel's fixes (no sight post, smaller trigger guard), OK'd; GLB re-sent.
- **2026-11-17** — Fidelity brief checked (nothing that changes the build). Prop mode (§9b) + pistol (936 tris, IoU
  ~0.89, grip/muzzle nodes, held on the guard's `handslot.r` with no transform); `PISTOL.md` + GLB in
  `~/Desktop/tinfox`. 87 tests pass. Awaiting Marcel's look.

- **2026-11-17** — Order changed (Marcel): weapons next (prop mode + pistol), then `hero-f` + worker.
- **2026-11-17** — ump: officer + parts committed; next session: `hero-f` template + worker.
- **2026-11-17** — Game reply to update 3: stride fix confirmed, rifle guard in. Open: vest colour (Marcel).
- **2026-11-17** — Officer: cap badge lower, leaning with the crown (Marcel); OK'd → `OFFICER.md` + GLB in
  `~/Desktop/tinfox`.
- **2026-11-17** — Officer v1: 5 new parts (coat with epaulettes, peaked cap, moustache, slim trousers, tall
  boots), fitted (IoU ~0.85), 18 clips, exported. Awaiting Marcel. 83 tests pass.

- **2026-11-17** — Officer sheet copied + measured (2.043 mm/px, top_y 45); building starts next session.

- **2026-11-17** — ump: rifle guard + update 3 handed to the game by Marcel; next: the officer.

- **2026-11-17** — Stride bake (`clip_stride`): walk/run feet planted for 1.6 / 4.0 m/s (Marcel: big run steps,
  moonwalking walk); guard + rifle guard re-sent (`GUARD-UPDATE-3.md`). 84 tests pass.

- **2026-11-17** — Game confirmed guard update 2 (guard closed). Rifle guard rebuilt, exported (validator 0/0, 18
  clips) and sent (`RIFLE-GUARD.md`). Next: the officer.

- **2026-11-17** — Crouch-aim clips (`over`), NEAREST sampler, guard update 2 sent; rifle guard v1 (3 new parts,
  fitted, IoU ~0.85); `compare_reference` pose fix. 81 tests pass. Next session: rifle guard to the game, then the officer.

- **2026-11-17** — ump: fit committed, Hunyuan files cleaned up; next: fitted guard to the game.

- **2026-11-17** — Automatic fitting loop (`fit_to_reference`, §7b): guard IoU ~0.69 → ~0.79 (workspace only). 80 tests.

- **2026-11-17** — Tinfox report: guard works in the game. 1H clips right arm only (`sides`), breathing crouch
  (`breathe`, 64 frames; library animations rebuilt). 77 tests pass. Update sent to the game agent.
- **2026-11-17** — Guard handed to the tin-wolf agent (brief + GLB in `~/Desktop/tinfox`). Marcel: ~75 % of the
  sheet is fine for now; see it in the game first.
- **2026-11-17** — Tinfox: AO baked into vertex colours (`shading.ao`, Marcel's pick B), guard rebuilt (COLOR_0,
  lit, validator 0/0). 77 tests pass.
- **2026-11-17** — Lit/unlit test in three.js (A flat, B vertex AO, C soft unlit, D AO + edges lit): vertex AO too
  weak, unlit glows in dark scenes, D is the lit candidate. Awaiting Marcel's look at `compare.html`.

- **2026-11-17** — Smoothness/paint test on the guard: the sheet is faceted too; subdivision and paint don't close
  the gap (form does). Awaiting Marcel: form pass, image-to-3D spike, or move on.

- **2026-11-17** — Marcel asked how close to the sheet we can get (90 %?): estimate 75–80 % procedurally; next
  session runs the subdivision test and the paint test on the guard (start-here list).

- **2026-11-17** — ump: PROGRESS start-here rewritten for Tinfox (guard done, next: guard in the game).

- **2026-11-17** — 2H stance: shoulders forward, arms in front of the chest. Tinfox style + guard committed + pushed.

- **2026-11-17** — Guard shoulders follow the arms (blended pad weights, pre-tilted).

- **2026-11-17** — 2H stance (arms forward), hero-m shoulders 0.25 / arm 0.53; trousers into the boots.

- **2026-11-17** — Guard face: smaller ears, no nostrils, wider nose tip, thin brown smile (9 colours).

- **2026-11-17** — Guard boots smaller (Marcel).

- **2026-11-17** — Guard face fixes: ears rooted in the head, solid nose (Marcel). 5,730 tris.

- **2026-11-17** — Guard v6: ears (rim + bowl + lobe), rounded nose with wings, squarer chin. 5,730 tris.

- **2026-11-17** — Guard back on mittens (Marcel); 5,090 tris.

- **2026-11-17** — Guard v5: face rebuilt (profile, eyes, brows, nose, smirk, ears), gloves with fingers. 5,474 tris.

- **2026-11-17** — Tinfox budget → hard 8,000; guard v4 (more sides, 4,746 tris): barely visible vs v3.

- **2026-11-17** — Guard v3: V-shaped chest. Awaiting Marcel.

- **2026-11-17** — Guard v2 (chest, hips, shoulder pads on the torso, sole). 3,826 tris. Awaiting Marcel.

- **2026-11-17** — Tinfox guard v1: 9 parts, 3,746 tris, 14 clips, exported. Awaiting Marcel's look.

- **2026-11-17** — Style `tinfox` + `hero-m` template from the guard sheet; guard spec + reference. 75 tests.

- **2026-11-17** — Tinfox shooter clips OK'd by Marcel (baked_layered sheet). Next: style `tinfox` + guard.

- **2026-11-17** — Tinfox started: shooter clips (aim/shoot 1H/2H arms-only baked, crouch, crouch walk), opt-in
  `spec.extra_clips`, arms-only channels in the GLB. 71 tests pass. Next: style `tinfox` + guard.

- **2026-11-17** — Cast sheet of all 8 lowpoly characters for the Heerschar agent (`workspace/_catalog/lowpoly/cast.png`).

- **2026-11-17** — Paladin metal → cell 51 (knight steel; Marcel), rebuilt, animated, exported.

- **2026-11-17** — Visible-overlap pose test, `P.covers` + `covered_visible` in validate, dwarf `interact` axe fix
  (`clip_offsets`). 67 tests pass. Committed + pushed `9360318`.

- **2026-11-17** — Rogue + villager detail pass (tunic mantle, hood behind the ears, cuffs, daggers, low boots;
  hair fringe, collar, apron, belt; two palette cells from the sheets); "finished look" checklist in lowpoly
  STYLE.md §1a. Paladin re-checked; dwarf arm offset tried and dropped. 64 tests pass. Committed + pushed
  `cea44af`. Awaiting Marcel's look.

- **2026-11-16** — Heerschar test: wizard finished, knight WIP → knight detail pass (7 parts, 3,964 tris), helmet
  and rogue hood close to the head, right-ear fix, slit tab removed. Marcel: "all good now". Lowpoly budget → 4,000.
  64 tests pass. Committed + pushed.

- **2026-11-16** — Knight + villager OK'd by Marcel. 11 new lowpoly parts (every slot ≥ 3), test mixes ranger/farmer/
  paladin (built, animated, exported), catalog as a labelled grid. Heerschar in-game test briefed. 64 tests.
  Committed + pushed `fb66f17`; session ends here.

- **2026-11-16** — Marcel's viewer rounds: rogue hood as one loft ("much better"), knight helmet/chest/pauldrons,
  villager hair/collar. Waiting for his check of knight + villager. 64 tests.
- **2026-11-16** — `dwarf` archetype (from Marcel's sheet) + 10 dwarf parts; dwarf fitted (IoU ≈ 0.84), animated,
  exported. All 5 Phase 4 characters now build from specs only. 64 tests.
- **2026-11-16** — Marcel's turnaround sheets for knight/rogue/villager/dwarf; first three fitted (IoU ≈ 0.8),
  animated, exported. Next: dwarf archetype.
- **2026-11-16** — Phase 4 started (lowpoly, RPG cast): 15 new parts; knight-lowpoly, rogue, villager from specs
  only, animated + exported; skirt weights extended to tabards over legs. Awaiting Marcel's look. 64 tests.
- **2026-11-16** — Round 4 (taller boots + knee blend: robe covers the boots in `attack`); **wizard approved**
  (Marcel; spec + 10 part hashes in `specs/wizard/spec.json`, `test_approval_still_valid[wizard]`). Phase 3 done. 64 tests.
- **2026-11-16** — Rounds 2–3 from Marcel's viewer checks: skirt split across both thighs, dark purple robe inside
  (9 colours accepted), chibi hand damping, staff leans clear of the hat brim. Marcel: "amazing".
- **2026-11-16** — Phase 3 built: `apply_animations` (clips, location scaling, floor clamp, upright staff bake),
  skirt weights, `pose_test` (penetration / floor / foot contact / sheet). Wizard + mage animate; wizard GLB has 8
  clips, validator 0/0, three.js plays them. 63 tests. Marcel: "works quite well", sleeve end showed at the
  shoulder → joint blends (shoulder, ankle). Waiting for his approval.
- **2026-11-16** — Session end: everything committed + pushed (`035a557`). Next: Phase 3 on the wizard, approval after its pose test (Marcel).
- **2026-11-16** — New style `lowpoly` (flat shading, chibi) from Marcel's wizard sheet; full wizard built (10 parts, IoU ≈ 0.75), exports clean; round 1 (rounder hands/feet, shoulder gap, brighter colours), round 2 (closed mitten tips, `paint.sl` preview light, skin 1). Marcel: "perfect".
- **2026-11-16** — Repo set up on the M4 Max / 64 GB (Blender 5.2.4, arm64 Python 3.13, 54 tests pass). AI spike `a1`: ~35 s per image (was ~18 min on 16 GB). Plank lines traced to the depth ControlNet, fixed with a subdivided depth guide. Lightning tested, full SDXL kept. `ai` approach in `paint_surface` (58 tests). Wizard head test: `ai` reinterprets simple faces → `keep_roles` + purple cell 38.

- **2026-11-15** — AI-texture spike (local SDXL + depth ControlNet + IP-Adapter, projected): clearly better than auto paint, ~18 min/image on 16 GB. Repo moved to `~/Jamon.digital/Webroot/game-pack-generator`; spike scripts committed under `spikes/ai-texture/`. Next: Mac Studio.
- **2026-11-15** — Painted head budget raised to 3,000 / 3,500 (Marcel); knight v3 head route kept.
- **2026-11-15** — Knight v3 head test (sweep/dome builders, bell helmet, grinning skull, cast shadows + faceted light): better, still procedural-looking; head 3,010 tris. Awaiting Marcel.
- **2026-11-15** — Painted surface tool: `paint_surface` MCP tool, unlit material/export (`KHR_materials_unlit`), surface-aware `validate`, viewer keeps linear textures; knight head exports clean. 54 tests pass.
- **2026-11-15** — Auto paint tuned on the knight (hue-shifted ramps, per-piece gradient, brush dabs/bands, rim light/shadow, rust from edges, glow halo); AO-bake seam bug fixed; palette cells 6/40/42 nudged. Marcel: direction OK; painted export = unlit (decided).
- **2026-11-15** — Knight sheet published (`specs/knight/`), spike committed + pushed (`4b8d8b7`, `7fc89d8`). Unlit export proposed, awaiting Marcel.
- **2026-11-15** — Marcel picked auto paint for `painted` (projection optional).
- **2026-11-15** — Knight head fitted to the sheet (v2 parts) for a fair projection test.
- **2026-11-15** — Spike fixes: UV overlap repair (black bars), conservative raster, 3× z-buffer, facing power 4.
- **2026-11-15** — Painted spike: `styles/painted` (draft), `chibi` template, knight skull + kettle helmet, `P.shell`, `paint_surface` job (auto vs projection), comparison sheet. 52 tests pass.
- **2026-11-15** — Phase 2 committed + pushed (`21656d4`). Style profiles refactor (`core.json` + `styles/clean/`) committed + pushed. Session ends here; next session starts the painted spike.
- **2026-11-15** — Staff switched to upright grip; mage approved by Marcel (spec + part hashes in `specs/mage/spec.json`). Phase 2 done.
- **2026-11-15** — Shading switched to smooth by angle 40°; viewer gets soft lighting by default; head/beard corners at 30° steps (2,380 tris).
- **2026-11-15** — Budget raised to 1,500–2,500 tris; builder got `P.rrect`/`P.rbox`; mage parts reworked (2,364 tris).
- **2026-11-15** — Phase 2 built: part builder + 8 tools, mage assembled from 10 parts (990 tris, IoU ≈ 0.85), awaiting approval.
- **2026-11-15** — Plan + style spec reviewed and revised (roles, archetypes, proportion templates, CC0 animation library). Repo created, Blender 5.2.4 pinned. Animation libraries compared (retarget test) → KayKit. Phase 1 built and pushed; `human` template calibrated on the mage reference and approved.
