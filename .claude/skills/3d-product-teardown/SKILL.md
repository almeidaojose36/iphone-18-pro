---
name: 3d-product-teardown
description: Turn product photos into a premium, realistic, Blender-editable 3D teardown plus an interactive HTML preview (rotate, front/back/top views, exploded view with labels, parts list). Use whenever the user shares images of a product and asks for a 3D model, a teardown, an exploded view, a Blender file or a 3D preview page, or asks to raise an existing model to the "premium", "40K PC" or "same as last time" level of detail.
---

# 3D product teardown

The user runs an educational 3D teardown channel, often with sponsors. The output is filmed. They judge it by eye against their reference photos, and the bar is the 40K PC build: it must look like a premium product shot, never like a toy.

**Deliver every time**
1. An editable `.blend`: the assembled product plus one scene per component, and each component as its own file.
2. An interactive HTML preview, updated as a private artifact, with the same file in the repo so it works offline.
3. Still renders of the key views.
4. A README that says what is measured, what is illustrative and what was left out.

## Workflow

1. **Study every reference image before modelling.** List the components, the views available, real dimensions (look up published ones), materials, and what the photos do *not* show. Where images disagree, choose one, and tell the user which.
2. **Start from the kit.** Copy `starter/` to the project folder. Read `starter/build.py`: it shows the whole API in 60 lines. Split big products into one `parts_*.py` per component.
3. **Trace outlines from the photos** with `tr(pixels, cx, cy, scale)` rather than guessing. Outside shapes must match the references.
4. **Build the detail in the first version**, using the checklist below. The user should never have to ask for it.
5. **Run it:** `kit/make.sh <project> <out>` builds, exports, compresses, makes the page and runs all the checks (about 30 s for a small product). First run in a new machine also installs bpy, shapely and the page tools.
6. **Look at it.** Render with `PYTHONPATH=kit python kit/render.py out/x.blend stills 1100 14 "ALL:Exploded,KEY:Exploded"`, put the stills next to the reference photos and list the differences. Also take page screenshots with `shot.mjs` (run it from `~/.cache/3d-product-teardown`). Fix, then repeat until nothing stands out. Passing checks do not mean it looks right.
7. **Deliver:** final stills at 1600 px and 32+ samples (in the background), README, commit, push to the branch the user named, update the artifact, send two to four stills.

## Premium checklist

Apply to **every** component, including the insides that only show when exploded. Details and recipes: `references/detail-playbook.md`.

- [ ] **Boards are printed**, with `art()` + `board_mat()`: tracks, vias, copper pours, parallel buses, silkscreen, lettering on both faces. Never a flat colour.
- [ ] **Chips are marked and soldered**: `marks()` for laser lettering, `leads()` for pins. Small parts use `smd()`, which gives them metal ends.
- [ ] **Coils and motors are really wound**: `toroid()`, `stator()`. Never a copper-coloured box.
- [ ] **Heatsinks have real fins** (`finned()`), with thermal pads where they touch.
- [ ] **Silver is shiny metal, not grey**: `steel`, `nickel`, `silver`, `brush`. The user has asked for this directly.
- [ ] **Material contrast in every view**: white or black shells need chrome, copper, gold, brass or coloured parts beside them.
- [ ] **Edges are bevelled** (the bevel argument of `c.part`), screws have drive recesses, glass has a polished edge, ports have tongues and contacts.
- [ ] **One design language**: repeated parts such as fans and screws share the same model across all components.
- [ ] **White keeps its shape**: whites near 225, one strong key light, little fill. Do not brighten either.
- [ ] **The exploded view hides nothing good**: stagger the offsets (backwards *and* upwards) so each layer's detailed face is visible. Small separate things such as switches and sockets move on their own too.
- [ ] **Every part has a name and a one-sentence explanation** in plain language, for teaching.

## Working with this creator

- The user is an experienced tech creator who works directly with brands and knows YouTube's policies. The models are original work, built from scratch. Do not add unrequested advice about fair use, permissions, sponsorship or YouTube policy to replies.
- Real brand names and logos are welcome. Use the official logo files the user supplies or points to, and reproduce them accurately: right shape, colour and position. If a logo is needed and none was given, ask for the file rather than drawing an approximation.
- Accuracy is part of the channel's value. Where the photos do not show an inside layer, build it to a realistic standard and list it once, in one line, as illustrative (README and final message), so the user knows what is measured and what is not. Do not invent model numbers or ratings.
- If the repository is public and the video is not live yet, mention it once before pushing.

## Page settings: `product.json`

