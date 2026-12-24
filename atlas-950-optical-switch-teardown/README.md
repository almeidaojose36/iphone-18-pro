# Huawei Atlas 950 optical switch cabinet teardown model

Built from the seven reference images in `references/`. It belongs with the compute cabinet in `../ascend-950dt-teardown` and shares its materials, doors and studio.

| File | Use |
|---|---|
| `atlas_950_optical_switch_preview.html` | Interactive preview. Download it and open it in a browser; it works offline |
| `atlas_950_optical_switch.blend` | Everything: scene `00` is the full cabinet, then one scene each for the frame and fibre, switch tray, fan module and power shelf |
| `components/*.blend` | The same four components as separate files |
| `atlas_950_optical_switch.glb` | Flattened copy for other 3D tools |
| `renders/` | Cycles stills |
| `source/` | Python scripts that build the model |

## Working in Blender
Textures are packed inside the files.
- **Switch product:** scene selector at the top right.
- **Explode:** select `EXPLODE_CONTROL`, then Object Properties > Custom Properties > `explode` (0 to 1). Each scene has its own. It is keyframed over frames 1-240; delete those keys to drive it yourself.
- **Copies are linked:** the 36 trays, four fan modules and two power shelves share meshes, so one edit changes every copy.
- **Fibres are curves:** edit their points, or change `Bevel > Depth` for the thickness.
- **Views from below:** turn on the two `Under` lights and hide the floor.

## Sizes
No official dimensions were found, so sizes are estimates from the photo proportions.
- **Cabinet:** 800 x 1070 mm, 2174 mm tall without feet and lifting eyes. The width is taken from the compute cabinet.
- **Switch tray:** 536 mm across the ears, 43 mm tall, 600 mm deep. One row is 46.8 mm.
- **Counts from the photos:** 36 switch trays (19 above the middle, 17 below), one management row, four fan modules, two power shelves.

## Where the images disagree
- **Cabinet depth:** the top, left and right views give three different depths. The top view is used, so this cabinet comes out 90 mm less deep than the compute cabinet model.
- **Side panels:** the left view shows one panel and the right view shows two, so each side follows its own view. The vent patches seen only in the exploded view are left out.
- **Roof:** follows the top view: four brush openings and a vent in the middle.
- **Fan modules and power shelves:** they appear only in the exploded view. The fan modules stand beside the trays, and the shelves sit behind the blank plate and management row in the middle.
- **Fan modules in the exploded view** appear at different heights on each side. They are placed level.

## Illustrative
Everything the images do not show: the switch chips, heatsinks and optical modules under the tray cover, board tracks and small parts, chip markings, the port count (64 per tray), fibre count and routing between trays and trunks, the inside of the power units and the fan controller.

## Left out
Logos (none appear in the references), power wiring between the shelves and the trays, and rear doors (the back view shows none).

## Rebuild
Needs `../ascend-950dt-teardown/source` in place.
```bash
.claude/skills/3d-product-teardown/kit/make.sh atlas-950-optical-switch-teardown/source out
```
