// Procedural "leaked iPhone 20 Pro" model.
// Units: 1 unit = 1 cm. Phone ~7.2 x 15.0 x 0.80 cm (6.41" class panel).
// Built entirely from primitives so every layer can be exploded, swapped or
// re-materialed per chapter (raw titanium, wireframe concept, X-ray, etc.).
import * as THREE from 'three';

export const DIM = {
  w: 7.2, h: 15.0, r: 1.08,     // outer silhouette + corner radius
  depth: 0.52,                   // frame core depth (bevels add the rest)
  bevel: 0.13,                   // rounded rail
  bezel: 0.075,                  // 0.75 mm — middle of the leaked 0.5–1 mm range
};

export function roundedRect(w, h, r, shape = new THREE.Shape()) {
  const x = -w / 2, y = -h / 2;
  shape.moveTo(x + r, y);
  shape.lineTo(x + w - r, y);
  shape.absarc(x + w - r, y + r, r, -Math.PI / 2, 0, false);
  shape.lineTo(x + w, y + h - r);
  shape.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2, false);
  shape.lineTo(x + r, y + h);
  shape.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI, false);
  shape.lineTo(x, y + r);
  shape.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5, false);
  return shape;
}

function roundedPath(w, h, r) {
  const p = new THREE.Path();
  roundedRect(w, h, r, p);
  return p;
}

function extrude(shape, depth, bevelT, bevelS, segs = 6, curveSegs = 48) {
  const g = new THREE.ExtrudeGeometry(shape, {
    depth, bevelEnabled: bevelT > 0, bevelThickness: bevelT, bevelSize: bevelS,
    bevelSegments: segs, curveSegments: curveSegs,
  });
  g.translate(0, 0, -depth / 2);
  g.computeVertexNormals();
  return g;
}

// ---------- materials ----------
export function makeMaterials() {
  return {
    titanium: new THREE.MeshPhysicalMaterial({
      color: 0x8d8a84, metalness: 1, roughness: 0.38,
      clearcoat: 0.15, clearcoatRoughness: 0.5,
    }),
    titaniumDark: new THREE.MeshPhysicalMaterial({ color: 0x55534f, metalness: 1, roughness: 0.45 }),
    frontGlass: new THREE.MeshPhysicalMaterial({
      color: 0x0a0c10, metalness: 0, roughness: 0.04, transparent: true, opacity: 0.22,
      clearcoat: 1, clearcoatRoughness: 0.02, depthWrite: false,
    }),
    rearGlass: new THREE.MeshPhysicalMaterial({
      color: 0xb9b6b0, metalness: 0.15, roughness: 0.55, clearcoat: 0.6, clearcoatRoughness: 0.35,
    }),
    lensGlass: new THREE.MeshPhysicalMaterial({
      color: 0x05070a, metalness: 0.2, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.02,
      iridescence: 0.6, iridescenceIOR: 1.6, iridescenceThicknessRange: [200, 600],
    }),
    black: new THREE.MeshStandardMaterial({ color: 0x050506, roughness: 0.6 }),
    sapphire: new THREE.MeshPhysicalMaterial({ color: 0x1b1d22, metalness: 0.3, roughness: 0.1, clearcoat: 1 }),
    board: new THREE.MeshStandardMaterial({ color: 0x10241c, roughness: 0.55, metalness: 0.2 }),
    chip: new THREE.MeshStandardMaterial({ color: 0xa9adb3, roughness: 0.3, metalness: 1 }),
    battery: new THREE.MeshStandardMaterial({ color: 0x23262b, roughness: 0.4, metalness: 0.6 }),
    cyan: new THREE.MeshBasicMaterial({ color: 0x06b6d4, toneMapped: false }),
    amber: new THREE.MeshBasicMaterial({ color: 0xf59e0b, toneMapped: false }),
  };
}

