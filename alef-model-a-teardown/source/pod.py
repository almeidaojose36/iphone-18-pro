"""Cabin pod: dark glass canopy, carbon tub, dashboard, yoke, screens, pedals, console. Exterior from the side, front and top photos, cockpit from the interior photo."""
from shape import *
from mech import eye, lz, lx, along, box_
_z = lambda G, y, x: float(G._at(G.P, np.array([float(y)]), np.array([G.top([(x, y)])[0][1]]))[0][2])
sb = lambda p, st=10: CAN.side(dense(p, st))                                                     # (y, z) on the car's left -> canopy domain
_bt = lambda y, x: CAN.top([(x, y)])[0][1]
YC = np.arange(-790., 951., 10.); WSP = 505.                                                     # half width of the big glass, read off the front and top photos
def _gx(y): return WSP*(1-abs((y-CY)/880.)**5)**.5
_g = np.array([(y, _bt(y, _gx(y))) for y in YC]); GLASS = Polygon(np.vstack([_g, (_g*[1, -1])[::-1]])).buffer(0).intersection(CANP.buffer(-30))
WG = Polygon(np.vstack([sb(spline(WINP, 12)), sb(PILL)])).buffer(0); WR_ = Polygon(sb(WINR)).buffer(-4).buffer(8).buffer(-4)
_e = CANP.buffer(.01); GULL = unary_union([WG.buffer(20, join_style=1), affinity.translate(WG, 0, -60).buffer(20)]).intersection(_e).difference(GLASS.buffer(9)).buffer(-8).buffer(8); GULL = max(polys(GULL), key=lambda q: q.area); _gb = GULL.bounds; GULL = unary_union([GULL, rect(_gb[0]+12, (_gb[1]+_gb[3])/2+40, _gb[2]-2, _gb[3]+900)]).intersection(_e).difference(GLASS.buffer(9)).buffer(-14).buffer(14); GULL = max(polys(GULL), key=lambda q: q.area)
WG = WG.intersection(GULL.buffer(-17)); WR_ = WR_.difference(GULL.buffer(14)).intersection(CANP.buffer(-26)); mirb = lambda p: affinity.scale(p, 1, -1, origin=(0, 0))
FR = unary_union([q for q in polys(CANP.difference(unary_union([GLASS, GULL.buffer(3), mirb(GULL).buffer(3), WR_, mirb(WR_)])).buffer(-3).buffer(3)) if q.area > 9000])
A_ = lambda y, z: inv(TUB, [(y, z)], (1, 2), tside)[0]
TD = Polygon(inv(TUB, dense([(-560, 1236), (-566, 1000), (-556, 800), (-470, 590), (-380, 500), (300, 500), (400, 560), (465, 760), (490, 1000), (500, 1236)], 16), (1, 2), tside)).buffer(-40).buffer(80).buffer(-40); TD = unary_union([TD, rect(TD.bounds[0]+30, -20, TD.bounds[2]-30, 120)])          # door opening in the tub
def _tubedge():
    a = np.arange(-TUB.half, TUB.half+1, 12.); P = TUB._at(TUB.P, a, np.full(len(a), 60.)); zt = np.interp(np.abs(P[:, 1]-CY), [0, 520, 800, 895], [1140, 1140, 1215, 1246])-6; b = [float(np.interp(-z, -TUB.P[np.argmin(abs(TUB.a-q)), :, 2], TUB.b)) for q, z in zip(a, zt)]; return a, np.array(b)
TA_, TB_ = _tubedge(); TUBP = Polygon(np.vstack([np.c_[TA_, TB_], [(TUB.half, TUB.b[-1]-1), (-TUB.half, TUB.b[-1]-1)]])).buffer(0)
flp = lambda p: affinity.scale(p, -1, 1, origin=(0, 0))
def hw(y, z, k=26.):
    """inner half width of the tub at height z"""
    zs = [q[0] for q in TZ][::-1]; a, b = np.interp(z, zs, [q[1] for q in TZ][::-1])-k, np.interp(z, zs, [q[2] for q in TZ][::-1])-k; return a*max(0., 1-abs((y-CY)/b)**2.7)**(1/2.7)
