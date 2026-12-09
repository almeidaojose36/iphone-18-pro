// Shared renderer, environments and helpers.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

export const COLORS = { amber: 0xf59e0b, cyan: 0x06b6d4, dark: 0x0d0f14, studio: 0xd8d5cf };

export function createStage(canvas, width, height) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(width, height, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 0.9;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(30, width / height, 0.1, 500);
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envTex = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environment = envTex;

  // --- Scenario 1: sunlit light-grey studio desk ---
  const studio = new THREE.Group();
  const desk = new THREE.Mesh(
    new THREE.PlaneGeometry(400, 400),
    new THREE.MeshStandardMaterial({ color: 0xb4b0a9, roughness: 0.8 }));
  desk.rotation.x = -Math.PI / 2;
  desk.receiveShadow = true;
  studio.add(desk);
  const sun = new THREE.DirectionalLight(0xfff1dc, 2.0);
  sun.position.set(-30, 45, 25);
  sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -25, right: 25, top: 25, bottom: -25, near: 1, far: 150 });
  sun.shadow.radius = 6;
  sun.shadow.bias = -0.0004;
  studio.add(sun, sun.target);
  studio.add(new THREE.HemisphereLight(0xffffff, 0xcfc9bf, 0.35));
  scene.add(studio);

  // --- Dark studio (#0D0F14): rim-lit vignette ---
  const dark = new THREE.Group();
  const rimL = new THREE.SpotLight(COLORS.cyan, 900, 80, 0.6, 0.8);
  rimL.position.set(-18, 10, -14);
  const rimR = new THREE.SpotLight(0xffffff, 700, 80, 0.6, 0.8);
  rimR.position.set(18, 14, -10);
  const key = new THREE.DirectionalLight(0xffffff, 2.2);
  key.position.set(8, 12, 20);
  dark.add(rimL, rimR, key, rimL.target, rimR.target);
  scene.add(dark);

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(width, height), 0.25, 0.4, 0.85);
  bloom.threshold = 1.0; // only HDR accents (toneMapped:false lines, lasers) bloom
  composer.addPass(bloom);
  composer.addPass(new OutputPass());

  const studioBg = new THREE.Color(COLORS.studio), darkBg = new THREE.Color(COLORS.dark);
  scene.background = studioBg.clone();
  scene.fog = new THREE.Fog(COLORS.studio, 90, 260);

  /** mix 0 = bright studio desk, 1 = dark charcoal studio */
  function setMood(mix) {
    scene.background.copy(studioBg).lerp(darkBg, mix);
    scene.fog.color.copy(scene.background);
    desk.material.opacity = 1 - mix;
    desk.material.transparent = mix > 0;
    desk.visible = mix < 0.999;
    studio.children.forEach((c) => { if (c.isLight) c.intensity = c.userData.base * (1 - mix); });
    dark.children.forEach((c) => { if (c.isLight) c.intensity = c.userData.base * mix; });
    scene.environmentIntensity = 1 - 0.45 * mix;
  }
  [...studio.children, ...dark.children].forEach((c) => { if (c.isLight) c.userData.base = c.intensity; });

  return { renderer, scene, camera, composer, bloom, setMood, sun, desk };
}

// ---------- tiny animation helpers ----------
export const clamp01 = (x) => Math.min(1, Math.max(0, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ease = (t) => { t = clamp01(t); return t * t * (3 - 2 * t); };
export const easeInOut = (t) => { t = clamp01(t); return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
/** progress of time t through [a,b] eased */
export const span = (t, a, b, fn = easeInOut) => fn((t - a) / (b - a));
