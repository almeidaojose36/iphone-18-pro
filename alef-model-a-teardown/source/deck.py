"""Rotor deck: eight carbon ducts joined into one frame, with the ring that carries the cabin."""
from mech import *
Z0, Z1 = 880., 985.; CC = (0, 80)
def deck():
    c = Comp('DECK', 'Rotor deck'); G = c.group; G('Front ducts', (0, -420, 0), 0, .7); G('Rear ducts', (0, 420, 0), 0, .7); G('Centre ring', (0, 0, -40), .1, .8); G('Sloping arms', (0, 0, 180), .2, .9); G('Motor arms', (0, 0, 160), .1, .9)
    for nm, R in (('Front', FRONTR), ('Rear', REARR)):
        sg = -1 if nm == 'Front' else 1; U_ = unary_union([circ(x, y, 319, 120) for x, y in R]); J = U_.buffer(130).buffer(-130); hol = unary_union([circ(x, y, 302, 120) for x, y in R]); web = J.difference(hol)
        inner = unary_union([p.buffer(-13) for p in polys(web.buffer(-13).buffer(6))]); inner = unary_union([p for p in polys(inner) if p.area > 900])
        b = B(); b.prism(web.difference(inner), Z0, Z1-4, 'carbon', 'z'); c.part(nm+' ducts', nm+' duct frame', b, 1.6, 'Four round carbon ducts made as one piece. A duct stops air spilling off the blade tips.', smooth=30)
        b = B(); b.prism(inner.buffer(1), Z0+34, Z0+40, 'carbong', 'z'); 
        for q in polys(inner): b.prism(q.buffer(-12).difference(q.buffer(-15)), Z0+40, Z0+52, 'carbong', 'z')
        c.part(nm+' ducts', nm+' stiffening webs', b, 0, 'Fill the gaps between the ducts and stop the frame from twisting.')
        b = B(); [lz(b, [(301.5, Z1-10), (300, Z1-5), (301, Z1), (306, Z1+3), (314, Z1+2), (319, Z1-3), (320.5, Z1-10), (315, Z1-6), (306, Z1-6), (301.5, Z1-10)], 'ductc', 128, (x, y, 0)) for x, y in R]; c.part(nm+' ducts', nm+' duct lips', b, 0, 'Rounded lips help air flow in smoothly.', recalc=True)
        b = B(); m = B()
        for x, y in R:
            for i in range(4):
                a = i*pi/2+pi/4; p, q = (x+70*cos(a), y+70*sin(a), RZ-10), (x+302*cos(a), y+302*sin(a), RZ-4); beam(b, p, q, 20, 15, 'carbon', 5); m.join(B().prism(rrect(-17, 0, 17, 7, 2, 2), RZ-26, RZ+18, 'nodea', 'z').xform(Matrix.Identity(4)), Matrix.Translation((x+301*cos(a), y+301*sin(a), 0)) @ Matrix.Rotation(a+pi/2, 4, 'Z')); 
                for s in (-1, 1): k = (x+294*cos(a)-s*9*sin(a), y+294*sin(a)+s*9*cos(a)); rod(m, (*k, RZ+10), (x+290*cos(a)-s*9*sin(a), y+290*sin(a)+s*9*cos(a), RZ+10), 3.6, 'steel', 6)
            lz(b, sect(46, 88, RZ-18, RZ, 3), 'carbon', 64, (x, y, 0))
        c.part('Motor arms', nm+' motor arms', b, .8, 'Slim carbon arms hold each motor in the middle of its duct.', recalc=True); c.part('Motor arms', nm+' arm brackets', m, 0, 'Aluminium feet bolted to the duct wall.', recalc=True)
    # centre ring, low round the cabin floor
    b = B(); at_ = (0, 80, 0); lz(b, sect(664, 712, 408, 424, 3), 'carbon', 160, at_); lz(b, sect(664, 712, 336, 352, 3), 'carbon', 160, at_); W = 24
    for i in range(W): e = B(); A = np.linspace(-.026, .026, 4); e.prism(Polygon([(700*cos(a), 700*sin(a)) for a in A]+[(676*cos(a), 676*sin(a)) for a in A[::-1]]), 350, 410, 'carbon', 'z'); b.join(e, Matrix.Translation(at_) @ Matrix.Rotation(2*pi*i/W, 4, 'Z'))
    c.part('Centre ring', 'Centre ring', b, 1, 'Carries the swivelling cabin. The windows between the ribs save weight.', recalc=True, smooth=30)
    b = B(); lz(b, sect(655, 664, 372, 420, 1.5), 'nodea', 160, at_); [b.join(B().cyl((688, 0, 423), 7, 5, 'steel', 'z', 6), Matrix.Translation(at_) @ Matrix.Rotation(2*pi*(i+.5)/48, 4, 'Z')) for i in range(48)]; c.part('Centre ring', 'Bearing track and bolts', b, .4, 'Polished track that the cabin gimbal runs in.', recalc=True)
    for nm, s, y1 in (('Front', -1, -1123), ('Rear', 1, 1203)):
        b, m = B(), B()
        for k in (1, -1):
            Yc = 80+s*470; P = spline([(k*560, Yc-s*20, 384), (k*628, 80+s*545, 430), (k*655, 80+s*640, 560), (k*656, 80+s*750, 730), (k*640, 80+s*835, 860), (k*625, y1-s*300, 918)], 16); sec = [(26*np.sign(cos(t))*abs(cos(t))**.5, 34*np.sign(sin(t))*abs(sin(t))**.5) for t in np.arange(20)*pi/10]; sweep(b, P, sec, 'carbon', up=(k, 0, 0.15))
            box_(m, *sorted((k*590, k*660)), *sorted((y1-s*318, y1-s*296)), 886, 976, 'nodea', 3); [m.cyl((k*(605+40*i), y1-s*318, 902+q*56), 5.5, -s*6, 'steel', 'y', 6) for i in (0, 1) for q in (0, 1)]; m.join(B().prism(rrect(-44, -30, 44, 30, 6, 3), 424, 434, 'nodea', 'z'), Matrix.Translation((k*570, Yc+s*14, 0)) @ Matrix.Rotation(math.atan2(s*490, k*560)+pi/2, 4, 'Z'))
        c.part('Sloping arms', nm+' sloping arms', b, 0, 'Drop from the ducts to the ring, clear of the doors.', recalc=True); c.part('Sloping arms', nm+' arm plates', m, .8, 'Bolted aluminium joints.', recalc=True)
    b = B()
    for x, y in FRONTR+REARR:
        s = 1 if y > 0 else -1; k = 1 if x > 0 else -1; a = math.atan2(-s, k*.35); P = spline([(x+40*cos(a), y+40*sin(a), RZ-60), (x+120*cos(a), y+120*sin(a), RZ-34), (x+290*cos(a), y+290*sin(a), RZ-26), (x+318*cos(a), y+318*sin(a), RZ-40), (x*.9+300*cos(a), y-s*395, RZ-90)], 10); sweep(b, P, [(6*cos(t), 6*sin(t)) for t in np.arange(8)*pi/4], 'hvc')
    c.part('Motor arms', 'Motor power cables', b, 0, 'Each motor has its own cable, so one failure cannot stop them all. '+ILL, recalc=True); return c
