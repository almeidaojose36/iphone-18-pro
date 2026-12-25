# Alef Model A flying car: 3D teardown

| File | What it is |
|---|---|
| `alef_model_a.blend` | The whole car, editable in Blender, plus one scene for each component |
| `components/` | Each component as its own `.blend` |
| `alef_model_a_preview.html` | Preview page. Download it and open it in a browser |
| `renders/` | Still pictures |
| `references/` | The pictures the model was built from |
| `source/` | The scripts that build everything |

## Moving things in Blender

Select the empty called `EXPLODE_CONTROL` and open Object Properties > Custom Properties. Each slider runs from 0 to 1.

- `explode`: takes the car apart
- `doors`: opens the lower doors and the roof windows
- `cruise`: rolls the car on its side into flight position and swivels the seats

The timeline also plays the take-apart (frame 1 closed, frame 130 apart). If the sliders do nothing, allow scripts to run when Blender asks.

## What comes from the pictures

- Length (5090 mm) and width (2120 mm) are the blueprint's figures.
- The body outline, lamps, mesh, doors, canopy, cockpit layout, rotor positions, frame, battery position, axles and wheels are traced or placed by eye from the pictures. No real car was measured.

## Where the pictures disagree

| Subject | Used here | Why |
|---|---|---|
| Height | About 1684 mm, from the side pictures | The blueprint says 2200 mm, but its own drawing is much lower |
| Propellers | About 600 mm across, placed as in the top picture | The 864 mm in the blueprint would not fit in the body |
| Wheels | Covered, as in the side pictures | The blueprint and interior picture show them open |
| Tail winglets | Appear only when the car comes apart | Only the exploded picture shows them |
| Rotor deck centre ring | Low, round the cabin floor | At the height in the exploded picture it would block the doors |

## Illustrative

These are not visible in the pictures, so they are plausible rather than confirmed: battery cells and cooling, motor insides, contents of the electronics boxes, the flight computer, cabin bearing details, the lower mesh and centre ribs, and the pictures on the screens. In flight position, only the seats swivel inside the cabin; how the real cabin turns may differ.

## Left out

Wiring looms beyond the main cables, seat belts' inner mechanism, brake pipes, glass heating, number plates and any maker's part numbers.

## Rebuild

```bash
bash alef-model-a-teardown/source/make.sh out
```

This also writes `out/alef_model_a.glb`, which is not stored here because of its size (63 MB). Stills:

```bash
python3 alef-model-a-teardown/source/shots.py out/alef_model_a.blend renders 1600 32 three_quarter,exploded
```
