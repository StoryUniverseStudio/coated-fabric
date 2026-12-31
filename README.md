# Coated fabric

Coated nylon and vinyl for Blender and Cycles, as used on mattresses, mats, seats and backpacks.

This repository has materials only, with no models.

![Seven pads in navy, grey, green, burgundy and blue nylon, and blue and black vinyl](images/preview.jpg)

## Files

| File | Textures |
|---|---|
| `Coated fabric.blend` | None. It works at any distance |

## How to use it

1. Link or append the material you want:

| Material | For |
|---|---|
| **Blue**, **Navy**, **Grey**, **Green** and **Burgundy coated nylon** | Mattress covers, gym mats and bags. A fine weave shows through |
| **Navy**, **Black**, **Red**, **Green** and **Grey pack cloth** | Backpacks and luggage. A coarser, duller weave, coated on the inside |
| **Grey lining**, **Black lining** | The smooth inside of a bag |
| **Blue vinyl**, **Black vinyl** | Seats and padding, with a leather-like grain |

2. Your model needs a UV map called `UVMap`, where 1 unit is 1 metre.

Each object gets different stains and scuffs.

![Close-up of green coated nylon, with the weave showing](images/close-up.jpg)

![Five straps in navy, black, red, green and grey pack cloth](images/pack-cloth.jpg)

### Optional: wear and dirt

If your model has these point attributes, from 0 to 1, the material responds to them.

| Attribute | Shows |
|---|---|
| `wear` | Paler, scuffed places |
| `cavity`, `grime` | Dust along seams, or spread out |
| `damp` | Wet fabric |

**To change it,** append the material and change the settings on its **Coated fabric** node: colour, shine, weave, grain, stains, scuffs and fading.

Made and tested in Blender 5.3 with Cycles. Older versions haven't been tested.

## Where the look comes from

It was made by eye, from general knowledge of wipe-clean covers. It isn't a copy of any particular fabric.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

The pads in the pictures are [Mattress](https://github.com/StoryUniverseStudio/mattress), made small. The straps are [Padded strap](https://github.com/StoryUniverseStudio/padded-strap), with edges in [Nylon webbing](https://github.com/StoryUniverseStudio/nylon-webbing).

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.2.0:** added two linings for bags. The other materials are the same
- **1.1.0:** added five colours of pack cloth, for bags. The other materials are the same
- **1.0.1:** the script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The materials are the same
- **1.0.0:** first version