function wallpaperTexture() {
  const c = document.createElement('canvas');
  c.width = 512; c.height = 1068;
  const g = c.getContext('2d');
  const bg = g.createLinearGradient(0, 0, 0, c.height);
  bg.addColorStop(0, '#0b1422'); bg.addColorStop(1, '#020305');
  g.fillStyle = bg; g.fillRect(0, 0, c.width, c.height);
  const blob = (x, y, r, col) => {
    const rg = g.createRadialGradient(x, y, 0, x, y, r);
    rg.addColorStop(0, col); rg.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = rg; g.fillRect(0, 0, c.width, c.height);
  };
  blob(150, 700, 420, 'rgba(6,182,212,0.55)');
  blob(420, 360, 360, 'rgba(245,158,11,0.35)');
  blob(300, 980, 300, 'rgba(14,90,140,0.5)');
  g.fillStyle = 'rgba(255,255,255,0.92)';
  g.font = '300 118px Helvetica, Arial, sans-serif';
  g.textAlign = 'center';
  g.fillText('9:41', c.width / 2, 250);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  return t;
}

// Map ShapeGeometry UVs (which are in shape units) to 0..1
function normalizeUV(geo, w, h) {
  const uv = geo.attributes.uv, p = geo.attributes.position;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, p.getX(i) / w + 0.5, p.getY(i) / h + 0.5);
  uv.needsUpdate = true;
}

function capsule(len, radius, mat) {
  const m = new THREE.Mesh(new THREE.CapsuleGeometry(radius, len, 6, 16), mat);
  return m;
}

/**
 * Build the phone.
 * opts.concept: true => steep "waterfall" dream concept (no island, no bezel)
 * Returns { group, layers, parts, mats, setExplode(k), setShellLift(k), setActionButton(k) }
 */
