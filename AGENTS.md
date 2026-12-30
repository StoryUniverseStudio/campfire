# Campfire: notes for AI agents

Three campfires, made only of ready-made pieces from other repositories. This one holds the layout, not the shapes. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `<collection>.json` | One recipe for each: every setting, part and position. **These are the masters** |
| `<collection>.blend` | The adjustable assemblies, built from the recipes. Don't edit them by hand |
| `asset.json` | The version, and which other repositories it needs |

## What to rely on

- **Collections:** `Unlit campfire`, `Burning campfire` and `Burnt-out campfire`, each in its own file.
- **Origin:** an empty with the collection's name, in the middle at ground level. Every piece is its child.
- **Objects** are named after the fire, what they are and a number, such as `Unlit campfire, stone 3`.
- **The ten stones are in the same places** in all three. Their sooty side is +X, which faces the fire.
- **Stones are sunk** about a quarter of their height, so the ground has to hide the bottom of them. One lies outside the ring on purpose.
- **Nothing is automatic between pieces.** There are no drivers, constraints or physics.
- **Materials** are set on each piece.
- **Light:** the embers light the scene in Cycles. For flames, append `Campfire flames` from [Flame](https://github.com/StoryUniverseStudio/flame) at Z = 0.045. It lights the scene in Cycles, but EEVEE needs a lamp. For smoke, append `Campfire smoke` from [Smoke](https://github.com/StoryUniverseStudio/smoke), at Z = 0.34 above flames or 0.10 above embers. They aren't dependencies.

## Known traps

- **Pieces are scaled** between 0.4 and 1.1, so textures on them are scaled as well.
- **Logs touch by their rough outline.** They were settled as simple solid shapes, so there can be gaps of a few millimetres or slight overlaps.
- **The three recipes repeat the ring of stones.** Change it in all three.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit the recipes, then follow the shared guide. Check all three fires.
