"""Vera Rubin NVL72 rack: frame, power shelves, coolant manifolds, bus bars and the copper NVLink spine. Traced from the rack photos; origin on the floor under the middle."""
from common import *
S = 600/290; X, Z = (lambda p: (p-512)*S), (lambda p: (972-p)*S)      # front and rear photos: 290 px = 600 mm
K = 600/391; TX = lambda p: (p-511.5)*K; TY = lambda p: (520-p)*(748/744)  # roof photo, fitted to the depth of the side and three-quarter photos
SY = lambda p: (p-508)*S                                   # right side photo: front edge 327 px, rear edge 689 px
W, D, Z0, Z1 = 300, 374, Z(950), Z(52); PITCH = 24.04*S
TY0 = -D+262.7+2                                           # tray origin, so tray fronts sit level with the frame
def row(i): return Z(178.6+24.04*(i+.5))                   # 27 rows from the top: 9 compute, 9 switch, 9 compute
RB = TY0+262.7                                             # tray rear plane
def R(x0, y0, x1, y1, r=0): a = sorted((X(x0), X(x1))); return rrect(a[0], Z(y1), a[1], Z(y0), r) if r else rect(a[0], Z(y1), a[1], Z(y0))
def FX(c_): return (c_/4+360-512)*S
def FZ(c_): return Z(45+c_/4)
def shelf(c, g, idx, z0, z1):
    """power shelf, front (dark) and rear (steel) faces, both read from the 4x crops"""
    zc, hh = (z0+z1)/2, (z1-z0)/2; y0, y1 = -D+34, RB+18; b = B(); b.box(FX(185), FX(1032), y0+3, y1-3, z0+.6, z1-.6, 'grey')
    q = lambda c_: zc+hh-(c_-155)/182*2*hh                 # crop rows 155..337
    for rear in (0, 1):
        y, d = (y1, 1) if rear else (y0, -1); mm = 'grey' if rear else 'blk'; fx = (lambda x: -FX(x)) if False else FX; mk = [(188, 360), (450, 768), (776, 952)]
        b.prism(rect(FX(185), z0+.6, FX(1032), z1-.6), *sorted((y-d*3, y-d*2.4)), 'black')
        for a, e in mk:
            p = rect(fx(a), z0+.8, fx(e), z1-.8); hub = circ((fx(a)+fx(e))/2, zc, 17, 28) if e-a < 200 and not rear else Polygon(); cr = unary_union([rect(*bb).buffer(0) for bb in ((fx(a), z0, fx(a)+9, z0+9), (fx(e)-9, z0, fx(e), z0+9), (fx(a), z1-9, fx(a)+9, z1), (fx(e)-9, z1-9, fx(e), z1))]); sqmesh(p, (fx(a)+3.4, z0+4, fx(e)-3.4, z1-4), 5.2, 3.8, unary_union([cr]), b, y, y-d*1.2, mm)
            if not hub.is_empty: b.prism(hub, *sorted((y-d*1.6, y-d*1.3)), 'mesh')
            [screw(b, u, y, v, 2.6, 'steel' if rear else 'gunscrew', 'y', d) for u in (fx(a)+5, fx(e)-5) for v in (z0+5.5, z1-5.5)]
        for a, e in ((366, 442), (958, 1030)):
            b.prism(rect(fx(a), z0+.8, fx(e), z1-.8), *sorted((y, y-d*2)), mm); xm = (fx(a)+fx(e))/2; g_ = cham(xm-11, q(322), xm+11, q(255), 5); b.prism(outline(g_.buffer(2), 2), *sorted((y, y+d*1.4)), 'black'); b.prism(g_, *sorted((y+d*.1, y+d*.2)), 'black'); [b.box(xm+o-.9, xm+o+.9, *sorted((y+d*.2, y+d*1.6)), q(290+t)-3, q(290+t)+3, 'nickel') for o, t in ((-5, -8), (5, -8), (0, 10))]
            [b.cyl((xm+o, y, q(188)), 2.2, d*.7, m_, n=16) for o, m_ in ((-7, 'gled'), (4, 'aled' if rear else 'silk'))]; [b.box(xm+o-3, xm+o+3, *sorted((y, y+d*.5)), q(222+t)-1.6, q(222+t)+1.6, 'silk' if t else 'dark') for o in (-7, 1, 8) for t in (0, 10)]
            if not rear: hx = fx(a)-3.; b.prism(rect(hx-2, q(318), hx+2, q(168)), y-20, y-16, 'gunscrew'); [b.box(hx-2, hx+2, y-20, y, q(v)-3, q(v)+3, 'gunscrew') for v in (172, 314)]
    [b.box(*sorted((sx*abs(FX(185)), sx*(X(640)-4))), y0-1, y0+2, z0+.6, z1-.6, 'cab2') for sx in (-1, 1)]; [flatscrew(b, sx*(abs(FX(150))-6), y0-1, zc+t, 4.4, 'gunscrew') for sx in (-1, 1) for t in (-26, 26)]
    c.part(g, f'Power shelf {idx}', b, 0, 'Turns the building supply into the high-current feed for the bus bars. The interior is not modelled.')
