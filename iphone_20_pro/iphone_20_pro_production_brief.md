# iPhone 20 Pro — Fast-Track 5-Scenario Hybrid Production Brief

- **Episode:** `Inside Apple's Leaked iPhone 20 Pro: 4 Engineering Shifts Explained [3D Teardown]`
- **Target Runtime:** 8:00 (voiceover ends ~7:39, then a 20s end-screen hold) — Fast-track 24–48h sprint build
- **Pipeline:** Blender (1 modified iPhone `.glb`) + Three.js / Hyperframes (4 procedural cutaway scenes) + ElevenLabs (`Almeida José`, voice ID `4CMNjoMhIa4nMPFl8ZX2`) + FFmpeg 4K
- **Color Coding:**
  - Warm Amber (`#F59E0B`) = Legacy / Bottleneck / Risk (Waterfall concept, PVD defect, multi-frame ghosting, graphite ceiling)
  - Cool Cyan (`#06B6D4`) = New 2027 Hardware (0.5–1mm bezel, 3D-printed titanium, LOFIC overflow, silicon-anode lattice)

Voiceover copy: `iphone_20_pro_voiceover_script.md`

> **Timing basis:** All timestamps are projected from the voiceover at ~150 WPM with ~1s between sections. Every cue is anchored to the spoken line quoted beside it (*"…"*): once the ElevenLabs audio is generated, snap each cue to that line on the waveform rather than to the clock.

---

## 5-Scenario Environment Map (Zero Single-Void Chapters)

| Scenario | Chapters | Environment | Core 3D Asset Approach (Fast Sprint) |
|---|---|---|---|
| 1. Bright Design Studio Desk | Cold Open & Ch. 1 (0:00–2:07) | Sunlit architectural light-grey studio desk (RoomEnvironment soft reflections) | Modify existing iPhone .glb in Blender: soften bezel curve, remove Action Button cutout, apply raw titanium PBR shader. |
| 2. Laser Powder-Bed Cleanroom Bay | Ch. 2 (2:07–3:37) | Bright industrial metal-AM cleanroom chamber with warm laser glow | Procedural Three.js powder bed + scanning laser beam + macro displacement shader for PVD coating adhesion test. |
| 3. Inside-the-Sensor Micro World | Ch. 3 (3:37–5:16) | Microscopic silicon-die landscape with glowing cyan/amber photon particles | Procedural Three.js pixel-bucket array + adjacent LOFIC overflow capacitor chambers (UnrealBloomPass 0.85+ threshold, 0.25 strength). |
| 4. Inside-the-Battery Micro World | Ch. 4 (5:16–6:31) | Dark-lit electrochemical cell interior transitioning to clean logic-board flyover | Procedural Three.js layered graphite sheets vs. 3D silicon-anode lattice + glowing lithium-ion spheres + A21 Pro / C3 chip callouts. |
| 5. Engineering Comparison Workbench | Ch. 5 & Outro (6:31–8:00) | Crisp neutral repair/comparison bench transitioning to dark charcoal #0D0F14 end-screen | Split-screen spec & timeline cards comparing iPhone 18 Pro vs. Leaked iPhone 20 Pro (Sept 2027). |

---

## Global Visual & Branding Rules

- **3D Brand Logos on Mention:** Whenever a brand (`Apple`, `Honor`, `Xiaomi`) is spoken in the voiceover, float its transparent-background extruded 3D metallic/glass logo with subtle rim lighting beside the hardware for 1.5–2 seconds, then fade out cleanly. Never place logos inside white-box plaques or keep them pinned across the outro.
- **B-Roll Pacing Rule:** Never stay in pure 3D renders for more than 25–35 seconds without cutting to a 3–5 second moody, cinematic human B-roll clip or physical analogy shot. (No 3D stretch below runs longer than 33s.)
- **Bottom-Right Footnotes:** Include understated source/prototype labels in the bottom-right corner (`Based on Dec 2026 leaks`, `Prototype specs subject to change`, `Simplified illustration, not to scale`).
- **Dark Studio (`#0D0F14`) Reserve:** Use strictly for the Host Intro exploded-layer lockup (0:47–0:53) and the final `WATCH NEXT` End Screen (7:34–8:00).

