// Cold Open (0:00–0:47) + Host Intro (0:47–0:53) — Scenario 1 & dark vignette.
// Times are absolute episode seconds, matching iphone_20_pro_production_brief.md.
import * as THREE from 'three';
import { buildPhone, toWireframe, makeMaterials } from '../phone.js';
import { span, lerp, ease, clamp01 } from '../stage.js';

export function setupColdOpen(stage) {
  const { scene } = stage;
  const mats = makeMaterials();
  const hero = buildPhone({ mats });
  const concept = buildPhone({ concept: true });
  concept.layers.internals.visible = false;
  concept.parts.cameraPlateau.visible = false;
  const wire = toWireframe(concept);
  // glowing all-screen face for the dream concept
  const dreamFace = concept.parts.screen.clone();
  dreamFace.material = new THREE.MeshBasicMaterial({ color: 0x06b6d4, transparent: true, opacity: 0.12, toneMapped: false, depthWrite: false });
  dreamFace.position.z += 0.01;
  concept.layers.display.add(dreamFace);

  // Laser-scan morph: solid hero below the scan plane, wire concept above it.
  stage.renderer.localClippingEnabled = true;
  const keepBelow = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0);
  const keepAbove = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0);
  const heroMats = new Set(), conceptMats = new Set();
  hero.group.traverse((o) => { if (o.material) heroMats.add(o.material); });
  concept.group.traverse((o) => { if (o.material) conceptMats.add(o.material); });
  const setScan = (y) => {             // y in world units; null = off
    keepBelow.constant = y == null ? 1e6 : y;
    keepAbove.constant = y == null ? 1e6 : -y;
  };
  heroMats.forEach((m) => (m.clippingPlanes = [keepBelow]));
  conceptMats.forEach((m) => (m.clippingPlanes = [keepAbove]));
  const scanLine = new THREE.Mesh(new THREE.PlaneGeometry(9.5, 0.05),
    new THREE.MeshBasicMaterial({ color: new THREE.Color(0x06b6d4).multiplyScalar(3), toneMapped: false, transparent: true, side: THREE.DoubleSide }));
  scanLine.material.clippingPlanes = [];
  hero.group.traverse((o) => { if (o.isMesh) o.castShadow = true; });

  const rig = new THREE.Group();          // hero hovers above the desk
  rig.add(hero.group, concept.group);
  const scanHolder = new THREE.Group(); scanHolder.add(scanLine); rig.add(scanHolder);
  scene.add(rig);

  // 4 glowing feature icons for the shell-lift tease (Display, Frame, Camera, Battery)
  const icons = ['display', 'frame', 'camera', 'battery'].map((name, i) => {
    const m = new THREE.Mesh(new THREE.RingGeometry(0.32, 0.42, 48),
      new THREE.MeshBasicMaterial({ color: 0x06b6d4, transparent: true, opacity: 0, toneMapped: false, side: THREE.DoubleSide }));
    const dot = new THREE.Mesh(new THREE.CircleGeometry(0.18, 32), m.material);
    m.add(dot);
    m.name = name;
    hero.group.add(m);
    return m;
  });
  icons[0].position.set(0, 4.2, 0.9);     // display — under front glass
  icons[1].position.set(-3.2, -1.0, 0); icons[1].rotation.y = -Math.PI / 2; // frame rail
  icons[2].position.set(-1.7, 5.6, -0.9); // camera — behind rear plateau
  icons[3].position.set(0.15, -2.6, 0.5); // battery

  const cam = stage.camera;
  const setCam = (pos, look, fov = 30) => { cam.position.copy(pos); cam.lookAt(look); cam.fov = fov; cam.updateProjectionMatrix(); };
  const V = (x, y, z) => new THREE.Vector3(x, y, z);

  /** Returns false if t is outside this sequence. */
  function update(t) {
    if (t < 0 || t >= 53) { rig.visible = false; return false; }
    rig.visible = true;
    rig.position.set(0, 9.5, 0);
    hero.setExplode(0); hero.setShellLift(0);
    icons.forEach((m) => (m.material.opacity = 0));
    stage.setMood(0);
    stage.bloom.strength = 0.25;
    setScan(null); scanLine.visible = false;
    hero.parts.actionButton.visible = true;

    // ---------- 0:00–0:13  concept reveal ----------
    if (t < 13) {
      concept.group.visible = true; hero.group.visible = false;
      wire.lineMat.opacity = 0.9;
      const k = span(t, 0, 13);
      rig.rotation.set(-0.06, lerp(0.55, 0.2, k), 0.03);
      setCam(V(lerp(-24, -4, k), lerp(14, 10.5, k), lerp(40, 33, k)), V(0, 9.5, 0), 30);
      stage.bloom.strength = 0.7;
      return true;
    }
    // 0:13–0:17 is Human B-Roll #1 (hold last frame for handles)
    // ---------- 0:17–0:30  morph to leak ----------
    if (t < 30) {
      { const o = span(t, 17, 30, ease); rig.rotation.set(-0.06, lerp(0.2, 0.95, o), 0.02); rig.updateMatrixWorld(); }
      const k = span(t, 17.5, 23.5);             // scan sweeps bottom -> top
      concept.group.visible = k < 1;
      hero.group.visible = true;
      const half = 7.5 + 0.4;
      const yLocal = lerp(-half, half, k);
      scanHolder.position.set(0, yLocal, 0);
      scanLine.visible = k > 0 && k < 1;
      scanHolder.updateMatrixWorld();
      // world-space scan plane through the scan line, along the phone's up axis
      const up = new THREE.Vector3(0, 1, 0).applyQuaternion(rig.getWorldQuaternion(new THREE.Quaternion()));
      const pt = scanLine.getWorldPosition(new THREE.Vector3());
      keepBelow.setFromNormalAndCoplanarPoint(up.clone().negate(), pt);
      keepAbove.setFromNormalAndCoplanarPoint(up, pt);
      hero.setActionButton(1 - span(t, 27.2, 28.6));
      const orbit = span(t, 17, 30, ease);
      // ends on the left rail so the Action Button removal reads
      // turn to show the left rail as the Action Button seals (~0:28)
      rig.rotation.set(-0.06, lerp(0.2, 0.95, orbit), 0.02);
      rig.updateMatrixWorld();
      setCam(V(lerp(-5, 2, orbit), lerp(11, 10.5, orbit), lerp(40, 42, orbit)), V(0, 9.5, 0), 28);
      stage.bloom.strength = lerp(0.7, 0.3, k);
      return true;
    }
    concept.group.visible = false; hero.group.visible = true;
    hero.setActionButton(0);
    // ---------- 0:30–0:47  shell lift tease ----------
    if (t < 47) {
      const lift = span(t, 30, 34);
      hero.setShellLift(lift);
      // icons: Display ~0:36, Frame ~0:38, Camera ~0:40.4, Battery ~0:44.8
      [36.0, 37.6, 40.4, 44.8].forEach((at, i) => {
        const on = ease((t - at) / 0.6);
        const pulse = 0.75 + 0.25 * Math.sin((t - at) * 5);
        icons[i].material.opacity = on * pulse;
        icons[i].scale.setScalar(lerp(0.4, 1, on));
      });
      const k = span(t, 30, 47, ease);
      rig.rotation.set(-0.05, lerp(-0.5, -0.75, k), 0);
      setCam(V(lerp(-4, 3, k), lerp(13, 11.5, k), lerp(46, 40, k)), V(0, 9.5, 0), 30);
      stage.bloom.strength = 0.45;
      return true;
    }
    // ---------- 0:47–0:53  host intro: dark vignette + 5-layer explode ----------
    const mood = span(t, 47, 48.5);
    stage.setMood(mood);
    hero.setShellLift(1 - span(t, 47, 48.5));
    hero.setExplode(span(t, 50.4, 52.2) * 1.6);           // "Let's take it apart" ~0:50.6
    icons.forEach((m) => (m.material.opacity = 0));
    const k = span(t, 47, 53, ease);
    rig.rotation.set(-0.15, lerp(-0.75, -0.95, k), 0.05);
    // pull-in, then widen to fit the exploded stack
    const out = span(t, 50.4, 52.4);
    setCam(V(lerp(3, 8, out), lerp(11.5, 15, out), lerp(36, 46, out)), V(lerp(0, -2, out), 9.5, 0), lerp(30, 34, out));
    stage.bloom.strength = 0.35;
    return true;
  }

  return { update };
}
