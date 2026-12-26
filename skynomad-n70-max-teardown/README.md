# Xiaomi SkyNomad N70 Max teardown

An editable Blender model and an interactive 3D page of the five-seat SkyNomad N70 Max, built from the 9 pictures in `references/`. The complete M15DRE engine is inside, with every moving part.

| File | What it is |
|---|---|
| `skynomad_n70_max_preview.html` | The interactive page. Download it and open it in any browser. It works offline. |
| `skynomad_n70_max.blend` | The whole car, assembled, plus one scene per component. |
| `components/` | Each component as its own `.blend`: body, hood, tailgate, doors, cabin, engine, tank and rear motor, battery, chassis, charging, heating and cooling, wheel, gas struts. |
| `renders/` | Still pictures of the key views. |
| `references/` | The pictures the model follows. |
| `source/` | The scripts that build everything. |

## The page

- Drag to rotate, scroll or pinch to zoom, right-drag to move.
- View buttons: 3D, Front, Back, Left, Right, Top, Bottom, Exploded.
- **Engine bay**, **Dashboard**, **Front seats**, **Rear seats**, **Boot**, **Rear lights** and **Underside** go straight to those angles and open the right parts.
- **Take it apart** plays the teardown. The slider stops it anywhere.
- **Open doors**, **Open hood**, **Open tailgate**, **See-through body**, **Wireframe body**, **Wheels turn** and **Engine runs** work on the assembled car.
- **Steer left or right** turns the front wheels, their brakes, the steering rods and the steering wheel together. In Blender, use `steer` on `EXPLODE_CONTROL` (1 = full left, -1 = full right). The angles are illustrative.
- **Flow** buttons turn the car to glass and show moving energy: pure electric, motorway cruise, full power, braking, charging and camping power.
- The tabs open each component on its own, with its own exploded view. The **Engine** tab has a **Cutaway**, and the **Battery** tab can lift one module.
- Click a part to read what it does, hide it, or show only that part.
- The Background buttons include green, for keying. Press **H** to hide all controls while recording.

## In Blender

- Pick a scene at the top right: `00 Xiaomi SkyNomad N70 Max` is the whole car, the others are single components.
- Press play: the car comes apart in the first 8 seconds, then each energy flow plays for 8 seconds. Markers name them.
- To pose it by hand, select the empty whose name starts with `EXPLODE_CONTROL` and open Object Properties > Custom Properties: `explode`, `doors`, `hood`, `hatch`, `engine_angle`, `flow`, `see_through`, `xray`, `wireframe`. Some are keyed, so delete the keyframes first if you want your own.
- If the sliders do nothing, allow Python when Blender asks on opening: the drivers need it.
- Use 64 or more render samples for the glass body, or it looks grainy.
- Parts are ordinary named meshes with their own materials. 1 Blender unit is 1 cm. `Left` and `Right` are named from the driver's seat, facing forward.

## Where the shape comes from

**Read off the pictures and published figures**
- Length 4960 mm, width 1998 mm, height 1785 mm, wheelbase 2950 mm, tracks 1680 and 1685 mm, from the blueprint.
- 76 kWh battery, 45-litre tank, 100 kW front motor, 210 kW rear motor and M15DRE engine.
- Body outline, panel gaps, glass, lamps, grille, bumpers, trim, roof rails, wheels and lettering.
- Cream seats, three screens, wood band, light line and floating console, from the cutaway photo.
- Order of the layers, from the exploded photo.

**Where the pictures disagree**

| Detail | Disagreement | Used |
|---|---|---|
| Front light bar | Missing in the front photo, present in the angled photo and the blueprint | Light bar |
| Wheels | Five wide spokes in the side photos, split spokes in the angled photo | Side photos |
| Cabin colour | Cream in the cutaway and exploded photos, grey in the others | Cream |
| Height | 1785 mm on the blueprint, 1765 mm in one published source | 1785 mm |
| Side flap | A flap shows on both sides | Charge port left, fuel right |

**Illustrative (not visible in the pictures)**
- Battery, motors, inverters, tank, axles, charging, heating and cooling are the N90 Max parts next door, moved to fit this shorter wheelbase. The two cars share the published layout, but nobody has confirmed that these parts are identical.
- Cabin details: seams, piping, perforation, walnut and copper trim, crystal dial, ambient light in the doors, screen content, sill plates, console switches, rear climate panel and boot fittings.
- The bare body structure, door mechanism, undersides of the panels, fold-down details, most of the underside and the insides of the engine.
- Energy flows follow the cables and shafts in the model. Their speed and thickness only show direction and more or less power.

**Sources for the figures:** [auto-data.net](https://www.auto-data.net/en/xiaomi-skynomad-n70-max-1.5t-76-kwh-422hp-extended-range-4wd-57787), [CnEVPost](https://cnevpost.com/2026/09/07/xiaomi-launches-sky-nomad-extended-range-suvs/), [Gizmochina](https://www.gizmochina.com/2026/09/07/xiaomi-skynomad-n70-erev-suv-launched-specs-price/), [ArenaEV](https://www.arenaev.com/xiaomi__max_2026-specs-1014.php).

## Rebuild

The car uses the N90 Max and engine scripts next door, so keep all three folders together.

```bash
bash .claude/skills/3d-product-teardown/kit/make.sh skynomad-n70-max-teardown/source out
```

This also writes `skynomad_n70_max.glb` for other 3D software. It is not stored here because of its size.