def side(right):
    """one side of the rack: upper and lower lift-off covers"""
    c = Comp('SIDER' if right else 'SIDEL', ('Right' if right else 'Left')+' side covers'); sx = 1 if right else -1; g = 'Covers'; c.group(g, (sx*200, 0, 0)); c.groups[g]['shell'] = 1; a = lambda u, v: sorted((sx*(W-u), sx*(W-v))); b, k, s = B(), B(), B(); yy = (lambda p: SY(p)) if right else (lambda p: -SY(p)-0)
    for zt, zb, ribs, lt in ((70, 491, (125, 436), 166), (510, 932, (565, 876), 606)):
        z1, z0 = Z(zt), Z(zb); y0, y1 = SY(377), SY(647); b.prism(rect(y0+1, z0+1, y1-1, z1-1), *a(1, 3), 'cab', 'x'); b.prism(outline(rect(y0+2, z0+2, y1-2, z1-2), 14), *a(3, 14), 'cab2', 'x')
        if right: [b.prism(rrect(y0+24, Z(q)-15, y1-24, Z(q)+15, 5), *a(-.8, 1), 'cab', 'x') for q in ribs]; pts = [(391, lt), (632, lt)]
        else: [k.box(*a(.5, 1), -SY(p)-.7 if False else SY(p)-.7, SY(p)+.7, z0+2, z1-2, 'black') for p in (439, 585)]; pts = [(393, lt+18), (630, lt+18), (452, zt+22), (571, zt+22)]
        for p, q in pts: u = SY(p); v = Z(q); tall = q == zt+22; w_, h_ = (12, 22) if tall else (18, 12); k.prism(outline(rrect(u-w_, v-h_, u+w_, v+h_, 3), 3), *a(-.8, 1), 'black_metal', 'x'); k.prism(rrect(u-w_+4, v-h_+4, u+w_-4, v+h_-4, 1.5), *a(.6, 1), 'black', 'x'); k.prism(rect(u-6, v-1, u+6, v+5), *a(0, .8), 'gund', 'x')
        [screw(k, sx*(W-1), SY(p), Z(q), 3, 'gunscrew', 'x', sx) for p in (384, 640) for q in (zt+8, zb-8)]
    c.part(g, 'Side covers', b, .8, 'Lift off to reach the inside.'); c.part(g, 'Latches and seams', k, 0, 'Slide latches release the covers.', recalc=True); return c

