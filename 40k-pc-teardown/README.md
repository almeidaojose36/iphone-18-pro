# 40K PC teardown model

White panoramic gaming PC, 420 x 285 x 400 mm, modelled at real size from the 36-image reference pack and the assembled product photos.

| File | Use |
|---|---|
| `40k_pc_preview.html` | Interactive preview. Download it and open it in a browser; it works offline |
| `40k_pc.blend` | Everything: scene `00 Assembled PC` plus one scene per component |
| `components/*.blend` | The six components as separate files |
| `40k_pc.glb` | Flattened copy for other 3D tools |
| `renders/` | Cycles stills |
| `source/` | Scripts that build the models, the preview and the renders |

Saved from Blender 5.3. Textures are packed inside the files.

## Working in Blender
- **Switch product:** use the scene selector at the top right.
- **Explode the PC:** in `00 Assembled PC`, select `EXPLODE_CONTROL`, then Object Properties > Custom Properties > `explode` (0 to 1). `explode_GPU`, `explode_RAM` and so on open that component while it is still in the PC.
- **Explode one component:** each component scene has its own `EXPLODE_CONTROL`.
- `explode` is already keyframed over frames 1-240: apart by 120, back together by 230. Delete those keys to drive it yourself.
- **Copies are linked:** the 4 memory sticks and 10 infinity fans share meshes with their component scenes. Edit one and all of them change.
- **Editable parts:** edge rounding is a live Bevel modifier, fins are Array modifiers, hoses, heat pipes and cables are curves.
- **Fan blades** have their origin on the axle, so they rotate on local Y.
- **Cameras:** `CAM Front`, `Back`, `Left`, `Right`, `Top`, `Three-quarter`, `Exploded` in every scene.
- Reference images sit at model scale in a hidden collection in each component scene.

## What follows the references and what is assumed
- Outside shapes are traced from the straight-on views and scaled to the dimensions in the pack.
- The assembled photos and the component pack differ. The component models follow the pack. The PC layout, the infinity fans on the radiator (10 in total, where the pack's README says 7), the pump lettering and the white GPU cable follow the assembled photos. The graphics card in those photos is a plainer design than the one in the pack; the pack's card is used.
- The graphics card's port row sits 8 mm lower than in its photo, so all four ports line up with the case opening.
- **Not modelled, because no reference shows them:** CPU, power supply, SSDs, motherboard and fan cables, and the monitor from the bundle photo.
- **Illustrative:** chips under the RAM heat spreaders, the inside of the graphics card (GPU, memory, power stages), fan motor, pump interior, and small motherboard parts. Check these with the sponsor before describing them as fact on camera.
- Fine filter mesh on the top and right side is a transparent texture. The larger round holes are real geometry.

## Rebuild
```bash
pip install bpy numpy pillow shapely
```
```bash
python source/build.py <reference_folder> .
```
```bash
python source/export_web.py 40k_pc.blend 40k_pc.glb
```
```bash
cd source/web && npm install && npx esbuild three-entry.js --bundle --minify --format=iife --global-name=THREE3D --outfile=three.min.js && node compress.mjs ../../40k_pc.glb web.glb && node pack.mjs viewer_template.html web.glb three.min.js ../../40k_pc_preview.html
```
