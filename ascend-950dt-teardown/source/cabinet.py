"""Atlas 950 compute cabinet, traced from the photos. Origin on the floor under the middle; 800 wide, 1160 deep, 2174 body height plus eyebolts."""
from common import *
S = 800/321                                                # front photo: 321 px wide = 800 mm
X, Z = (lambda p: (p-512)*S), (lambda p: (972-p)*S)
K = 800/565; TX, TY = (lambda p: (p-512)*K), (lambda p: (511-p)*K)   # top photo, 565 px wide
W, D, Z0, Z1 = 400, 580, Z(943), Z(70)                      # half width, half depth, underside and top of the body
DRAWER_Y = -50                                              # front face of the drawers ends up 206 mm behind the doors
PITCH = 69*S
def drawer_z(i): return Z(343)-i*PITCH
MX, MY = 331, 415                                           # coolant pipes at the back
def R(x0, y0, x1, y1, r=0): a = sorted((X(x0), X(x1))); return rrect(a[0], Z(y1), a[1], Z(y0), r*S) if r else rect(a[0], Z(y1), a[1], Z(y0))
def door(c, g, sy, lights_on):
    """pair of mesh doors; sy -1 front, +1 rear"""
    y0 = sy*(D-22); y1 = sy*D; a, e = min(y0, y1), max(y0, y1); b, m = B(), B()
    for x0, x1, h0, h1 in ((372, 511.4, 387, 498), (512.6, 652, 526, 637)):
        o = R(x0, 92, x1, 923); i = R(h0, 107, h1, 907, 2); b.prism(o.difference(i), a, e, 'cab'); b.prism(outline(i.buffer(3), 3), a+2, e-2, 'black_metal'); x_, z_, X_, Z_ = i.bounds; honey(m, x_-2, X_+2, z_-2, Z_+2, 15, y1-sy*4, y1-sy*5.5, 'mesh', .47); b.box(x_, X_, *sorted((y0, y0+sy*3)), Z(500)-9, Z(500)+9, 'cab2')
    c.part(g, 'Door frames', b, 1.2, 'Two hinged doors.' if sy < 0 else 'The rear doors appear only in the exploded photo, so they are hidden while the cabinet is closed.'); c.part(g, 'Door mesh', m, 0, 'Thousands of real holes let air through while keeping hands out.')
    b = B(); s_ = 1 if sy < 0 else -1; hx = lambda p: s_*X(p); H_ = lambda x0, z0, x1, z1, r: rrect(min(hx(x0), hx(x1)), Z(z1), max(hx(x0), hx(x1)), Z(z0), r)
    b.prism(H_(524, 461, 549, 551, 2), y1, y1+sy*1.5, 'black_metal'); b.prism(H_(522.5, 475, 537.5, 541, 5), y1+sy*1.5, y1+sy*8, 'steel'); b.prism(outline(H_(525, 481, 535, 520, 9), 2.4), y1+sy*8, y1+sy*8.4, 'black_metal'); b.prism(H_(525.6, 482, 534.4, 519, 8), y1+sy*8, y1+sy*20, 'nickel'); ringlathe(b, [(.01, 0), (7, 0), (7, 1.6), (5.4, 2.4), (.01, 2.4)], 'nickel', (hx(530), y1+sy*8, Z(529)), sy, 32); b.box(hx(530)-.8, hx(530)+.8, *sorted((y1+sy*10.4, y1+sy*10.6)), Z(529)-3.4, Z(529)+3.4, 'black'); c.part(g, 'Swing handle and lock', b, .6, 'Chrome swing handle with a key lock.', recalc=True)
    b = B()
    for x in (-(W-52), W-52):
        for z in (Z(145), Z(385), Z(630), Z(870)): b.cyl((x+(-7 if x < 0 else 7), sy*(D-11), z-30), 7, 60, 'black_metal', 'z', 20); b.cyl((x+(-7 if x < 0 else 7), sy*(D-11), z-34), 4, 68, 'steel', 'z', 16)
    c.part(g, 'Hinges', b, 0, 'Lift-off hinges.')
    if lights_on: b = B(); [b.prism(rrect(X(p)-6.5, Z(908), X(p)+6.5, Z(106), 3), y1-7, y1+2.6, 'cyan') for p in (367, 657)]; c.part(g, 'Strip lights', b, 0, 'Show at a glance that the cabinet is running.')
    if lights_on: b = B(); [b.box(X(p)-8, X(p)+8, y1-sy*-4, y1+16, Z(912), Z(102), 'black_metal') for p in (367, 657)]; c.part(g, 'Light channels', b, .5)

