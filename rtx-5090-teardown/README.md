# ROG Astral GeForce RTX 5090 Dhahab teardown model

Modelled at real size from the seven reference photos in `references/`. Card body 357.6 mm long and 76 mm deep, 149.3 mm tall including the PCI Express contacts (published dimensions).

| File | Use |
|---|---|
| `rtx_5090_dhahab_preview.html` | Interactive preview. Download it and open it in a browser; it works offline |
| `rtx_5090_dhahab.blend` | Everything: scene `00` is the assembled card, then one scene per component |
| `components/*.blend` | Shroud, fan, heatsink, circuit board and backplate as separate files |
| `rtx_5090_dhahab.glb` | Flattened copy for other 3D tools |
| `renders/` | Cycles stills |
| `source/` | Python scripts that build the model |

## Working in Blender
Saved from Blender 5.3. Textures are packed inside the files.
- **Switch component:** scene selector at the top right.
- **Explode the card:** in scene `00`, select `EXPLODE_CONTROL`, then Object Properties > Custom Properties > `explode` (0 to 1). `explode_HEATSINK`, `explode_BOARD` and so on open one component inside the assembled card. Each component scene has its own control.
- **Animation:** `explode` is keyframed over frames 1-240, apart by 120 and back together by 230. Delete those keys to drive it yourself.
- **Copies are linked:** the three front fans share meshes, so one edit changes all three. The rear fan is separate.
- **Editable parts:** edge rounding is a live Bevel modifier, fins are Array modifiers, heat pipes are curves. Fan blades turn on local Y.
- **Cameras:** `CAM Front`, `Back`, `Left`, `Right`, `Top`, `Three-quarter` and `Exploded` in every scene.

## Measured, chosen and illustrative
- **Traced from the photos:** outlines, fan positions, turquoise panels, backplate openings and engraving layout, bracket, ports, long-edge lettering.
- **The photos disagree in places.** Choices made:
  - Depth: the two end views scale to about 67 mm, the top view to about 75 mm. The published 76 mm is used.
  - Fin direction: the right-hand end view shows fins stacked the other way from every other photo. The majority is followed, with louvres on the end plate to match that view.
  - Light bar: plain gold from above, turquoise in the three-quarter view. It is modelled lit; the page's RGB button switches it off.
  - Memory: the exploded photo shows about 14 chips. 32 GB of GDDR7 needs sixteen, so sixteen are modelled.
  - Vapour chamber: the exploded photo carries the copper plate under the whole heatsink. It stops at the end of the circuit board here, because the rear fan needs a clear path.
- **Finish:** at the creator's request the gold is shinier than in the photos, and grey metals (bracket, GPU spring bracket, heatsink frame, screws, inductors) are bright silver. The photos show a satin gold, a dark nickel spring bracket and a gunmetal port bracket. Colours are in `materials()` in `source/common.py`.
- **Illustrative:** fan motors, small board parts, board tracks, chip markings, the number of power phases, heat pipe routing, the inside face of the backplate.
- **ROG mark and ASUS lettering:** the ROG mark is traced from the front photo, where it is about 65 pixels wide. ASUS and GEFORCE RTX use a similar typeface. Replace them with the official vector files for close-ups.
- **Not modelled:** power cable, fan and light wiring.

## Rebuild
```bash
.claude/skills/3d-product-teardown/kit/make.sh rtx-5090-teardown/source out
```
