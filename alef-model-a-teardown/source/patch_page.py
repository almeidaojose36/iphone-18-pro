"""python patch_page.py <kit template> <out template> : adds two things to the preview page for this car: the 'cruise' roll of the whole model, and propellers that turn about the vertical axis"""
import sys
s = open(sys.argv[1], encoding='utf8').read()
def sub(a, b):
    global s
    if s.count(a) != 1: sys.exit(f'template changed, found {s.count(a)} x: {a[:70]}')
    s = s.replace(a, b)
sub("function pose(a){", "const rm=new T.Matrix4(),rq=new T.Matrix4();function rollK(){return M&&M.key==='ALL'&&OPEN.cruise?ss(0,1,OPEN.cruise.v):0}\nfunction rollM(){const k=rollK();return rm.makeTranslation(0,90+66*k,0).multiply(rq.makeRotationZ(k*Math.PI/2)).multiply(rq.makeTranslation(0,-90,0))}\nfunction rollIt(){const k=rollK();rollM().decompose(M.root.position,M.root.quaternion,M.root.scale);if(!k){M.root.position.set(0,0,0);M.root.quaternion.identity()}}\nfunction pose(a){")
sub("return b.translate(offW(a,x))}", "b.translate(offW(a,x));return rollK()?b.applyMatrix4(rollM()):b}")
sub("a.node.visible=!gone(a,e);pose(a)}", "a.node.visible=!gone(a,e);pose(a)}rollIt();")
sub("for(const a of M.items)if(a.open)pose(a);shade=dirty=true", "for(const a of M.items)if(a.open)pose(a);rollIt();shade=dirty=true")
sub("v.clone().add(offW(a,e)).project(cam)", "v.clone().add(offW(a,e)).applyMatrix4(rollM()).project(cam)")
sub("t.point.clone().sub(offW(a,e))", "t.point.clone().applyMatrix4(rollM().invert()).sub(offW(a,e))")
sub(":f.rotateZ(-dt*7*f.userData.spin);turn-=dt*7", ":f.userData.axis==='z'?f.rotateY(dt*9):f.rotateZ(-dt*7*f.userData.spin);turn-=dt*7")
open(sys.argv[2], 'w', encoding='utf8').write(s)
