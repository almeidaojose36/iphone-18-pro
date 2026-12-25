# Tesla Cybercab teardown

An editable Blender model and an interactive 3D page, built from the 14 pictures in `references/`.

| File | What it is |
|---|---|
| `tesla_cybercab_preview.html` | The interactive page. Download it and open it in any browser. It works offline. |
| `tesla_cybercab.blend` | The whole car, assembled, plus one scene per component. |
| `components/` | Each component as its own `.blend`: body, doors, hood, hatch, cabin, charge flap, drive unit, battery, wheels. |
| `tesla_cybercab.glb` | The same model for other 3D software. |
| `renders/` | Still pictures of the key views. |
| `references/` | The pictures the model follows. |
| `source/` | The scripts that build everything. |

## The page

- Drag to rotate, scroll or pinch to zoom, right-drag to move.
- View buttons: 3D, Front, Back, Left, Right, Top, Bottom, Exploded.
- **Trunk**, **Engine bay**, **Underside** and **Charge port** go straight to those angles and open the right parts.
- **Take it apart** plays the teardown. The slider stops it anywhere.
- **Open doors**, **Open hatch**, **Open hood**, **Open charge port**, **Cut-away side**, **See-through body** and **Wheels turn** work on the assembled car.
- The tabs open each component on its own, with its own exploded view.
- Click a part to read what it does, hide it, or show only that part.
- The Background buttons include green, for keying. Press **H** to hide all controls while recording.

## In Blender

- Pick a scene at the top right: `00 Tesla Cybercab` is the whole car, the others are single components.
- Press play to run the take-apart animation.
- To pose it by hand, select the empty whose name starts with `EXPLODE_CONTROL` and open Object Properties > Custom Properties. `explode` pulls the car apart. In the assembled scene, `doors`, `hatch`, `hood` and `port` open the panels, and `cutaway` removes the side section over the charging cables. All run from 0 to 1.
- If the sliders do nothing, allow Python when Blender asks on opening: the drivers need it.
- Parts are ordinary named meshes with their own materials. 1 Blender unit is 1 cm, so the car is 420 units long.
- `Left` and `Right` are named from the seat, facing forward.

## Where the shape comes from

**Read off the pictures**
- Length 4200 mm, width 1754 mm, height 1408 mm and wheelbase 2650 mm, from the blueprint.
- Body outline, panel gaps, glass, light bar, bumpers, wheel covers, cabin layout, lettering.
- Wheel sizes: front 700 mm, rear 766 mm, scaled from the side views.
- Engine bay layout, hood frame, underbody layout, charging socket and orange cables, from pictures 12 to 14.
- Trunk: moulded surround, rounded opening and seal, ribbed bulkhead, hatch lining, struts and cable conduits, from the open-hatch picture (9).
- One motor at the front, and the order of the layers, from the exploded picture.

**Where the pictures disagree**

| Detail | Disagreement | Used |
|---|---|---|
| Overhangs | Blueprint text says front 790 / rear 760 mm. Its own drawing and both side photos show about 697 / 853 mm. | The photos |
| Roof to hatch seam | The top photo puts it much further forward than the side photo and blueprint. | Side photo and blueprint |
| Tail | Its curve differs between the top and side photos. | Close to the side photos |
| Open doors | The open-trunk picture (9) leans them out further than the open-door picture (7). In (9) they would cut through the roof rail or dashboard on a single hinge. | As close to picture 9 as a single hinge allows without touching the body |
| Steering wheel | Picture 14 shows one through the side window. The cabin picture shows none. | No steering wheel |

**Illustrative (not visible in the pictures)**
- Inside the motor, gearbox and inverter; the battery cells and wiring; what sits inside the fuse box and brake unit; the door mechanism; suspension details; the bare body structure.

**Left out**
- Brand lettering on the tyres.

## Rebuild

```bash
bash .claude/skills/3d-product-teardown/kit/make.sh tesla-cybercab-teardown/source build
```

Run it from the top of the repository. It writes the `.blend`, `.glb`, page and components to `build/` and checks them.

Stills:

```bash
python3 .claude/skills/3d-product-teardown/kit/render.py build/tesla_cybercab.blend build/renders 1600 32 "ALL:Three-quarter,ALL:Exploded"
```

```bash
python3 tesla-cybercab-teardown/source/shots.py build/tesla_cybercab.blend build/renders 1600 32 all_doors_open,trunk,trunk_rear,engine_bay,underside,charge_port
```
