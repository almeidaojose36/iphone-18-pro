# Deep Teardown — iPhone 20 Pro 3D

Procedural Three.js scenes for the episode, driven by the timestamps in
`../iphone_20_pro_production_brief.md`. The whole phone is built from
primitives in `src/phone.js` (no .glb needed), so every layer can be exploded,
X-rayed or re-materialed per chapter.

| File | What it is |
|---|---|
| `src/phone.js` | Leaked iPhone 20 Pro model: raw titanium frame, 0.75 mm bezel, smaller Dynamic Island, curved front/rear glass, camera plateau, no Action Button, internals (A21 Pro, C3, battery, camera modules). `setExplode`, `setShellLift`, `setActionButton`, `toWireframe`. |
| `src/stage.js` | Renderer, Scenario 1 studio desk, `#0D0F14` dark studio (`setMood`), bloom, easing helpers. |
| `src/shots/coldOpen.js` | Cold Open + Host Intro (0:00–0:53): wireframe dream concept → laser-scan morph to the leak → Action Button seals → shell lift with 4 feature icons → dark 5-layer explode. |
| `src/main.js` | Timeline driver (`window.renderAt(seconds)`). |
| `render.mjs` | Offline renderer (headless Chromium → PNG frames → FFmpeg). |

## Run

```bash
npm install
# live preview: serve this folder and open index.html?t=17 (jump to 0:17)
node render.mjs --stills 6,21,42,52.5 --w 1280 --h 720          # stills
node render.mjs --from 0 --to 53 --fps 24 --w 1280 --h 720 --out renders/cold_open_preview_720p.mp4
node render.mjs --from 0 --to 53 --fps 30 --w 3840 --h 2160 --out renders/cold_open_4k.mp4   # final
```

B-roll windows (0:13–0:17, 0:40–0:44) render as handles; cut them over in the edit.
Callout labels, headline text, footnotes and brand logos go on in the compositing
layer, not in 3D.

## Status

- [x] Phone model + Cold Open / Host Intro
- [ ] Ch. 1 — OLED optical cutaway, size overlay, button consolidation
- [ ] Ch. 2 — powder-bed sintering, stress ribs, PVD macro
- [ ] Ch. 3 — LOFIC pixel-bucket micro world
- [ ] Ch. 4 — logic board flyover, graphite vs. silicon lattice
- [ ] Ch. 5 — comparison workbench, end-screen hero orbit
