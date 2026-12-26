# Xiaomi SkyNomad N90 Max teardown

An editable Blender model and an interactive 3D page of the SkyNomad N90 Max with its pop-up roof, built from the 9 pictures in `references/`. The complete engine is inside, with every moving part. It also has a project of its own in [`../m15dre-engine-teardown`](../m15dre-engine-teardown).

| File | What it is |
|---|---|
| `skynomad_n90_max_preview.html` | The interactive page. Download it and open it in any browser. It works offline. |
| `skynomad_n90_max.blend` | The whole car, assembled, plus one scene per component. |
| `components/` | Each component as its own `.blend`: roof lid, tent, body, doors, hood, tailgate, cabin, engine, tank and rear motor, battery, charging, heating and cooling, chassis, wheel. |
| `renders/` | Still pictures of the key views. |
| `references/` | The pictures the model follows. |
| `source/` | The scripts that build everything. |

## The page

- Drag to rotate, scroll or pinch to zoom, right-drag to move.
- View buttons: 3D, Front, Back, Left, Right, Top, Bottom, Exploded.
- **Roof tent**, **Engine bay**, **Dashboard**, **Bed and cabinets**, **Rear lights** and **Underside** go straight to those angles and open the right parts.
- **Take it apart** plays the teardown. The slider stops it anywhere.
- **Lower roof**, **Open doors**, **Open hood**, **Open tailgate**, **See-through body** and **Wheels turn** work on the assembled car.
- **Steer left or right** turns the front wheels, their brakes, the steering rods and the steering wheel together. **Straight** centres them.
- **Engine runs** starts and stops the engine. In the assembled car it runs while the hood is open, the body is see-through or the car is apart. The **Engine** tab adds **Cutaway**, which shows the pistons and valves at work.
- **Flow** buttons turn the car to glass and show moving energy: pure electric, motorway cruise, full power, braking, charging and camping power. Blue is electricity, amber is fuel, engine power or camping power, green is energy won back.
- **Wireframe body** draws the body as contour lines. **Slow motion** slows the engine down.
- **Lift one module** in the Battery tab takes the lid away and raises one cell module off the cooling plate.
- **Hybrid comparison** is a simplified teaching model of an ordinary hybrid next to this car.
- The tabs open each component on its own, with its own exploded view. **Charging** has the charge port, charger with V2L and DC-DC converter. **Heating and cooling** has the heat pump, coolant pipes, climate unit, air for the roof tent and heated floor.
- Both electric motors come apart along their shaft, and both inverters open upwards.
- Click a part to read what it does, hide it, or show only that part.
- The Background buttons include green, for keying. Press **H** to hide all controls while recording.

## In Blender

- Pick a scene at the top right: `00 Xiaomi SkyNomad N90 Max` is the whole car, the others are single components.
- Press play to run the take-apart animation.
- To pose it by hand, select the empty whose name starts with `EXPLODE_CONTROL` and open Object Properties > Custom Properties. `explode` pulls the car apart. In the assembled scene, `steer` turns the front wheels (1 = full left, -1 = full right), `roof` lowers the pop-up roof, and `doors`, `hood` and `hatch` open the panels. All run from 0 to 1.
- The engine runs when you press play. By hand, turn `engine_angle` (degrees) on the same empty. In the engine's own scene, `cut` opens it up.
- The whole-car timeline is 56 seconds long. The first 8 take the car apart, then each energy flow plays for 8 seconds. Markers name them. To pose by hand use `flow` (0 to 6), `see_through`, `xray` and `wireframe` on `EXPLODE_CONTROL`; they are keyed, so delete a keyframe track first if you want your own.
- Use 64 or more render samples for the glass body, or it looks grainy.
- If the sliders do nothing, allow Python when Blender asks on opening: the drivers need it.
- Parts are ordinary named meshes with their own materials. 1 Blender unit is 1 cm.
- `Left` and `Right` are named from the driver's seat, facing forward.

## Where the shape comes from

**Read off the pictures and published figures**
- Length 5285 mm, width 1998 mm, wheelbase 3080 mm, height 1925 mm with the roof down.
- Body outline, panel gaps, glass, lamps, rear light loop, bumpers, trim, wheels and lettering.
- Roof lid, tent, windows and folding arms, from the side, front and rear photos.
- Seats, bed, cabinets, wood-look floor and dashboard, from the cutaway photo.
- With the roof down the lid lies level with the panels around it, so only a hairline joint shows. The raised name, ribs and trim appear once it opens. No picture shows the closed position.
- The closed model is therefore about 1.83 m tall at the lidar. Xiaomi quotes 1925 mm.
- Battery case, tank, motors, orange cables, axles and the order of the layers, from the exploded photo.

**Where the pictures disagree**

| Detail | Disagreement | Used |
|---|---|---|
| Height with the roof up | The blueprint is labelled 2294 mm, but every photo shows the lid peaking near 2830 mm | Photos |
| Wheels | Eight wide paddles in the cutaway photo, a finer mesh in the outside photos | Cutaway photo |
| Seats | Four seats and a bed in the cutaway photo, six seats in the exploded photo | Four seats and a bed |
| Engine direction | The see-through car photos show the intake pipes at the front, the engine photos the turbo | Engine photos |
| Front and rear overhang | Drawn shorter on the blueprint than its own dimensions | Dimensions |
| Badge on the rear pillar | Not readable | SKYNOMAD, a guess |
| Second pair of characters on the tailgate | Garbled in the photo | Left out |

**Illustrative (not visible in the pictures)**
- The premium cabin finish: leather seams, piping, perforation, walnut and copper trim, crystal dial, speakers and orange ambient light in the doors.
- Inside the engine: firing order, valve timing and most hidden parts. Its charge pipe and EGR cooler were added on request and only show when the engine is taken apart.
- Energy flows follow the cables and shafts in the model. Their speed and thickness only show direction and more or less power.
- The charge port sits at the rear left because the video script says so. The fuel filler is therefore on the right.
- The steering angles (31 degrees for the inner wheel, 25 for the outer) and the steering rods.
- The roof sensors, cam phasers and the colours and timing of the gas in the cylinders.
- All of charging, heating and cooling: shapes, positions and the routes of pipes and cables. The figures (6.6 kW V2L, 1.7 m² heated floor, 38 °C) come from the video script, not from a source checked here.
- The fuel tank sits 58 mm lower than first drawn, so cables and coolant pipes fit between it and the floor.
- The bare body structure, door mechanism, underside of the hood, insides of the motors and inverters, battery cells and their number, contactors, pyro-fuse and control board, screen content, mattress, suspension details and most of the underside.

**Sources for the figures:** [CarNewsChina](https://carnewschina.com/2026/09/07/xiaomi-launches-skynomad-n90-max-featuring-a-native-electric-pop-up-roof-cabin/), [Electrek](https://electrek.co/2026/07/10/xiaomi-skynomad-n90-erev-suv), [ArenaEV](https://www.arenaev.com/xiaomi_skynomad_n90_max_2026-specs-1016.php), [CnEVPost](https://cnevpost.com/2026/07/10/xiaomi-sky-nomad-suvs-regulatory-filing/).

## Rebuild

The car uses the engine scripts next door, so keep both folders together.

```bash
bash .claude/skills/3d-product-teardown/kit/make.sh skynomad-n90-max-teardown/source out
```

This also writes `skynomad_n90_max.glb` for other 3D software. It is not stored here because of its size.
