# Huawei Atlas 650E teardown

A Blender-editable 3D model of the Huawei Atlas 650E, an air-cooled 14U AI server, built from the nine images in `references/`.

| File | What it is |
|---|---|
| `huawei_atlas_650e.blend` | Everything: the assembled server plus one scene per component |
| `components/*.blend` | Each component as its own file |
| `huawei_atlas_650e_preview.html` | Interactive preview. Open it in a browser; it works offline |
| `huawei_atlas_650e.glb` | The same model for other 3D programs |
| `renders/` | Still images |
| `source/` | The scripts that build the model |

## In Blender
- Pick a scene at the top right: `00 Huawei Atlas 650E` is the whole server.
- Select `EXPLODE_CONTROL` and change its custom properties: `explode` takes it apart, `lid`, `sides` and `deck` remove the covers and the accelerator deck. The timeline (frames 1 to 240) plays the explosion.
- Repeated parts (fans, drives, accelerators, power supplies) are linked copies. Edit one mesh and every copy follows.

## Taken from the references
- Size: 482 x 622 x 900 mm (width across the rack ears, 14U height, depth), from the blueprint. The depth is not confirmed by a published source.
- Front, rear, lid and side details are traced from the matching photos.
- Eight Ascend 950DT accelerators, two Kunpeng 950 processors, air cooling and 14U are confirmed on [Huawei's product page](https://www.hiascend.com/en/hardware/ai-server?tag=650e).
- The accelerator module is the one made for the Atlas 950 teardown (`Huawei-Ascend-950DT` branch), with an air cooler instead of its cold plate.

## Where the images disagree
- **Rear:** follows the rear photo (fans, two network modules, six power supplies), not the blueprint, which shows expansion slots there. The front handles that the photo repeats at the rear are left out, because the side and top views do not have them.
- **Drives:** ten drives, a service panel and a vent module, as in the front photo. The blueprint says twelve.
- **Accelerators:** eight, as in the exploded photo and Huawei's specification. The interior photo shows nine coolers.
- **Lid:** the top photo is shorter than the blueprint, so its pattern is stretched to the 900 mm depth.
- **Side walls:** split as in the exploded photo, with a fixed lower half. The interior photo shows an open side.

## Illustrative
Everything the images do not show: all circuit board layouts and small parts, chip markings, the inside of the fans, drives, power supplies and network modules, the power backplane and copper bus bar routing, the number of memory sticks, the processor package shape, and the role of the sixteen upper bays.

## Left out
Logos (none appear in the references), power ratings, network and mains cables, most internal wiring, and the small tab latches between the front fans.

## Rebuild
```bash
.claude/skills/3d-product-teardown/kit/make.sh huawei-atlas-650e-teardown/source out
```
