# Waymo Jaguar I-PACE teardown

An editable Blender model and an interactive 3D page of the Waymo robotaxi, built from the 12 pictures in `references/`.

| File | What it is |
|---|---|
| `waymo_ipace_preview.html` | The interactive page. Download it and open it in any browser. It works offline. |
| `waymo_ipace.blend` | The whole car, assembled, plus one scene per component. |
| `components/` | Each component as its own `.blend`: roof sensors, corner sensors, body, doors, hood, tailgate, cabin, boot computers, motors and axles, battery, wheel. |
| `waymo_ipace.glb` | The same model for other 3D software. |
| `renders/` | Still pictures of the key views. |
| `references/` | The pictures the model follows. |
| `source/` | The scripts that build everything. |

## The page

- Drag to rotate, scroll or pinch to zoom, right-drag to move.
- View buttons: 3D, Front, Back, Left, Right, Top, Bottom, Exploded.
- **Roof sensors**, **Motor bay**, **Boot computers**, **Dashboard**, **Passenger screen** and **Underside** go straight to those angles and open the right parts.
- **Take it apart** plays the teardown. The slider stops it anywhere.
- **Open doors**, **Open hood**, **Open tailgate**, **See-through body** and **Wheels turn** work on the assembled car.
- The tabs open each component on its own, with its own exploded view.
- Click a part to read what it does, hide it, or show only that part.
- The Background buttons include green, for keying. Press **H** to hide all controls while recording.

## In Blender

- Pick a scene at the top right: `00 Waymo Jaguar I-PACE` is the whole car, the others are single components.
- Press play to run the take-apart animation.
- To pose it by hand, select the empty whose name starts with `EXPLODE_CONTROL` and open Object Properties > Custom Properties. `explode` pulls the car apart. In the assembled scene, `doors`, `hood` and `hatch` open the panels. All run from 0 to 1.
- If the sliders do nothing, allow Python when Blender asks on opening: the drivers need it.
- Parts are ordinary named meshes with their own materials. 1 Blender unit is 1 cm.
- `Left` and `Right` are named from the driver's seat, facing forward.

## Where the shape comes from

**Read off the pictures**
- Length 4682 mm, wheelbase 2990 mm and body width 1895 mm, from the blueprint.
- Body outline, panel gaps, glass, lamps, grille, bumpers, wheels, and the WAYMO and W lettering.
- Roof sensor unit, corner sensors, grille sensor and rear camera, seen from outside.
- Seats, dashboard, steering wheel, console and passenger screen (pictures 9 and 10).
- Boot computers, hoses and cables (picture 11). Motor bay layout and hood frame (picture 12).
- Two motors, the battery with its raised rear section, and the order of the layers (picture 7).

**Where the pictures disagree**

| Detail | Disagreement | Used |
|---|---|---|
| Length | The blueprint text says 4682 mm. Its own drawing and the side photos scale to about 4524 to 4580 mm. | The blueprint text |
| Sensor dome | The top photo puts it about 150 to 230 mm further forward than the side photo and blueprint. | Side photo and blueprint |
| Rear lamps and trim | The back photo shows them 40 to 85 mm lower than the side photo. | Side photo |
| Roof height | The side photo is about 2.5% taller than the car's 1565 mm. | 1565 mm |

**From general knowledge of the car, not from the pictures**
- Height 1565 mm without the sensors, and a battery of 432 flat pouch cells in 36 modules.

**Illustrative (not visible in the pictures)**
- Insides of the lidar, radars and computers; insides of the motors, gearbox and inverter; battery module layout and wiring; door mechanism; suspension details; the bare body structure; the underside.

**Left out**
- The emblems on the steering wheel and wheel caps, which are too small to read in the pictures.
- The screens show example content in the style of the photos.

## Rebuild

```bash
bash .claude/skills/3d-product-teardown/kit/make.sh waymo-ipace-teardown/source out
```
