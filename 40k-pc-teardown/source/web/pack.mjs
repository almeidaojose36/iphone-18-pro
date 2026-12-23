// node pack.mjs template.html web.glb three.min.js out.html : one self-contained page, works offline
import fs from 'fs';const [t,g,l,o]=process.argv.slice(2),r=p=>fs.readFileSync(p);
const h=r(t,'utf8').toString().replace('__GLB__',()=>r(g).toString('base64')).replace('__THREE__',()=>r(l).toString().replaceAll('</script','<\\/script'));
fs.writeFileSync(o,h);console.log('html MB',(h.length/1e6).toFixed(1));
