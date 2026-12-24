# NVIDIA Vera Rubin NVL72 rack and compute tray teardown model

Built from the 14 reference images in `references/`. The parts fit inside each other: rack > compute tray > Rubin GPU module.

| File | Use |
|---|---|
| `vera_rubin_nvl72_preview.html` | Interactive preview. Download it and open it in a browser; it works offline |
| `vera_rubin_nvl72.blend` | Everything: scene `00` is the full rack, then one scene per component |
| `components/*.blend` | GPU, compute tray, switch tray, rack frame, side covers and bezel as separate files |
| `vera_rubin_nvl72.glb` | Flattened copy for other 3D tools |
| `renders/` | Cycles stills |
| `source/` | Python scripts that build the model |

## Working in Blender
Textures are packed inside the files.
- **Switch product:** scene selector at the top right.
- **Explode:** select `EXPLODE_CONTROL`, then Object Properties > Custom Properties > `explode` (0 to 1). Each scene has its own.
- **Side covers:** in scene `00`, the `covers` property on the same object takes them off without exploding the rest.
- **Animation:** `explode` is keyframed over frames 1-240, apart by 120 and back together by 230. Delete those keys to drive it yourself.
- **Copies are linked:** the 18 compute trays, 9 switch trays and all GPUs share meshes, so one edit changes every copy.
- **Appear only when exploded:** the tray lids and the GPU module's own cold plate.
- **Cameras:** `CAM Front`, `Back`, `Left`, `Right`, `Top`, `Three-quarter` and `Exploded` in every scene. The GPU lies face up, so its `Front` camera looks straight down.

## What was checked against NVIDIA's documentation
18 compute trays with 4 Rubin GPUs and 2 Vera CPUs each, 9 NVLink switch trays, 4 power shelves, and a cable spine at the back.
Sources: [DGX Vera Rubin hardware guide](https://docs.nvidia.com/dgx/dgxvr-user-guide/hardware.html), [NVL72 system hardware](https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware), [Lenovo product guide](https://lenovopress.lenovo.com/lp2527.pdf), [Supermicro datasheet](https://www.supermicro.com/datasheet/datasheet_Supermicro_NVIDIA_Vera_Rubin_NVL72.pdf).

## Sizes
No official dimensions were found. Sizes are estimates from the photo proportions, with the rack taken as 600 mm wide.
- **Rack:** 600 x 748 mm, about 1860 mm tall without feet.
- **Compute tray:** body 431 mm wide, 525 mm deep, 47.6 mm tall.

## Where the images disagree
- **Rack depth:** the side and three-quarter views agree on about 750 mm; the top view suggests far more. The side views are used.
- **Tray front:** black in the tray images, champagne gold in the rack images. The tray scene has the black front, the rack has the gold bezel.
- **GPUs:** bare in the top-down tray image, under copper plates in the three-quarter one. Plates are on when assembled; the GPUs show when exploded.
- **HBM memory:** the image shows 6 stacks per GPU, the model has 8. That figure was not confirmed in the sources above.
- **Tray memory:** flat boards as in the top-down view, not upright sticks as in the three-quarter view.
- **Tray rear:** one large coolant coupling per side as in the back view, not two as in the top and side views.

## Illustrative
Everything the images do not show clearly: board layouts, the switch tray's internals, the CPU package, connectors under the modules, chip markings, coolant direction (steel in, copper out), and the number of strands in the copper spine.

## Left out
Logos (none are readable in the references), the inside of the power shelves, and loose cables. In the full rack, five trays open with their main internals; the other 22 are closed shells. The tray scenes have everything.

## Rebuild
```bash
.claude/skills/3d-product-teardown/kit/make.sh vera-rubin-nvl72-teardown/source out
```
