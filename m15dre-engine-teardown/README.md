# Xiaomi M15DRE 1.5T range extender teardown

An editable Blender model and an interactive 3D page of the turbo engine, generator and inverter that charge the SkyNomad N90 Max, built from the 9 pictures in `references/`.

| File | What it is |
|---|---|
| `m15dre_engine_preview.html` | The interactive page. Download it and open it in any browser. It works offline. |
| `m15dre_engine.blend` | The whole engine, assembled, plus one scene per component. |
| `components/` | Each component as its own `.blend`: cylinder head, block and pistons, turbo, intake, belt drive, generator, inverter, cables, stand. |
| `renders/` | Still pictures of the key views. |
| `references/` | The pictures the model follows. |
| `source/` | The scripts that build everything. |

## The page

- Drag to rotate, scroll or pinch to zoom, right-drag to move.
- View buttons: 3D, Front, Back, Left, Right, Top, Bottom, Exploded.
- **Pistons and valves**, **Generator inside**, **Turbo** and **Belt drive** go straight to those angles.
- **Cutaway** slides the front of the engine off to show the inside. Colours in the cylinders show the four strokes: blue for fresh air, orange for burning, grey for exhaust. **Slow motion** slows it down. **Moving parts turn** spins the shafts and wheels.
- **Take it apart** plays the teardown. The slider stops it anywhere.
- The parts list on the right switches each subassembly on and off: camshafts, valves, pistons, crankshaft, turbo parts, generator parts, power modules and so on.
- **Engine runs** starts and stops the whole mechanism, also while it is taken apart. One crank angle drives everything: pistons, rods, crankshaft, chain, camshafts at half speed, 16 valves and springs (firing order 1-3-4-2), belt and pulleys, flywheel, damper and generator rotor. The turbo turns only about five times as fast as the crankshaft, so you can see it; a real one is far faster.
- In Blender, press play to run it, or set `engine_angle` (degrees) on the EXPLODE_CONTROL object.
- The tabs open each component on its own. Click a part to read what it does.
- The Background buttons include green, for keying. Press **H** to hide all controls while recording.

## In Blender

- Pick a scene at the top right. `00` is the whole engine, the others are single components.
- Press play to run the take-apart animation.
- To pose it by hand, select the empty whose name starts with `EXPLODE_CONTROL` and open Object Properties > Custom Properties. `explode` pulls it apart and `cut` opens the cutaway. Both run from 0 to 1.
- If the sliders do nothing, allow Python when Blender asks on opening: the drivers need it.
- Parts are ordinary named meshes with their own materials. 1 Blender unit is 1 cm.

## Where the shape comes from

**Read off the pictures**
- Overall layout and proportions, cam cover, coils, exhaust manifold, heat shield, turbo, intake runners, plenum, throttle, alternator, pumps, pulleys, generator ribs, inverter case, plugs and orange cables.
- Four pistons, rods, crankshaft, camshafts, valves and generator windings, from the cutaway and exploded pictures.
- The 860 x 510 mm display stand.

**Where the pictures disagree**
- The front and left photos show the engine at slightly different scales. The front photo is used.

**Illustrative (not visible in the pictures)**
- The cam phasers, and the colours and timing of the gas in the cylinders.
- Inverter: board, SiC power modules, busbars and capacitor count.
- Engine: firing order, valve timing and valve angle, torsional damper, oil pickup, piston ring details, parts of the timing drive, winding and tooth counts.
- Fuel: the rail sits where the rear photo shows it. That it feeds direct injectors, and its high-pressure pump, are illustrative.
- Turbo: the split into two channels (twin-scroll) is illustrative. The photos only show the outside.

**Added on request, not in the pictures**
- The charge pipe and the EGR cooler. They stay hidden on the assembled engine, so it still matches the photos, and appear as soon as it comes apart.

## Rebuild

```bash
bash .claude/skills/3d-product-teardown/kit/make.sh m15dre-engine-teardown/source out
```

This also writes `m15dre_engine.glb` for other 3D software. It is not stored here because of its size.
