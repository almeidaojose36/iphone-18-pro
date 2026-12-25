# Motional Hyundai Ioniq 5 robotaxi teardown

An editable Blender model and an interactive 3D page of the Motional robotaxi, built from the 8 pictures in `references/`.

| File | What it is |
|---|---|
| `motional_ioniq5_preview.html` | The interactive page. Download it and open it in any browser. It works offline. |
| `motional_ioniq5.blend` | The whole car, assembled, plus one scene per component. |
| `components/` | Each component as its own `.blend`: roof sensors, side lidars, body, doors, hood, tailgate, cabin, boot computers, motors and axles, battery, wheel. |
| `motional_ioniq5.glb` | The same model for other 3D software. |
| `renders/` | Still pictures of the key views. |
| `references/` | The pictures the model follows. |
| `source/` | The scripts that build everything. |

## The page

- Drag to rotate, scroll or pinch to zoom, right-drag to move.
- View buttons: 3D, Front, Back, Left, Right, Top, Bottom, Exploded.
- **Roof sensors**, **Motor bay**, **Boot computers**, **Dashboard**, **Rear sensors** and **Underside** go straight to those angles and open the right parts.
- **Take it apart** plays the teardown. The slider stops it anywhere.
- **Open doors**, **Open hood**, **Open tailgate**, **See-through body** and **Wheels turn** work on the assembled car.
- The tabs open each component on its own, with its own exploded view.
- Click a part to read what it does, hide it, or show only that part.
- The Background buttons include green, for keying. Press **H** to hide all controls while recording.

## In Blender

- Pick a scene at the top right: `00 Motional Ioniq 5 robotaxi` is the whole car, the others are single components.
- Press play to run the take-apart animation.
- To pose it by hand, select the empty whose name starts with `EXPLODE_CONTROL` and open Object Properties > Custom Properties. `explode` pulls the car apart. In the assembled scene, `doors`, `hood` and `hatch` open the panels. All run from 0 to 1.
- If the sliders do nothing, allow Python when Blender asks on opening: the drivers need it.
- Parts are ordinary named meshes with their own materials. 1 Blender unit is 1 cm.
- `Left` and `Right` are named from the driver's seat, facing forward.

## Where the shape comes from

**Read off the pictures**
- Length 4655 mm, wheelbase 3000 mm, body width 1890 mm, height 1605 mm (1930 mm with sensors), from the blueprint.
- Body outline, panel gaps, creases, glass, pixel lamps, bumpers, black cladding, wheels and lettering.
- Roof sensor pod, twin lidars on the front wings, front camera and radars, rear camera and lidar, seen from outside.
- Boot computer rack with blue hoses, two motors, two rows of eight battery modules with a raised rear box, and the order of the layers (picture 7).

**Where the pictures disagree**

| Detail | Disagreement | Used |
|---|---|---|
| Roof colour | Black glass in the top photo, silver in the others | Silver |
| Roof lidar position | About 75 mm further forward in the top photo than in the side photo | Side photo |
| Front and rear overhang | About 758 mm each in the side photo; 845 and 810 mm on the blueprint | Blueprint |
| Rear wiper | In the top photo, not in the rear photo | None |
| Roof rails | Only in the exploded photo | None |
| Wheel-arch covers | Grey in the exploded photo, black elsewhere | Black |
| Height with sensors | 1930 mm on three blueprint views, 1990 mm on the front view | 1930 mm |

**Illustrative (not visible in the pictures)**
- Most of the dashboard, screens and controls; the motor bay; insides of the sensors, computers, motors and battery; door mechanism; suspension details; the bare body structure; the underside.

## Rebuild

```bash
bash .claude/skills/3d-product-teardown/kit/make.sh motional-ioniq5-teardown/source out
```
