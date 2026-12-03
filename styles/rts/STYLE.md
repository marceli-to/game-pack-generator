# styles/rts/STYLE.md — the "rts" style (draft)

Units for a medieval real-time strategy game in the look of late-1990s pre-rendered strategy games, seen from a
high isometric camera at ~50 px tall. Reference: Marcel's man-at-arms sheet
(`specs/man-at-arms/reference/turnaround.png`, generated from `~/Desktop/aoe-prompts/01-man-at-arms.txt`).

**Status: draft** (2026-11-30). Same section numbers as the root `STYLE.md`; values marked `→ style.json` live in
`styles/rts/style.json`.

---

## 1. Visual style

**In one sentence:** simple low-poly soldiers and villagers with realistic-ish proportions, painted with mostly
flat colour areas, soft light from the top left and a slightly grainy texture.

- **Proportions:** about 6.5 heads, NOT chibi; slightly broad shoulders, slightly oversized hands and boots, so the
  silhouette reads at ~50 px.
- **Shapes:** few, large, simple shapes (the sheets ask for "a model of about 1,500 polygons"). Helmet, tabard,
  sleeves, gloves and boots carry the silhouette.
- **Surface:** one colour area per part with soft shading baked in; a fine grain instead of patterns (mail is a grey
  with a coarse grain, no rings; cloth without folds, seams or quilting). No rivets, small buckles or tiny details.
- **Face:** a few planes, brows, a nose; no wrinkles, no gore.
- **Team colour:** what the sheets draw in `#2F5F8F` blue (tabard, helmet band, plume, shield face) is role
  `primary` on palette cell 33 `#2E4A73` (the lit mid-tone the sheets give `#2F5F8F`).

**Not allowed:** chibi proportions, photo textures, normal/roughness maps, more than one material, fine patterns.

## 2a. Archetypes & height → style.json

| Archetype | Body height | Heads tall (approx.) |
|---|---|---|
| `soldier-m` (default) | 1.7–1.9 | 6.5 |

Headwear may add at most 20 % of body height on top. `villager-m` and `villager-f` follow with their sheets (10, 11).

## 3. Polygon budget → style.json

| Asset | Target | Hard limit |
|---|---|---|
| Character complete | 1,500–3,000 tris | 4,000 |
| Head incl. hair/headwear | ≤ 700 | 1,000 |
| Hand-held accessory (weapon, tool) | ≤ 400 | 600 |
| Back accessory (cape, backpack) | ≤ 400 | 600 |
| Weapon (prop, own GLB) | ≤ 400 | 600 |
| Prop (towers, buildings, siege) | ≤ 6,000 | 10,000 |

Up to ~200 units on screen. Hard limit 4,000 (was 3,500; 2026-11-30): it includes the hand items (a sword ~190, a shield ~300), which the game gets as their own nodes. Weapons and shields are their own GLBs on `handslot.r/l` (prompt.md §1.3), so a unit's
hands stay empty. The Castle may use the prop hard limit; other buildings stay within 2,000–6,000.

## 4. Surface: painted (draft) → style.json

Surface mode **`painted`** (as the `painted` style, root STYLE.md §4): roles resolve to a base colour (palette cell,
`styles/rts/palette.png`, the `painted` palette with cells from the man-at-arms sheet: 6 skin `#B98458`, 13 linen
`#C4B091`, 33 team blue `#2E4A73` (the sheet's mid-tone of the prompt's `#2F5F8F`), 40 mail `#5C5651`, 41 steel `#98938E`, 45 glove/boot leather `#5E4128`, 46 boot
leather `#664629`, 47 belt `#4F3925`) and the result is baked into one texture per unit.

- **One material** `M_Painted`, texture **512²** (`texture_size`), UVs per unit.
- **`auto` paint**, tuned soft for this look: key light from the top left, a weak top-to-bottom gradient per piece,
  AO, a mild cast shadow; almost no brush dabs, no value bands, no rust, cracks or scratches. On top a fine value
  **grain** (`auto.grain`, per role `grain` / `grain_scale`): the sheets' slightly grainy paint; role `armor` (mail)
  gets a strong, fine grain as its only "pattern". Small rim light on metal (helmet).
- **Default: `projection`** (decided by Marcel and the game, 2026-11-30: the 3D unit with the sheet painted on read
  closest to the sheet): the unit's own turnaround sheet is projected onto the fitted model, posed with the arms down
  as the sheet draws them (`projection.posed`: the comparison pose, `spec.compare.arms_down_deg`), computed at
  `projection.supersample` = 4 × the texture size and box-filtered down. `auto` paint fills what no view sees and
  stays on hand items (weapons have their own sheet). The sheet's own soft light stays in the texture.
- **`auto`** (the soft procedural paint below) is the fallback and the start image for the projection.
- **Team mask** (`team_mask`): the faces of the listed roles (`primary`) as a greyscale PNG in the texture's UV
  layout, `paint/<approach>_mask.png`; `export` copies it next to the GLB as `character-<name>.mask.png`. The game keeps
  the sheet's blue for one team and recolours the masked pixels for the other.
- **Export unlit** (`KHR_materials_unlit`): the camera and the light never move in an RTS, so the light lives in the
  texture, as in the pre-rendered originals.
- **Team colour (open):** a painted texture can't be recoloured by moving palette UVs. Options for the game: a
  second GLB/texture per team (paint again with `primary` on red), or a shader swap of the team hue.
- Max. 8 base colours per character, as in `clean`.

## 5. Shading & normals

- **Smooth by angle, 40°**, as in `painted`. The texture carries the soft light; the normals stay simple.

## 7a. Proportion templates (values) → style.json

- **`soldier-m` (draft):** read off the man-at-arms sheet with a metric grid at 1.867 mm/px (floor y 1036, skull top
  under the helmet 1.80 m, chin 1.53, eyes 1.66): head joint 1.51, head 0.21 × 0.24 m, shoulders at x ±0.21,
  shoulder-to-wrist 0.54 m, torso guide 0.40 × 0.26 m, hips 0.93 (x ±0.13, hidden by the tabard), ankles 0.10, foot
  0.22 m ankle-to-toe + 0.08 m heel, 0.16 m wide, 0.10 m high. The sheet draws the arms ≈ 75° down from the T-pose.

## 11. Preview renders → style.json

As in `clean`: front, side, back, ¾; 512 px per view; background `#E8E8E8`.

## 10. Export → style.json

- **Hand items as their own nodes** (`hand_item_nodes`, asked by the game, 2026-11-30): the faces of
  `accessory_hand_r` / `accessory_hand_l` are exported as unskinned meshes `weapon_r` / `weapon_l`, children of the
  `handslot.r` / `handslot.l` joints (same material). The game can swap or hide a weapon without touching the body.
- **Team mask** next to the GLB: `character-<name>.mask.png` (§4).

