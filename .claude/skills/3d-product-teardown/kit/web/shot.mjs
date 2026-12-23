import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const [,,file,out,w,h,...steps]=process.argv;
const p=await b.newPage({viewport:{width:+w,height:+h},reducedMotion:'reduce',colorScheme:process.env.DARK?'dark':'light'});p.on('console',m=>['error','warning'].includes(m.type())&&!/fonts|ERR_|GPU stall|GL Driver/.test(m.text())&&console.log(m.type(),m.text()));p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto('file://'+file,{waitUntil:'domcontentloaded'});await p.waitForFunction('window.viewer',null,{timeout:50000});let i=0;
for(const s of steps){await p.evaluate(s);await p.waitForTimeout(1500);await p.screenshot({path:`${out}_${i++}.png`,timeout:60000})}
console.log('overflow',await p.evaluate('document.documentElement.scrollWidth-innerWidth'));await b.close();
