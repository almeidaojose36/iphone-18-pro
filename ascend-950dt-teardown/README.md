# Huawei Atlas 950 cabinet, compute drawer and Ascend 950DT teardown model

Built from the 21 reference images in `references/`, in three levels that fit inside each other: cabinet > drawer > accelerator module.

The matching optical switch cabinet is in `../atlas-950-optical-switch-teardown`.

| File | Use |
|---|---|
| `ascend_950dt_preview.html` | Interactive preview. Download it and open it in a browser; it works offline |
| `ascend_950dt.blend` | Everything: scene `00` is the full cabinet, then one scene each for the frame and cooling, the drawer and the module |
| `components/*.blend` | Cabinet, drawer and module as separate files |
| `ascend_950dt.glb` | Flattened copy for other 3D tools |
| `renders/` | Cycles stills |
| `source/` | Python scripts that build the model |

## Working in Blender
Textures are packed inside the files.
- **Switch product:** scene selector at the top right.
- **Explode:** select `EXPLODE_CONTROL`, then Object Properties > Custom Properties > `explode` (0 to 1). Each scene has its own.
- **Animation:** `explode` is keyframed over frames 1-240, apart by 120 and back together by 230. Delete those keys to drive it yourself.
- **Copies are linked:** the eight modules in the drawer and the eight drawers in the cabinet share meshes, so one edit changes every copy.
- **Appear only when exploded:** the module's cold plate and the cabinet's rear doors, because the assembled photos do not show them.
- **Studio:** each scene has its own softboxes, a floor that only shows the contact shadow, and a grey backdrop. The module lies face up, so its `Front` camera looks straight down. The two `Under` lights are off; for views from below, turn them on and hide the floor.
- **Surfaces:** metals and plastics use grain and roughness maps, packed in the file. Change them in the material's image nodes.
- **Cameras:** `CAM Front`, `Back`, `Left`, `Right`, `Top`, `Three-quarter` and `Exploded` in every scene.

## Sizes
No official dimensions were found, so sizes are estimates taken from the photo proportions.
- **Module:** 165 x 106 mm, from the size of comparable accelerator modules.
- **Drawer:** 540 mm across the rack ears, 117 mm tall, 648 mm deep, from the 21-inch open rack width.
- **Cabinet:** 800 x 1160 mm, 2174 mm tall without feet and lifting eyes, from the 47U height listed for it.

## Where the images disagree
- **Accelerators per drawer:** the exploded drawer image shows about 12 modules under about 14 cold plates. Huawei's figures are 64 accelerators and 16 CPUs per cabinet, so each of the eight drawers has 8 accelerators and 2 CPUs.
- **Cabinet and drawer depth:** the side views do not match the top views. The top views are used.
- **Side panels:** one full-height panel, as in the side views. The three-quarter view splits it in two.
- **Roof:** follows the top view, not the three-quarter view.
- **Rear pipes:** round pipes with blue and red valves, as in the back view. The exploded view shows square ones.
- **Drawers inside the cabinet:** the cabinet images show a different, taller drawer face. The detailed drawer images are used, with a vent strip filling the space between drawers.
- **Drawer rear:** the right side view puts couplings and handle at opposite ends, the left view puts them together. Couplings are at both ends, as in the front and back views.

## Illustrative
Everything the images do not show: main board layout, CPUs and memory sticks, link switch heatsinks, cable headers, pipe routing inside the drawer, hose routing at the back, board tracks, small parts, solder ball count and chip markings. The roles given to the smaller dies are inferred from their position.

## Left out
Logos (none appear in the references), network and fibre cables, and a drawer cable harness. Drawers 2 to 8 in the full cabinet are closed shells without internals; the drawer scene has all of them.

## Rebuild
```bash
.claude/skills/3d-product-teardown/kit/make.sh ascend-950dt-teardown/source out
```
