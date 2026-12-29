# Campfire: notes for AI agents

Three campfires, made only of ready-made pieces from other repositories. This one holds the layout, not the shapes. `README.md` explains it to people. This file covers what you need to use or change it.

## Files

| File | What it is |
|---|---|
| `Campfire - *.blend` | The three fires at each detail level. Every shape and material is linked |
| `Campfire.blend` | The same, with a modifier on each piece, for changing it |
| `source/campfire.py` | Which pieces, and where each rests. **This is the master** |
| `source/build.py` | Rebuilds every `.blend` here |
| `asset.json` | The version, and which other repositories this needs, at the exact versions used. [Format](https://github.com/StoryUniverseStudio/asset-format) |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Campfire - Standard.blend", link=False) as (src, dst):
    dst.collections = ["Burning campfire"]
bpy.context.scene.collection.children.link(dst.collections[0])
bpy.data.objects["Burning campfire"].location = (0, 0, 0)
```

- **Collections:** `Unlit campfire`, `Burning campfire` and `Burnt-out campfire`.
- **Keep the folders** listed under `open` in `asset.json` beside this one, or it has no shapes. The Hero shapes of `log` and `stone` are in their GitHub releases, so use `asset_tool.py fetch campfire`, which gets those too.

## What to rely on

- **Origin:** an empty with the collection's name, in the middle at ground level. Every piece is its child.
- **Objects** are named after the fire, what they are and a number, such as `Unlit campfire, stone 3`.
- **The ten stones are in the same places** in all three. Their sooty side is +X, which faces the fire.
- **Stones are sunk** about a quarter of their height, so the ground has to hide the bottom of them. One lies outside the ring on purpose.
- **Nothing is automatic between pieces.** There are no drivers, constraints or physics.
- **Materials** are set on the objects, not the meshes, in the light files.
- **Light:** the embers light the scene in Cycles. For flames, append `Campfire flames` from [Flame](https://github.com/StoryUniverseStudio/flame) at Z = 0.045. It lights the scene in Cycles, but EEVEE needs a lamp. For smoke, append `Campfire smoke` from [Smoke](https://github.com/StoryUniverseStudio/smoke), at Z = 0.34 above flames or 0.10 above embers. They aren't dependencies.

## Known traps

- **Meshes are found by name.** Renaming a ready-made piece in `log`, `stone` or `ash-bed` breaks these files.
- **Pieces are scaled** between 0.4 and 1.1, so textures on them are scaled as well.
- **Logs touch by their rough outline.** They were settled as simple solid shapes, so there can be gaps of a few millimetres or slight overlaps.
- **Some collections are far apart** in the files. Each empty has an X offset, so set its location after appending.

## Change it

1. To change the layout, edit `source/campfire.py`. To change a shape, change it in its own repository.
2. Get every repository it needs with `asset_tool.py fetch campfire --build`.
3. Run `blender -b --factory-startup --python-exit-code 1 -P source/build.py`. It reads the settings of the ready-made pieces from their own build scripts, and stops if a shape doesn't match.
4. Look at renders of all three fires, at all three levels.
5. Keep object and collection names the same, because other scenes depend on them. If one has to change, make it a new major version.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
