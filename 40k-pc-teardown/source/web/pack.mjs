// node pack.mjs template.html web.glb room_web.glb three.min.js backdrop_dir out.html : one self-contained page, works offline
import fs from 'fs';const [t,g,m,l,d,o]=process.argv.slice(2),r=p=>fs.readFileSync(p),b=p=>r(p).toString('base64');
const h=r(t,'utf8').toString().replace('__GLB__',()=>b(g)).replace('__ROOM__',()=>b(m)).replace('__BD__',()=>JSON.stringify([1,9,32,86].map(e=>'data:image/webp;base64,'+b(`${d}/room_${e}.webp`)))).replace('__THREE__',()=>r(l).toString().replaceAll('</script','<\\/script'));
fs.writeFileSync(o,h);console.log('html MB',(h.length/1e6).toFixed(1));
