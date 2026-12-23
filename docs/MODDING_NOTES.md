# Modding notes: how SpellForce 2 works inside

A working diary: file formats, database tables, game rules found on the way, and what was changed when.
Section numbers have gaps because private notes were left out. "In game: not seen yet" lines describe the state on the day they were written.
Folders named `_modding_work`, `extracted` and `reference` hold original game files. They are not in this repository.

## 3. Mod profile switcher (PowerShell)

- **Scripts:** `Switch Mods.bat` and `Switch-Mods.ps1` in the game folder. It refuses to run while the game is running.
- **Profiles** live in `_mod_profiles\<name>\`:
  - `list.txt`: game-relative paths, **backslashes, CRLF line endings**;
  - `files\`: the profile's files while it is inactive.
- `_mod_profiles\_vanilla\` holds backed-up originals. `_mod_profiles\active.txt` names the active profile; it has a **UTF-8 BOM**.
- **Activating** a profile backs up any original that isn't in `_vanilla` yet, then moves the profile's files into the game. **Deactivating** moves them back into `files\` and restores the vanilla copies.
- **ACTIVE now: `Vanilla - TEST cube Realm Tower`.** Its `list.txt` has 104 entries: 77 sci-fi building files and 27 mech rifleman files, including `base\data\GameData.cff`. Its files currently sit loose in the game folder.
  - When you add a new file to the game while this profile is active, **append its path to that `list.txt`**, or the switcher won't track it.
  - The name is historical (it started as a cube test). Renaming means changing both the folder name and `active.txt`.
- **Other profiles:**

  | Profile | Notes |
  |---|---|
  | Vanilla | |
  | World of SpellForce 0.73 + maps + visuals | Its sub-factions are buildings inside existing factions, not dropdown entries. |
  | World of SpellForce 0.76 + visuals | No sub-factions. |
  | SpellForce 2 Neo | 1,741 files; launched via `Spellforce2Neo.exe`. |
  | TotalLar 1.3.8 | 736 files; patches `SpellForce2.exe`; AI profile Standard; ships its own Undead/Beast building models. |
  | The Rise of Heroes v35.2 | 7,236 files; Russian text only. A translation was estimated at about 2,400 strings / 26k words; not started. |
  | UI Mini Fix 0.7.1 | |
  | Vanilla - TEST craftsman 10 silver | Proof that database edits work. |

- **Other folders in the game folder:**
  - `_backup_before_WoS_v076`, `_WoS_v076_files_set_aside` (empty), `_removed_mods\Better HUD` (the player disliked it);
  - `_mod_installers`, `_mods_installed.json` (stale);
  - `_modding_work\extracted\` (original game files extracted from the paks, see §8);
  - `_modding_work\toolkit\` (this folder).

## 4. File formats (decoded)

### 4.1 PAK archives (`base\pak\*.pak`, also `addon1\pak`)
- Header `<4I>`: magic `0x014B4150`, dir_offset, dir_uncompressed_len, dir_compressed_len.
- The directory is zlib-compressed: `u32 count`, then per entry `u32 name_len, name, u32 start, u32 stop`.
- File data is stored **raw** (uncompressed).
- **Loose files in the game folder override the pak contents.** That is how every mod here works: drop a file at the same relative path.
- Tool: `lib/pak_tool.py` (index / find / extract).

### 4.2 GameData.cff (`base\data\GameData.cff`; `addon1\data\gamedata.cff` holds only the 31 Dragon Storm units and is merged with the base file)
- The language file `english.cff` uses the same container.
- Layout: a 20-byte header (magic `0xDD72DD12`, version 3), then 27 blocks. Each block is a `<HHHIHI>` header (table id, 0, 1, compressed size, format, uncompressed size) followed by a zlib stream.
- **There are no checksums.** A recompressed file is accepted by the game (tested).
- Tool: `lib/cff.py`, with `load`, `save`, `table` and `unit_records`. `data/tables.pkl` holds the decompressed tables.
- **Tables:**

  | Table | Contents |
  |---|---|
  | 9006 | RTS units |
  | 9008 | Buildings: names, model paths, effects |
  | 9007 | NPC / quest buildings |
  | 9038 | Abilities (400 rows: u8 2, u32 id, u8 flag, str, str) |
  | 9049 | Heroes |
  | 9029 | Avatar templates (includes `SKIRMISH_REALM_AVATAR`) |
  | 9012 | XP per level (31 entries) |
  | 9001 / 9030 / 9034 | Items |
  | 9002 | Spells |
  | 9025 | Quests |
  | 9015 | Resources |
  | 9005 | Figures (unit visuals; "Realm - Human" and so on) |
  | 9014 | Objects (architecture) |

- **Unit record layout (9006):** u32 id, u32 2, u8 1, u16 HP, u16 mana, u16 armor, f32 1.0, ...
  - The tail holds min/max damage floats, a **cost list** (`u32 n` then n×(`u8 resource type`, `u16 amount`); type 4 = silver, 5 = lenya) and the requirements.
  - The craftsman is id 69, with cost pattern `01 00 00 00 04 14 00` (silver 20 → we changed it to 10, and it worked).
- **Worker cost scaling** (user-verified): base price, +50% from 20 workers, +100% from 40. The rule is stored somewhere other than the unit record.
- **Cut content:** unit models for Undead, Beast and Demon units exist in the paks. The Undead/Beast building rows exist in 9008, but their building models are missing; TotalLar ships its own.
- Skirmish hero/avatar names (e.g. "Anuir") most likely live in `english.cff`, which isn't decoded yet.

### 4.3 DRS model container (same family as BattleForge; magic `-981667554`)
- Header `<iiiiI>`: magic, version, node_info_offset, hierarchy_offset, node_count. Node infos are 32 bytes each: magic, id, offset, size, then 16 spacer bytes.
- Tool: `lib/drsc.py`. `parse()` returns `{infos, payload{idx:bytes}, ...}`; `build(p, payloads)` rewrites the header, infos, hierarchy and payloads.
- **Node magics:**

  | Magic | Node |
  |---|---|
  | 100449016 | CGeoMesh (simple collision/picking mesh) |
  | -933519637 | CGeoOBBTree |
  | -1900395636 | **CDspMeshFile** (the visible mesh) |
  | -196433635 | CGdLocatorList (flag, unit exits, torches) |
  | 268607026 | collisionShape |
  | -1746446328 | **placementShape** (SpellForce 2 only; SR-ImpEx needed a patch, see `patches/`) |
  | -761174227 | animation-related |

  Skinned models also contain `CDspJointMap`, `CSkSkinInfo` and `CSkSkeleton`. Animations are separate `.ska` files. Both are decoded in §9; some figures use the simpler `drrs` container (§9.2).
- **A building `_main` has 9 nodes:** root, CGeoMesh, CGeoOBBTree, CDspMeshFile, CGdLocatorList, 2× collisionShape, 2× placementShape. Upgrade and frame files have 5 (no collision). We **keep every original node** and replace only the CDspMeshFile, CGeoMesh and OBB.
- **CGeoMesh:** `i32 1, i32 index_count, u16 indices[], i32 vertex_count, vec4 verts[]`. We use an 8-vertex box.
- **CGeoOBBTree** (single node): `i32 magic, i32 ver, i32 count`, then 12 floats.
  - The 12 floats are three axis vectors scaled by the half-extents, `(0,0,-hz) (hx,0,0) (0,-hy,0)`, then the centre `(cx,cy,cz)`.
  - These are followed by 12 zero bytes, `i32 ntri, i32 ntri`, and the triangle indices (u16).
  - `sf2kit.write()` rewrites them as a box around the new mesh.

### 4.4 Native SpellForce 2 CDspMeshFile (what the game wants)
- **File header:** `i32 1314189598, i32 0, i32 mesh_count, 6f bbox(min xyz, max xyz)`, which is 36 bytes.
- **Per mesh:**
  1. `i32 vc, i32 fc, u16 faces[fc*3]`;
  2. `u8 stream_count`, then per stream `i32 rev, i32 vsize, data`. The main stream is **rev 133121, 32 bytes: pos3, normal3, uv2**; skinned meshes add a stream `(12, 8)`;
  3. `6f bbox`;
  4. material: `i16 25697`, `i32 param`. **Use param -86061054** (the BattleForge -86061052 rendered black). Some original meshes use -86061052 or -86061053 with extra bytes;
  5. `i32 bool 0`;
  6. textures: `i32 n`, then per texture `i32 ident` (`'sffd'` = col 1684432499, `'lcps'` = spec 1936745324), `i32 len, name, i32 0`;
  7. 12 zero bytes.
- **File trailer:** 48 bytes = 3 × vec4.
  - **For ground decals these three vec4 are the decal's corner points, and the game positions the decal by THEM, not by the vertices** (this cost three rounds of debugging).
  - For buildings we copy the trailer from a working mesh.
- We always write **one mesh using one texture atlas** (`building_realm_scifi_col/spec`). `nativemesh.split_mesh()` gives the byte ranges of the material and texture sections.
- **Winding:** the cross product `(b-a)×(c-a)` must point **outward**, i.e. agree with the stored normal. `sf2kit` enforces this.

### 4.5 Rendering rules learned in game
1. **Textures must be in the model's folder** (`base\gfx\buildings\realm\`), otherwise they render black.
2. **DDS needs a full mipmap chain** and a fixed header (see `lib/dds_tools.py`). Without them the texture shows as a sliver or black.
3. V runs top-down.
4. Keep **spec textures low (~40 grey)**: high spec bleaches everything white. The first tower came out white for this reason.
5. Ground decals use DXT5 with alpha for soft edges.
6. Coordinates in the game file are **y up, -z = front** (towards the default camera), x right. The default camera looks at the world about 45° rotated, so screen-right is not +x.

### 4.6 How buildings are composed (from table 9008)

| Building | Files used | Upgrade behaviour |
|---|---|---|
| Headquarters | `headquarter_main`, `_frame`, `_decal`; `_addon` is the animated team flag (kept) | Upgrades `headquarter_upgrade_{human,elves,dwarves}` are **overlays** placed in corners. |
| Tower | `tower_main`, `_frame`, `_decal` | Upgrades `tower_upgrade_{human,elves,dwarves}` are **overlays**; the dwarf upgrade also has `tower_decal_dwarves`. |
| Farm | `human_farm_main`, `_frame`, `_decal` | **Cattle Farm** = `human_farm_upgrade` + `_upgrade_decal`. Table 9008 lists the main model too, so the two may be drawn together; ours is a full model. |
| Blacksmith | `blacksmith_*` | **Workshop** = `blacksmith_upgrade_main` (full replacement) + animated `_upgrade_addon` + `_upgrade_decal`. |
| Dwarven Forge | `dwarven_forge_*` | **Master Armory** = `dwarven_forge_upgrade_main` (full) + animated `_upgrade_addon`. |
| Elen Shrine | `elf_elen_shrine_main` + static `_addon` (hidden by us); frame is `elen_shrine_frame` | **Eldar Grove** = `elf_elen_shrine_upgrade` (full) + `_addon`. |
| Order Stronghold | `human_order_stronghold_main`; frame is `order_stronghold_frame` | **Citadel of Wisdom** = `human_order_stronghold_upgrade` (full). |
| Others | stonemason (+ animated addon), smeltery (+ 2 animated addons), alchemist, castle, warrior_guild, hall_of_heroes, elvenfortress | — |

- Not used in skirmish (campaign only): sawmill, moonsilver_smeltery, `elf_elen_shrine_old`, herohall.
- `building_neutral_hall_of_heroes_main` is shared by every faction. **Do not touch it.**
- Most buildings spawn `Effect_Building_Torch.xml` (flames) at locators. These were not yet checked against the sci-fi models.

## 5. The toolkit (this folder)

```
lib/        drsc.py, nativemesh.py   DRS container + native mesh parsing
            cff.py                   GameData.cff load/save/tables
            pak_tool.py              pak index/find/extract
            dds_tools.py             SpellForce 2-compatible DDS writer (mips + header fix)
            decal_paint.py           sci-fi ground pad painter (DXT5)
            hide_addon.py            make a skinned/animated model invisible safely
