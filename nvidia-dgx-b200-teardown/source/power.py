"""Locking power cord, and the six supplies with their cords and fault lights.
The cord follows NVIDIA's user guide: 1,200 mm, C19 with a grey twist ring at the supply, C20 with two clips at the PDU (cords.jpg, locking-cord.png). Sizes of the plugs are typical ones.
Same frame as psu.py: origin at the middle of the supply's face, the cable runs towards -Y."""
from common import *
from psu import U_, V_
from rear import PSUX
CX_, CZ_ = (U_(293)+U_(980))/2, (V_(672)+V_(165))/2
def ringpts(w, h, r, n=8):
    r = min(r, w/2-.01, h/2-.01); return [(sx*(w/2-r)+r*cos(a+i*pi/2/n), sz*(h/2-r)+r*sin(a+i*pi/2/n)) for sx, sz, a in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 3*pi/2)) for i in range(n+1)]
def loft(b, S, m, x=CX_, z=CZ_):
    """skin through rounded rectangles: S = [(y, width, height, corner radius)]"""
    V, F, n = [], [], 36
    for y, w, h, r in S: V += [(x+p, y, z+q) for p, q in ringpts(w, h, r)]
    for i in range(len(S)-1): F += [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for j in range(n)]
    b.add(V, F+[tuple(range(n)), tuple(range(len(V)-n, len(V)))[::-1]], m)
def cord():
    c = Comp('CORD', 'Locking power cord'); A, R_, K, D = 'Supply plug (C19)', 'Twist ring', 'Cable', 'PDU plug (C20)'
    c.group(A, (0, 60, 0), .1, .8); c.group(R_, (0, 25, 0), .1, .8); c.group(K); c.group(D, (0, -60, 0), .1, .8)
    b = B(); sl = [rect(-3.5, 7., 3.9, 10.2), rect(-8.9, -1.2, -2.8, 1.95), rect(3.5, -1.2, 9.4, 1.95)]; b.prism(rrect(CX_-13.1, CZ_-9.4, CX_+13.1, CZ_+9.4, 1).difference(unary_union(sl)), -1.7, 15, 'black')
    loft(b, [(-1.7, 31, 23.4, 2), (-15, 31, 23.4, 2), (-24, 26, 21.4, 5), (-30, 21, 20, 9)], 'black'); c.part(A, 'C19 connector', b, 0, 'Goes into the power supply. Rated for 16 A and more, unlike an ordinary PC cord.', recalc=True)
    b = B(); loft(b, [(-30, 22.4, 22.4, 11.1), (-31, 23.4, 23.4, 11.6), (-42, 23.4, 23.4, 11.6), (-43, 22.4, 22.4, 11.1)], 'ringg')
    for i in range(7):
        for s in (0, pi): a = s+(i-3)*.13; b.box(CX_+11.5*cos(a)-.55, CX_+11.5*cos(a)+.55, -41.4, -31.6, CZ_+11.5*sin(a)-.4, CZ_+11.5*sin(a)+.4, 'ringg')
    c.part(R_, 'Twist ring', b, 0, 'Turn it to the closed padlock and the plug can not be pulled out by accident.', recalc=True)
    b = B(); loft(b, [(-43, 18, 18, 8.9), (-50, 16, 16, 7.9), (-72, 12.4, 12.4, 6.1)], 'black'); [loft(b, [(-52-i*5, 16.4-i*.8, 16.4-i*.8, 8), (-54.4-i*5, 16.2-i*.8, 16.2-i*.8, 8)], 'black') for i in range(4)]
    zf, ze = -17.8, -10.6; pipe(b, [(CX_, -66, CZ_), (CX_, -120, CZ_), (CX_, -230, zf), (CX_, -1010, zf), (CX_, -1070, ze), (CX_, -1112, ze)], 5.4, 'black', 40, 20, 8)
    loft(b, [(-1104, 12.4, 12.4, 6.1), (-1128, 15.4, 15.4, 7.6), (-1130, 15.4, 15.4, 7.6)], 'black', CX_, ze); [loft(b, [(-1108-i*5, 14.6+i*.5, 14.6+i*.5, 7), (-1110.4-i*5, 14.8+i*.5, 14.8+i*.5, 7)], 'black', CX_, ze) for i in range(4)]
    c.part(K, 'Cable', b, 0, 'One of six cords of 1.2 metres that NVIDIA ships with the server.', recalc=True)
    b = B(); loft(b, [(-1130, 22, 20, 6), (-1134, 22, 20, 6), (-1138, 19, 18, 6), (-1148, 27, 23, 4), (-1154, 31, 24, 2), (-1184, 31, 24, 2)], 'black', CX_, ze); g = rrect(CX_-15.5, ze-12, CX_+15.5, ze+12, 2); b.prism(g.difference(rrect(CX_-13.4, ze-9.8, CX_+13.4, ze+9.8, 1)), -1206, -1184, 'black')
    b.box(CX_-7, CX_+7, -1176, -1158, ze+12, ze+12.15, 'print'); c.part(D, 'C20 connector', b, 0, 'Goes into the power distribution unit of the rack.', recalc=True)
    b = B(); [b.box(x0, x1, -1203, -1184, z0, z1, 'nickel') for x0, x1, z0, z1 in ((CX_-1, CX_+1, ze+2.2, ze+7), (CX_-8, CX_-6, ze-5.6, ze+.4), (CX_+6, CX_+8, ze-5.6, ze+.4))]; c.part(D, 'Plug pins', b, .2, 'Line, neutral and earth.')
    b = B(); [b.prism(poly([(CX_+s*p, y) for p, y in ((15.5, -1196), (17, -1199), (17, -1184), (19.6, -1160), (18.4, -1159), (15.5, -1180))]), ze-4.5, ze+4.5, 'ringg', 'z') for s in (-1, 1)]; c.part(D, 'Locking clips', b, .2, 'Two clips snap into the PDU. Press both to release the plug.', recalc=True); return c
def power(PSU, CORD):
    """seen from the rear, supply 1 on the left. Explode it and the cords come out one after the other, 6 first"""
    c = Comp('PWR', 'Power bay'); S_ = 'Power supplies'; c.group(S_)
    for i, p in enumerate(PSUX): embed(c, S_, PSU, ('Face plate', 'Power inlet', 'Pull handle', 'Green release latch', 'Status lights', 'Case', 'Top cover'), Matrix.Translation((FX(p), 0, 0)), f'Supply {i+1}')
    for i, p in enumerate(PSUX):
        g = f'Cord {i+1}'; c.group(g, (0, -80, 0), .06+(5-i)*.13, .3+(5-i)*.13); embed(c, g, CORD, None, Matrix.Translation((FX(p), 0, 0)), g)
        f = f'Fault light {i+1}'; c.group(f, (0, 0, 0), 0, 1, ghost=True); b = B(); ringlathe(b, [(.01, 0), (1.75, 0), (1.55, .6), (.01, .8)], 'aledx', (FX(p)-26.8, 0, 14.8), -1, 18); ringlathe(b, [(.01, 0), (1.75, 0), (1.55, .6), (.01, .8)], 'gund', (FX(p)-26.8, 0, 8.1), -1, 18); c.part(f, 'Fault light', b, 0, 'Turns amber when the supply loses its mains power.', recalc=True)
    return c