def cabinet():
    c = Comp('CABINET', 'Cabinet frame and cooling')
    A = 'Frame'; c.group(A); c.group('Front doors', (560, -1020, 0), 0, .55); c.group('Left side panel', (-540, 0, 0), .05, .6); c.group('Right side panel', (540, 0, 0), .05, .6); c.group('Rear doors', (0, 900, 0), .0, .7, ghost=True)
    for g in ('Front doors', 'Left side panel', 'Right side panel', 'Rear doors'): c.groups[g]['shell'] = 1
    c.group('Coolant pipes', (0, 400, 0), .2, .85); c.group('Copper power bar', (0, 610, 0), .1, .85); c.group('Network panels'); O = 'Roof'; c.group(O, (0, 0, 330), .3, 1, rot=FLAT); c.groups[O]['shell'] = 1
    # ================= frame
    b = B()
    for sx in (-1, 1):
        for sy in (-1, 1): b.prism(Polygon([(sx*W, sy*(D-24)), (sx*(W-46), sy*(D-24)), (sx*(W-46), sy*(D-30)), (sx*(W-6), sy*(D-30)), (sx*(W-6), sy*(D-72)), (sx*W, sy*(D-72))]), Z0+42, Z1-46, 'cab', 'z')
    c.part(A, 'Corner posts', b, 1, 'Four folded steel posts carry the full weight.')
    b = B(); ring = rect(-W, -D+22, W, D-22).difference(rect(-W+46, -D+80, W-46, D-80)); b.prism(ring, Z0, Z0+42, 'cab', 'z'); b.prism(rect(-W+1, -D, W-1, -D+23), Z0, Z0+44, 'cab', 'z'); b.prism(rect(-W+1, D-23, W-1, D), Z0, Z0+44, 'cab', 'z'); b.prism(ring, Z1-60, Z1-48, 'cab2', 'z'); b.prism(rect(-W+20, -D+30, W-20, D-30), Z0+3, Z0+5, 'cab2', 'z'); c.part(A, 'Base and top ring', b, 1.2, 'The base spreads the load to the feet.')
    b = B(); sl = lambda n, p, x0, z: [Polygon([(x0+i*p, z-9), (x0+i*p+5, z-9), (x0+i*p+14, z+9), (x0+i*p+9, z+9)]) for i in range(n)]
    for sx in (-1, 1): b.prism(unary_union(sl(34, 13, -225, (Z0+20))), sx*W, sx*(W+.4), 'black', 'x')
    c.part(A, 'Base vents', b, 0)
    b = B()
    for sx in (-1, 1):
        for y in (-330, 235):
            x0, x1 = sorted((sx*242, sx*284)); zz = np.arange(Z0+75, Z1-80, 24.); g = rect(x0, Z0+44, x1, Z1-60); g = g.difference(unary_union([rect(sx*266-4.5, z-4.5, sx*266+4.5, z+4.5) for z in zz])); b.prism(g, y, y+2.4, 'cab2'); b.box(*sorted((sx*282, sx*284)), y, y+46, Z0+44, Z1-60, 'cab2')
    c.part(A, 'Mounting rails', b, 0, 'Square holes set the spacing for everything that is bolted in.')
    b = B()
    for sx in (-1, 1):
        for z in (Z0+60, Z(660), Z(385), Z1-90): b.box(*sorted((sx*(W-10), sx*(W-34))), -D+30, D-30, z-18, z+18, 'cab2'); [b.box(*sorted((sx*(W-9.4), sx*(W-10))), y, y+10, z-5, z+5, 'dark') for y in range(-480, 480, 40)]
        for z in (Z0+60, Z(660), Z(385), Z1-90):
            for y in (-318, 250): b.box(*sorted((sx*282, sx*(W-30))), y, y+24, z-12, z+12, 'cab2')
    c.part(A, 'Cross braces', b, .8, 'Stop the tall frame from twisting.')
    b = B(); [b.box(*sorted((sx*284, sx*(W-3))), y, y+2, Z0+44, Z1-60, 'cab2') for sx in (-1, 1) for y in (-326, 232)]; b.box(-W+46, W-46, -D+25, -D+27, Z0+40, Z0+62, 'cab2'); b.box(-W+46, W-46, -D+25, -D+27, Z1-62, Z1-40, 'cab2'); b.box(-6, 6, -D+23.5, -D+25, Z0+44, Z1-48, 'cab2'); c.part(A, 'Air baffles', b, 0, 'Close the gaps beside the drawers so air cannot leak around them.')
    b, k = B(), B()
    for i in range(8):
        z = drawer_z(i)
        for sx in (-1, 1): b.box(*sorted((sx*247.6, sx*252)), -326, 240, z-15, z+15, 'grey'); b.box(*sorted((sx*240, sx*252)), -326, 240, z-74, z-71, 'grey')
        b.box(-240, 240, -40, -38, z-58.5-(PITCH-117)+2, z-60, 'cab2')
        for y, s_ in ((-333, -1), (240, 1)):                    # trim around the vent strip between two drawers
            zc = z-58.5-(PITCH-117)/2; o = rect(-268, zc-24, 268, zc+24); hh = [rect(-232+j*118, zc-13, -122+j*118, zc+13) for j in range(4)]; b.prism(o.difference(unary_union(hh)), y, y+s_*2, 'cab2'); [k.box(-268, 268, *sorted((y+s_*2, y+s_*9)), zc+t-2.2, zc+t+2.2, 'grey') for t in (-21, 21)]; [honey(b, h.bounds[0]-2, h.bounds[2]+2, h.bounds[1]-1, h.bounds[3]+1, 9, y+s_*.6, y+s_*1.4, 'mesh', .43) for h in hh]; [screw(k, x, y+s_*2, zc, 4.4, 'steel', 'y', s_) for x in (-256, 256)]
    c.part(A, 'Drawer slides and vent strips', b, 0, 'Each drawer runs on its own pair of slides.'); c.part(A, 'Steel trims and screws', k, .5)
    b = B()
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*(W-34), sy*(D-34); e = B(); e.lathe([(.01, 0), (24, 0), (25, 2), (25, 8), (22, 12), (10, 16), (9, 17), (9, 44), (.01, 44)], 'black_metal', n=36); b.join(e, Matrix.Translation((x, y, 0)) @ Matrix.Rotation(pi/2, 4, 'X')); b.cyl((x, y, 14), 6.5, Z0-10, 'steel', 'z', 24); b.cyl((x, y, 46), 15, 12, 'steel', 'z', 6)
            x, y = sx*(W-122), sy*(D-86); [b.cyl((x+o-9, y, 30), 30, 18, 'rubber', 'x', 40) for o in (-12, 12)]; b.cyl((x-24, y, 30), 13, 48, 'steel', 'x', 28); b.box(x-27, x+27, y-22, y+22, 62, Z0, 'black_metal'); [b.prism(Polygon([(y-20, 62), (y+20, 62), (y+10, 22), (y-10, 22)]), x+t-1.5, x+t+1.5, 'black_metal', 'x') for t in (-25.5, 25.5)]
    c.part(A, 'Feet and castors', b, .4, 'Roll it into place, then wind the feet down to take the weight.', recalc=True)
    # ================= side panels
    for sx, g in ((-1, 'Left side panel'), (1, 'Right side panel')):
        b = B(); zb, zt = Z(924), Z(89); ys = [-(D-74), -240, 240, D-74]
        for i in range(3): b.prism(rect(ys[i]+.9, zb, ys[i+1]-.9, zt), *sorted((sx*(W-2), sx*(W-5))), 'cab', 'x')
        b.prism(rect(ys[0], zb, ys[3], zt), *sorted((sx*(W-5), sx*(W-6.5))), 'cab2', 'x'); [b.prism(rect(y-7, zb+20, y+7, zt-20), *sorted((sx*(W-6.5), sx*(W-16))), 'cab2', 'x') for y in (-240, 240)]; b.prism(rect(ys[0]+30, Z(500)-10, ys[3]-30, Z(500)+10), *sorted((sx*(W-6.5), sx*(W-18))), 'cab2', 'x'); c.part(g, 'Side cover', b, .8, 'Lifts off for service. The ribs on the inside stop it rattling.')
        b = B()
        for y in (-445, 445):
            for z in (Z(223), Z(630)): b.prism(rrect(y-31, z-19, y+31, z+19, 3).difference(rrect(y-14, z-12, y+14, z+12, 2)), *sorted((sx*(W-2), sx*(W-.6))), 'black_metal', 'x'); b.prism(rrect(y-14, z-12, y+14, z+12, 2), *sorted((sx*(W-2), sx*(W-1.6))), 'black', 'x'); b.prism(rect(y-10, z-1, y+10, z+9), *sorted((sx*(W-1.6), sx*(W-.8))), 'gund', 'x')
        ringlathe(b, [(.01, 0), (17, 0), (17, 1.4), (15, 2.2), (9, 2.2), (9, 1), (.01, 1)], 'black_metal', (sx*(W-2), 0, Z(108)), sx, 40, 'x'); ringlathe(b, [(.01, 0), (8.6, 0), (8.6, 1.8), (.01, 1.8)], 'steel', (sx*(W-2), 0, Z(108)), sx, 30, 'x'); b.box(*sorted((sx*(W-.2), sx*(W))), -1, 1, Z(108)-5, Z(108)+5, 'black'); [screw(b, sx*(W-2), y, z, 3.4, 'gunscrew', 'x', sx) for y in (-228, 228) for z in np.linspace(zb+80, zt-80, 7)]
        c.part(g, 'Latches and lock', b, 0, 'Slide latches at the edges and a key lock at the top.', recalc=True)
    door(c, 'Front doors', -1, True); door(c, 'Rear doors', 1, False)
    # ================= roof (flat group: local z runs to the rear, local y = -height)
    b = B(); t = -Z1; rf = rrect(-W, -D, W, D, 6); cp = [(TX(424), TY(216), 'blue'), (TX(600), TY(216), 'red')]; br = [(304, 735, 494, 825), (531, 735, 721, 825)]; brh = [rect(TX(a+11), TY(f-13), TX(e-11), TY(d+11)) for a, d, e, f in br]
    ho = unary_union([circ(x, z, 26, 40) for x, z, _ in cp]+brh); b.prism(rf.buffer(-7).difference(ho), t, t+5, 'cab'); b.prism(rf.difference(rf.buffer(-7)), t+2.5, t+46, 'cab'); b.prism(rf.buffer(-7).difference(ho), t+5, t+6.5, 'cab2')
    b.prism(rect(TX(310), TY(262), TX(714), TY(168)).difference(unary_union([circ(x, z, 26, 40) for x, z, _ in cp])).buffer(0), t-1.5, t, 'cab'); [b.prism(rect(TX(a), TY(f), TX(e), TY(d)), t-1.5, t, 'cab') for a, e in ((247, 297), (727, 777)) for d, f in ((274, 420), (584, 731))]; [b.prism(rect(TX(a), TY(f), TX(e), TY(d)).difference(h), t-5, t, 'black_metal') for (a, d, e, f), h in zip(br, brh)]; c.part(O, 'Roof panel', b, .8, 'Pipes and cables all enter from above.')
    b = B()
    for sy in (-1, 1):
        for x0 in (-335, 145):
            for i in range(27): b.box(x0+i*7.2, x0+i*7.2+3.6, t+14, t+32, sy*(D-.2), sy*(D+.3), 'black') if sy > 0 else b.box(x0+i*7.2, x0+i*7.2+3.6, t+14, t+32, -(D+.3), -(D-.2), 'black')
    for sx in (-1, 1): [b.prism(Polygon([(t+32, -225+i*13), (t+32, -220+i*13), (t+14, -211+i*13), (t+14, -216+i*13)]), *sorted((sx*(W-.2), sx*(W+.3))), 'black', 'x') for i in range(34)]
    c.part(O, 'Vent slots', b, 0)
    b = B(); r = random.Random(3)
    for h in brh:
        x0, z0, x1, z1 = h.bounds; zm = (z0+z1)/2; n = 110
        for i in range(n):
            for s_ in (-1, 1): x = x0+(i+.5)*(x1-x0)/n; w = r.uniform(.7, 1.1); o = r.uniform(-1.4, 1.4); y = t+2+r.uniform(-1, 1); b.add([(x-w, y, zm+s_*44), (x+w, y, zm+s_*44), (x+w+o, y, zm+s_*1.2), (x-w+o, y, zm+s_*1.2)], [(0, 1, 2, 3)] if s_ < 0 else [(3, 2, 1, 0)], 'brushes')
        b.prism(h, t+8, t+9, 'black')
    c.part(O, 'Brush strips', b, 0, 'Bristles seal around the cables and keep dust out.')
    b = B()
    for x, z, col in cp:
        prim(b, circ(0, 0, 40, 64).difference(circ(0, 0, 20, 40)), 0, 4, col, (x, t-1.5, z), -1); prim(b, circ(0, 0, 36, 6).difference(circ(0, 0, 19, 40)), 4, 20, 'steel', (x, t-1.5, z), -1); ringlathe(b, [(16, -40), (22, -40), (22, 26), (26, 28), (26, 38), (22, 40), (22, 52), (25, 54), (25, 62), (22, 64), (17, 64), (16, 62), (16, -40)], 'nickel', (x, t-1.5, z), -1, 56); ringlathe(b, [(.01, 20), (16, 20), (16, 24), (7, 24), (6, 48), (4, 50), (.01, 50)], 'steel', (x, t-1.5, z), -1, 32)
    c.part(O, 'Main coolant couplings', b, 0, 'The whole cabinet is cooled through these two connections.', recalc=True)
    b = B()
    for x, z in ((258, 157), (765, 157), (258, 865), (765, 865)):
        e = B(); e.lathe([(18+4.6*cos(a*pi/6), 4.6*sin(a*pi/6)) for a in range(13)], 'gund', n=40); b.join(e, Matrix.Translation((TX(x), t-32, TY(z))) @ Matrix.Rotation(pi/2, 4, 'Z')); ringlathe(b, [(.01, 0), (15, 0), (15, 5), (8, 9), (6, 16), (.01, 16)], 'gund', (TX(x), t, TY(z)), -1, 32)
    c.part(O, 'Lifting eyes', b, 0, 'A crane hooks on here.', recalc=True)
    b = B(); pts = [(348, 176), (512, 176), (676, 176), (317, 215), (707, 215), (348, 255), (512, 255), (676, 255), (271, 281), (752, 281), (271, 415), (752, 415), (271, 591), (752, 591), (271, 725), (752, 725)]; [flatscrew(b, TX(x), t-1.5, TY(z), 4.4) for x, z in pts]; [flatscrew(b, TX(x), t, TY(z), 4.4) for x, z in ((292, 158), (732, 158), (259, 203), (765, 203), (265, 511), (759, 511), (259, 819), (765, 819), (292, 863), (732, 863))]; [flatscrew(b, TX(x), t-5, TY(z), 4) for x0, y0, x1, y1 in br for x in (x0+4, x1-4) for z in (y0+5, y1-5)]; c.part(O, 'Roof screws', b, 0, recalc=True)
    # ================= network panels, front and rear faces
    g = 'Network panels'; b, k, p = B(), B(), B()
    for y, s_ in ((-333, -1), (240, 1)):
        f = lambda a, e: sorted((y+s_*a, y+s_*e)); rows = [(92, 107.3), (108, 126.3), (127, 142.3), (143, 159.4), (181.6, 198.3), (199, 215.4), (240.6, 251.4), (277.6, 293.3), (294, 311), (871, 887.3), (888, 908.3), (909, 924)]
        for a, e in rows: b.box(-268, 268, *f(0, 2.4), Z(e), Z(a), 'cab2'); [b.box(x-6, x+6, *f(2.4, 2.8), (Z(a)+Z(e))/2-3, (Z(a)+Z(e))/2+3, 'black') for x in (-256, 256)]
        for a, e, kind in ((160, 181, 0), (216, 240, 1), (252, 277, 1)):
            b.box(-268, 268, *f(0, 2.4), Z(e), Z(a), 'cab2'); zm = (Z(a)+Z(e))/2
            for q in range(4):
                for i in range(6):
                    x = -230+q*119+i*17.2+8
                    for zz in ((0,) if kind == 0 else (-12, 12)): k.box(x-7.6, x+7.6, *f(2.4, 7), zm+zz-8.5, zm+zz+8.5, 'grey' if kind == 0 else 'jack'); k.box(x-5.4, x+5.4, *f(7, 7.2), zm+zz-6, zm+zz+4.5, 'black'); [p.box(x-3.6+j*1.2, x-3+j*1.2, *f(7.2, 7.4), zm+zz+1, zm+zz+4, 'gold') for j in range(7)]
                if kind: p.prism(line([(-230+q*119-6, zm-26), (-230+q*119-6, zm-34), (-230+q*119+4, zm-34)], 6), *f(2.4, 34), 'black_metal'); p.prism(rect(-230+q*119-9, zm-26, -230+q*119-3, zm+24), *f(2.4, 6), 'black_metal')
    c.part(g, 'Panels', b, .5, 'Blank panels close the empty space so air goes where it is needed.'); c.part(g, 'Network sockets', k, .3, 'Management network connections. Port count follows the photo.'); c.part(g, 'Contacts and cable rings', p, 0)
    # ================= coolant pipes
    g = 'Coolant pipes'; zt, zb = Z(150), Z(880); b, v = B(), B()
    for sx, col in ((1, 'blue'), (-1, 'red')):
        x = sx*MX; b.cyl((x, MY, zb), 16, zt-zb, 'steel', 'z', 48); [ringlathe(b, [(.01, 0), (19, 0), (20, 1), (20, 16), (19, 17), (.01, 17)], 'nickel', (x, MY, z), d, 40, 'z') for z, d in ((zt, 1), (zb, -1))]
        for i in range(8):
            z = drawer_z(i)+Z(0)-Z(40); prim(v, rrect(-20, -17, 20, 17, 7), -26, 26, col, (x, MY, z), 1, 'z'); prim(v, rrect(-13, -12, 13, 12, 6), -40, 40, col, (x, MY, z), 1, 'z'); ringlathe(v, [(.01, 0), (11, 0), (11, 6), (7, 8), (7, 12), (.01, 12)], 'nickel', (x, MY+17, z), 1, 28); v.box(x-4, x+4, MY+29, MY+33, z-26, z+8, col); zo = z-88
            ringlathe(b, [(17, -9), (20, -9), (20, 9), (17, 9), (17, -9)], 'nickel', (x, MY, zo), 1, 36, 'z'); ringlathe(b, [(.01, 14), (10, 14), (10, 24), (8, 26), (8, 34), (.01, 34)], 'nickel', (x, MY, zo), -sx, 28, 'x')
        for zc in (Z(260), Z(560), Z(840)): b.box(*sorted((x+sx*10, sx*(W-34))), MY-4, MY+4, zc-10, zc+10, 'cab2'); ringlathe(b, [(16.2, -6), (22, -6), (22, 6), (16.2, 6), (16.2, -6)], 'cab2', (x, MY, zc), 1, 36, 'z')
    c.part(g, 'Main coolant pipes', b, 0, 'One pipe feeds cool liquid to all eight drawers and the other collects the warm liquid.', recalc=True); c.part(g, 'Shut-off valves', v, .8, 'One drawer can be removed without stopping the rest.', recalc=True)
    yr = DRAWER_Y+324; f = B()
    for i in range(8):
        z = drawer_z(i); zo = z+(Z(0)-Z(40))-88; cx = 347*540/922
        for col, sx, zc in (('supply', 1, z+42*540/922), ('return', -1, z-44*540/922)):
            ringlathe(f, [(9, 30), (14.6, 30), (15.2, 31), (15.2, 52), (14, 53), (14, 58), (11, 60), (11, 74), (8, 75), (8, 30), (9, 30)], 'nickel', (cx, yr, zc), 1, 40)
            path = [(cx, yr+72, zc), (cx, yr+92, zc), (cx+30, yr+112, zc), (MX-34, MY, zo)] if sx > 0 else [(cx, yr+72, zc), (cx-6, yr+88, zc), (cx-50, yr+97, zc-6), (-150, yr+97, zc-6), (-MX+60, yr+106, zo+4), (-MX+34, MY, zo)]
            c.tube(g, f'Drawer {i+1} {col} hose', path, 8, 'hose', 'Steel braid stops the hose from swelling under pressure.', res=10)
    c.part(g, 'Hose couplings', f, 0, 'Click on and off without spilling.', recalc=True)
    for x, sx, n_ in ((TX(424), 1, 'Supply'), (TX(600), -1, 'Return')): y = TY(216); o = 0 if sx > 0 else -34; c.tube(g, f'{n_} hose from the roof', [(x, y, Z1-44), (x, y, Z1-74+o*.5), (x+sx*60, y-4, Z1-104+o), (sx*(MX-60), MY+2, Z1-104+o), (sx*MX, MY, Z1-150+o*.5), (sx*MX, MY, zt+12)], 14, 'hose', 'Carries coolant from the roof connection.', res=12)
    # ================= copper power bar
    g = 'Copper power bar'; bx = -24*S; by = yr+122; b, k, m = B(), B(), B(); b.box(bx-21, bx+21, by, by+9, Z(893), Z(124), 'cu')
    for z in (Z(138), Z(880)): ringlathe(k, [(.01, -52), (34, -52), (34, -44), (24, -40), (20, -30), (26, -26), (20, -20), (26, -14), (20, -8), (24, 0), (.01, 0)], 'seal', (bx, by, z), 1, 40); ringlathe(m, [(.01, 0), (11, 0), (11, 5), (.01, 5)], 'steel', (bx, by+9, z), 1, 6)
    for i in range(8):
        z = drawer_z(i); px = (512-868)*540/922
        for dz in (22, -24): b.box(bx-26, bx+26, by+9, by+15, z+dz-15, z+dz+15, 'cu'); [b.box(*sorted((bx+t*21.2, bx+t*26)), by-3, by+9, z+dz-15, z+dz+15, 'cu') for t in (-1, 1)]; ringlathe(m, [(.01, 0), (9, 0), (9, 5.5), (.01, 5.5)], 'steel', (bx, by+15, z+dz), 1, 6)
        b.box(px-13, bx+20, by-9, by-.2, z+9, z+35, 'cu'); b.box(px-13, px-4, yr+20, by-9, z+9, z+35, 'cu'); k.prism(rrect(px-20, z-36, px+20, z+36, 4), yr+9.5, yr+30, 'black'); b.box(px-13, px+13, yr+30, yr+38, z+9, z+35, 'cu')
    c.part(g, 'Busbar and taps', b, .8, 'One solid copper bar powers all eight drawers. A cable for this much current would be too thick to bend.'); c.part(g, 'Insulators and plugs', k, .4, 'Keep the live copper away from the steel frame.', recalc=True); c.part(g, 'Bolts', m, .3, 'Bolted joints carry the current from the bar to each tap.', recalc=True)
    return c