def rack():
    c = Comp('RACK', 'Frame, power and cooling'); A = 'Frame'; c.group(A); O = 'Roof'; c.group(O, (0, 0, 200), .3, 1, rot=FLAT); c.groups[O]['shell'] = 1; PW = 'Power shelves'; c.group(PW, (0, -480, 0), .2, .8); RP = 'Rear coolant plates'; c.group(RP, (0, 340, 0), .2, .95); SP = 'NVLink copper spine'; c.group(SP, (0, 800, 0), .1, .9); BU = 'Bus bars'; c.group(BU, (0, 1140, 0), .05, .85); MA = 'Coolant manifolds'; c.group(MA, (0, 1420, 0), 0, .8); RL = 'Slide rails'; c.group(RL)
    # ================= frame
    pf, pr = 18*S, 18*S; b = B(); dF, dR = SY(377), SY(647)
    for sx in (-1, 1):
        s = lambda u, v: sorted((sx*(W-u), sx*(W-v))); b.box(*s(0, pf), -D, -D+3, Z0, Z1-44, 'cab'); b.box(*s(0, 3), -D+3, dF, Z0, Z1-3, 'cab'); b.box(*s(pf-3, pf), -D+3, -D+60, Z0, Z1-44, 'cab2'); b.box(*s(0, pr), D-3, D, Z0, Z1-44, 'cab'); b.box(*s(0, 3), dR, D-3, Z0, Z1-3, 'cab'); b.box(*s(pr-3, pr), D-60, D-3, Z0, Z1-44, 'cab2')
        for z0, z1 in ((Z1-39, Z1-3), (Z(510), Z(491)), (Z0, Z(932))): b.box(*s(0, 3), dF, dR, z0, z1, 'cab'); b.box(*s(3, 24), dF, dR, z0, z0+3, 'cab2')
    c.part(A, 'Corner posts and side beams', b, 1, 'Folded steel that carries well over a tonne of equipment.')
    b = B()
    for y in (-D, D-3): b.box(-W, W, y, y+3, Z1-44, Z1-1, 'cab'); b.box(-W, W, y, y+3, Z0, Z(931), 'cab')
    b.box(-W+3, W-3, -D+3, D-3, Z0+2, Z0+5, 'cab2'); b.box(-W+3, W-3, -D+3, -D+40, Z1-47, Z1-44, 'cab2'); b.box(-W+3, W-3, D-40, D-3, Z1-47, Z1-44, 'cab2'); c.part(A, 'Top and bottom rails', b, 1.2, 'Tie the four posts together.')
    b = B(); hz = np.arange(Z(925), Z(78), 24.85)
    for sx in (-1, 1):
        for y in (-D+22, RB+30): x0, x1 = sorted((sx*246, sx*(W-pf+1))); g_ = rect(x0, Z(930), x1, Z(74)); hs = [rect(sx*254-3.4, z-3.4, sx*254+3.4, z+3.4) for z in hz]; b.prism(g_.difference(unary_union(hs)), y, y+2.4, 'cab2'); b.box(*sorted((sx*(W-pf), sx*(W-pf+2.4))), y, y+44, Z(930), Z(74), 'cab2'); [b.box(sx*(W-pf)-1*sx-.4, sx*(W-pf)-1*sx+.4, y+18, y+30, z-4, z+4, 'dark') for z in hz[::2]]
    c.part(A, 'Mounting rails', b, 0, 'Square holes set the height of every tray.')
    b = B()
    for sx in (-1, 1):
        for y, d in ((-D, -1), (D, 1)): [flatscrew(b, sx*abs(X(376)), y, Z(q), r_, 'gunscrew', d) for q, r_ in ((59, 2.4), (69, 2.4), (94, 2.4), (108, 2.4), (152.5, 4.2), (169.5, 4.2), (830, 4.2), (848, 4.2), (893, 2.4), (907, 2.4), (938, 2.4))]; b.box(sx*abs(X(376))-3.5, sx*abs(X(376))+3.5, *sorted((y, y+d*.3)), Z(523), Z(509), 'black')
        for p in (336, 366, 656, 679): [screw(b, sx*W, SY(p), Z(q), 3.4 if q in (153, 170, 830, 848) else 2.2, 'gunscrew', 'x', sx) for q in ((94, 108, 893, 907) if p in (366, 656) else (94, 108, 153, 170, 830, 848, 893, 907))]
    c.part(A, 'Frame bolts', b, 0, recalc=True); b = B(); t = B()
    for sx in (-1, 1):
        for y in (SY(340), SY(674)): x = sx*abs(X(379)); ringlathe(b, [(.01, 0), (18, 0), (19, 2), (18, 8), (9, 12), (.01, 12)], 'black_metal', (x, y, 0), 1, 36, 'z'); b.cyl((x, y, 11), 6, Z0-11, 'steel', 'z', 24); b.cyl((x, y, Z0-10), 13, 10, 'black_metal', 'z', 6)
        for y in (SY(381), SY(642)):
            x = sx*abs(X(411)); [t.cyl((x+o-8, y, 27), 27, 16, 'rubber', 'x', 40) for o in (-13, 13)]; b.cyl((x-24, y, 27), 11, 48, 'steel', 'x', 24); b.box(x-30, x+30, y-22, y+22, Z0-6, Z0, 'black_metal'); [b.prism(Polygon([(y-21, Z0-5), (y+21, Z0-5), (y+10, 18), (y-10, 18)]), x+q-1.5, x+q+1.5, 'black_metal', 'x') for q in (-26, 26)]
    c.part(A, 'Feet and castors', b, .4, 'Roll it into place, then wind the feet down.', recalc=True); c.part(A, 'Castor wheels', t, 1.6)
    # ================= slide rails
    b = B()
    for i in range(27):
        for sx in (-1, 1): z = row(i); s = lambda u, v: sorted((sx*u, sx*v)); b.box(*s(222.4, 223.8), -D+26, RB+28, z-13.5, z+13.5, 'grey'); b.box(*s(219.6, 222.4), -D+26, RB+28, z+12.3, z+13.5, 'grey'); b.box(*s(219.6, 222.4), -D+26, RB+28, z-13.5, z-12.3, 'grey'); [b.box(*s(223.8, 246), y, y+3, z-9, z+9, 'grey') for y in (-D+26, RB+26)]; [b.cyl((sx*222.3, y, z), 2.4, -sx*.9, 'steel', 'x', 14) for y in (-300, -180, -60, 60, 120)]
    c.part(RL, 'Slide rails', b, 0, 'One pair for each of the 27 trays.')
    # ================= power shelves
    for i, (a, e) in enumerate(((83, 130.6), (130.8, 178), (827.5, 875), (875.2, 922.5))): shelf(c, PW, i+1, Z(e), Z(a))
    # ================= rear coolant plates: steel box per row, elbows and service ports
    y = RB+58; b, k, v = B(), B(), B()
    for i in range(27):
        z = row(i)
        for sx in (-1, 1):
            a = lambda u, w_: sorted((sx*u, sx*w_)); x0, x1 = a(80, 219); hole = circ(sx*188, z, 22, 32); b.prism(rect(x0, z-23.6, x1, z+23.6), y-1.6, y, 'grey'); b.prism(rect(x0, z-23.6, x1, z+23.6).difference(rect(x0+1.4, z-22.2, x1-1.4, z+22.2)), y-26, y-1.6, 'grey'); b.cyl((sx*188, y-24, z), 13, 23, 'black', n=28); b.box(sx*128-3, sx*128+3, y, y+.3, z+19.5, z+21.5, 'dark')
            for p in (118, 91): x = sx*p; ringlathe(v, [(.01, 0), (10.4, 0), (10.4, 1.4), (9.4, 2.4), (7.2, 2.4), (6.6, 6), (5, 6), (5, 2), (.01, 2)], 'nickel', (x, y, z+1), 1, 20); [v.cyl((x+8.3*cos(q), y+2.4, z+1+8.3*sin(q)), 1.1, .5, 'dark', n=6) for q in np.arange(0, 6.2, 2*pi/5)]
            xe = sx*150; ringlathe(k, [(.01, 0), (13.5, 0), (13.5, 3), (10, 4), (10, 14), (.01, 14)], 'nickel', (xe, y, z+2), 1, 32); e = B(); m = 10
            for q in range(m+1):                            # smooth elbow from the plate to the side
                t = q/m*pi/2; ce = (sx*12*(1-cos(t)), 12*sin(t)); [e.v.append((xe+ce[0]+9.6*cos(u)*(-cos(t))*sx*-1*-1, y+14+ce[1]+9.6*cos(u)*sin(t), z+2+9.6*sin(u))) for u in np.arange(20)*2*pi/20]
            for q in range(m):
                for u in range(20): e.f.append((q*20+u, q*20+(u+1) % 20, (q+1)*20+(u+1) % 20, (q+1)*20+u)); e.m.append(0)
            e.k = ['nickel']; k.join(e); o = (xe+sx*12, y+26, z+2); ringlathe(k, [(.01, 0), (10.6, 0), (10.6, 12), (.01, 12)], 'nickel', o, sx, 32, 'x'); prim(k, circ(0, 0, 13, 6), 12, 24, 'nickel', o, sx, 'x'); ringlathe(k, [(.01, 24), (9, 24), (9, 27), (10.6, 28), (10.6, 33), (9, 34), (9, 38), (.01, 38)], 'steel', o, sx, 32, 'x')
    c.part(RP, 'Rear plates', b, .2, 'Each tray slides on to one of these. Water connects by itself.', seg=1); c.part(RP, 'Quick-connect elbows', k, 0, 'Join each tray to the main coolant pipes.', recalc=True); c.part(RP, 'Service ports', v, 0, 'For filling, draining and testing.', recalc=True)
    # ================= manifolds
    xm, ym = 238, y+26; b, k = B(), B()
    for sx in (-1, 1):
        zt, zb = Z(165), Z(842); b.cyl((sx*xm, ym, zb), 12.4, zt-zb, 'steel', 'z', 48)
        for z, d in ((zt, 1), (zb, -1)): ringlathe(k, [(.01, 0), (15, 0), (15, 14), (13, 16), (13, 34), (14.4, 35), (14.4, 40), (12, 41), (.01, 41)], 'nickel', (sx*xm, ym, z), d, 40, 'z')
        for i in range(27): z = row(i)+2; ringlathe(k, [(9, 9), (9, 27), (12, 28), (12, 37), (7, 37), (7, 31), (.01, 31)], 'nickel', (sx*(xm+0), ym, z), -sx, 24, 'x'); ringlathe(k, [(12.2, -7), (14.4, -7), (14.4, 7), (12.2, 7), (12.2, -7)], 'nickel', (sx*xm, ym, z), 1, 32, 'z')
        for z in (Z(215), Z(383), Z(622), Z(790)): b.box(*sorted((sx*(xm-4), sx*(W-pf+2))), ym+8, ym+14, z-10, z+10, 'black_metal'); ringlathe(b, [(12.6, -9), (18, -9), (18, 9), (12.6, 9), (12.6, -9)], 'black_metal', (sx*xm, ym, z), 1, 36, 'z')
        n_ = 'Supply' if sx < 0 else 'Return'
        for z, d in ((zt+40, 1), (zb-40, -1)): c.tube(MA, f'{n_} {"upper" if d > 0 else "lower"} elbow', bent([(sx*xm, ym, z-d*4), (sx*xm, ym, z+d*20), (sx*xm, D+6, z+d*20)], 18), 10.5, 'steel', 'Leads out of the back of the rack.'); ringlathe(k, [(9, 0), (24, 0), (24, 7), (13, 8), (13, 18), (24, 19), (24, 26), (9, 26), (9, 0)], 'black_metal', (sx*xm, D-2, z+d*20), 1, 40)
    c.part(MA, 'Coolant manifolds', b, 0, 'One pipe feeds cool liquid to all 27 trays, the other collects the warm liquid.', recalc=True); c.part(MA, 'Manifold couplings', k, 0, 'One branch for every tray.', recalc=True)
    # ================= bus bars
    b, k = B(), B(); yb = y+3
    for sx in (-1, 1):
        x0, x1 = sorted((sx*70.5, sx*80)); b.box(x0, x1, yb, yb+20, Z(852), Z(154), 'cu'); [k.cyl((sx*75.2, yb+20, row(i)+PITCH/2-3), 2, .6, 'black', n=12) for i in range(27)]
        for z0, z1, s_ in ((Z(166), Z(103), 1), (Z(903), Z(840), -1)):
            a, e = sorted((sx*46, sx*80)); zm = (z0+z1)/2; b.prism(Polygon([(yb, z0), (yb+27, z0), (yb+27, zm-6), (yb+20, zm+4), (yb+20, z1), (yb+13, z1), (yb+13, zm+2), (yb+20, zm-8), (yb+20, z0+34), (yb, z0+34)] if s_ > 0 else [(yb, z1), (yb+27, z1), (yb+27, zm+6), (yb+20, zm-4), (yb+20, z0), (yb+13, z0), (yb+13, zm-2), (yb+20, zm+8), (yb+20, z1-34), (yb, z1-34)]), a, e, 'cu', 'x')
            for u in ((a+e)/2-7.5, (a+e)/2+7.5):
                for f in (.1, .26, .76, .92): zz = z0+(z1-z0)*(f if s_ > 0 else 1-f); prim(k, circ(0, 0, 6, 6), 0, 5, 'steel', (u, yb+(27 if f < .5 else 20), zz)); k.cyl((u, yb+(32 if f < .5 else 25), zz), 3.6, 3, 'steel', n=16)
        for zc, _ in ((Z(131), 0), (Z(875), 0)):            # straps that join the shelves in pairs
            x = sx*137; b.box(x-16, x+16, RB+20, RB+27, zc-46, zc+46, 'cu'); b.prism(rrect(x-14, zc-68, x+14, zc+68, 13), RB+18.2, RB+20, 'grey'); [prim(k, circ(0, 0, 5.6, 6), 0, 5, 'steel', (x, RB+27, zc+t)) for t in (-33, -18, 18, 33)]
    c.part(BU, 'Copper bus bars', b, .8, 'Solid copper. Carry the power for every tray down the back of the rack.'); c.part(BU, 'Bus bar bolts', k, 0, recalc=True)
    # ================= spine
    y0 = RB+34; zt, zb = Z(172), Z(832); bx = (-120, zb, 120, zt); im = art(*bx, dict(base=(18, 48, 36), pour=(22, 58, 44), tr=(32, 76, 58), via=(110, 104, 70), silk=(150, 160, 150)), 61, 1.6, [], [], [], 300, 0); mat('spb', 'Spine board', (18, 48, 36), 0, .45, tex=img('spine_art', im), uv=lambda p, n: ((p[0]-bx[0])/(bx[2]-bx[0]), (p[2]-bx[1])/(bx[3]-bx[1]))); b, k, wr, o_ = B(), B(), B(), B()
    pl = rect(*bx); b.prism(pl.difference(unary_union([])), y0, y0+3, 'spb'); R_ = random.Random(2)
    for i in range(27):
        z = row(i); b.box(-69, 69, y0+3, y0+24, z-20.5, z+20.5, 'black'); [b.box(-69+j*3.45, -67.6+j*3.45, y0+24, y0+25.6, z-19, z+18, 'blk2') for j in range(40) if (j*3.45-69) % 24.4 < 8.4 or (j*3.45-69) % 24.4 > 15.6]
        for j in range(5): x = -48.8+j*24.4; k.box(x-3.4, x+3.4, y0+24, y0+26, z-12.5, z+13, 'cu'); [k.cyl((x, y0+26, z+t), 1, .4, 'dark', n=10) for t in (-9, 9)]
        for sx in (-1, 1): k.box(*sorted((sx*46, sx*66)), y0+22, y0+28, z-24.4, z-22, 'nickel'); b.box(*sorted((sx*2, sx*40)), y0+18, y0+27, z-24, z-21.4, 'blk')
        # front face: connector blocks on both edges and the copper looms that join them
        for sx in (-1, 1):
            b.box(*sorted((sx*104, sx*118)), y0-26, y0, z-21, z+21, 'black'); o_.box(*sorted((sx*101, sx*104)), y0-25, y0-1, z-20, z+20, 'cagef'); [k.box(*sorted((sx*118, sx*118.4)), y0-24+j*4, y0-22+j*4, z-19, z+19, 'gold') for j in range(6)]
            up = 1 if i > 13 else -1
            for j in range(14): zz = z-18+j*2.77; xi = sx*(18+(j % 7)*5.2+R_.uniform(-.5, .5)); yy = y0-8-(j//7)*6-(i % 3)*3.2; wire(wr, [(sx*101, y0-13, zz), (sx*84, y0-20-R_.uniform(0, 5), zz), (xi+sx*14, yy-3, zz+up*8), (xi, yy, z+up*30), (xi, yy, z+up*52)], 1.35, 'wirecu', 6, 11)
        if i % 3 == 1: o_.box(-62, 62, y0-26, y0-21, z-23, z-18, 'blk'); [o_.box(x-2, x+2, y0-26, y0, z-23, z-18, 'blk') for x in (-60, 0, 60)]
    for sx in (-1, 1):
        for q in range(7):
            for m in range(2): x = sx*(18+q*5.2); b_ = y0-7-m*6; wr.cyl((x, b_, zb+20), 2.1, zt-zb-40, 'wirecu', 'z', 8)
    for z in (zt-9, zb+3): [b.box(x-11, x+11, y0-9, y0, z, z+7, 'chip') for x in (-84, -58, -32, 32, 58, 84)]
    c.part(SP, 'Spine board and connectors', b, 0, 'Every tray plugs into this. Together with the trays it makes 72 GPUs behave like one.'); c.part(SP, 'Copper contacts', k, 0); c.part(SP, 'Copper cable looms', wr, 0, 'Copper instead of fibre: over a short distance it needs far less power. The number of strands is illustrative.'); c.part(SP, 'Cable clamps and shields', o_, .2)
    # ================= roof (flat group: local z to the rear, local y = -height)
    t = -Z1; b = B(); rf = rect(-W, -D, W, D); cu = [rrect(TX(p)-28, TY(q)-28, TX(p)+28, TY(q)+28, 5) for p in (352, 671) for q in (228, 800)]; hx = [rect(TX(p0), TY(q1), TX(p1), TY(q0)) for p0, p1, q0, q1 in ((340, 372, 294, 384), (652, 684, 294, 384), (340, 372, 644, 733), (652, 684, 644, 733), (426, 497, 289, 321), (526, 597, 289, 321))]; op = [circ(TX(434), TY(256), 17, 36), line([(TX(546), TY(256)), (TX(590), TY(256))], 38, 1)]
    sheet(b, rf.difference(unary_union(cu+hx+op)), t, t+2, 'cab'); b.prism(rf.difference(rf.buffer(-3)), t+2, t+5, 'cab'); pan = [(330, 383, 426, 601), (641, 694, 426, 601), (404, 618, 180, 231), (404, 522, 234, 276), (404, 618, 280, 331), (404, 618, 333, 653), (404, 618, 655, 858)]
    for p0, p1, q0, q1 in pan: g_ = rect(TX(p0), TY(q1), TX(p1), TY(q0)); sheet(b, g_.buffer(-1).difference(unary_union(hx+op)), t-1, t, 'cab')
    [b.prism(outline(g_.buffer(5, join_style=1), 4), t-1.4, t+.2, 'cab') for g_ in cu]; c.part(O, 'Roof panels', b, .5, 'Removable plates for cables and pipes.')
    b, k = B(), B(); [b.prism(line([(TX(430), TY(q)), (TX(594), TY(q))], 15, 1), t-3.4, t-.9, 'cab') for q in (391, 459, 526, 595, 811)]; [b.prism(line([(TX(p), TY(190)), (TX(p), TY(838))], 8, 1), t-2.2, t+.2, 'cab') for p in (395, 629)]; c.part(O, 'Pressed ribs', b, 1.2, 'Stiffen the roof.', seg=3)
    b = B(); [hexmesh(b, g_, 6.6, t+1, 'mesh', .44) for g_ in hx]; b.prism(unary_union(hx).buffer(3), t+7, t+8, 'black') if False else None; c.part(O, 'Roof vents', b, 0, 'Real hexagonal holes.')
    b = B()
    for p in (352, 671):
        for q in (228, 800):
            x, z = TX(p), TY(q); g_ = rrect(x-27.5, z-27.5, x+27.5, z+27.5, 5); b.prism(g_.difference(g_.buffer(-1.6)), t+1, t+34, 'black_metal'); b.prism(g_, t+33, t+34.6, 'black_metal'); ringlathe(b, [(.01, 0), (15, 0), (15, 4), (8, 7), (.01, 7)], 'gund', (x, t+33, z), -1, 28); e = B(); e.lathe([(12+3.6*cos(a*pi/6), 3.6*sin(a*pi/6)) for a in range(13)], 'gunscrew', n=32); b.join(e, Matrix.Translation((x, t+17, z)) @ Matrix.Rotation(pi/2, 4, 'Z')); [flatscrew(b, x+a*33, t-1.4, z+f*33, 2.6) for a in (-1, 1) for f in (-1, 1)]
    for p0, p1, q0, q1 in pan:
        for p in ((p0+p1)/2,) if p1-p0 < 60 else (p0+7, p1-7):
            for q in ((q0+7, q1-7) if q1-q0 < 260 else (q0+27, q0+160, q1-26)): flatscrew(b, TX(p), t-1, TY(q), 2.7)
    b.prism(outline(circ(TX(493), TY(256), 16, 32), .8), t-1.2, t-.9, 'black'); b.prism(outline(rect(TX(420), TY(215), TX(476), TY(189)), .8), t-1.2, t-.9, 'black'); c.part(O, 'Lifting points and screws', b, 0, 'A crane hooks on at the four corners.', recalc=True)
    return c
