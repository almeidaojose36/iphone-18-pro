"""python page.py <preview.html> : run after the kit's make.sh. Teaches the page three things the kit's viewer does not know:
parts that slide and stay visible (the motherboard tray), parts with a second movement (the tray lid) and parts shown only when a button says so (cords, fault lights)."""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
r("it.slide=n.userData.slide;", "it.slide=n.userData.slide;for(const q of['keep','vis','vmin','open2','slide2'])it[q]=n.userData[q];")
r("a.node.visible=k<.985}", "let on=a.keep||k<.985;if(a.slide2){const k2=ss(0,1,OPEN[a.open2]?.v||0);a.node.position.add(v.set(a.slide2[0],a.slide2[2],-a.slide2[1]).multiplyScalar(.1*k2));on=on&&k2<.985}if(a.vis){on=shown(a);a.hid=!on}a.node.visible=!!on}")
r("const gone=(a,x)=>a.ghost&&x<=.01;", "const shown=a=>a.vis.split(',').reduce((t,q)=>t+(OPEN[q]?.v||0),0)>a.vmin,gone=(a,x)=>a.vis?!shown(a):a.ghost&&x<=.01;")
r("for(const a of M.items){if(gone(a,x)||", "for(const a of M.items){if(a.vis||gone(a,x)||")      # cords do not change the framing
r("M.items.some(a=>a.open===q)", "M.items.some(a=>[a.open,a.open2,...(a.vis||'').split(',')].includes(q))")
open(p, 'w', encoding='utf-8').write(s)