buildings/  sf2kit.py                THE KIT: Proc (procedural shapes), kit() (KayKit parts via Blender),
                                     merge(), write(V,F,container,out), scaffold(), decal()
            compose4.py              Blender side of kit() (8-tile atlas UV remap)
            buildings.py             designs of the 12 Realm buildings + upgrades; `python buildings.py [name...]`
            tower_upgrades.py        the 3 tower upgrade overlays
            scaffold_gen.py          sci-fi construction rig generator
            prev_multi.py            Blender preview renders: `python prev_multi.py -- b_alchemist b_castle`
            index.json               bbox of every original Realm building .drs (used to fit new models)
units/      skinned units, weapons and animations: see §9.8 (`python units/build_all.py`)
reference/  building_realm_tower_main.drs   known-good native mesh; its material block, trailer and box collision are copied
assets/     kaykit_space/, kaykit_city/      KayKit Space Base Bits + City Builder Bits (CC0, by Kay Lousberg)
            textures/scifi_atlas.png         4096×2048 shared atlas, 8 tiles of 1024: S space, C city, G green, P procedural |
                                             V purple, R red, B blue, Y gold (tags used in layouts)
            textures/future_atlas_v2.png     procedural panels (metal | glass windows / glow | dark), = tile P
            other atlases/decal pngs used for tower/HQ/farm
legacy/     earlier one-off scripts (tower, HQ, farm, cube test, SR-ImpEx import/render helpers)
patches/    sr_impex_placementShape.patch   for github.com/Maxxxel/SR-ImpEx-for-Blender (BattleForge .drs add-on)
data/       tables.pkl, pakindex.json
previews/   renders of every finished building
```

**Environment variables** (defaults are relative to this folder):
- `SF2_EXTRACTED`: folder holding the original `.drs` files (it also searches `realm_all/` and `decal/` inside it). Set it to `_modding_work\extracted`.
- `SF2_OUT`: output folder (default `toolkit/out`).
- `SF2_WORK`: scratch folder for npz/obj/preview files.

**Layout conventions in `buildings.py`:**
- Each part is `[part_name, x, y, z, rot_deg, scale, tile_tag]` in KayKit units. **+y is the front**, z is up.
- Procedural parts use `g(x,y)` to convert to game metres. `fit()` scales the whole model into the original building's footprint (×0.95, with a height cap).
- `write()` puts the mesh into the original container. `scaffold()` makes the frame; `decal()` re-textures the ground and moves it by updating the trailer corners too.

**Workflow that works:**
1. Design the building.
2. Run `buildings.py <name>`.
3. Run `prev_multi.py` to render a preview and look at it.
4. Commit the files to `base\gfx\buildings\realm\`.
5. Append the paths to the active profile's `list.txt`.
6. The player restarts the match (models load at match start) and builds the building.
7. Screenshot it and fix what's wrong.

## 6. What is installed now (all in `base\gfx\buildings\realm\`, all listed in the active profile)

- **Tower:** sci-fi spire with energy rings (`building_realm_future_col/spec`), 3 overlay upgrades, scaffold, ground decal, and the dwarf decal. The tower was verified in game.
- **Headquarters:** KayKit base (`building_realm_futurehq_col/spec`), 3 upgrades placed in corners, scaffold, ground decal. Verified in game.
- **Farm and Cattle Farm:** hydroponic farm with greenhouse, crop trays and a water tower (`building_realm_futurefarm_col/spec`), scaffold, green decals. The farm and its decal were verified in game.
- **New in the last batch** (shared atlas `building_realm_scifi_col/spec`; **NOT yet checked in game**):
  - Stonemason, Smeltery, Alchemist, Warrior Guild, Blacksmith, Workshop, Dwarven Forge, Master Armory, Elen Shrine, Eldar Grove, Elven Fortress, Order Stronghold, Citadel, Hero Hall, Castle;
  - the 3 Tower upgrades;
  - scaffolds and decals for all of them;
  - hidden addons: stonemason, smeltery ×2, blacksmith_upgrade, dwarven_forge_upgrade, elf_elen_shrine.
- **Ground decal textures:** `building_realm_future_decal_col` (cyan), `building_realm_futurefarm_decal_col` (green), `building_realm_future_decal_spec`.
- **Pending checks for the player:** footprint fit and centring, torch flames floating next to the models, whether the hidden addons cause any errors, and whether the Cattle Farm is drawn twice (full model plus overlay).

## 7. Known pitfalls, and their fixes

| Symptom | Cause | Fix |
|---|---|---|
| Model black | Wrong material param, texture not in the model's folder, or UVs on a black region of the atlas | Use param -86061054, put the texture in the building's folder, check the UVs |
| Model inside-out | Winding reversed | Enforce outward winding (sf2kit does this) |
| Only a sliver of texture shows | No mipmaps, or a wrong DDS header | Full mip chain + header fix (`dds_tools.py`) |
| Everything washed out / white | Spec too high | Keep spec at about 40 |
| Ground decal won't move or resize | The game positions decals by the 48-byte trailer corners | Edit the trailer, not only the vertices |
| Blender crashes on import | A helper file named `inspect.py` shadowed the stdlib module | Never name a helper `inspect.py` |
| Weapon hangs upside down or points at the sky | Built for the wrong hand | Check the slot number in the 9006 record (7 = left, 8 = right), §9.1 |
| New projectile model never shows | The visible arrow is a mesh inside an effect XML | Edit the effect, §9.8 |
| A change seems to have no effect | The game was not restarted after the copy | Compare the time of `rglog.txt` with the installed file, §9.2 |
| RAR5 archives fail in libarchive | Unsupported format | Use 7-Zip (`7zz`) |
| Neo installed on top of another profile | User ran its installer without switching to Vanilla first | Always switch to Vanilla before running an installer. It was untangled via Neo's install record; 70 originals were restored and hash-verified |

## 8. Extracted originals (in the game folder)

`_modding_work\extracted\`:
- the original realm tower `.drs` files (main, frame, decal) and HQ/farm files;
- `decal\`: decal `.drs` files and the HQ decal texture;
- `realm_all\`: **every Realm building `.drs`** (63 files) and `index.json`;
- `crossbowman\`: every original file of the Realm Crossbowman (`human_scout`), plus its sound XML and the ghost version.

Re-extract anything with `lib/pak_tool.py extract <game_dir> <regex> <out>`.

## 9. Units: skinned models and animations (DECODED AND WORKING IN GAME)

Session 2, 2026-12-21/22. The Realm Crossbowman is now a mech rifleman with its own model, rifle, animations, plasma shot, sound and icon. **The player confirmed the finished result in game on 2026-12-21 at 23:58.** Tools are in `units/`.

### 9.1 Recipe for replacing a unit (do it in this order)
1. **Find the unit** in table 9006 (`cff.unit_records`). The record holds the figure path, weapon path(s), sound XML and icon. Model names differ from unit names (the Crossbowman is `human_scout`).
2. **Read the weapon slot**, the u16 before the weapon path: **7 = left hand (`Fig_palm_l`), 8 = right hand (`Fig_palm_r`), 10 = shield**. Crossbow and bows are slot 7. Build the weapon in the space of THAT palm bone.
3. **Extract** the `.drs`, `.ams`, `.ska`, textures and sound XML. Put the folder in the regex: the tool writes flat names, and `figures\test\` holds files with the same names.
4. **Build the model** around the existing skeleton, one bone per rigid part, at most 24 bones per mesh. Keep the `skel` chunk byte-identical.
5. **Render the exported files** with the game's own animations, weapon attached to the right bone, and show the player.
6. **Use new names for everything** and point the 9006 record at them, with names of the SAME LENGTH as the originals. Then campaign NPCs that share the old model stay untouched.
7. Copy to the game, add every path to the active profile's `list.txt`, ask for a full restart, then check.

### 9.2 Checking in game (this cost us the most time)
- **Compare, don't eyeball.** Crop the unit from the screenshot and render every hypothesis (old/new clip x left/right hand) from the same angle.
- **Check the restart:** `rglog.txt` is rewritten when the game starts. Its time must be later than the time of the last installed file.
- The first capture is often black or shows the pause menu. Take 3-4 in a row; the later ones show the running game. The window id changes after each restart.
- Sound and timing have to be judged by a person in game.

### 9.3 `drrs` container (26 figure files in base06; most others use the DRS node container of 4.3)
`'srrd'`, u32 1, then chunks: tag (4 chars, reversed), u32 size, u32 flag, payload. Ends with `'.FOE'`. Chunks: `mesh` (= CDspMeshFile, flag 1), `join` (CDspJointMap, flag 1), `geom` (CGeoMesh), `skin` (CSkSkinInfo), `skel` (CSkSkeleton). The payloads are the same as the DRS nodes; `figure_npc_human_scout_ghost.drs` is the same unit in the node container.

- **mesh:** i32 mesh count, bbox, then meshes as in 4.4, without the 1314189598 header. Stream 2 is `(12, 8)`: 4 x u8 weight (sum 255), 4 x u8 **local** joint index. Figures use material 25638 plus extra bytes; `sf2fig.py` copies those from the original.
- **join:** i32 1, i32 groups; per mesh i32 n, n x i16 = local index -> bone id. The originals never exceed 24 bones per mesh.
- **geom + skin:** `skin` pairs with the **geom** vertices, not the display mesh: i32 1, i32 n, then per vertex 4 x f32 weight, 4 x i32 bone id.
- **skel:** i32 magic 1558308612, i32 version 2, i32 n; n x 4 rows of (vec3, i32) = inverse bind matrix (row vectors), row 0 int = parent, row 1 int = index into the name list; then the name list sorted by hash: u32 hash, i32 id, string, i32 child count, children.

### 9.4 Coordinates
Left handed, y up, **the figure faces -z**, its right side is -x. Row vectors: `v' = v @ M`, `world = local @ parent`. To Blender: (x, z, y) and reverse the winding. Projectiles fly towards **-z**. The human skeleton has 45 bones.

### 9.5 `.ska` version 3 (756 files in base06 use v3; 2, 4, 5 and 6 also occur)
i32 magic -1491828473, i32 3, i32 track count; tracks: u32 first key, u32 key count, u32 type (0 = position, 1 = rotation), u32 bone hash; i32 key total; f32 times (0..1); keys = 8 x f32 (value xyzw, tangent xyzw); f32 duration in seconds; i32 loop.
- Rotations are quaternions xyzw, used as `M = standard_matrix(q)` with row vectors (i.e. conjugated).
- Hermite curves; tangents are central differences per unit of normalised time. Looping clips stop before 1.0 and wrap.
- 90 tracks = position + rotation for each of the 45 bones.

