# NVIDIA DGX B200 teardown

A Blender-editable 3D model of the NVIDIA DGX B200, an air-cooled 10U AI server, built from the nine images in `references/`.

| File | What it is |
|---|---|
| `nvidia_dgx_b200.blend` | Everything: the assembled server plus one scene per component |
| `components/*.blend` | Each component as its own file |
| `nvidia_dgx_b200_preview.html` | Interactive preview. Open it in a browser; it works offline |
| `nvidia_dgx_b200.glb` | The same model for other 3D programs |
| `renders/` | Still images |
| `comparison/` | DGX H200, DGX B300 and GB200 NVL72 at true scale, next to the B200 |
| `source/` | The scripts that build the model |

## In Blender
- Pick a scene at the top right: `00 NVIDIA DGX B200` is the whole server.
- Select `EXPLODE_CONTROL` and change its custom properties: `explode` takes it apart, `lid`, `sides` and `deck` remove the covers, the side walls and the GPU deck; `tray` slides the motherboard tray out to the rear and `tlid` takes its lid off; `cords` shows the power cords and `cord_1` to `cord_6` unplug them. An unplugged supply shows an amber fault light, and from two unplugged cords on the fault light on the front lights up too. The timeline (frames 1 to 240) plays the explosion.
- Repeated parts (fans, drives, GPUs, power supplies) are linked copies. Edit one mesh and every copy follows.

## Measured or published
- Size: 482.2 x 444 x 897.1 mm (width across the rack ears, 10U height, depth), from the blueprint and NVIDIA's documents. The depth is taken from the rack ears to the tips of the rear handles; the bezel and front handles stand in front of that.
- Front, rear, top and side details are traced from the matching photos, except the network area, exhaust grille and power supplies at the rear.
- The network area (the 2U motherboard tray) is traced from the port figure in NVIDIA's [user guide](https://docs.nvidia.com/dgx/dgxb200-user-guide/introduction-to-dgxb200.html): four OSFP ports in the centre, BlueField-3 cards in slots 1 and 2 (two QSFP112 ports and one RJ45 each), a 100 Gb/s Ethernet card in slot 3, the carrier with the two 1.92 TB M.2 boot drives in slot 4, and below them two USB ports, VGA, BMC (1 Gb/s), LAN (10 Gb/s), UID, power and BMC reset buttons, the code display and the serial port.
- Inside, two network modules with four ConnectX-7 chips each sit on their own board in front of the processors, and four DensiLink cables run past the processors to the OSFP ports. This arrangement follows the network and motherboard tray figures in the same guide.
- Eight B200 GPUs with 1,440 GB of memory in total, two NVSwitch chips, two Xeon Platinum 8570 processors, two M.2 drives for the operating system, eight U.2 data drives and six 3.3 kW supplies: [NVIDIA user guide](https://docs.nvidia.com/dgx/dgxb200-user-guide/introduction-to-dgxb200.html) and [product page](https://www.nvidia.com/en-us/data-center/dgx-b200/).

## Where the sources disagree
- **Network ports:** the model follows NVIDIA's guide. The rear photo in `references/` shows something else: three modules with sixteen port cages each, and a different service panel.
- **Colour of the network area:** silver with dark lettering, as in NVIDIA's figure. The rear photo shows it in black. The frame around it is still black, as in the photo.
- **Processor board:** moved 130 mm towards the rear to make room for the network modules, as in NVIDIA's tray figure.
- **Exhaust grille:** the plain silver mesh of NVIDIA's rear figure, with its green thumbscrews and levers. The rear photo shows a black hexagon grille instead.
- **Power supplies:** traced from the close-up in NVIDIA's [service manual](https://docs.nvidia.com/dgx/dgxb200-service-manual/psu-replacement.html): 1U high, with a bar handle and a green release latch. The rear photo shows taller supplies with an upright handle. Because NVIDIA's are lower, the motherboard tray and everything on it sit 19 mm lower than in the photo, and the exhaust mesh is 19 mm taller. Power supply 1 to 6 in the model are PSU 0 to 5 in NVIDIA's manual.
- **Rear fans:** left out, because NVIDIA's rear figure shows none. The rear photo shows fifteen behind the grille.
- **GPU deck position:** the GPU board ends 13.5 cm before the rear face, measured in NVIDIA's [GPU tray figure](https://docs.nvidia.com/dgx/dgxb200-user-guide/_images/dgx-b200-gpu-tray.png) with the tray taken as 430 mm wide. The space behind it is empty there too.
- **GPU deck layout:** the order and spacing follow the same figure: midplane connectors along the front edge, a row of GPUs, the two NVSwitch chips under one black cover, and the second row of GPUs. The exploded image shows the switch chips behind the GPUs instead. NVIDIA's cover carries its logo; the model's is plain.
- **Midplane:** NVIDIA's [service manual](https://docs.nvidia.com/dgx/dgxb200-service-manual/motherboard-tray-removal-install.html) says the motherboard tray plugs into a midplane, and the GPU tray figure shows midplane connectors, but no figure shows the board. Its position and its sockets follow from the parts it joins. Its height, air openings, brackets and small parts are illustrative. The bridge board that covers the 9 cm between the midplane and the GPU deck is an assumption.
- **Power path:** NVIDIA's GPU tray figure says that power reaches the GPU tray through the midplane. The copper bars therefore run from the supplies under the motherboard tray to the midplane. Their exact route is illustrative.
- **Drives:** eight, as in the front photo and NVIDIA's guide. The exploded image shows twelve on the processor tray.
- **Processor coolers:** finned towers in the style of the interior photo, but only as tall as the 2U motherboard tray allows; the ones in the photo would stop the tray from sliding out. The exploded image shows flat copper blocks.
- **Front fans:** twenty, as in the front photo. The exploded image shows four columns.

## Illustrative
Everything the images do not show: the make, length and exact position of the M.2 boot drives under their carrier (NVIDIA's figure shows only the back of the board), all circuit board layouts and small parts, chip markings, the inside of the fans, drives, power supplies, network cards and OSFP module, the small parts, connectors and exact size of the network modules and their board, the exact path of the DensiLink cables, the board behind the rear ports, the power backplane and bus bar routing, the exact die and memory layout of the GPU package, and the front button functions.

Added for the video script, also illustrative: the gold lid on each B200 module (it comes from the production brief, no NVIDIA figure shows it), the CoWoS-L interposer with the number and size of its silicon bridges, the position and number of the Astera Labs retimers, the plug sizes of the power cords (type, length, twist ring and clips follow NVIDIA's user guide), which of the two lights on a supply turns amber, and the small parts of the older Hopper board. The order and spacing on the Hopper board (`HOP`) follow the GPU tray figure in NVIDIA's [DGX H100/H200 user guide](https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html).

## Left out
Logos (none appear in the references), rating labels, transceivers, external network cables, the black air baffles of the motherboard tray, the drive cables and most other internal wiring.

## Rebuild
```bash
.claude/skills/3d-product-teardown/kit/make.sh nvidia-dgx-b200-teardown/source out
python3 nvidia-dgx-b200-teardown/source/page.py out/nvidia_dgx_b200_preview.html
```
The second command adds the sliding tray, the tray lid and the cords to the page.

The kit's page test reports `lid`, `deck`, `tray` and the `cord` buttons as failed because it only looks for sideways movement. These parts move up or to the rear; a stricter test that follows every direction passes.
