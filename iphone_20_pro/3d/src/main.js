// Timeline driver. Exposes window.renderAt(seconds) for the offline renderer,
// and plays in real time when opened in a normal browser (?t=12 to jump).
import { createStage } from './stage.js';
import { setupColdOpen } from './shots/coldOpen.js';

const params = new URLSearchParams(location.search);
const W = +(params.get('w') || 1920), H = +(params.get('h') || 1080);
const canvas = document.getElementById('c');
const stage = createStage(canvas, W, H);
const sequences = [setupColdOpen(stage)];

function renderAt(t) {
  for (const s of sequences) s.update(t);
  stage.composer.render();
}
window.renderAt = (t) => { renderAt(t); return true; };
window.ready = true;

if (!params.has('offline')) {
  const t0 = performance.now() - (+(params.get('t') || 0)) * 1000;
  const loop = () => { renderAt(((performance.now() - t0) / 1000) % 53); requestAnimationFrame(loop); };
  loop();
}