export function buildPhone(opts = {}) {
  const mats = opts.mats || makeMaterials();
  const { w, h, r, depth, bevel, bezel } = DIM;
  const concept = !!opts.concept;
  const group = new THREE.Group();
  group.name = concept ? 'conceptPhone' : 'iphone20Pro';

  const halfT = depth / 2 + bevel;              // front/back face of rail (z)
  const layers = {
    frontGlass: new THREE.Group(), display: new THREE.Group(), frame: new THREE.Group(),
    internals: new THREE.Group(), rearGlass: new THREE.Group(),
  };
  Object.values(layers).forEach((l) => group.add(l));
  const parts = {};

  // ---- titanium frame (ring with rounded rails) ----
  const ring = roundedRect(w - 2 * bevel, h - 2 * bevel, r - bevel);
  const inner = 0.22;
  ring.holes.push(roundedPath(w - 2 * bevel - 2 * inner, h - 2 * bevel - 2 * inner, r - bevel - inner));
  parts.frame = new THREE.Mesh(extrude(ring, depth, concept ? 0.02 : bevel, concept ? 0.02 : bevel, 8, 64), mats.titanium);
  layers.frame.add(parts.frame);

  // mid-plate (the structural sheet inside the frame)
  parts.midPlate = new THREE.Mesh(
    extrude(roundedRect(w - 0.5, h - 0.5, r - 0.25), 0.05, 0, 0), mats.titaniumDark);
  layers.frame.add(parts.midPlate);

  // ---- buttons (no Action Button on the leak) ----
  const railX = w / 2 - 0.01;
  const btn = (name, side, y, len, mat = mats.titanium) => {
    const b = capsule(len, 0.07, mat);
    b.position.set(side * railX, y, 0);
    b.scale.set(0.8, 1, 1.6);
    layers.frame.add(b);
    parts[name] = b;
    return b;
  };
  btn('power', 1, 2.7, 1.5);
  btn('cameraControl', 1, -2.3, 1.1, mats.sapphire);
  btn('volUp', -1, 3.0, 1.0);
  btn('volDown', -1, 1.7, 1.0);
  btn('actionButton', -1, 4.6, 0.5);             // removed in the leak — see setActionButton
  // USB-C
  const port = new THREE.Mesh(new THREE.CapsuleGeometry(0.1, 0.55, 4, 12), mats.black);
  port.rotation.z = Math.PI / 2;
  port.scale.z = 0.6;
  port.position.set(0, -h / 2 + 0.005, 0);
  layers.frame.add(port);

  // ---- front glass + display ----
  const glassBevel = concept ? 0.32 : 0.09;     // waterfall vs. gently curved
  const gShape = roundedRect(w - 2 * glassBevel - 0.02, h - 2 * glassBevel - 0.02, r - glassBevel);
  parts.frontGlass = new THREE.Mesh(extrude(gShape, 0.02, glassBevel * 0.55, glassBevel, 8, 64), mats.frontGlass);
  parts.frontGlass.position.z = halfT - glassBevel * 0.45;
  parts.frontGlass.renderOrder = 2;
  layers.frontGlass.add(parts.frontGlass);

  const b = concept ? 0.0 : bezel;
  const dw = w - 2 * 0.12 - 2 * b, dh = h - 2 * 0.12 - 2 * b;
  const dGeo = new THREE.ShapeGeometry(roundedRect(dw, dh, r - 0.12 - b), 64);
  normalizeUV(dGeo, dw, dh);
  parts.screen = new THREE.Mesh(dGeo, new THREE.MeshBasicMaterial({ map: wallpaperTexture(), toneMapped: false }));
  parts.screen.position.z = halfT - 0.06;
  layers.display.add(parts.screen);
  // black border ring under the glass = the bezel
  const border = roundedRect(w - 0.2, h - 0.2, r - 0.1);
  border.holes.push(roundedPath(dw, dh, r - 0.12 - b));
  parts.bezel = new THREE.Mesh(new THREE.ShapeGeometry(border, 64), mats.black);
  parts.bezel.position.z = halfT - 0.061;
  layers.display.add(parts.bezel);
  if (!concept) {
    // smaller Dynamic Island (shrunk vs. 17/18 Pro)
    const island = new THREE.Mesh(new THREE.ShapeGeometry(roundedRect(1.55, 0.42, 0.21), 24), mats.black);
    island.position.set(0, dh / 2 - 0.45, halfT - 0.055);
    layers.display.add(island);
    parts.island = island;
  }

  // ---- rear glass ----
  parts.rearGlass = new THREE.Mesh(extrude(gShape, 0.02, 0.05, 0.09, 6, 64), mats.rearGlass);
  parts.rearGlass.position.z = -halfT + 0.04;
  layers.rearGlass.add(parts.rearGlass);

  // camera plateau + lenses (sits on the rear glass)
  const cam = new THREE.Group();
  const plat = 3.55;
  const plateau = new THREE.Mesh(extrude(roundedRect(plat, plat, 0.95), 0.06, 0.05, 0.05, 6, 48), mats.titanium);
  cam.add(plateau);
  const lensPos = [[-0.82, 0.82], [-0.82, -0.82], [0.85, 0]];
  parts.lenses = [];
  for (const [x, y] of lensPos) {
    const ringM = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.72, 0.2, 48), mats.titanium);
    ringM.rotation.x = Math.PI / 2;
    ringM.position.set(x, y, -0.12);
    const glass = new THREE.Mesh(new THREE.CircleGeometry(0.56, 48), mats.lensGlass);
    glass.rotation.y = Math.PI;
    glass.position.set(x, y, -0.225);
    const iris = new THREE.Mesh(new THREE.RingGeometry(0.18, 0.3, 48), new THREE.MeshPhysicalMaterial({ color: 0x1b2a40, metalness: 0.6, roughness: 0.2 }));
    iris.rotation.y = Math.PI;
    iris.position.set(x, y, -0.228);
    cam.add(ringM, glass, iris);
    parts.lenses.push(glass);
  }
  const flash = new THREE.Mesh(new THREE.CircleGeometry(0.2, 32), new THREE.MeshStandardMaterial({ color: 0xe8e2cf, roughness: 0.3 }));
  flash.rotation.y = Math.PI; flash.position.set(0.85, 1.15, -0.081);
  const lidar = new THREE.Mesh(new THREE.CircleGeometry(0.2, 32), mats.black);
  lidar.rotation.y = Math.PI; lidar.position.set(0.85, -1.15, -0.081);
  cam.add(flash, lidar);
  cam.position.set(-w / 2 + plat / 2 + 0.35, h / 2 - plat / 2 - 0.35, -halfT - 0.02);
  layers.rearGlass.add(cam);
  parts.cameraPlateau = cam;

  // ---- internals (visible when exploded / X-ray) ----
  const battery = new THREE.Mesh(extrude(roundedRect(5.6, 7.8, 0.35), 0.38, 0.03, 0.03), mats.battery);
  battery.position.set(0.15, -2.6, 0);
  const cellStripe = new THREE.Mesh(new THREE.PlaneGeometry(5.0, 0.06), mats.cyan);
  cellStripe.position.set(0.15, -0.95, 0.22);
  layers.internals.add(battery, cellStripe);
  parts.battery = battery;
  const boardShape = roundedRect(6.2, 4.6, 0.4);
  const board = new THREE.Mesh(extrude(boardShape, 0.08, 0.01, 0.01), mats.board);
  board.position.set(0, 4.3, 0);
  layers.internals.add(board);
  const a21 = new THREE.Mesh(new THREE.BoxGeometry(1.25, 1.25, 0.12), mats.chip);
  a21.position.set(1.4, 4.6, 0.1);
  const c3 = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.8, 0.1), mats.chip);
  c3.position.set(1.4, 3.1, 0.1);
  layers.internals.add(a21, c3);
  parts.a21 = a21; parts.c3 = c3; parts.board = board;
  // camera module bodies behind the lenses (stacked LOFIC sensor modules)
  for (const [x, y] of lensPos) {
    const body = new THREE.Mesh(new THREE.BoxGeometry(1.35, 1.35, 0.5), mats.titaniumDark);
    body.position.set(cam.position.x + x, cam.position.y + y, -0.05);
    layers.internals.add(body);
  }

  // ---- controls ----
  const base = {};
  for (const [k, l] of Object.entries(layers)) base[k] = l.position.clone();

  function setExplode(k, spacing = 2.2) {
    // 5 layers along Z: front glass, display, frame, internals, rear glass
    const order = ['frontGlass', 'display', 'frame', 'internals', 'rearGlass'];
    order.forEach((name, i) => { layers[name].position.z = base[name].z + (2 - i) * spacing * k; });
  }
  function setShellLift(k) {               // glass floats 15 mm (1.5 units) away
    layers.frontGlass.position.z = base.frontGlass.z + 1.5 * k;
    layers.display.position.z = base.display.z + 1.5 * k;
    layers.rearGlass.position.z = base.rearGlass.z - 1.5 * k;
  }
  function setActionButton(k) {            // 1 = present, 0 = sealed into rail
    const a = parts.actionButton;
    a.visible = k > 0.001;
    a.scale.set(0.8 * k, Math.max(k, 0.001), 1.6 * k);
  }
  if (!concept) setActionButton(1);

  return { group, layers, parts, mats, setExplode, setShellLift, setActionButton };
}

/** Glowing wireframe version of a built phone (for the "all-screen dream"). */
export function toWireframe(phone, color = 0x06b6d4) {
  const lineMat = new THREE.LineBasicMaterial({ color: new THREE.Color(color).multiplyScalar(1.6), transparent: true, opacity: 0.9, toneMapped: false });
  const fillMat = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0.06, depthWrite: false, toneMapped: false });
  const meshes = [];
  phone.group.traverse((o) => { if (o.isMesh) meshes.push(o); });
  for (const m of meshes) {
    const edges = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 25), lineMat);
    edges.position.copy(m.position); edges.rotation.copy(m.rotation); edges.scale.copy(m.scale);
    m.parent.add(edges);
    m.material = fillMat;
  }
  return { lineMat, fillMat };
}