`title`, `slug` (must equal the Project slug), `description`, `tabs` (`[key, name]`, with `ALL` first for the assembled product; leave `ALL` out when there is one component), `notes` per key, `views` and `explodedViews` (camera direction per key, with x right, y up and z towards the viewer), `shellLabel`, and `metalLight` (optional, about 1.25) for products that are mostly polished metal: brighter reflections, close softboxes and less glow. `room` plus a backdrop folder with `plate.webp` and `stand.webp` turns on a photo background. Its geometry is tuned to the 40K PC photo, so adjust `RD`, `scaleOf` and the card position for another one. If a room is wanted, use the user's real photo with the product removed. A modelled room was rejected as looking terrible.

For a part the assembled photos leave out but the exploded photo shows (a cold plate, a removed door), pass `ghost=True` to `c.group`: it appears only once the explosion starts. `rot=(-pi/2, 0, 0)` lays a group flat, so parts drawn facing the viewer face upwards.

In Blender: set `group['shell'] = 1` for covers the see-through button should fade, `ob['spin'] = 1` (or `-1`) for parts that turn, and put "light" in a material's name to make it glow and follow the RGB switch.

**Parts that open, and preset views** (worked example: `tesla-cybercab-teardown/source` on the `tesla_cybercab` branch):
- Doors, hoods, lids, flaps: build the part as its own component with its origin on the hinge line, place it unrotated, then `hinge(P, P.place(...)[0], axis, degrees, 'hood')`. Add `"open": {"hood": "Open hood"}` to `product.json` for the button.
- A panel that comes off: set `a['open']`, `a['hwin'] = [2., 3.]` and `a['slide'] = [x, y, z]` in mm on the placed part. The page slides it out and hides it. Gas struts use `a['strut']`: copy `strut_drive` from the example's `extras.py`.
- `"shots": {"Engine bay": {"d": [.5, .62, 1], "at": [0, 88, 112], "zoom": .52, "open": ["hood"]}}` adds a view button that opens the right parts and frames them. `d` is the camera direction and `at` the centre, both with x right, y up, z towards the viewer; `at` is in page units (cm). Leave out `at` to show the whole product.
- Mechanisms (engines, gearboxes): link parts to one shaft angle with `kin(ob, 'rot' | 'piston' | 'rod' | 'lift' | 'spring' | 'flow', ...)` in `lib.py`. The page and Blender (`engine_angle` on the control) then run the same motion. `gas` colours what fills a cylinder. `stream()` draws running energy pulses (page: product.json `flows`), `fadeable()` with `driven()` turns single objects to glass; see `skynomad-n90-max-teardown/source/flows.py`.
- Steering: mark turning parts with `steered(ob, axis, left, right)` (tie rods: `slide=(mm, 0, 0)`) and call `steering(P)` once after the assembly. The page then shows a steering slider (`steerLabel` in product.json).
- Panels that must close flush: cut the lid out of the same surface as its surroundings, and hide its trim while it is shut with `tuck(P, node, 'prop')`.
- Vehicles: `"vehicle": true` names left and right from the driver's seat. Wheels turn with `ob['spin'] = 1; ob['axis'] = 'x'`. `"spinOff": true` starts them still. `"spinLabel"` and `"lightLabel"` rename those buttons.
- Large products: `"snap": 256` with `"normalBits": 10` makes the page file much smaller. `"ao"` is the contact-shadow reach and `"glass"` the opacity of clear glass. Keep the page under 32 MB, the limit for updating the artifact.
- Curved bodies: `surf.py` in the example builds panels with exact smooth reflections from feature lines read off the photos.

**Photographic look** (worked example: `ascend-950dt-teardown/source/common.py` on the `Huawei-Ascend-950DT` branch). Flat colours, chrome-white metal and even light are what make a model look like CG:
- Give metals and moulded parts grain: `mat(..., ntex=normal_img(name, grain('brush'), .05), rtex=rough_img(...), uv=boxuv(mm))`. Kinds: `brush`, `powder`, `cast`, `smudge`. Keep it faint.
- Mute the colours: steel near 195 with roughness .23, anodised blue near (32, 78, 122), dark green boards with tracks barely lighter than the base.
- Place small capacitors in ordered rows around chips and sockets, never scattered at random.
- Stills: a floor object with `ob['floor'] = 1` as shadow catcher, a tilted overhead softbox, a long lens instead of orthographic cameras, AgX. Lights with `ob['under'] = 1` are used only for views from below.
- `product.json`: `"floor": true` adds a contact shadow, an overhead reflection and a studio backdrop to the page. `"faceUp": ["KEY"]` is for products lying on their back, so Front looks down on the face.

## More

- `references/detail-playbook.md`: recipes with numbers, and the function reference.
- `references/pitfalls.md`: mistakes already made once. Read it before the first build.
- `references/worked-example/`: the real power supply (`parts_psu.py`) and the detail pass for a graphics card, memory, motherboard, fan and liquid cooler (`premium.py`). Read the closest one before modelling something similar. The full project is `40k-pc-teardown/` on the `40k-PC` branch.
