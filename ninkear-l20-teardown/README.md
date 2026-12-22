# Ninkear L20 teardown model

| File | Use |
|---|---|
| `ninkear_l20.blend` | Editable model (saved from Blender 5.3; textures are packed inside) |
| `ninkear_l20_preview.html` | Interactive preview. Open in a browser with internet access |
| `ninkear_l20.glb` | Flattened copy for other 3D tools |
| `renders/` | Cycles stills |
| `source/` | Scripts that build the model, the preview and the renders |

## Working in Blender
- **Explode:** select `EXPLODE_CONTROL`, then Object Properties > Custom Properties > `explode` (0 to 1). It is already keyframed over frames 1-240: apart by 120, back together by 230. Delete those keys to drive it yourself.
- **Move one assembly:** each has an `ASM ...` empty. Its travel is a driver on Location.
- **Ports and vents:** live Boolean modifiers. Unhide the `Cutters (boolean)` collection to move or resize an opening.
- **Dark vents:** `Vent backing panels` keeps the slots black, as in the references. It is a visual aid, not a confirmed part; hide it to see through the vents.
- **Fins:** Array modifiers. **Heat pipes:** curves. **Port labels:** text objects.
- **Fan:** `Fan impeller` spins on its own axle and is keyframed.
- **Cameras:** `CAM Front`, `Back`, `Left`, `Right`, `Top`, `Three-quarter`, `Exploded`.
- The five straight-on reference images are in the hidden `Reference images` collection, at model scale.

## What is measured and what is assumed
- Scale is estimated from the standard USB, HDMI and RJ45 openings: about 130 x 127 x 43 mm. Check against the real unit.
- The outside follows the straight-on views. The reference pack disagrees with itself on side vents (one row, two rows, or a mesh window) and on the lid lines.
- The inside follows a single exploded illustration. Chip identities, small parts, board traces, hidden faces and the board standoffs are illustrative.