def pod():
    c = Comp('POD', 'Cabin pod'); G = c.group
    G('Canopy glass', (0, 0, 420), 0, .7)['shell'] = 1; G('Canopy frame', (0, 0, 250), .05, .8); G('Overhead panel', (0, 0, 120), .1, .8); G('Dashboard', (0, -330, 60), .1, .9); G('Screens', (0, -60, 230), .15, .95); G('Steering yoke', (0, 190, 90), .2, 1.); G('Centre console', (0, 0, 130), .2, .9); G('Pedals', (0, -520, -30), .2, .9); G('Carbon tub', (0, 0, -120), 0, .8); G('Floor', (0, 0, -10), .1, .9)
    # canopy
    s = Sheet(); panel(s, CAN, GLASS.buffer(-2), 'canglass', 5, cell=(26, 22), roll=1); place_sheet(c, 'Canopy glass', 'Windscreen and roof glass', s, 'One dark glass bubble runs from the nose of the cabin over the roof to the back.')
    def q(a): panel(a, CAN, WR_.buffer(-2), 'winglass', 5, cell=(22, 18), roll=.8)
    a, b = two(q); place_sheet(c, 'Canopy glass', 'Rear side glass, left', a, 'Small fixed window behind the door.'); place_sheet(c, 'Canopy glass', 'Rear side glass, right', b, 'Small fixed window behind the door.')
    s = Sheet(); panel(s, CAN, FR, 'canopy', 30, 'carbon', off=2, cell=(22, 18), roll=4); place_sheet(c, 'Canopy frame', 'Canopy frame', s, 'Gloss dark frame that holds the glass. Its curved arches show in the front and top photos.')
    s = Sheet(); ed = GLASS.buffer(10).difference(GLASS.buffer(-13)); panel(s, CAN, ed, 'gasket', 12, off=-6, cell=(24, 16), roll=.5); [panel(s, CAN, g.buffer(9).difference(g.buffer(-10)), 'gasket', 10, off=-6, cell=(24, 16), roll=.5) for g in (WR_, mirb(WR_))]; place_sheet(c, 'Canopy frame', 'Glass seals', s, 'Black rubber keeps water out.')
    s = Sheet(); bar = rect(-62, -999, 8, 999).intersection(GLASS.buffer(16)); panel(s, CAN, bar, 'canopy', 22, 'alcan', off=-9, cell=(18, 24), roll=4); place_sheet(c, 'Canopy frame', 'Roof cross bar', s, 'Joins the two arches and carries the overhead switches.')
    b = B(); z = _z(CAN, cw(605, 421)[0], 0); y = cw(605, 421)[0]; fin = Polygon([(y-46, z-10), (y+44, z-14), (y+40, z+16), (y+26, z+25), (y+6, z+22)]).buffer(-3).buffer(3); b.prism(fin, -9, 9, 'gloss', 'x'); b.cyl((0, y+18, z+6), 5, 34, 'proj', 'y', 20); c.part('Canopy frame', 'Roof antenna and camera', b, 2, 'Small pod on the roof, seen in the side and rear photos.')
    # overhead switches
    zt = _z(CAN, -27, 0)-34; b, m = B(), B(); b.prism(rrect(-125, -110, 125, 40, 22, 5), zt-26, zt, 'alcan', 'z'); b.prism(rrect(-112, -96, 112, 26, 14, 4), zt-31, zt-26, 'black_metal', 'z')
    for i in range(7):
        x = -90+i*30; b.prism(rrect(x-9, -80, x+9, -52, 3, 2), zt-33, zt-31, 'dark', 'z'); rod(m, (x, -66, zt-32), (x, -72, zt-52), 3, 'nickel', 12); lx_ = 'warnred' if i in (1, 2, 5) else 'nickel'; rod(m, (x, -71, zt-46), (x, -74, zt-58), 4.6, lx_, 14)
        m.cyl((x, -22, zt-31), 8, -7, 'warnred' if i == 3 else 'black_metal', 'z', 24); m.cyl((x, 6, zt-31), 3, -1.5, 'led' if i % 3 == 0 else 'can', 'z', 14)
    c.part('Overhead panel', 'Overhead panel', b, 2, 'Suede-covered panel for the flight switches.'); c.part('Overhead panel', 'Flight switches', m, .4, 'Red switches are for functions that must not be pressed by accident.')
    # tub
    side_ = TUBP.difference(unary_union([TD, flp(TD)])); s = Sheet(); panel(s, TUB, side_, 'carbong', 20, 'carbon', cell=(26, 22), roll=3); place_sheet(c, 'Carbon tub', 'Carbon tub', s, 'Stiff carbon shell round the passengers. It turns as one piece with the seats.')
    def seal(a): p = TD.buffer(-1).difference(TD.buffer(-15)).intersection(TUBP.buffer(-2)); panel(a, TUB, p, 'rubber', 26, off=5, cell=(20, 14), roll=5)
    a, b = two(seal); [place_sheet(c, 'Carbon tub', 'Door seal, '+n, q, 'Thick rubber round the opening, as in the interior photo.') for q, n in ((a, 'left'), (b, 'right'))]
    fl = Polygon(segg(452, 530)).union(Polygon(segg(452, 530)*[-1, 1])).buffer(0); b = B(); b.prism(fl, 436, 446, 'carbong', 'z'); [b.box(x-10, x+10, -330, 500, 424, 436, 'carbon') for x in (-300, -150, 0, 150, 300)]; c.part('Carbon tub', 'Tub floor', b, 1, 'Ribs underneath make the floor stiff.'); b = B(); b.prism(fl.buffer(-30), 446, 454, 'carpet', 'z'); c.part('Floor', 'Carpet', b, 2, 'Dark carpet.')
    # dashboard: profile (y, z) swept across the cabin, narrowing with the tub
    PR = spline([(-735, 1096), (-650, 1112), (-540, 1118), (-450, 1112), (-408, 1092), (-398, 1062), (-412, 1012), (-420, 968), (-440, 930), (-490, 900), (-560, 884)], 8); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PR, axis=0), axis=1))]; U_ = np.linspace(-1, 1, 81); hu = np.array([hw(y, z, 30) for y, z in PR]); hu = np.maximum(hu, 60)
    DG = Grid(U_*600, np.linspace(0, L[-1], len(PR)), np.stack([np.stack([u*hu, PR[:, 0]+34*abs(u)**3*np.clip((PR[:, 0]+700)/200, 0, 1), PR[:, 1]-26*abs(u)**3], 1) for u in U_]), (0, -600, 1000)); la = L[-1]; yb = lambda z: float(np.interp(-z, -PR[40:, 1], L[40:])) if 0 else float(L[np.argmin(abs(PR[:, 1]-z)+(PR[:, 0] < -470)*999)])
    b0, b1 = yb(1050), yb(985); vent = rect(-590, b0+6, 590, b1-8)
    s = Sheet(); panel(s, DG, rect(-599, 1, 599, b0), 'leatherb', 8, 'dark', cell=(24, 10), roll=2, back=False); panel(s, DG, rect(-599, b1, 599, la-1), 'leatherb', 8, 'dark', cell=(24, 10), roll=2, back=False); place_sheet(c, 'Dashboard', 'Dashboard', s, 'Soft top with a layered front edge.')
    s = Sheet(); panel(s, DG, rect(-599, b0+2, 599, b1-2), 'black_metal', 3, off=-9, cell=(24, 10), back=False); [panel(s, DG, rect(-590, b0+10+i*13, 590, b0+13+i*13), 'trimdk', 9, off=0, cell=(24, 4), roll=.6) for i in range(4)]; [panel(s, DG, rect(x-1.6, b0+7, x+1.6, b1-7), 'trimdk', 9, off=1, cell=(6, 10), roll=.5) for x in range(-560, 561, 56)]; place_sheet(c, 'Dashboard', 'Air vents', s, 'Slim full-width vent hidden in the dash line.')
    s = Sheet(); [panel(s, DG, rect(-588, v, 588, v+2.4), 'stitch', 1.5, off=1.2, cell=(24, 4), roll=.4, back=False) for v in (b0-14, b1+12)]; place_sheet(c, 'Dashboard', 'Blue stitching', s, 'Matches the seats and doors.')
    b, m = B(), B(); b.prism(rrect(300, 896, 470, 942, 8, 3), -434, -420, 'black_metal'); [ringlathe(m, [(.01, 0), (13, 0), (13, 3), (10.5, 4), (10, 15), (8.5, 17), (.01, 17)], 'nickel', (325+i*40, -420, 919), 1, 28) for i in range(4)]; c.part('Dashboard', 'Knob panel', b, 1, 'Four knobs left of the wheel, as in the interior photo.'); c.part('Dashboard', 'Metal knobs', m, .4, 'Turned aluminium.')
    # screens
    T = Matrix.Translation((152, -366, 1080)) @ Matrix.Rotation(radians(12), 4, 'X') @ Matrix.Rotation(pi, 4, 'Z'); b = B(); b.join(B().prism(rrect(-322, -116, 322, 116, 14, 5), 3, 24, 'gloss'), T); b.join(B().prism(rrect(-318, -112, 318, 112, 12, 5), 24, 30, 'black_metal'), T); b.join(B().box(-120, 120, 28, 70, -60, 20, 'trimdk'), T)
    c.part('Screens', 'Flight display housing', b, 1.4, 'Thin black glass slab.'); display(c, 'Screens', 'Flight display', 626, 214, T, 'pfd', 'Speed, horizon, altitude and map. The picture on the screen is illustrative.')
    T2 = Matrix.Translation((0, -330, 830)) @ Matrix.Rotation(radians(46), 4, 'X') @ Matrix.Rotation(pi, 4, 'Z'); b = B(); b.join(B().prism(rrect(-104, -182, 104, 182, 12, 5), 0, 20, 'gloss'), T2); b.join(B().prism(rrect(-112, -240, 112, 200, 16, 5), 12, 44, 'carbong'), T2)
    for i in range(6): b.join(B().cyl((-80+i*32, 13, -212), 9, -12, 'warnred' if i in (1, 2, 5) else 'nickel', 'y', 24), T2)
    c.part('Screens', 'Centre screen housing', b, 1.2, 'Slopes down to the console, with a row of buttons under it.'); display(c, 'Screens', 'Centre screen', 194, 350, T2 @ Matrix.Translation((0, -1, 0)), 'tab', 'Battery charge and settings. The picture on the screen is illustrative.')
    # yoke
    YM = Matrix.Translation((262, -178, 938)) @ Matrix.Rotation(radians(-20), 4, 'X') @ Matrix.Rotation(pi, 4, 'Z'); b, m = B(), B(); K = 20; P = spline([(-118, 0, 92), (-138, 0, 72), (-148, 0, 20), (-140, 0, -40), (-104, 0, -84), (-50, 0, -98), (0, 0, -100), (50, 0, -98), (104, 0, -84), (140, 0, -40), (148, 0, 20), (138, 0, 72), (118, 0, 92)], 9); sec = [(15*cos(a), 19*sin(a)) for a in np.arange(18)*pi/9]; e = B(); sweep(e, P, sec, 'leatherb', up=(0, 1, 0)); b.join(e, YM)
    for s_ in (-1, 1): e = B(); cushion(e, s_*118-17, s_*118+17, -20, 20, 74, 122, 'leatherb', n=3.); b.join(e, YM); m.join(B().cyl((s_*117, -19, 104), 6, -5, 'warnred' if s_ > 0 else 'nickel', 'y', 20), YM); b.join(B().prism(Polygon([(s_*40, 20), (s_*138, 14), (s_*138, -14), (s_*40, -20)]), -4, 12, 'black_metal'), YM); [m.join(B().prism(rrect(s_*92-14, z-5, s_*92+14, z+5, 2, 2), -9, -4, 'satin'), YM) for z in (-6, 7)]; m.join(B().prism(Polygon([(s_*66, 30), (s_*104, 52), (s_*108, 44), (s_*70, 22)]), 18, 23, 'satin'), YM)
    b.join(B().prism(Polygon([(-24, -30), (24, -30), (15, -96), (-15, -96)]), -2, 10, 'black_metal'), YM); e = B(); cushion(e, -58, 58, -22, 16, -42, 42, 'leatherb', n=3.6); b.join(e, YM); m.join(B().prism(logo(54), -23.4, -21, 'emblem'), YM); c.part('Steering yoke', 'Yoke', b, 0, 'Aircraft-style wheel with no top. Left-hand drive, as in the interior photo.', recalc=True); c.part('Steering yoke', 'Yoke buttons and emblem', m, .4, 'Thumb buttons keep both hands on the yoke.', recalc=True)
    b = B(); rod(b, (262, -186, 934), (262, -400, 1000), 26, 'black_metal', 32); [boot(b, (262, -300, 968), (262, -396, 998), 44, 52)] if 'boot' in globals() else None; rod(b, (205, -255, 958), (160, -238, 970), 6, 'black_metal', 12); rod(b, (319, -255, 958), (364, -238, 970), 6, 'black_metal', 12); c.part('Steering yoke', 'Steering column', b, .5, 'Sends the driver\'s movements to the computer by wire. '+ILL, recalc=True)
    # console between the seats
    b, m = B(), B(); pr = Polygon([(-330, 454), (400, 454), (420, 560), (300, 600), (-40, 622), (-130, 622), (-215, 630), (-330, 738)]).buffer(-10).buffer(10); b.prism(pr, -46, 46, 'leatherb', 'x'); [b.prism(outline(pr.buffer(-14), 2), *sorted((k*46, k*47.4)), 'stitch', 'x') for k in (-1, 1)]; c.part('Centre console', 'Console', b, 6, 'Low console between the seats.')
    T3 = Matrix.Translation((0, 100, 616)) @ Matrix.Rotation(radians(-4), 4, 'X'); m.join(B().prism(rrect(-40, -130, 40, 180, 8, 4), 0, 5, 'gloss', 'z'), T3); m.join(B().cyl((0, -76, 5), 23, 5, 'satin', 'z', 40), T3); m.join(B().cyl((0, -76, 5), 9, 40, 'nickel', 'z', 20), T3); e = B(); cushion(e, -19, 19, -98, -52, 38, 84, 'leatherb', n=3.); m.join(e, T3)
    for i in range(6): m.join(B().prism(rrect(-32+(i % 3)*24, 0+i//3*30, -14+(i % 3)*24, 20+i//3*30, 3, 2), 5, 8, 'black_metal', 'z'), T3); m.join(B().cyl((-23+(i % 3)*24, 26+i//3*30, 5), 1.6, 1, 'led', 'z', 10), T3)
    [m.join(B().cyl((x, 100, 5), 12, 10, 'warnred' if x < 0 else 'nickel', 'z', 28), T3) for x in (-20, 20)]; [lz(m, [(16, 0), (30, 0), (32, 2), (30, 4), (26, 4), (25, -22), (.01, -22)], 'satin', 40, (0, y, 622)) for y in ()]; c.part('Centre console', 'Lever and switches', m, .6, 'The lever picks drive or lift. '+ILL)
    b, m = B(), B()
    for x, w, z in ((214, 34, 600), (316, 24, 590)):
        M_ = Matrix.Translation((x, -452, z)) @ Matrix.Rotation(radians(-28), 4, 'X'); m.join(B().prism(rrect(-w, -42 if w > 30 else -74, w, 42, 7, 3), 0, 7, 'casing'), M_ @ Matrix.Rotation(pi, 4, 'Z')); [b.join(B().prism(rrect(-w+7, z_, w-7, z_+6, 2, 2), 7, 11, 'rubber'), M_ ) for z_ in range(-34 if w > 30 else -66, 34, 12)]; rod(b, (x, -462, z), (x, -520, z+170), 9, 'black_metal', 16); box_(b, x-20, x+20, -540, -500, z+150, z+190, 'black_metal', 4)
    c.part('Pedals', 'Pedal plates', m, .8, 'Brake and power, for driving on the road.', recalc=True); c.part('Pedals', 'Pedal arms and grips', b, .6, 'Rubber strips stop shoes slipping.', recalc=True)
    return c
from mech import boot
def gull(k=1):
    """roof-hinged side window. Origin = hinge line"""
    n = 'left' if k > 0 else 'right'; c = Comp('GULL'+('L' if k > 0 else 'R'), 'Roof window, '+n); G = c.group; G('Frame', (0, 0, 0), 0, 1); G('Glass', (k*190, 0, 0), .1, .9); G('Fittings', (k*-160, 0, 0), .1, .9); O = (-HG[0]*k, -HG[1], -HG[2]); fl = (lambda s: s) if k > 0 else mirrored
    s = Sheet(); panel(s, CAN, GULL.buffer(-2).difference(WG.buffer(1)), 'canopy', 26, 'carbon', off=2, cell=(20, 16), roll=4); place_sheet(c, 'Frame', 'Window frame', fl(s).shift(O), 'Carbon frame. The upper half of the door opens upwards, as in the interior photo.')
    s = Sheet(); panel(s, CAN, WG.buffer(8).difference(WG.buffer(-10)), 'gasket', 9, off=-7, cell=(20, 14), roll=.5); panel(s, CAN, GULL.buffer(-6).difference(GULL.buffer(-20)), 'rubber', 8, off=-26, cell=(20, 14), roll=2); place_sheet(c, 'Fittings', 'Seals', fl(s).shift(O), 'Rubber round the glass and the frame.')
    s = Sheet(); panel(s, CAN, WG.buffer(-1.5), 'winglass', 5, cell=(22, 18), roll=.8); place_sheet(c, 'Glass', 'Side glass', fl(s).shift(O), 'Dark side window.')
    b = B(); 
    for y in (-90, 210): e = B(); e.prism(rrect(-16, -22, 16, 22, 3, 2), 0, 30, 'black_metal', 'z'); e.cyl((0, -26, 8), 9, 52, 'nickel', 'y', 20); b.join(e, Matrix.Translation((HG[0]-2, y, HG[2]-34)))
    rod(b, (566, -230, 1330), (520, -250, 1490), 8, 'black_metal', 20); rod(b, (550, -236, 1390), (516, -252, 1505), 4.5, 'nickel', 16); eye(b, (566, -230, 1328), 9, 14, 'x')
    for q in (0,): b.prism(rrect(300, 1168, 356, 1190, 6, 3), 588, 604, 'nickel', 'x')
    b.v = [(x, y, z) for x, y, z in b.v]; b = b if k > 0 else mirrored(b); b.v = [(x+O[0], y+O[1], z+O[2]) for x, y, z in b.v]; c.part('Fittings', 'Hinges, gas strut and latch', b, .5, 'Two hinges on the roof and a gas strut to hold it open.', recalc=True); return c
HG = (503., 60., _z(CAN, 60, 500))
