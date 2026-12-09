// Offline frame renderer: headless Chromium steps the timeline frame-by-frame.
// node render.mjs --from 0 --to 53 --fps 30 --w 1920 --h 1080 --out renders/cold_open.mp4
// node render.mjs --stills 5,20,29,42,52 --w 1280 --h 720
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { chromium } from 'playwright';

const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > 0 ? process.argv[i + 1] : d; };
const root = path.dirname(new URL(import.meta.url).pathname);
const W = +arg('w', 1920), H = +arg('h', 1080);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(root) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
}).listen(0);
const port = server.address().port;

const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: W, height: H } });
page.on('console', (m) => { if (m.type() === 'error') console.error('[page]', m.text()); });
page.on('pageerror', (e) => console.error('[page]', e.message));
await page.goto(`http://localhost:${port}/index.html?offline&w=${W}&h=${H}`);
await page.waitForFunction(() => window.ready === true, null, { timeout: 60000 });

const grab = async (t, file) => {
  await page.evaluate((t) => window.renderAt(t), t);
  const data = await page.evaluate(() => document.getElementById('c').toDataURL('image/png'));
  fs.writeFileSync(file, Buffer.from(data.split(',')[1], 'base64'));
};

const outDir = path.join(root, 'renders');
fs.mkdirSync(outDir, { recursive: true });
if (arg('stills')) {
  for (const s of arg('stills').split(',')) {
    const f = path.join(outDir, `still_${String(s).replace('.', '_')}s.png`);
    await grab(+s, f); console.log('wrote', f);
  }
} else {
  const from = +arg('from', 0), to = +arg('to', 53), fps = +arg('fps', 30);
  const frames = path.join(outDir, 'frames'); fs.rmSync(frames, { recursive: true, force: true }); fs.mkdirSync(frames, { recursive: true });
  const n = Math.round((to - from) * fps);
  for (let i = 0; i < n; i++) {
    await grab(from + i / fps, path.join(frames, `f_${String(i).padStart(5, '0')}.png`));
    if (i % 25 === 0) console.log(`frame ${i}/${n}`);
  }
  const out = path.resolve(arg('out', path.join(outDir, 'preview.mp4')));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(fps), '-i', path.join(frames, 'f_%05d.png'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', out]);
  console.log('wrote', out);
}
await browser.close(); server.close();
