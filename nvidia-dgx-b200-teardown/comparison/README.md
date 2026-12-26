# DGX B200 next to DGX H200, DGX B300 and GB200 NVL72

True-scale, Blender-editable models of the machines the DGX B200 is compared with. The full teardown of the DGX B200 is one folder up.

| File | What it is |
|---|---|
| `nvidia_dgx_comparison.blend` | The lineup, the H200 and B200 side by side with height rails, and one scene per machine |
| `components/*.blend` | Each machine and rack tray as its own file |
| `nvidia_dgx_comparison_preview.html` | Interactive preview. Open it in a browser; it works offline |
| `nvidia_dgx_comparison.glb` | The same models for other 3D programs |
| `renders/` | Still images |

In Blender, pick a scene at the top right. `EXPLODE_CONTROL` in each machine's own scene takes it apart; in the lineup it spreads the machines. In the rack, trays are linked copies: edit one and every copy follows.

## Measured or published
| Machine | Size (H x W x D) | Source |
|---|---|---|
| DGX H200 | 356 x 482.3 x 897.1 mm, 8U | [NVIDIA DGX H100/H200 guide](https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html) |
| DGX B200 | 444 x 482.2 x 897.1 mm, 10U | The teardown |
| DGX B300 | 442 x 482.6 x 904.2 mm, 10U | [NVIDIA DGX B300 guide](https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html) |
| GB200 NVL72 | 2,236 x 600 x 1,068 mm, plus 50 mm of wheels | [Supermicro](https://www.supermicro.com/en/products/rack/srs-gb200-nvl72), [Vertiv MGX rack](https://www.vertiv.com/49912c/globalassets/shared/vertiv-mgxrack_data-sheet_emea_english_sl-80496_rev0426.pdf) |

- Fronts and rears are traced from the figures in NVIDIA's guides, the rack from the [DGX GB200 guide](https://docs.nvidia.com/dgx/dgxgb200-user-guide/hardware.html): two management switches, four power shelves, ten compute trays, nine NVLink switch trays, eight compute trays and four power shelves, from top to bottom.

## Where the sources disagree
- **Rack size:** NVIDIA's guide gives none. HPE lists its version at 2,495 mm.
- **Rack feet:** NVIDIA's figure shows a rack bolted to seismic bracing. The model stands on wheels, as in Vertiv's data sheet.
- **DGX B300 version:** the one with twelve AC supplies. NVIDIA also sells one fed by a bus bar, without them.

## Illustrative
- H200: motherboard tray, power supplies and network cards are the B200's, because NVIDIA's rear figures look alike. The coolers have the B200's shape at two thirds of the height; that height is estimated from the rear figure.
- B300: fan modules are the B200's. Side wall panels, depth of the bezel and handles.
- Rack: depth of the trays, manifolds, hoses, cable cartridges, bus bar, side panels and rear bezel.
- Metal foam pattern, colours and all small parts.

## Left out
- Logos. Everything inside the B300, the rack trays and the comparison B200. Inside the H200, only the GPU board and its coolers are modelled.
- The chilled water plant and the power cables of the rack.

## Rebuild
From the repository root, with the skill's kit: `bash .claude/skills/3d-product-teardown/kit/make.sh nvidia-dgx-b200-teardown/source/comparison out`. The machines are in `source/machines.py`.
