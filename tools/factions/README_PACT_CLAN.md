# Pact & Clans sci-fi buildings (added 2026-12-22)

Style: PACT = xeno-gothic alien (dark metal, violet accents) | CLANS = scrap-war industry (rusty tanks, chimneys, containers).
Source models (CC0, by rubberduck, OpenGameArt) - user downloads, not included here:
  - alien-buildings-set.zip  (opengameart.org/content/alien-buildingbase-set)        -> Pact
  - OGA_industrial.zip       (opengameart.org/content/high-quality-industrial-asset-pack) -> Clans
  Unpack each into its own folder; .blend files were checked: no embedded scripts.

Pipeline (paths inside the scripts point to the old container's /tmp; adjust):
  1. pc2_layouts.py  - main building layouts (piece name, x, y, target size m, rot[, z])
  2. pc3_spec.py     - builds g_pact.json / g_clan.json: mains + upgrades ("upgrade" = main + extras, full model)
                       + overlays ("overlay" = tower/HQ add-ons, positioned with the main's transform)
  3. bake_faction.py - Blender: copies pieces, joins, smart-UV, Cycles-bakes DIFFUSE COLOR into ONE texture per model,
                       exports arrays. Clans: industrial .blend has no texture nodes -> materials rebuilt from
                       baked_textures/<object>_diff(.jpg|_edited.jpg|.png); warm/rust tint. Pact: green accents -> violet.
  4. pc3_write.py    - game space (-x, z, y), fit into original footprint, write drs + DDS (one col+spec per model,
                       textures live in base\gfx\buildings\pact|clan\), scaffolds (faction atlas), decals (violet / orange
                       pads), hides skinned add-ons + the 2 skinned Pact "Shadows" upgrades + tower_of_faces_decoration.
  5. prev_game.py    - renders the final game meshes with their textures (sanity check).
Installed: 233 files via _modding_work\pact_clan_scifi.zip, all listed in the active profile list.txt.
Upgrade mapping: tower_* and headquarter_* upgrades = overlays; every other upgrade = full model (base + extras),
because table 9008 is ambiguous about replace vs. overlay - a full model looks right either way.
