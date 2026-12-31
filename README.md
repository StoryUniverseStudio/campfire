# Campfire

A campfire for Blender, in a ring of old stones: stacked and unlit, burning down to embers, or burnt out.

![A campfire with glowing embers](images/preview.jpg)

- **Every piece is separate:** each log, stone and twig can be selected, moved or swapped
- **The same ring each time:** only the wood and ash change, so you can cut from one state to the next
- **Light files:** the shapes and materials stay in their own repositories
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, set on each piece
- **CC0:** free for anything, with no credit needed

The burning one has glowing embers that give off real light. **Flames and smoke are separate,** in [Flame](https://github.com/StoryUniverseStudio/flame) and [Smoke](https://github.com/StoryUniverseStudio/smoke). See [Adding flames and smoke](#adding-flames-and-smoke).

## Quick start

The shapes and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/campfire
python3 asset-format/asset_tool.py fetch campfire
```

Then link or append one of these collections:

| Collection | File | What it shows |
|---|---|---|
| **Unlit campfire** | `Unlit campfire.blend` | Fresh wood stacked in an old ring |
| **Burning campfire** | `Burning campfire.blend` | Charred logs with glowing embers |
| **Burnt-out campfire** | `Burnt-out campfire.blend` | Cold charcoal and ash, the morning after |

The files have no scripts inside. Move or turn a fire with the empty in the middle, which is at ground level. Each is about 1.3 metres across. Made and tested in Blender 5.3. Older versions haven't been tested.

![Fresh wood stacked in an old ring](images/unlit.jpg)

![Cold charcoal and ash](images/burnt-out.jpg)

## Changing it

- **Move or delete** any piece. Nothing else depends on it.
- **Change a shape:** open one of the files, select a piece, and change the settings in its modifier. [Log](https://github.com/StoryUniverseStudio/log), [Stone](https://github.com/StoryUniverseStudio/stone) and [Ash bed](https://github.com/StoryUniverseStudio/ash-bed) explain them all.
- **Change the glow:** see [Charred wood](https://github.com/StoryUniverseStudio/wood-charred).

![Close-up of the embers](images/embers.jpg)

## Adding flames and smoke

Append these and put them in the middle of the fire. Neither is needed, and nothing is linked.

| Fire | [Flame](https://github.com/StoryUniverseStudio/flame) | [Smoke](https://github.com/StoryUniverseStudio/smoke) |
|---|---|---|
| **Burning campfire**, with flames | **Campfire flames**, 4.5 cm above the ground | **Campfire smoke**, 34 cm above the ground |
| **Burning campfire**, embers only | None | **Campfire smoke**, 10 cm above the ground |
| **Burnt-out campfire** | None | **Thin smoke**, 5 cm above the ground |

## What it's made from

| Piece | Repository |
|---|---|
| Logs, branches, kindling and charcoal | [Log](https://github.com/StoryUniverseStudio/log) |
| Stones | [Stone](https://github.com/StoryUniverseStudio/stone) |
| Ash | [Ash bed](https://github.com/StoryUniverseStudio/ash-bed) |
| Materials | [Oak bark](https://github.com/StoryUniverseStudio/bark-oak), [Sycamore bark](https://github.com/StoryUniverseStudio/bark-sycamore), [Oak wood](https://github.com/StoryUniverseStudio/wood-oak), [Charred wood](https://github.com/StoryUniverseStudio/wood-charred), [Weathered stone](https://github.com/StoryUniverseStudio/stone-weathered) and [Ash](https://github.com/StoryUniverseStudio/ash) |

## Rebuilding it

You only need this if you change the design. Each one is described in its own file, such as `Unlit campfire.json`, which lists the parts, their settings and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from them:

```
python3 asset-format/asset_tool.py fetch campfire --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "campfire/Unlit campfire.json" --make adjustable
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "campfire/Burning campfire.json" --make adjustable
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "campfire/Burnt-out campfire.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Unlit campfire:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 3,794,231 to 5,195,949 |
| Standard | Normal shots | 37,858 to 52,446 |
| Background | Filling a scene | 2,404 to 3,236 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.6.1/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and exact versions of what this needs are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials are made from these, with their colours adjusted.

All textures were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Oak bark | Bark 012 | [ambientCG](https://ambientcg.com/a/Bark012) | [CC0 Textures](https://cc0-textures.com/t/cc0t-bark-012) | [8K JPG](https://ambientcg.com/get?file=Bark012_8K-JPG.zip) |
| Sycamore bark | Bark 009 | [ambientCG](https://ambientcg.com/a/Bark009) | [CC0 Textures](https://cc0-textures.com/t/cc0t-bark-009) | [2K JPG](https://ambientcg.com/get?file=Bark009_2K-JPG.zip) |
| Split wood | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Ends of the logs | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |
| Stones | Rock 050 | [ambientCG](https://ambientcg.com/a/Rock050) | [CC0 Textures](https://cc0-textures.com/t/cc0t-rock-050) | [8K JPG](https://ambientcg.com/get?file=Rock050_8K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipes, the parts and the program that builds them, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.0.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.0.0:** now built from recipes, one for each, instead of its own scripts. Each one is now in its own file. Ready-made files are no longer stored here, because the recipes can build them. The old files and scripts are in version 1.0.2. It looks the same
- **1.0.2:** the readme explains how to add flames and smoke. The Blender files are the same
- **1.0.1:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.0.0:** first version
