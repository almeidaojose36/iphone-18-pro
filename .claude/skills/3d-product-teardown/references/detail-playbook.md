# Detail playbook

Millimetres everywhere. Component space: X right, -Y towards the viewer, Z up. 1 Blender unit = 1 cm.

## Building blocks (`kit/lib.py`)

| Call | Makes |
|---|---|
| `c = Comp('KEY', 'Title')` | a component in its own scene |
| `c.group('Name', (dx, dy, dz), t0, t1)` | a layer that moves by that offset between t0 and t1 of the explosion |
| `b = B()` then `b.prism(shape, y0, y1, mat, axis)` | an extruded 2D shape (shapely), holes allowed |
| `b.box(x0, x1, y0, y1, z0, z1, mat)`, `b.cyl(centre, r, h, mat, axis, n)`, `b.lathe([(r, y)...], mat)` | basic solids |
| `b.perf(...)` | perforated sheet with real holes |
| `c.part('Group', 'Name', b, bevel, 'note', origin=, recalc=, smooth=, arr=(count, step))` | the finished object |
| `c.tube('Group', 'Name', points, radius, mat, 'note')` | cable, hose or heat pipe. A point can be `(p, handle_in, handle_out)` |
| `blades(...)`, `screw(b, x, y, z, r, mat, axis, dir)` | fan blades, screws with a recess |
| `rrect`, `cham`, `circ`, `line`, `outline`, `squircle`, `poly`, `tr` | 2D shapes; `tr` traces photo pixels |
| `mat(key, name, rgb, metal, rough, coat=, emit=, tex=, uv=)` | a material. `boxuv(size)` and `planar(x0, x1, z0, z1)` lay out textures |

If a lathe or blade set looks inside-out or black, pass `recalc=True`.

## Detail tools (`kit/detail.py`)

| Call | Use |
|---|---|
| `art(x0, z0, x1, z1, GREEN/DARK/WHITE, seed, px_per_mm, buses, pours, texts, n_tracks, n_refs)` | draws one board face. 7 px/mm for a 300 mm board, 14 to 16 for small ones |
| `board_mat(key, name, x0, z0, x1, z1, front, back, base)` | one texture for both faces, lettering readable on both |
| `marks(c, group, name, Q)` with `Q = [(x0, x1, z0, z1, y, side, cell)]` | lettering on chips. Cells are listed in `CELLS`; edit them for the product |
| `leads(b, x0, x1, z0, z1, y, pitch, length, 'xz')` | solder pins around a chip |
| `smd(b, x, z, half_w, half_h, y0, y1, 'ceramic'/'chip')` | resistor or capacitor with metal ends. Scatter 60 on a small board, 300 to 400 on a large one, keeping clear of big parts |
| `chokes(b, Q, x, z, half, y, height)` | moulded inductor with its R15 marking |
| `can(b, x, z, y, r, h)` | metal capacitor with a groove, rim and polarity band |
| `toroid(b, matrix, r_in, r_out, h, turns, wire_r, core_mat, gap)` | ring core wound with real wire |
| `stator(b, y0, y1, r_in, r_out, poles, turns, wire_r, centre)` | motor coils on a steel core |
| `to220(b, y, z, side, P)` | power transistor for a heatsink (board facing +X) |
| `finned(shape, y0, y1, n, mat, inset)` | heatsink with fins around its sides |
| `drop(c, *names)`, `remat(ob, key)` | replace or re-skin a finished part, for upgrading an older model |

## Proven numbers

- White shell (226, 228, 231), roughness .36, coat .25. Chrome roughness .09, polished steel .16, aluminium fins .22.
- Green board base (20, 62, 50); track colour about twice as bright as the base, or tracks disappear at video size.
- Chip lettering light grey on (31, 33, 37). Solder and leads are always metal.
- Bevels: .1 to .3 on chips, .5 to .8 on plastic parts, 1 to 2.2 on large shells.
- Wire radius .4 to .9. Leave a small gap between turns so they read as separate wires.
- Mirror-like silicon: metal .75, roughness .08, on a green substrate with a ring of tiny capacitors.
- Exploded offsets: at least one part-depth of clear space between layers. Add upward movement when a deep part would hide the next one, as in graphics card heatsink (0, 0, 0), board (0, 80, 78), backplate (0, 160, 150).
- Keep the assembled scene near 1.2 million triangles or fewer. In `P.place`, `skip=` leaves out inner parts that can never be seen while closed.

## By product type

- **Phones, tablets, laptops:** battery with wrap and connector, shielded and unshielded board areas, camera modules with coated glass elements, flex cables as thin gold-brown ribbons, speaker mesh, screws, antenna lines, thermal film.
- **Cameras and lenses:** each glass element separate with a coloured coating, brass and black anodised barrels, engraved scales as textures, aperture blades, focus motors with real windings, contacts in gold.
- **Audio:** driver with cone, surround, copper voice coil and magnet, crossover or amplifier board, damping foam, grille with real holes.
- **Appliances and tools:** motor with stator, rotor and bearings, gears with real teeth, power board like the PSU example, seals, wiring in real colours.
