# NVIDIA DGX B200 teardown

A Blender-editable 3D model of the NVIDIA DGX B200, an air-cooled 10U AI server, built from the nine images in `references/`.

| File | What it is |
|---|---|
| `nvidia_dgx_b200.blend` | Everything: the assembled server plus one scene per component |
| `components/*.blend` | Each component as its own file |
| `nvidia_dgx_b200_preview.html` | Interactive preview. Open it in a browser; it works offline |
| `nvidia_dgx_b200.glb` | The same model for other 3D programs |
| `renders/` | Still images |
| `source/` | The scripts that build the model |

## In Blender
- Pick a scene at the top right: `00 NVIDIA DGX B200` is the whole server.
- Select `EXPLODE_CONTROL` and change its custom properties: `explode` takes it apart, `lid`, `sides` and `deck` remove the covers, the side walls and the GPU deck. The timeline (frames 1 to 240) plays the explosion.
- Repeated parts (fans, drives, GPUs, power supplies) are linked copies. Edit one mesh and every copy follows.

## Measured or published
- Size: 482.2 x 444 x 897.1 mm (width across the rack ears, 10U height, depth), from the blueprint and NVIDIA's documents. The depth is taken from the rack ears to the tips of the rear handles; the bezel and front handles stand in front of that.
- Front, rear, top and side details are traced from the matching photos.
- Eight B200 GPUs with 1,440 GB of memory in total, two NVSwitch chips, two Xeon Platinum 8570 processors, two M.2 drives for the operating system, eight U.2 data drives and six 3.3 kW supplies: [NVIDIA user guide](https://docs.nvidia.com/dgx/dgxb200-user-guide/introduction-to-dgxb200.html) and [product page](https://www.nvidia.com/en-us/data-center/dgx-b200/).

## Where the sources disagree
- **Network ports:** the rear photo shows three modules with sixteen port cages each. NVIDIA's guide describes four OSFP cages for the GPU network plus BlueField-3 cards. The model follows the photo.
- **Rear:** follows the rear photo (exhaust grille, three network modules, service panel, six supplies in a row). The blueprint, interior and exploded images each show a different rear.
- **Rear fans:** fifteen, because the rear photo shows them behind the grille. No other image does.
- **Drives:** eight, as in the front photo and NVIDIA's guide. The exploded image shows twelve on the processor tray.
- **Processor coolers:** finned towers as in the interior photo. The exploded image shows flat copper blocks.
- **Front fans:** twenty, as in the front photo. The exploded image shows four columns.

## Illustrative
Everything the images do not show: all circuit board layouts and small parts, chip markings, the inside of the fans, drives, power supplies, network modules and service panel, the power backplane and bus bar routing, the exact die and memory layout of the GPU package, the number of memory sticks, and button functions.

## Left out
Logos (none appear in the references), rating labels, transceivers, mains and network cables, and most internal wiring.

## Rebuild
```bash
.claude/skills/3d-product-teardown/kit/make.sh nvidia-dgx-b200-teardown/source out
```
The kit's page test reports `lid opens` and `deck opens` as failed because it only looks for sideways movement and these parts lift straight up. Both were checked separately and work.
