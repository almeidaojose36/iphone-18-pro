// node pack.mjs template.html web.glb three.min.js product.json out.html [backdrop_dir] : one self-contained page, works offline
import fs from 'fs';const [t,g,l,j,o,d]=process.argv.slice(2),r=p=>fs.readFileSync(p),b=p=>r(p).toString('base64'),cfg=JSON.parse(r(j,'utf8')),esc=s=>String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
if(cfg.room&&!d)throw Error('product.json asks for a room but no backdrop folder was given');
const h=r(t,'utf8').toString().replaceAll('__TITLE__',()=>esc(cfg.title)).replace('__DESC__',()=>esc(cfg.description)).replace('__CFG__',()=>JSON.stringify(cfg).replace(/</g,'\\u003c')).replace('__GLB__',()=>b(g)).replace('__BD__',()=>JSON.stringify(cfg.room?['plate','stand'].map(e=>'data:image/webp;base64,'+b(`${d}/${e}.webp`)):[])).replace('__THREE__',()=>r(l).toString().replaceAll('</script','<\\/script'));
fs.writeFileSync(o,h);console.log('page MB',(h.length/1e6).toFixed(1));