---

## Beat-by-Beat Hybrid Production Breakdown

### Cold Open (0:00 – 0:47) — Scenario 1: Bright Design Studio Desk

- **0:00 – 0:13 (3D Concept Reveal):** Camera glides across a sunlit light-grey studio desk toward a glowing wireframe "dream" iPhone with steep waterfall glass and zero cutouts.
  - **3D Logo Cue (0:03 — *"Apple wanted its next big redesign"*):** Floating extruded brushed-aluminum Apple 3D logo beside the concept for 2 seconds, then fades.
  - **Headline Callout:** `THE ALL-SCREEN DREAM`
  - **Footnote:** `Early 20th-anniversary concept`
- **0:13 – 0:17 (Human B-Roll #1 — 4s — *"Then reality stepped in."*):** Close-up of hands holding a sleek smartphone on a wooden table in natural daylight, thumb swiping near the edge.
- **0:17 – 0:30 (3D Morph to Leak — *"A fresh leak of Apple's 2027 anniversary prototype…"*):** Cross-dissolve back to the studio desk. The wireframe concept morphs smoothly into the solid raw-titanium leaked iPhone 20 Pro prototype: subtle quad-curved glass, slim 0.5–1mm bezel, smaller Dynamic Island, Action Button vanishing from the left rail (land the vanish on *"the Action Button is gone"* ~0:28).
  - **Callout Labels:** Thin white leader lines with cyan dots pointing to `0.5–1mm Bezel`, `Raw 3D-Printed Titanium`, `Action Button Removed`.
  - **Footnote:** `Based on Dec 2026 leaks (fpt.)`
- **0:30 – 0:40 (Shell Lift Tease — *"Apple is testing four big engineering shifts…"*):** Glass front and back begin floating 15mm away from the titanium mid-frame as 4 glowing cyan icons pulse in one by one as each shift is named: Display (~0:36), Frame (~0:38).
- **0:40 – 0:44 (Human B-Roll #2 — 4s — *"a camera sensor that captures true HDR in a single shot"*):** Person framing a bright outdoor skyline photo on a phone.
- **0:44 – 0:47 (Shell Lift Payoff — *"and Apple's first silicon battery"*):** Back on the floating shell; Camera and Battery icons light up so all 4 icons (Display, Frame, Camera, Battery) glow together.

### Host Intro (0:47 – 0:53) — Brief Dark Charcoal Vignette (`#0D0F14`)

- **0:47 – 0:53:** Smooth camera pull-in as the background transitions to `#0D0F14`. On *"Let's take it apart"* (~0:51), the prototype explodes cleanly along the Z-axis into 5 crisp layers (quad-curved front glass, OLED + Dynamic Island, 3D-printed titanium frame, LOFIC stacked camera + A21 Pro board + silicon battery, curved rear glass).
  - **Title Lockup:** Small uppercase eyebrow `ENGINEERING DISSECTION` above bold white `DEEP TEARDOWN` framed by thin cyan corner brackets.

### Chapter 1: Why the all-screen dream shrank (0:53 – 2:07) — Scenario 1: Bright Design Studio Desk

- **Chapter Card (0:53):** Top-left amber vertical bar + `CHAPTER 1` / `Why the all-screen dream shrank`.
- **0:53 – 1:20 (3D Optical Cutaway — *"Early plans for the twentieth-anniversary iPhone…"*):** Cross-section of the OLED display stack showing infrared Face ID rays and selfie camera light trying to pass through dense OLED pixel layers—amber distortion waves highlight why full under-display selfie optics weren't ready.
  - **3D Logo Cue (0:58 — *"what Apple left on the drafting table"*):** Floating glass Apple 3D logo for 1.5s.
  - **Comparison Card (~1:12 — *"According to the latest leaks…"*):** Amber `✕ Under-Display Selfie` vs. Cyan `✓ 0.5–1mm Quad-Curved Bezel`.
- **1:20 – 1:25 (Human B-Roll #3 — 5s — *"putting the entire selfie camera under the screen… simply wasn't ready"*):** Real-world shot of someone taking a quick selfie or unlocking their phone with Face ID in bright outdoor light.
- **1:25 – 1:46 (3D Bezel & Size Overlay — *"So this prototype keeps a very slim bezel…"*):** Macro on the 0.5–1mm bezel and curved edges, then a side-by-side silhouette overlay showing prototype test panels (`6.41"` and `6.96"`) over the iPhone 18 Pro (`6.3"` / `6.9"`) on *"around 6.41 inches and 6.96 inches"* (~1:43).
  - **Footnote:** `Prototype sizes based on supply-chain leaks`
- **1:46 – 1:50 (Human B-Roll #3b — 4s — *"Look along the side rail, though, and something's missing."*):** Macro of a thumb sliding along a phone's metal side rail and pressing a side button.
- **1:50 – 2:07 (3D Button Consolidation — *"The Action Button is gone…"*):** Camera orbits to the side rail. The old Action Button slot seals shut in solid titanium while a cyan highlight pulses over the multifunctional Camera Control key; on *"one fewer hole cut through the metal band"* (~1:58) the rail turns into a bare titanium band as a handoff to Chapter 2.

### Chapter 2: A frame built from titanium dust (2:07 – 3:37) — Scenario 2: Laser Powder-Bed Cleanroom Bay

- **Chapter Card (2:07):** `CHAPTER 2` / `A frame built from titanium dust`.
- **2:07 – 2:12 (Human B-Roll #3c — 5s — *"After moving to an aluminum unibody on the iPhone 18 Pro…"*):** Hand turning a current aluminum iPhone in window light, catching the matte metal edge.
- **2:12 – 2:31 (3D Powder-Bed Sintering — *"Apple is bringing titanium back…"*):** Camera enters a bright industrial metal-printing cleanroom bay. A sweeping recoater blade spreads fine silver-grey recycled titanium powder; a sharp cyan/white laser traces and fuses the iPhone 20 Pro mid-frame layer-by-layer out of the dust.
  - **3D Logo Cue (2:12 — *"Apple is bringing titanium back"*, first frame back in 3D):** Floating metallic Apple 3D logo for 1.5s.
  - **Headline Callout (2:18 — *"the frame is 3D-printed"*):** `LAYER-BY-LAYER TITANIUM`
- **2:31 – 2:36 (Human B-Roll #4 — 5s — *"When you mill a frame from a solid chunk of metal…"*):** Macro real-world clip of a CNC mill throwing metal chips, or precision metal laser sparks.
- **2:36 – 2:59 (3D Stress-Point Reinforcement — *"Printing layer by layer lets engineers add extra titanium…"*):** X-ray wireframe of the printed chassis lights up internal structural ribs thickening specifically at the four corners and around the Camera Control slot—contrasted with an amber ghost of wasted CNC-milled titanium scrap falling away.
- **2:59 – 3:04 (Human B-Roll #4b — 5s — *"There is one catch Apple is still wrestling with…"*):** Technician turning a raw, uncoated brushed-titanium part under a bright inspection light.
- **3:04 – 3:37 (3D Macro PVD Coating Failure — *"Printed metal comes out with a microscopic, grainy surface texture."*):** Camera dives to microscopic scale on the outer titanium rail, revealing tiny sintered peaks and valleys. A colored PVD coating layer sprays downward and cracks/lifts along the rough micro-texture in amber (~3:22, *"On the outside of a flagship iPhone…"*), then pulls back to the clean raw titanium prototype (~3:31, *"raw titanium is the cleanest version they can show"*).
  - **Callout Label:** `Micro-roughness disrupts PVD color bond`
  - **Quick Inset Card (3:11 — *"On cellular Apple Watch models…"*):** Small silhouette of cellular Apple Watch inner frame showing `Inside: Rough texture helps antenna plastic grip` vs. `Outside: Visible PVD finish challenge`.
  - **Footnote:** `Simplified illustration, not to scale`

### Chapter 3: The camera that stops spilling light (3:37 – 5:16) — Scenario 3: Inside-the-Sensor Micro World

- **Chapter Card (3:37):** `CHAPTER 3` / `The camera that stops spilling light`.
- **3:37 – 3:42 (Human B-Roll #5a — 5s — *"The biggest quiet upgrade lives inside the main camera"*):** Macro of a phone's rear camera lens catching a flare as someone raises it to shoot into the sun.
- **3:42 – 4:03 (Split-Screen HDR Problem — *"When you shoot an HDR photo on an iPhone today…"*):** Camera dives through the rear main lens onto the stacked CMOS sensor. Above it, a split-screen UI compares multi-frame software HDR stitching (3 offset ghosted frames in amber, on *"It snaps a rapid burst of exposures"* ~3:56) vs. a single crisp cyan frame.
- **4:03 – 4:08 (Human B-Roll #5 — 5s — *"until someone walks across the frame or you hit record"*):** Someone filming on a phone as a person walks quickly through a backlit scene.
- **4:08 – 4:33 (3D LOFIC Pixel-Bucket Simulation, Part 1 — *"This prototype moves to a custom stacked sensor built around LOFIC…"*):** Inside the micro-world sensor grid, each photodiode appears as a sleek glowing glass "bucket." On *"Imagine every pixel on the sensor as a bucket"* (~4:23) rain begins; soft blue drops (shadows) sit low in dark buckets (~4:30).
  - **Title Card (4:13):** `LOFIC = Lateral Overflow Integration Capacitor`
- **4:33 – 4:38 (Human B-Roll #5b — 5s / Physical Analogy — *"A bright sky fills the bucket almost instantly, and once it overflows…"*):** Real-world clip of water pouring rapidly into a small clear glass until it overflows onto a counter, paired with a clean lower-third caption: `Overflowing light = blown-out sky`.
- **4:38 – 5:08 (3D LOFIC Pixel-Bucket Simulation, Part 2 — *"LOFIC bolts a tiny overflow tank right beside every pixel."*):** Intense amber/white rain (bright sky) fills highlight buckets to the rim—then instead of spilling off the edge, a lateral gate opens (~4:52, *"spills sideways into that capacitor"*) and channels the extra charge cleanly into a cyan LOFIC Overflow Capacitor bolted right beside each pixel.
  - **Callout Labels:** `Photodiode (Main Bucket)` → `Lateral Gate` → `LOFIC Overflow Capacitor`.
  - **Footnote:** `Simplified illustration, not to scale`
- **5:08 – 5:13 (Human B-Roll #6 — 5s — *"That means cleaner backlit photos and smoother HDR video"*):** Real-world backlit portrait shot with crisp blue sky detail behind a moving subject.
- **5:13 – 5:16 (Payoff Card):** Dissolve into a clean single-exposure checkmark badge (`✓ Single-Frame True HDR` / `✓ Reduced Video Ghosting`).

### Chapter 4: Inside Apple's first silicon battery (5:16 – 6:31) — Scenario 4: Inside-the-Battery Micro World

- **Chapter Card (5:16):** `CHAPTER 4` / `Inside Apple's first silicon battery`.
- **5:16 – 5:29 (3D Logic Board Flyover — *"Flip past the camera module…"*):** Camera glides over the internal motherboard, illuminating two metallic chip packages with leader lines: `2nm A21 Pro` (~5:21) and `C3 Modem` (~5:25), before diving straight into the dark-wrapped battery cell beside them.
- **5:29 – 5:34 (Human B-Roll #7 — 5s — *"Apple is moving to a silicon-anode battery."*):** Everyday hand plugging a USB-C cable into a low-battery smartphone on a bedside table.
- **5:34 – 5:58 (3D Graphite vs. Silicon-Anode Lattice, Part 1 — *"Inside the iPhone in your pocket right now…"*):** Inside the cell interior, split the viewport:
  - **Left (Amber — Graphite Anode, ~5:34):** Flat, cramped pencil-lead carbon sheets holding a limited row of glowing lithium spheres (`Cramped Storage Ceiling` on *"it hits a tight ceiling"* ~5:47).
  - **Right (Cyan — Silicon Anode, ~5:53 — *"Silicon can hold far more lithium ions…"*):** Open 3D silicon lattice packing far more glowing lithium spheres into the exact same bounding box.
- **5:58 – 6:03 (Human B-Roll #8 — 5s + Physical Analogy Caption — *"Think of switching from a single-level parking lot to a multi-story garage…"*):** Quick aerial/timelapse clip of a multi-story parking garage (`Same footprint, more capacity`).
- **6:03 – 6:31 (3D Silicon Lattice, Part 2 — *"You won't suddenly get double the battery life…"*):** Back in the lattice, subtle gentle pulsing rings illustrate the swelling trade-off engineers must control (~6:09). On *"one of the biggest battery jumps"* (~6:24), the assembled battery cell snaps back into the titanium frame.
  - **3D Logo Cues (6:16 — *"Honor and Xiaomi"*):** Brief 1.5s floating extruded Honor and Xiaomi 3D logos side-by-side, followed by Apple 3D logo fading cleanly (~6:20, *"while Apple took its time"*).

### Chapter 5: What to keep in mind & Outro (6:31 – 8:00) — Scenario 5: Comparison Workbench → Dark End-Screen

- **Chapter Card (6:31):** `CHAPTER 5` / `Wait or buy now?`
- **6:31 – 6:36 (Human B-Roll #8b — 5s — *"One quick reality check… inside Apple's factories"*):** Moody shot of an electronics assembly line, workers in cleanroom suits handling unbranded devices.
- **6:36 – 6:46 (3D Comparison Workbench Intro — *"unreleased prototypes only carry internal codenames"*):** The iPhone 18 Pro (left) and leaked iPhone 20 Pro prototype (right) rest on a clean studio workbench; a small amber tag `! Unconfirmed final name & specs` appears over the prototype.
- **6:46 – 6:51 (Human B-Roll #9 — 5s — *"details can still shift before a September 2027 launch"*):** Person setting their phone down on a desk next to a coffee cup, thinking over an upgrade.
- **6:51 – 7:23 (3D Comparison Workbench Checklists — *"So here's the simple version."*):** Animated minimalist checklist cards slide in:
  - **Buy Today (iPhone 18 Pro, ~6:53):** `✓ Variable-aperture camera` · `✓ Up to 34h / 43h video playback` · `✓ Available now`
  - **Wait ~9 Months (Leaked Sept 2027, ~7:07):** `✓ Nearly borderless curved display` · `✓ 3D-printed titanium frame` · `✓ Single-shot LOFIC HDR` · `✓ Silicon-anode battery` · `! Unconfirmed final name & specs`
  - **Footnote:** `Apple official specs (18 Pro) vs. Dec 2026 leaks`
- **7:23 – 7:34 (Engagement Prompt — *"Which one actually makes you want to wait…"*):** Clean dark translucent card centers over a slow hero orbit of the exploded titanium/LOFIC/silicon layers:
  - **Question text:** `Which upgrade makes you wait: the slimmer display, 3D-printed titanium, LOFIC HDR, or the silicon battery?`
  - **Pill badge below (~7:32):** `Tell me in the comments`
- **7:34 – 8:00 (Signature End-Screen Lockup — `#0D0F14`):**
  - **Left side:** Slow-rotating 3D hero cutaway of the iPhone 20 Pro + brand lockup `Deep Teardown` with tagline `See what makes everyday tech work`.
  - **Right side:** Clean `WATCH NEXT` card with thin cyan border (leave interior clear for YouTube Studio's clickable End Screen element — set it to run 7:40–8:00, YouTube's 20s maximum — and link directly to `iPhone 18 Pro Max Manufacturing Cost vs. Retail Price` or `Mac mini M6 Teardown`).
  - **Final line (7:34 – 7:39):** "I'm Almeida José, and I'll see you in the next teardown." Hold the end screen with music only from 7:39 to 8:00.
