# Coated fabric: notes for AI agents

Wipe-clean coated nylon and vinyl for Blender and Cycles, as used on mattresses, mats and seats. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Coated fabric.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Blue coated nylon', 'Navy coated nylon', 'Grey coated nylon', 'Green coated nylon', 'Burgundy coated nylon', 'Blue vinyl', 'Black vinyl', 'Navy pack cloth', 'Black pack cloth', 'Red pack cloth', 'Green pack cloth', 'Grey pack cloth', 'Grey lining', 'Black lining']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Blue coated nylon**, **Navy coated nylon**, **Grey coated nylon**, **Green coated nylon**, **Burgundy coated nylon**, **Blue vinyl**, **Black vinyl**, **Navy pack cloth**, **Black pack cloth**, **Red pack cloth**, **Green pack cloth**, **Grey pack cloth**, **Grey lining**, **Black lining**.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Optional point attributes, 0 to 1:** `wear`, `cavity`, `grime`, `damp`.
- **Each object gets its own marks,** from Object Info's Random value. Objects that must match have to be joined.
- **The weave is 0.45 mm,** so it only shows close up.

## Change it

The script is `coated-fabric/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