### 9.6 Animation set (`.ams`)
- Jobs: 0 idle (attitude 1 = combat idle), 1 walk, 2 run, 10 shoot, 11 hit, 12 die, 15 aim, 16 aim up 65 degrees, 17 shoot up 65 degrees. More names are in the exe (`kVisJob...`).
- `distance` = metres per walk/run cycle, so keep cycle length and feet. We keep all original clip durations.
- Footstep sounds are keyed to the walk/run **file names** in the unit's sound XML. Update it when the clips get new names.
- The original's recoil starts about 45 ms into `shoot`. The exact moment the bolt is released is not known.

### 9.7 Team colour, icon
- The **alpha of the _spec texture** is the player colour mask: 0 = team colour, 255 = normal. The diffuse should be near white there. Unit textures are DXT3 with mipmaps.
- **Icon:** `base\gfx\ui\icon\units\realm\icon_unit_realm_scout_up.tga`, 50x50, uncompressed 32 bit TGA stored bottom-up, with a footer; the alpha only rounds the corners. A loose file with the original name works.

### 9.8 The shot: projectile, trail and sound are ONE effect
- The visible arrow is **not** `projectile_*.drs`. It is `<Element type="Mesh" resource="ME_Arrow.drs">` inside an effect XML, together with the trail and the sound.
- The exe knows two of them (CVisProjectile, code at 0x76ce53): projectile type 2 -> `base\gfx\effects\effect_misc_bolttrail_sound.xml`, anything else -> `effect_misc_arrowtrail_sound.xml`.
- **The Realm Crossbowman uses the ARROW effect** (confirmed: only overriding that one changed the shot). Both are overridden now, so **every bow and crossbow in the game fires plasma**.
- Sound chain: effect XML -> `base\sound\04_spells\effect_realm_mech_shot_sound.xml` -> `realm_mech_plasma_shoot1-4.wav` (mono, 16 bit, 44.1 kHz; original lengths kept because the effect is set to loop).
- Effect meshes and their textures live in `base\gfx\effects\`.
- **Lead for a per-unit shot:** in the same function a projectile can bring its own effect name (virtual calls +0x5c / +0x60). Not investigated.
- Launch points: `base\data\projectilestartpositions.xml`, and an offset in the unit record.
- **Arc of the shot:** no setting found in the XML/Lua files; it looks hard-coded in the exe (CGdProjectileArrow). We decided not to patch the exe.

### 9.9 Loose files and names: what is proven
- Loose `.drs`, `.tga` and effect `.xml` files with **original** names override the paks.
- New names reached through a changed GameData.cff record work for `.drs`, `.ams`, `.ska`.
- Unproven: whether loose `.ams` / `.ska` / `.wav` with original names are ignored. It looked that way, but the wrong-hand rifle and the wrong shot effect explain what we saw. New names avoid the question.

### 9.10 The mech rifleman as installed
- **27 files** in the active profile. A complete copy in game folder layout: `_modding_work\mech_rifleman\final\` (detailed model; the 6 files in `light\` go on top). The `step1`-`step8` folders next to it are history; do not install from them.
- **GameData.cff:** only unit 70 in table 9006 changed (45 bytes, names of equal length): `figure_realm_mechs`, `weapon_realm_mechs_crossbow`, `figure_realm_mechtrooper.xml`. Stats, cost and abilities are untouched. `_vanilla` holds the original. In multiplayer everyone needs the same database.
- Original design built in code, no downloaded assets. 4,800 triangles, 3 meshes (8/13/13 bones); the old crossbowman has 1,006 triangles, the Human Titan 4,100.
- **Light version** in `mech_rifleman\light\` (6 files, same names as in `final\`): 1,808 triangles instead of 4,800, rifle 272 instead of 660, textures 512/256. `units/parts.py` builds it by default; `SF2_MECH_LITE=0` builds the detailed one. **INSTALLED 2026-12-22, not yet confirmed in game.** To go back, copy the same 6 files from `final\`.
- **Own clips:** walk, run, idlewar, aim, aim_65degree, shoot, shoot_65degree. The combat clips share one shouldered pose; the 65 degree ones raise the muzzle only 14 degrees (`UP` in `anims2.py`), so the mech does not aim steeply at flyers.
- **Still original:** idle, idlespecial, hit1-3, die. In hits and death the hands let go of the rifle.
- Campaign: Realm Crossbowmen trained there are presumably mechs too (same 9006 record, not tested). The NPCs "Deadeye" and "Helfdans Crossbowman" stay human (table 9005, original files).

### 9.11 Scripts in `units/`
Needs bpy, numpy, scipy, Pillow, cairocffi, gcc. Paths are in `cfg.py`.

| Script | Purpose |
|---|---|
| `sf2skin.py`, `pose.py`, `model.py` | parse containers, skeleton, skin, `.ska`; pose and skin a model |
| `sf2fig.py`, `skaw.py` | WRITE figures, static models, animations |
| `parts.py`, `build.py`, `asm.py`, `tex.py` | mech and rifle design, UV, baked and painted textures |
| `build_all.py` | model, textures and first animations (`export.py`, `bolt.py`, `anims.py`). Do not run `export.py` before `tex.py` has finished |
| `anims2.py` | the combat clips now in use (walk/run come from `anims.py`) |
| `refit_left.py` | **the rifle now in use**, moved into left-hand space. Run after `build_all.py` |
| `effect_bolt.py`, `sound.py`, `icon.py` | plasma effect, shot sounds, unit icon |
| `fast.py`, `r.c`, `film.py`, `prev.py`, `rend.py` | fast renderer, video, Blender renders |

`build_all.py` still writes the OLD file names; rename as in 9.10 when installing.

### 9.12 Open points
- The player has not decided whether bows should get their normal arrows back (needs the per-unit lead in 9.8).
- Not checked: frame rate with large armies, shots at flyers, the campaign.
- Voice lines are the originals; the player does not mind.
- Possible polish: own idle, hit and death clips.

---------------------------------------------------------------------------------------------------
### 9.13 Second batch: lightsaber soldier and missile tank (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
Complete copies in game folder layout: `_modding_work\blade_trooper\final\` and `_modding_work\missile_tank\final\` (the latter holds the current `GameData.cff`). State before: `_modding_work\GameData_before_units2.cff`, `list_before_units2.txt`. 54 files, all with new names; originals stay untouched, so other users of the old models (campaign) keep them.
- **Unit 81 Realm Soldier** -> `figure_realm_bladetrooper` (1,644 tris) + `weapon_realm_energyblade` + `weapon_realm_energybuckler`. Same skeleton, plays the ORIGINAL `figure_human_guard_*.ska`. Own `.ams`, own sound XML (swings `realm_blade_swing1-4.wav`), blade glow `Effect_RealmBlade_Glow.xml`.
- **Unit 72 Realm Mounted Crossbowman** -> `figure_realm_missiletank` (1,952 tris) + `weapon_realm_missilepod` (500). Horse and rider skeleton with REWRITTEN bind pivots, 12 new `.ska`. Missile `Effect_RealmTank_Missile.xml`, exhaust `Effect_RealmTank_Exhaust.xml`, launch offset in the record changed to (0.36, 1.85, 0.30).
- Stats, price and abilities unchanged. Icons replaced under their original names.

**Unit record parts (table 9006, also 9005):** after the display name `u32 count`, then `[u32 unit][u16 slot][u32 len][path][u32 0]`. Slots: 5 body figure (.drs) or body effect (.xml), 7 left hand, 8 right hand (model AND a second entry with an effect, as in unit 704), 10 shield, **16 the unit's own projectile (.drs or effect .xml)**, 24 separate death model, 52 effect when hit, 53 effect on death (only seen on units that vanish; not used for the tank). A unit can have several entries with the same slot.
**Own projectile per unit, from the exe:** the CVisProjectile constructor (0x76cdc0) picks the bolt/arrow effect first and then replaces it with the unit's own path if there is one (virtual +0x5c / +0x60), for every projectile type. That is the clean way to give one unit its own shot. Seen in the code and in original data (unit 92 axe, 364 ghost archer); not yet seen in game with our files.
**Effects:** `<Link parent="Source" slot="SpellCastHand_R">` pins an element to an `.ams` slot, `parent=""` for projectiles; world="1" leaves particles behind. Particle sheets are grids: `Particle Texture Division` 3 = 8x8, 2 = 4x4; `Shape` = row*8+column (std_particles: 4 soft glow, 6/7 smoke, 26/27 fire).
**`.ska` versions 2-6** share header, times and keys; the tail starts with f32 duration, i32 loop. Treads: sawtooth position keys with explicit linear tangents (3rd item of a track in `skaw.write_ska`).
**Next step if the tank fires missiles in game:** give the mech (70) its own slot 16 entry with a copy of the plasma effect, then remove `effect_misc_arrowtrail_sound.xml` and `effect_misc_bolttrail_sound.xml` from game and list, so normal bows shoot arrows again. Until then all bows still fire plasma.
Scripts: `soldier.py`, `tank.py` (design), `build_soldier.py`, `build_tank.py`, `tank_anim.py`, `fx.py`, `build_fx.py`, `sound2.py`, `icon2.py`, `prev2.py` (preview), `install2.py <source GameData.cff> <output folder>` (collects files, edits the records, checks references).

### 9.14 Third batch: robot knight and hover gunship (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
Complete copies: `_modding_work\robot_paladin\final\` and `_modding_work\hover_gunship\final\` (the latter holds the current `GameData.cff`). State before: `GameData_before_units3.cff`, `list_before_units3.txt`. 47 files, new names, originals untouched. Some sounds are shared with 9.13 (`realm_blade_swing*`, `realm_tank_hit*`, `realm_tank_explode`), so removing the soldier or tank also needs a look here.
- **Unit 71 Realm Paladin** -> `figure_realm_cyberpaladin` (3,656 tris; the original has 2,584) + `weapon_realm_longsaber` + `weapon_realm_kiteshield`. Horse and rider are ONE figure; in the bind pose the rider floats above and behind the horse. Plays the ORIGINAL `figure_human_paladin_*.ska`. Glow `Effect_RealmPaladin_Glow.xml`. ORNG is painted gold in `build_knight.py`.
- **Unit 73 Realm Mage** (originally a wizard on a griffin) -> `figure_realm_hovergunship` (1,896 tris) + `weapon_realm_arccoil`. Mage skeleton (112 bones) with REWRITTEN bind pivots, 10 new `.ska`. `Effect_RealmGunship_Coil.xml` (coil and arc glow), `Effect_RealmGunship_Death.xml`.
- **The mage's basic attack is MELEE** (all range floats in the record are 0; the griffin claws). The gunship therefore shows a 2.1 m electric arc: five mesh pieces on the left arm bones, parked inside the nose and thrown out between 44 % and 60 % of the attack clips (`ZB`, `F0`, `F1` in `gunship_anim.py`). Spells use `cast` (job 18) and `resolve` (job 19).
- **Flying units have no die clip (no job 12).** They vanish and `Effect_Misc_FlyingDeath.xml` plays; slot 53 replaces it per unit.
- Flyers are modelled around height 0; the game adds the flying height (seen in the original clips, not measured).
- Loops with spinning parts need an EVEN number of turns, otherwise the quaternion sign does not close.
Scripts: `knight.py`, `gunship.py` (design), `build_knight.py`, `build_gunship.py`, `gunship_anim.py`, `build_fx2.py`, `sound3.py`, `icon3.py`, `install3.py <source GameData.cff> <output folder>`.

### 9.15 Fourth batch: crystal elves (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
The player chose "crystals only" (teal crystal, white opal, gold bands, mint glow, team colour crystals). Complete copy: `_modding_work\crystal_elves\final\` (holds the current `GameData.cff`, md5 5dba58ac7748c8be8b451d10cfe248d6). State before: `GameData_before_elves.cff`, `list_before_elves.txt`. 75 files, new names (`*realm_crystal*`), only the three icons keep the original names. Undo: put those two files back.
- **Unit 75 Realm Ranger** -> `figure_realm_crystalranger` (776 tris, original 1,084) + `weapon_realm_crystalbow` (178). Plays the ORIGINAL `figure_elf_archer_*.ska`, so it is the safest of the three. Slot 7 `Effect_RealmCrystal_Bow.xml`, slot 16 `Effect_RealmCrystal_Arrow.xml` (own mesh `ME_RealmCrystal_Arrow.drs`, own sound), so it no longer uses the generic arrow that was turned into plasma.
- **Unit 76 Realm Druid** -> `figure_realm_crystaldruid` (1,044 tris, original 1,237) + `weapon_realm_crystalstaff` (208). 13 new `.ska`: original clips with new tracks for the leg bones only. The legs are hidden by the skirt, so knee/ankle/ball carry six crystals that orbit her, contract while casting, burst out on release and drop when she dies.
- **Unit 74 Realm Treant** -> `figure_realm_crystaltreant` (2,184 tris, original 4,266). 12 new `.ska`, same trick with the inner toe bones (`toe_in_00..02`): six crystals orbit the crown. Slot 5 (second entry) `Effect_RealmCrystal_Heart.xml` on SpellHit.
- All three: slot 52 = `Effect_NoEffect_NoSound.xml` (no blood).
- One shared texture `texture_realm_crystalelves_col/_spec.dds` (1024x512 atlas, 7 tiles, painted in code, no baking). Tile TEAM has spec alpha 0.
- Orbit rule: the ring has 1/3-turn symmetry, so each loop turns a multiple of 1/3 and ends on the next identical crystal. The last key sits at 0.9995, not 1.0 (original loops never have a key at 1.0).
- The dead bodies of ranger and druid: the originals also ship `figure_elf_*_dead.drs`; GameData does not reference them for these units, so nothing was made.
Scripts: `crystal.py` (shard builder, atlas), `crystal_elves.py` (designs), `crystal_anim.py` (orbits), `build_fx3.py`, `sound4.py`, `icon4.py`, `install4.py <source GameData.cff> <output folder>`.
Not installed: a package with lighter versions of the mech models (`SF2_lighter_models.zip`, sent to the player in chat).

## 11. Pact & Clans sci-fi buildings (2026-12-22)
**The Pact part is replaced by section 35 (Void Cult).** All Pact and Clans buildings, upgrades, scaffolds and ground pads are installed (233 files, listed in the active profile). Pipeline and notes: `toolkit/factions/README_PACT_CLAN.md`. Not yet checked in game.

## 12. Castle, Order Stronghold and Citadel in the mech style (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
- Replaces the KayKit versions of `castle_main`, `human_order_stronghold_main` and `human_order_stronghold_upgrade` (Citadel of Wisdom). Same file names, new textures `building_realm_mech{castle,stronghold,citadel}_col/_spec.dds`. Copies: `_modding_work\mech_castle_citadel\final\`; the KayKit versions are in `before\`. Scaffolds and ground decals are unchanged.
- Triangles: castle 3,744 (KayKit version 6,626), stronghold 1,456 (2,680), citadel 2,240 (3,998). Texture 2048 per building.
- Scripts: `units/fortress.py` (design), `units/build_fortress.py castle|stronghold|citadel` (needs `SF2_REALM_ORIG` = `extracted\realm_all` and `SF2_TOWER_REF`). It uses the unit pipeline (`parts.py`, `makeunit.py`, `tex.py`); `makeunit.HALF` bakes the shading at half size, `tex.BK` holds the bake settings for big models.
- **The originals of castle and stronghold are symmetric about the DIAGONAL: their front points to (-x,-z), straight at the default camera.** The older KayKit buildings were built with the front along -z. `turn()` in `build_fortress.py` does the 45 degree rotation. Not checked for the other buildings.
- **CGdLocatorList (magic -196433635):** 12 byte header (third i32 = count), then 52 bytes per entry: 9 floats rotation, 3 floats position, i32 type. Types: 1 exit, 3 rally, 4 spots around the building, 7/8 probably damage fire and smoke, 10 health bar, 12 flag on the roof, **17 torch flame, 13 hanging banner, 14 standard flag, 18 chimney smoke** (CORRECTED in section 16: an earlier version of this note had 13 and 17 swapped; matched by position and table 9008, not proven in game). Positions can be edited; that is how the flames were moved onto our stacks and bowls. The upgrade file has an empty list, so the main file's flags presumably stay.
- **Building spec textures use alpha as a shadow/occlusion mask, not as a team colour mask** (judged from the original textures). Player colour on buildings comes only from the flag models.

## 13. Elven buildings in the crystal style (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
- Replaced (same file names): `elf_elen_shrine_main` (1,834 tris), `elf_elen_shrine_upgrade` = Eldar Grove (2,148), `elvenfortress_main` (1,948), `headquarter_upgrade_elves` (934), `tower_upgrade_elves` (632), and the ground decals of shrine and fortress. New textures: `building_realm_crystal_col/_spec.dds` (2048x1024 atlas from `crystal.py`, sapphire instead of the team tile), `building_realm_crystal_decal_col.dds`. GameData is unchanged. Scaffolds, building icons, HQ base and tower base are unchanged.
- Copies: `_modding_work\crystal_buildings\final\`; the versions before are in `before\`, the list in `list_before_crystal_buildings.txt`. Script: `units/crystal_buildings.py` (needs `SF2_REALM_ORIG` and `SF2_TOWER_REF`).
- **DECODED, corrects 4.6: an upgrade in table 9008 has two lists: parts to ADD (`u32 count`, entries), then parts to REMOVE (`u32 count`, entries).** What is not removed stays visible:
  - HQ and tower upgrades: remove nothing, so they are overlays.
  - **Eldar Grove: adds `_upgrade`, removes only `_addon`. The shrine main model STAYS, so the grove is an overlay.** The new grove is built for that.
  - **Workshop: adds `blacksmith_upgrade_main`, addon and decal, removes only the blacksmith decal. The blacksmith main STAYS**, so our full Workshop model is probably drawn on top of the blacksmith. Not fixed yet.
  - Cattle Farm, Citadel and Master Armory remove the old main model, so they are full replacements. This answers the Cattle Farm question in section 6.
- Moved locators: only the roof flag (type 12) of shrine and fortress.

## 15. Human HQ and tower upgrades in the mech style (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
- Replaced (same names): `headquarter_upgrade_human` (2,180 tris: armoured guardian with a planted energy sword, missile bastion, two barriers) and `tower_upgrade_human` (1,340 tris: armoured base with four buttresses, collar, gun deck with two twin guns and two missile boxes). New textures `building_realm_mechhq_col/_spec.dds`, `building_realm_mechtower_col/_spec.dds` (2048). `tower_upgrade_elves` was rebuilt (724 tris) so that it stacks.
- **The three race upgrades STACK on HQ and tower, so always check all combinations.** Space on the HQ (x, z): human (-4.1, 4.0) and (4.15, 4.05), elves (4.35, -3.25), dwarves about (-4, -3.9). Layers on the tower: human base r 1.72 up to 1.05, buttresses at 45/135/225/315 degrees out to r 2.0, collar 3.35-4.02, gun deck 4.55-5.5, weapons up to about 6.6. Elves: crystals between the buttresses, small shards at 4.3 under the deck, ring at 7.4 above the weapons. Dwarves: ring wall r 1.75-2.75 up to 1.35.
- Copies in `_modding_work\mech_upgrades\` (`final\`, `before\`), list in `list_before_mech_upgrades.txt`. Script: `units/mech_upgrades.py` (needs `SF2_REALM_ORIG`, `SF2_REALM_NOW`, `SF2_TOWER_REF`); its `XP` class places and turns groups of parts.
- Still in the space base style: HQ and tower themselves.
- Dwarves: the player chose magma + drill, see section 16. The Warrior Guild trains all dwarves and is unlocked by the dwarven HQ upgrade, so it belongs to the dwarf style.

## 16. Magma + drill dwarves: units, buildings and upgrades (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
The player chose "magma and drill, but more magmatic", wants to FEEL their aura, and wants them light. Black iron and basalt, glowing lava cracks, brass, flames, embers, drills. Complete copy: `_modding_work\magma_dwarves\final\` (holds the current `GameData.cff`, md5 b9901c75a13f8c4257db95992b81dd9d); overwritten files in `before\`. State before: `GameData_before_magma.cff`, `list_before_magma.txt`. 80 files, list.txt now has 594 entries. Undo: put those two files back and copy `before\base\gfx` over.
- **Unit 77 Realm Defender** -> `figure_realm_magmadefender` (1,262 tris, original 1,032) + `weapon_realm_magmahammer` (152) + `weapon_realm_magmashield` (404). **Unit 78 Realm Elite** -> `figure_realm_magmaelite` (1,010; original 1,024) + `weapon_realm_magmasaw` (184) in both hands. Both play the ORIGINAL clips.
- **Unit 79 Dwarven Catapult** -> `figure_realm_magmamortar` (1,638; original 1,184), tracked magma mortar with a front drill. Onager skeleton (11 bones) with rewritten pivots and 6 new `.ska`: wheels = wheels, `throwing_arm_1` = barrel (recoil), `throwing_arm_attatchment_stone` = boulder in the barrel (hidden after the shot, reloads after 0.55 s), `lever_1` = drill, `glas_1` = lower track links. Wreck `figure_realm_magmamortar_die.drs` (slot 24, static). Slot 16 = `Effect_RealmMagma_Boulder.xml` (own mesh, flame, smoke). Launch point (3 floats in record 79) moved to the muzzle: (0, 2.77, -0.66).
- Aura = second entry in slot 5 (`Effect_RealmMagma_*Aura.xml`) plus weapon effects in slots 7/8. 39 to 67 particles per unit. No real light on units, only glow sprites. Slot 52 = no blood.
- One texture for all: `texture_realm_magmadwarves_col/_spec.dds` (1024x512).
- **Buildings** (same file names): forge (964 tris; original 2,012), Master Armory (1,352 + addon 348 with a spinning drill and gear, own `_addon_animation_1.ska`), Warrior Guild (1,050; original 3,471), HQ dwarven upgrade (796), tower dwarven upgrade (990), three ground decals. Textures `building_realm_magma_col/_spec.dds`, `building_realm_magma_decal_col.dds`.
- **DECODED: in table 9008 an entry is `[u32 id][u8 slot][u8 0 main / 2 upgrade][u32 len][path][u32 0 or animation path]`. Slot 0x2a = torch effect. Every building has its own torch path, so it can be changed per building.** Forge and guild now use `Effect_RealmDwarf_Lava.xml` (orange light, glow, flame, embers); Elen Shrine and Elven Fortress use `Effect_RealmCrystal_Lamp.xml` (mint light instead of a fire inside a crystal).
- EXPERIMENT: the HQ and tower dwarven upgrade files had an empty locator list; both now have two torch locators (type 17). If the game reads them, normal torches burn on the braziers. If not, nothing happens. Check this in game.
- **Fixed: castle and stronghold.** Types 13 and 17 had been swapped, so torches and banners would have been in each other's place. Only the locators changed (`fix_locators.py`, `fortress.py` corrected).
Scripts: `dwarf_kit.py` (shape builder, atlas painter), `magma.py` (textures, writers, locators), `magma_buildings.py`, `magma_units.py` (designs and catapult clips), `build_fx5.py`, `sound5.py`, `icon5.py`, `fix_locators.py`, `install5.py <source GameData.cff> <output folder>`, `preview_magma_*.py`. They need `SF2_REALM_ORIG`, `SF2_REALM_NOW`, `SF2_TOWER_REF`, `SF2_DWX`.

## 17. Craftsman = builder drone (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
The player picked the hover drone out of three ideas (`worker_concepts.py`: builder bot, engineer in an exosuit, drone). Yellow work drone with one eye, four fans, two arms, team colour on roof, shoulders and back. Copy: `_modding_work\builder_drone\final\` (current `GameData.cff`, md5 9380a1e2221cdfdb75e4074eedbe9b6f), overwritten files in `before\`. State before: `GameData_before_drone.cff`, `list_before_drone.txt`. 56 files.
- **Unit 69** -> `figure_realm_builderdrone` (1,068 tris; original 998) with 17 new `.ska` (all clips of the original `.ams`, same durations). Own `.ams`, sound file, `Effect_RealmDrone.xml` (thruster glow, beacon, sparks; 32 particles).
- **DECODED: `base/data/workertools.xml` (newest copy in sf2_base24.pak) sets the tools of every race.** `fraction id` 1 = Realm; `equipment id` 0 axe, 1 hammer, 2 pickaxe, 3 sickle. We ship a loose copy where only the Realm lines point to `weapon_realm_chainsaw / weldgun / rockdrill / lasercutter`. The unit record itself only lists the hammer.
- **DECODED: the carried goods are fixed paths in SpellForce2.exe: `good_human_worker_iron / _lenya / _stone.drs`, shared by ALL races.** So Pact and Clan workers carry our containers too. They hold them from above, the drone from below, so the models are open on both sides. `_log`, `_silver` and `_mithrill` exist but the exe does not name them.
- `base/sound/figure_human_worker.xml` is also a default path in the exe (used when a unit has no sound file, judged from its place in the code); left original.
- Animation (`drone_anim.py`): fully procedural. The whole body is one rigid piece moved by the pelvis; arms by two-bone IK; fans spin on the leaf bones `ball_l/r` and `eyelid_l/r_END`, whose pivots were moved to the fan centres in the skeleton.
- Spark trick: slot `SpellCastEye_R` points to `head_EFFECT_END`. That bone waits 4 m under the ground and jumps to the tool tip only while the tool works.
- Icons: `icon_unit_realm_worker_up` and the `_stone`, `_iron`, `_lenya` versions. The first one is also used by some undead and beast units in the campaign.
Scripts: `drone.py`, `drone_anim.py`, `build_fx6.py`, `sound6.py`, `icon6.py`, `install6.py <source GameData.cff> <output folder>`, `preview_drone.py`, `preview_drone_sheet.py`. Originals: `extracted\worker`, `extracted\worker_data`.

## 18. Realm Titan = Living Star (installed 2026-12-22, NOT YET CONFIRMED IN GAME)
Chosen from four ideas (`titan_concepts.py`: Trinity, Storm Archangel, War Colossus, Living Star). Plates of black and gold armour around a small sun, four blade wings, spinning halo, three orbiting planets (crystal, magma, metal = the three races), two star blades. Copy: `_modding_work\living_star\final\` (current `GameData.cff`, md5 aa17e5ec9605e43f94e71d16cb5e4c12). State before: `GameData_before_star.cff`, `list_before_star.txt`. 47 files.
- **Unit 80** -> `figure_realm_livingstar` (3,465 tris; original 4,100) + `weapon_realm_starblade` in both hands (196 each; original axe 532, sword 350). The body plays the ORIGINAL clips unchanged. Only free bones got new tracks: `special_1_l` = halo, `special_1_r`, `cloth_rear_1_l/r` = planets (their pivots were moved in the skeleton), `head_EFFECT_END` = impact point, `mouth_EFFECT_END` = flare. The last two wait 30 m under the ground and jump into place for the impacts and leaps.
- **The Titan's lightning spell (Divine Bolt) is a shared spell; the player wants it left alone.** His `.ams` uses `special_cast` (2.0 s, leap with both blades raised) and `special_resolve` (1.0 s, landing). `cast` and `resolve` exist but are NOT used by the action list.
- **DECODED: effect links accept full bone names as slot, for example `slot="Fig_head_tskel_a"`** (used by original effects), so emitters can sit on any bone without a slot in the `.ams`. Slot names found in original `.ams` files also include Head, Chest, SpellResolve, LeftShoulder, RightShoulder, LowerArmLeft/Right, KneeLeft/Right, SpellHitFeet.
- Effects: `Effect_RealmTitan_Star.xml` (418 particles, 3 real lights), `Effect_RealmTitan_BladeL/R.xml` (136 each). Heavy on purpose: the game expects few Titans. Lower the `Particles` values if it is slow.
- Own sounds (swings, hits, steps, wings, charge, slam, death) and icon. Slot 52 = no blood.
Scripts: `livingstar.py`, `livingstar_anim.py`, `build_fx7.py`, `sound7.py`, `icon7.py`, `install7.py <source GameData.cff> <output folder>`, `preview_star.py`, `preview_star_sheet.py`. Originals: `extracted\titan`.
With this unit all 13 trainable Realm units have a new look.

## 19. Realm base buildings, round 1: headquarters, tower, working buildings (not seen in game yet)

Everything of the Realm base now uses our own models; no KayKit building model is drawn any more by the ten buildings below.

- Files: `_modding_work/base_buildings/{final,before}`; scripts `toolkit/units/base_kit.py` (4x4 atlas, builder class `B`, writers, animated addons), `base_buildings.py` (the designs), `build_base.py` (writes all), `install8.py` (table 9008), `preview_base.py`. Reference files for a rebuild: `toolkit/reference/realm_base/{orig,ska}` (env `SF2_REALM_ORIG2`, `SF2_REALM_SKA`).
- One texture for all: `building_realm_mechbase_col/_spec.dds` (2048 / 1024, 16 tiles). Ground: `building_realm_mechbase_decal_col.dds` and `building_realm_mechbase_farm_decal_col.dds`.
- Triangles (old -> new): headquarters 5614 -> 2262, tower 824 -> 780, farm 1894, Cattle Farm 2496, Stonemason 800 + 316 moving, Smeltery 1048 + 188 moving, Alchemist 1778, Blacksmith 1092, Workshop add-on 704 + 56 moving, Hall of Heroes 1272, building sites 508 each.
- **Workshop flicker, cause and fix.** The Workshop upgrade in table 9008 ADDS `blacksmith_upgrade_main`, `_addon` and `_decal` and removes only the old decal, so the Blacksmith stays visible. The Workshop file used before was a complete building, so both were drawn in the same place. The new Workshop is only an assembly bay on the free yard right of the Blacksmith (x 1.3 to 4.7), like the original. No data change was needed.
- Headquarters: four flat landing pads mark the upgrade corners (blue = human, two at the back; light blue = elves, front right; lava = dwarves, front left). Pads are lower than .12, so the upgrades cover them. Free space kept: hero spots type 9 at (+-1.79,-2.72), team banners at |x| .7 to 1.45, z -4.52.
- Tower: shaft radius stays below 1.0 between y .85 and 6.0, so the collars of the human and elven upgrades still fit.
- Hall of Heroes: the hero spot (type 9) is at y 3.43; the platform top is built to that height.
- Animated addons: pivots of the original joints are moved with `addon()` in `base_kit.py`, each with its own `.ska` under the original name (stonemason drill, saw and stone; smeltery ladle and ingots on the belt, which dive into the belt before they jump back; Workshop crane).
- Building sites: `frame(x0,x1,y0,y1,h)` makes the scaffold for any footprint.
- Table 9008: torch effect (slot 0x2a) of eight records replaced: `Effect_RealmBase_LampBlue.xml` (headquarters, tower, farm, Stonemason, Hall of Heroes), `LampAmber` (Smeltery, Blacksmith), `LampPurple` (Alchemist). The torch effect belongs to the main record, so upgrade locators would show the same lamp. Therefore the extra torch locators in the dwarven headquarters and tower upgrades (section 16, experiment) are removed again.
- Locators moved: roof flags, hanging banners, lamps, chimney smoke (Blacksmith, Smeltery). Type 18 (chimney smoke) has no effect entry in those two records, so no smoke is expected there.

## 20. In-game findings of 2026-12-22 (evening test)

- Seen working in game: lightsaber soldiers, builder drone, new building sites, new ground and yellow working buildings (screenshots).
- **Emitters with `world="1"`: the emitter box (`Emitter Geometry`) keeps the axes of the map. Only its centre (`Translate`) follows the bone.** A long box along a sword therefore shows as a fixed horizontal line across the blade. Rule: long boxes only with `world="0"`; with `world="1"` use boxes that are equal in x and z, or several small ones along the weapon.
- Fixed by this rule: `Effect_RealmBlade_Glow`, `Effect_RealmPaladin_Glow` (element `swing` removed), `Effect_RealmTitan_BladeL/R` (`swing` removed, drops split in three), `Effect_RealmTitan_Star` (plasma, burst and ring boxes), `Effect_RealmTank_Exhaust` (one emitter per pipe), `Effect_RealmCrystal_Staff`. Old files: `_modding_work/effect_fix_1/before`.
- Farm ground: the original `human_farm_decal` meshes are squares turned by 45 degrees, so only a corner showed in front of the farm. `ground_rect()` in `build_base.py` now writes a ground of any size, square to the building. Both farms use `building_realm_mechbase_decal_col`; the separate farm ground texture is gone from section 19.
- Glow tiles do not glow by themselves in the game, they are lit like any texture. Molten metal needs a bright, smooth texture (dark islands looked like animal fur). Specular of large light surfaces: 30 or less, glass 16, otherwise they burn out to white in the sun.
- Green shapes on top of buildings are the engine's outline of own units standing behind them, not a texture error.

## 21. Crossbowman (mech rifleman): a third of the damage, three times the attack speed (2026-12-22, asked by the player)

- **DECODED, attack block in the tail of a 9006 unit record: `02 [u32 attack interval in ms] ...`, then f32 range, later `[f32 min damage][f32 max damage]`, then the cost list.** The meaning of the interval is read from comparing units (Soldier 1500, Crossbowman 2500, Titan 2500, worker 1300); it still needs the check in game.
- Unit 70: interval 2500 -> 833, damage 12 to 24 -> 4 to 8, range 14 unchanged. Only 5 bytes of table 9006 changed. GameData.cff is now `f4456e9b798406df8824ca70fab6fd2a`.
- `figure_realm_mech_shoot.ska` and `_shoot_65degree.ska`: length set to 0.70 s so that one shot fits into 0.83 s (length = f32 at file end - 8).
- Undo: copy `_modding_work/crossbowman_rapid_fire/before` back. In multiplayer everyone needs the same database.

## 22. Living Star, second version (2026-12-22, not seen in game yet)

- Reason: in game the first version (section 18) looked like loose plates with gaps, and the wings floated beside the body.
- `livingstar.py`: closed suit of armour (dark undersuit volumes everywhere, shells around them), sun in the chest with a golden ring, full helmet with crown, large shoulders, armoured wing arms on bones `arm`, `elbow`, `wrist`, `index_1`, three layers of feathers, closed halo. 7,085 triangles (original Titan 4,100, first version kept in `livingstar_v1.py`). Same skeleton, animations, sounds and file names. The wing mesh group uses 24 bones, which is the limit.
- New engraved textures (`rich()`), new icon, glow of chest and face moved in front of the armour in `Effect_RealmTitan_Star.xml`.
- Undo: `_modding_work/living_star_v2/before`.

## 23. Violet druid, darker crystals (2026-12-22, not seen in game yet)

- In game ranger and druid looked the same: both white and mint, burned out by the sun.
- Druid (unit 76): own texture `texture_realm_crystaldruid_col/_spec.dds` (violet crystal, magenta, pink light) for body and staff; `Effect_RealmCrystal_Staff.xml` is pink and violet. Same shape, triangles and animations.
- Ranger and treant: `texture_realm_crystalelves` is a deeper teal with darker tips, shine 92 -> 46 and 84 -> 34. Crystal buildings have their own texture and did not change.
- `crystal.atlas(D, pal, spec, name)` takes colour ramps per unit. New icons for all three. Undo: `_modding_work/violet_druid/before`.

## 24. Timing of ranged attacks, DECODED from the exe (2026-12-22)

- The first try of section 21 broke the Crossbowman: he aimed and never shot (seen by the player in game).
- A ranged attack is two jobs. `kGdJobHitTargetRanged2` (id 7, the shot) has a FIXED length from `base/data/GdBaseValues.xml` (`<Job id="7" duration="1000" />`, in pak sf2_base01). `kGdJobHitTargetRanged1` (id 6, aiming) gets attack interval minus that length (constructors 0x8900f0 and 0x891b40, lookup 0x6f1d30). **Interval below the length of job 7 gives a negative number that is read as unsigned: the unit aims for weeks.** Time runs in steps of 0.1 s. This also confirms that the u32 from section 21 is the attack interval in ms.
- Fix: own loose `base/data/GdBaseValues.xml` with job 7 = 500. Crossbowman: 0.3 s aiming + 0.5 s shot. For all other ranged units and towers the attack interval stays the same, only the shot part is 0.5 s shorter and the aiming part 0.5 s longer. `figure_realm_mech_shoot*.ska` are 0.50 s long.
- The same file holds the walking speeds (`WalkSpeeds`) and other job times (cast 1000, critical hit 300, corpse 19000).
- Undo together with section 21: remove `GdBaseValues.xml` and its line in list.txt.
- Second step, asked by the player ("even faster"): Crossbowman interval 400 ms (0.1 s aiming + 0.3 s shot), damage stays 4 to 8, job 7 = 300, shoot clips 0.30 s. GameData.cff `c89d64ec2ed45a8761e37747a19ecefb`. That is 6.25 times the original rate and about twice the original damage per second. The 0.8 s version is in `_modding_work/crossbowman_rapid_fire/step1_0.8s`. The floor with these jobs is interval = job 7 + 100.
- Armour: the unit value is a small flat number, and one spell in the exe computes max(0, value - armour) (0x8b5dcc). The formula for normal hits was not found, so very small damage per shot is risky.

## 25. Armour, DECODED from the exe (2026-12-22)

- Function 0x88ef20, once per damage entry of a hit: `roll = min + random(max - min)`; **damage type 1: `max(0, roll - armour)`; every other type: `roll`, armour is ignored.** Armour is a flat number, there is no minimum damage.
- Unit record (9006): at byte 9 `u16 health, u16 mana, u16 armour`. Damage entry in the tail: `u32 count`, then `[u8 type][f32 min][f32 max]`. Realm armour: Craftsman 0, Crossbowman 5, Druid 5, Ranger 6, tank 7, Soldier 8, Titan 9, Elite 9, Mage 10, Treant 10, catapult 10, Paladin 12, Defender 15.
- Type 3 (direct damage) ignores armour: the tank, the Clans Axeman and the second attack of the Fire Gargoyle use it. Some skills turn type 1 into 3 for a hit. Buildings take no damage from types 2 and 7 (0x8222a0).
- After that the receiver (0x813cd0) multiplies by the difficulty: damage to one side x 0.75 / 1 / 1.2 / 1.3, damage to the other side x 1.25 / 1 / 0.9 / 0.8.
- **Consequence for section 24:** the Crossbowman with 4 to 8 damage does nothing against armour 8 or more. The note "about twice the original damage per second" is only true against armour 0.
- **Fix, agreed with the player:** Crossbowman (70) damage entry is now type 3 (ignores armour), 1 to 3 per shot, interval 400 ms = 5 damage per second against every target (original: 7.2 against armour 0, 4.4 against 7, 1.4 against 15). GameData.cff `d91b54854802c5a33037e2a676dafd5c`. Previous file: `_modding_work/crossbowman_rapid_fire/step2_0.4s_4to8`.
- Then raised a little on request: 2 to 4 per shot = 7.5 damage per second against every target. GameData.cff `e47a0be443fce74adcada17c0e424598` (current).

## 26. Flight path of shots, DECODED; patched copy of the exe (2026-12-22, tested by the player in game: works)

- Function 0x8cd820 moves a projectile on a straight line and adds `arc * clamp(distance/50, .1, 2) * (1 - t*t)` to the height. The arc height is a constant pushed by each class: CGdProjectileArrow 5.0 (0x8c973a each step, 0x8c9cff launch), CGdProjectileTowerArrow 5.0 (0x8cc24a, 0x8cc3d8), CGdProjectileRockBullet and CGdProjectileFireBall 20.0 (0x8cb7fa, 0x8ca3d1). No data file sets it.
- `SpellForce2_straight.exe` in the game folder = copy with CGdProjectileArrow set to 0.0 (4 bytes: 0x4C973D, 0x4C973E, 0x4C9D02, 0x4C9D03). Made by `toolkit/patches/straight_shots.py`. **`SpellForce2.exe` is unchanged** (md5 `63511a9ed898dc00457c5fb588832b21`).
- Applies to every unit that uses the arrow class: all archers and crossbows of all races, probably the missile tank. Towers, rocks and fireballs keep their arc. Travel time and damage do not depend on the arc.
- No code signature, no checksum, no fixed file name; `steam_appid.txt` is present, and the player confirmed that the copy starts and runs.

### 26.1 Tower shots straight too (2026-12-22, user confirmed: straight shots work)
- `SpellForce2_straight.exe` now also has CGdProjectileTowerArrow at 0.0 (4 more bytes: 0x4CC24D, 0x4CC24E, 0x4CC3DB, 0x4CC3DC), md5 `c80d3984a30f27fe69b2fce5a3461adf`. The version before (units only) is `toolkit/patches/SpellForce2_straight_v1.exe.bak`. Rocks and fireballs keep their arc.

## 27. Realm Tower shot, look only (installed 2026-12-22, not seen in game yet)

- The tower's shot is an ability (table 9002): **148** for the plain tower, **149** when it has the human upgrade (listed in table 9008 in the tower record and in the human tower upgrade record). No other building in 9008 has them.
- CGdProjectileTowerArrow brings its own effect (virtual +0x5c returns 1, +0x60 at 0x8cea10 reads slot 7 of the ability's effect list). So the Crossbowman plasma (`effect_misc_arrowtrail_sound.xml`) does not reach the tower.
- Effect list of an ability: slot 3 = hit effect, slot 7 = flight effect. 148: `Effect_Arrow_Tower_Trajectory/_Hit.xml`, 149: `Effect_Arrow_Tower_Improved_Trajectory/_Hit.xml`.
- Replaced by loose files with the same four names (no change in GameData.cff or the exe). New: `ME_RealmTower_Lance.drs` (320 tris), `ME_RealmTower_Twin.drs` (64 tris), `TX_RealmTower_Shot_col/_spec.dds`. 148 = ice blue lance with three rings, 149 = two amber bolts.
- Damage, range, speed, arc and sound are unchanged. The original flight and hit effects have no sound entry; a shot sound can be put into the flight effect's SoundFilename (as in 9.8).
- Scripts: `units/build_fx9.py`, `units/preview_tower_shot.py`. Copies: `_modding_work/tower_shot/{final,before}`. Undo: remove the eight files and their lines in list.txt.

## 28. Building sites: block removed (installed 2026-12-22, fix not seen in game yet)

- The eight `*_frame.drs` from section 19 had a half-built steel hull, a glowing panel and a hanging white crate inside. In the game this looked like a wrong building, and the real building grows through it. **Rule: a `_frame` model stays empty inside**; the engine shows the frame and the growing main model together.
- `frame()` in `units/base_buildings.py` changed (508 -> 476 tris), same names, no change in list.txt. Copies: `_modding_work/building_sites_fix/{final,before}`.
- The older open scaffolds (castle, stronghold, forge, warrior guild, shrine, elven fortress) never had it.

## 29. Upgraded Realm Tower fires a missile (installed 2026-12-22, confirmed by the player in game)

- Ability 149 only (tower with the human upgrade); the plain tower keeps the blue lance of section 27. The twin bolts are replaced, `ME_RealmTower_Twin.drs` stays in the folder but is no longer used.
- `effect_arrow_tower_improved_trajectory.xml`: own mesh `ME_RealmTower_Missile.drs` (204 tris) with `TX_RealmTower_Missile_col/_spec.dds`, flame, smoke and light copied from `effect_fireball_tower_trajectory` and resized. `effect_arrow_tower_improved_hit.xml`: explosion elements of `effect_fireball_tower_hit` + the original sparks and light in orange. No sound (the original has none either; no arrow tower sound file exists in the paks).
- No change in GameData.cff or the exe. Scripts: `units/build_fx10.py`, `units/preview_tower_missile.py`. Copies: `_modding_work/tower_missile/{final,before}`.

## 30. Military elves and dwarves (installed 2026-12-22, NOT SEEN IN GAME YET)
The player found the crystal elves "just a bunch of crystals" and the dwarves too little changed; the player wants robust military units like the humans, same colours, some crystal and lava kept. This REPLACES the unit looks of 9.15, 16 and 23 (the old files stay on disk and in list.txt, unused by the records). Complete copy `_modding_work/military_elves_dwarves/final/` (GameData.cff md5 `1b8cc653c997aec085b8aa76c2338825`), state before in `before/` (GameData.cff, icons, list, old scripts). 99 files; list.txt has 812 entries.
- **75 Ranger** -> `figure_realm_stalker` (3,598 tris) + `weapon_realm_railrifle` (642). Hooded sniper on the HUMAN SCOUT skeleton, plays the Crossbowman's rifle clips (`figure_realm_mech_*`, `figure_human_scout_*`), rifle in slot 7 (palm_l). Shot `Effect_RealmMil_RailShot.xml` (own mesh and sound). Launch point moved to the muzzle.
- **76 Druid** -> `figure_realm_fieldtech` (4,314) + `weapon_realm_emitterstaff` (482), violet. ORIGINAL druid clips; the cape bones `mantle_1..5` carry two hanging tool arms. Real legs again.
- **74 Treant** -> `figure_realm_strider` (5,386; original 4,266), walker, ORIGINAL treant clips.
- **77 Defender** -> `figure_realm_siegeguard` (3,158) + `weapon_realm_blastshield` (428) + `weapon_realm_powerhammer` (512). **78 Elite** -> `figure_realm_breacher` (3,684) + `weapon_realm_breachsaw` (606, both hands). ORIGINAL clips. **The shield hangs on `lower_arm_attach_l`, not on the palm: outside = +z, long axis along (.64,.76) in design x,y.**
- **79 Catapult** -> `figure_realm_howitzer` (3,982), wreck `_die` (3,530), 6 own clips. `lever_1` = rear spades (down when standing, folded while driving), `glas_1`/`shield_1` = lower/upper track links, `throwing_arm_1` = gun. Projectile `ME_RealmHowitzer_Shell.drs`. Launch point = muzzle (0, 3.44, -1.57). Job 7 = 300 ms, so the recoil sits at the start of the shoot clip.
- Launch points in unit records: x, height, z with **front = POSITIVE z**, opposite to the models (-z). The first version had this wrong: see section 32.
- Stats, prices, abilities unchanged. Effects `Effect_RealmMil_*.xml`, 12 to 43 particles per unit effect. New sounds `realm_mil_*`; hammer, saw, mortar and staff sounds are the older ones.
- **Kit `units/mil.py`:** `MP` = parts.Parts plus `shell` / `tube` / `vert` (rounded closed shells through cross-sections, smooth normals below a crease angle), `sheet` (curved plate with thickness), `dome` (pauldrons), `plate`, `path`, painted seams along mesh edges (`seam=`), hazard stripes (`det='haz'`). `UM` + `scene` = preview with the right glow colour. `DRAFT=1` bakes quick small textures.
- Scripts: `stalker.py`, `fieldtech.py`, `strider.py`, `siege.py`, `howitzer.py` (`build_mil.sh` runs all, about 12 minutes), `build_fx11.py`, `sound8.py`, `icon8.py`, `install9.py <source GameData.cff> <output folder> <folder with the current mech files>`, `preview_mil.py`.
- Still in the old style: the crystal and magma BUILDINGS and the elven/dwarven HQ and tower upgrades. Agreed idea: change them after the player has seen the units.

## 31. Starting resources of skirmish maps: 300 -> 10,000 (installed 2026-12-22, NOT SEEN IN GAME YET)

- **A `.map` file uses the same container as GameData.cff** (4.2, `lib/cff.py` reads it). The start amounts are in **table 1004 = player kits**, one kit per start position (`pk_kit1`, `pk_kit2`, ...).
- Kit record: 14 fixed bytes, `u32 length + name`, `u8 3`, `u8 count`, then count x (`u8 resource type`, `u16 amount`), then `u32 1`. Types: 4 = silver, 5 = lenya (as in 4.2), 1 = stone (inferred). Original PvP maps: 300 stone + 300 silver, no lenya; the two addon maps also have 300 lenya. Coop maps have their own amounts (Ironheart Foothills coop: 1000 lenya) and were not changed.
- Installed as loose files: 12 maps in `base\map\pvp\`, 2 in `addon1\map\pvp\`, and `base\map\pvpcommunity\compvpsuns.map`. All kits are changed, so computer players get the same. Only table 1004 differs from the originals. All 15 are in the active profile's list.txt.
- When a map is in several paks, the script takes the highest pak number (assumed to be the version the game uses).
- Script: `patches/start_resources.py <game_dir> <amount> <out_dir>`. Copies: `_modding_work/starting_resources/{final,before}`.
- Undo: move the 14 pak maps out of the game folders, copy `before/compvpsuns.map` back, and remove the 15 lines from list.txt.

## 32. Ranger and howitzer shots started behind the unit (fixed 2026-12-22, fix not seen in game yet)

- Seen in game: the Ranger's shot appeared about 2 m behind his back. Cause: section 30 wrote the launch points with the model's front (-z), but **launch points use +z = front** (original Crossbowman z +0.488, hero rod +1.455 in `projectilestartpositions.xml`). x keeps its sign (inferred: right hand is -x in both).
- Unit 75: z -1.882 -> +1.882; unit 79: z -1.574 -> +1.574. Only these values changed in table 9006. `install9.py` corrected too.
- Undo: `_modding_work/launch_point_fix/before/GameData.cff`.

## 33. Military buildings of the elves and dwarves (installed 2026-12-22, NOT SEEN IN GAME YET)

- Replaces the crystal and magma buildings (sections 17 to 19, 23) and both HQ and tower upgrades, to match the units of section 30. Old textures `building_realm_crystal_*` and `building_realm_magma_*` stay on disk, unused by these models. Copies: `_modding_work/military_buildings/{final,before,old_scripts}`; `before/list.txt` is the old list. No change in GameData.cff or effects.
- **Elves** (teal hull, bronze, mint light): Elen Shrine 3,704 tris (domed command post, reactor crystal in armoured claws, two barrack capsules), Eldar Grove overlay 5,416 (three mechanical trees with leaf shields and a sensor ring, pink laboratory tanks), Elven Fortress 4,802 (command tower, two rail gun turrets), HQ radar post 2,052, tower exo-frame 2,368.
- **Dwarves** (grey steel, rust, gold, hazard stripes): Forge 4,114 (blast furnace, drill rig, boiler), Master Armory 5,538 + animated drill and gear 516, Warrior Guild 7,528 (a buried war helmet with two gun forts), HQ howitzer 2,076, tower ring wall with four mortars.
- One 2048 texture per building: `building_realm_milelf_*`, `building_realm_mildwarf_*` (addon 1024). Ground decals are 1.28x larger (dwarven tower 1.55x), because the plinths hid the old size.
- Tower upgrades stack in every combination: the elven arms stand at 0/90/180/270 degrees, r 1.9 to 2.4, outside the human gun deck and inside the dwarven wall (r 2.1 to 3.3). HQ and tower upgrade locator lists stay EMPTY.
- Moved locators: shrine flag and both lamps (now at the gate), fortress flag, guild flag, small changes of torches. Exits and rally points unchanged.
- **Kit `units/kit_b.py`:** `BP` = mil.MP plus nested movable frames (`with m.at(x,y,z,angle,scale,mir):`), `both` (mirror), `around`, `stack` (polygon prismoid), `arm` (curved limb), `ring`, `lid`; panel lines and rivets painted in world space (`PAN`), concrete and second glow material (`CONC`, `HOT`), `write` (bakes, keeps the container of the installed file, moves locators), `decal`. `elf_b.py`, `dwarf_b.py` = designs, one job name per argument. Set `SF2_REALM_NOW` and `SF2_REALM_ORIG`; `SZ=1024 SPP=6` = quick draft (seconds per building). `preview_mil_buildings.py` = pictures with units, `check_mil_buildings.py <new> <installed>` = structure check.
- A cap of `shell`/`vert` faces along the LAST step of the profile: when a profile turns back down (bowl, vat) the cap looks down and is invisible from above. Use `lid` there.
- `tex.py`: material ids are stored with step 24 instead of 40 (up to 10 materials); `GLOWS` and `HOOK` are new.

## 35. Pact = the Void Cult: all units, the worker drone, all buildings and upgrades (installed 2026-12-23, NOT SEEN IN GAME YET)

- the whole Pact is a magic cult. Dark elves: violet plate and cloth. Shadows: dark smoke with magenta. Gargoyles: fire (orange), frost (ice blue), stone (grey, violet veins). Necromancer and Alchemist: soul green and bone. Replaces the metal look of section 11 for the Pact; the Clans are unchanged. Copies: `_modding_work/void_cult/{final,before}` (`before/list.txt` = list with 851 lines; now 1,146), `install.py`, `sums.txt`. Old textures `building_pact_*_col.dds` of section 11 stay on disk, unused. Moonsilver smeltery and sawmill (not in skirmish) still have the look of section 11.
- **Units** (triangles, weapons apart): Shadow Blade 3,046, Sorceress 4,020, Necromancer 3,278, Death Knight 5,916, Arachnis 6,232, Titan 5,728, fire 3,936 / frost 5,012 / stone gargoyle 2,994, Shadow Assassin 1,996, Nightmare 3,468, Ravage 3,507. New names have the SAME LENGTH as the old: `darkelf`→`voidelf`, `gargoyle`→`voidgarg`, `shadow`→`voidsh`. Bodies play the ORIGINAL clips and sounds; the new `.ams` is a copy of the original where only the health bar moves.
- **Worker = thrall drone** `figure_voidelf_slave` (unit 82, 3,312 tris): needed because all races carry the same goods (paths fixed in the exe, section 17). Realm worker skeleton, 17 own clips, own sounds `pact_thrall_*.wav` and `base/sound/figure_voidelf_slave.xml`, tools `weapon_voidelf_slave_{axe,hammer,pickaxe,sickle}`.
- **`base/data/workertools.xml`: `<fraction id="2">` is the PACT** (paths `fraction_3/weapon_darkelf_slave_*`), folder number and id differ. Only its four lines changed.
- **GameData.cff, table 9006:** units 82, 96 to 107 (body, weapons, glow effects). **`cff.unit_records` does not split ids 100 (Arachnis) and 103 (stone gargoyle): their bytes lie inside the spans of 99 and 102.** `install12.py edit()` finds a unit by `<IH unit, 5>` inside the host span. Table 9008: 13 lamp effects swapped (`Effect_Building_Torch` / `Effect_Misc_Campfire` → `Effect_PactVoid_Lamp{Violet,Green,Fire,Magenta}`). Fire and frost gargoyles keep their original effects. Projectiles unchanged.
- **Buildings:** same file names, new textures `building_pact_void_*` (2048 main, 1024 upgrade/frame, 512 addon, spec half), ground pads in three textures `building_pact_void_ground{,_fire,_shadow}`. ALL Pact upgrades are overlays on the visible main model, so each upgrade was built to fit around it; race upgrades of HQ and tower fit in every combination (elves: gate/ring, gargoyles: outer pedestals/foot, shadows: crown floating above). HQ 10,516 tris, tower 2,182.
- `tower_of_faces_decoration` and `bloodfire_upgrade_addon_2` are not used by table 9008 (written anyway).
- **Icons:** unit icons `base/gfx/ui/icon/units/pact/`, building icons `base/gfx/ui/icon/buildings/pakt/` (sic, "pakt"; originals in sf2_base09.pak), 50x50 TGA, alpha kept from the original.
- **Scripts in `units/`:** `pactkit.py` (unit kit), `pact_elves.py`, `pact_beasts.py`, `thrall.py`, `thrall_anim.py`; `pactb_kit.py` (gothic building kit: spire, gate, lancet, rift, buttress, statue, plinth), `pactb_core.py` (HQ, tower), `pactb_work.py`, `pactb_army.py`, `pactb_site.py` (sites and ground); `build_fx12.py`, `sound9.py`, `icon12.py`, `install12.py`; previews `pv.py` (units), `pvb.py` (buildings), `sheet12.py` (labelled sheets). Each design file takes names as arguments, `DRAFT=1` = quick version. Everything at full quality takes under half an hour on 4 cores.
- To check in game: weapons in both hands, health bar height, drone work clips and goods, lamps, upgrade overlays, sites, shadow crowns turning above HQ and tower.

## 36. New names for all Realm and Pact units, buildings and upgrades (installed 2026-12-23, NOT SEEN IN GAME YET)

- **Language files DECODED** (`base/data/english.cff`, same container as GameData): tables 9036 buildings, 9037 upgrades, 9047 player units, 9046 campaign characters, 9035 campaign buildings: `u32 count`, then `u32 id, description, name`; a string = `u32 length` + UTF-16LE, any length. 9003 = interface texts (`u8`, key, text; `QACastle` etc. = quick select buttons). `polish.cff` stores cp1250 byte values as characters.
- 26 units, 28 buildings, 22 upgrades renamed, with matching descriptions. Names and texts are in `units/names13.py`: `names13.py <original english.cff> <original polish.cff> <output folder>`, always from the originals in `_mod_profiles/_vanilla/base/data`.
- Installed for English and Polish (same names, Polish descriptions). Other languages, voice lines, campaign characters (9046) and the shared buttons "Headquarter" and "Altar of Life" (`QAHQ`, `QAHeroHall`, used by all factions) are unchanged. Copies: `_modding_work/new_names/{before,final}`.

## 37. Building and upgrade icons of all three factions (installed 2026-12-23, NOT SEEN IN GAME YET)

- 75 icons `base/gfx/ui/icon/buildings/{realm,pakt,clan}/icon_building_*.tga` rendered from the installed models (50x50, header and alpha of the originals from sf2_base09.pak). They cover every icon used by table 9008 except the campaign sawmill. This replaces the first Pact building icons of section 35.
- Colour code like the originals: teal = raw material building, gold = upgrade, blue / green / orange / purple = race. Upgrades that only add parts show the main building dark and the new part bright.
- Two clan icon names have no `_up`: `headquarter_orc_upgrade`, `headquarter_babarian_upgrade`. Realm: `worrior_guild`, `dwarfen_forge`, `order_stronghold__up` (sic).
- Script `units/icon13.py realm|clan|pact` (needs the installed models under `SF2_BLD`). Run it again after a building changes. Copies: `_modding_work/building_icons/{before,final}`.

## Crash reports, and the missile tank idle crash (found and fixed 2026-12-23, fix NOT YET CONFIRMED IN GAME)

- **The game writes a crash report by itself:** `Documents\SpellForce2\Diag\` with `crashdata.mdmp` (minidump), `log.txt`, `movie.pmv` (recording of the match). Every crash overwrites the previous one. Copies: `_modding_work/crash_reports/<date_time>/`. Read it in the container with `minidump` + `capstone`; exe base 0x400000, no relocation.
- Crash of 2026-12-23 14:21 UTC: read of address 0 at 0x7790f6, called from 0x789272 (animation loop), unit id 72 (missile tank) on the stack. Memory was NOT the cause: 1.25 GB of 2 GB address space in use, peak 1.28 GB.
- **DECODED, `.ams` variant weights:** 0x789100 takes `rand() % 100` and walks through the variants, subtracting each `weight` (default 100 when missing, loader 0x77a8f0). If the weights of one `<animation>` add up to less than 99, some rolls match no variant, it returns null and the game crashes. **Rule: weights of every `<animation>` must add up to 100.**
- Cause: `install2.py` removed the tank's third idle variant (weight 20) and left 60 + 20 = 80, so 19 % of the tank's idle rolls crashed the game. Now 80 + 20. One byte in `figure_realm_missiletank.ams`, also in `missile_tank/final`, and `install2.py` corrected.
- **Run `python3 _modding_work/toolkit/units/check_ams.py` from the game folder after every new or changed `.ams`.** It checks all sets, loose and in paks, for weights below 99, empty animations and missing clips. After the fix only original leftovers remain (`test.ams`, `figure_human_paladin_e3.ams`).
- Undo: `_modding_work/tank_idle_crash_fix/before`.

## 38. Pact magic: void bolts, soul fire, frost shards, ember bolts, shadow claws, rifts (installed 2026-12-23, ONLY SEEN IN RENDERS)

- 35 new effects `Effect_PactFx_*.xml` + 7 meshes `ME_PactFx_*.drs`, 4 pictures `BB_PactFx_{Ring,Star,Slash,Soul}.dds`, ground sign `DE_PactFx_Rune.dds`, palette `TX_PactFx_col/_spec.dds`, all in `base/gfx/effects`. Original effects are untouched. Each file keeps header, sound and length of its original.
- **Table 9002 (abilities), record DECODED further:** `u8 5, u32 id, u8 1, u8 1, u8 kind (1 direct, 2 area, 3 projectile), u8 damage type flag (0x01 physical, 0x08 fire, 0x10 ice, 0x40 black), u32 1000, ...8 bytes, u32 length, icon path, u32, parameters..., u32 number of effects, {u8 slot, u32 length, path}, u32 0`. Slots: 1 cast, 2 resolve (at the caster), 3 hit (at the target), 4 overtime, 5 impact (area), 6 start of a shadow strike, 7 flight.
- Pact abilities: 158 Void Oracle, 257 + 267 + (inside the span of 99) Soul Binder, 163 Rift Weaver, 268 Rime Fiend, 157 Ember Fiend, 115 Gloom Reaper, 117 Dread Wing, 116 Abyss Devourer, 153 Void Herald; tower 102 (plain), 176 (Rune Ring), 175 (Abyss Crown, uncovers hidden units). Only 157 and 175 are real projectiles. **Every other Pact spell hits at once**, so its flight is drawn inside the resolve effect. All basic attacks of the Pact are melee. Ability 102 is also used by the undead tower of the campaign, which now shoots void bolts too.
- **Flight between caster and target inside one effect:** `<Link parent="Source" slot="..." destinationslot="SpellHit" span="1">` stretches local z so that 0 = caster and 1 = target; x and y stay metres (read from `effect_lifetap_resolve` and `effect_pain_tower_resolve`; buildings use `parent="Destination" slot="" aim="1"`). A mesh whose Translate runs from z .05 to .97 in .24 s is a visible bolt; its z scale is a share of the distance. The hit effects start their burst at .22 s.
- Time of a key = index x track length; `dim="TimeElapsed" mode="Clamp"` plays once. Billboards and meshes disappear by colour black / scale 0. Burst of an emitter = keys on `Start Alpha ` (with the space).
- Effects have at most 48 particles, the ember bolt in flight 134 (original 620).
- Scripts: `units/build_fx14.py` (needs the originals in `extracted/pactfx`), `install14.py <GameData.cff> <out>`, `preview_fx14.py out.jpg` (plays the finished files on the units; particle motion and brightness are approximations). Copies and undo: `_modding_work/pact_magic/{before,final}`.
- To check in game: does the bolt start at the hand / tower crystal and reach the target, size of the rings, brightness, direction of the ember bolt.

## 39. Void Herald (Pact Titan, unit 107), second version (installed 2026-12-23, ONLY SEEN IN RENDERS)

- Reason: the first version looked like a plastic toy (smooth lilac plates, thick solid glow tubes, flat cloth). Same file names, skeleton, clips and `.ams`; no change in GameData.cff or list.txt. Five files: `figure_voidelf_titan.drs/_col/_spec`, `Effect_PactVoid_Titan.xml`, unit icon.
- Model `units/pact_titan.py`: 16,020 triangles (before 5,728), textures 2048 (before 1024). Muscle body under overlapping plates, ribs around the void in the chest, helm with bone mask and horns, broken eclipse, torn cloth in team colour. `titan()` in `pact_beasts.py` is the old version, do not run it for the game.
- **How the metal gets rid of the plastic look (`forged()`):** a clean material map is drawn from the triangles, then the distance to the plate outline gives rim, groove, toothed line and inner line, so every plate gets its own engraving. Rims are only brass on large plates, otherwise steel. Widths must stay below about 5 px at 2048, because most plates are only 40 to 100 px wide (12 px made the whole model golden). Glow is only used for eyes, void ring, eclipse edge, runes and thin cracks.
- New bone while modelling: call `on(bone)` before every `arm()`, otherwise parts stick to the bone used last (floating barrels in the first try).
- Aura `units/build_fx15.py`: 259 particles, 27 elements (Living Star: 418): violet light on `SpellHit`, flames on the eclipse, shoulders and hands, back smoke, ground fog, rising motes. Hands use the slots `LeftHand` / `RightHand` of the `.ams`.
- `light()` in `build_fx12.py` does not apply its radiance values (returns the text before the change), so the Pact building lamps have the torch's 0.2 to 0.3. Harmless; `lum()` in `build_fx15.py` does it right.
- Pictures: `preview_herald.py out.jpg`, `cmp_herald.py` (old and new). Copies and undo: `_modding_work/void_herald2/{before,final}`.
- To check in game: brightness of light and fog when several units stand near, flames on hands, speed with several Titans.

## 40. Realm magic: own spell effects for Field Tech, Arc Gunship, Breacher and Living Star (installed 2026-12-23, ONLY SEEN IN RENDERS)

- GameData.cff table 9002, only the effect paths of four abilities changed, all numbers are the same: 264 Field Tech heal (slots 1, 2, 3), 263 Arc Gunship shock (1, 2, 3), 259 Breacher thunder strike (6, 3, 5), 152 Living Star divine bolt (1, 2, 3, 5). In skirmish each id belongs to that unit only; a few campaign characters use the same ids. The original effect files were shared with other spells, so they are untouched: we point to new files `Effect_RealmFx_*.xml`.
- 38 new files in `base/gfx/effects` (`Effect_`, `ME_`, `BB_`, `DE_`, `TX_RealmFx_*`), all in list.txt. 12 to 82 particles per effect.
- Scripts in `toolkit/units`: `fxkit.py` (general builder), `build_fx16.py` (designs), `preview_fx16.py out.jpg [tech|gunship|breacher|star]` or `preview_fx16.py film out.mp4`, `install16.py <current GameData.cff> <out folder>`. The original effects they start from are in `extracted/realmfx`.
- Undo: copy `_modding_work/realm_magic/before/GameData.cff` and `list.txt` back if nothing newer was installed, otherwise run the path change backwards. The new effect files do no harm when unused.
- **Billboards, read from the original files:** the Scale track is HALF the size in metres. `AlignY` 0 = stays upright and turns only around the vertical axis (rays, candles, lightning), 1 = always faces the camera (flashes, shine).
- **Pact effects (section 38) corrected the same day:** `board()` in `build_fx14.py` now writes `AlignY` 1 (only the soul picture stays upright) and scale x 0.55; `preview_fx14.py` draws billboards at 2 x scale. 30 effect files replaced, same names, no change in GameData.cff or list.txt. `AlignY` agrees with all 52 original billboards checked (flames, skull, light beams 0; explosions, shine 1); "half the size" is read from typical sizes and not proven in game, so 0.55 looks acceptable either way. Undo: `_modding_work/pact_magic_fix/before`. Only seen in renders.
- Emitters with `span="1"`: Force x z of Force Direction = share of the distance (original 5 x 0.2 = 1), particles fly from caster to target. `Link span="1"` stretches local z 0..1 between caster and target, x and y stay metres. Key time = index x track length.
- To check in game: brightness, size of the flashes, beam start at the staff / gun, rock slabs on slopes, several Breachers at once.
