"""Exterior: graphite shell, rotor mesh, lamps, rim round the cabin, wheel covers, lower trim."""
from shape import *
def lattice(sh, G, poly, m, pa=50., pb=36., bar=8.5, border=11., depth=22.):
    """open grid with real holes: bars follow the surface, every hole has walls. Cells along the edge are trimmed to the outline"""
    U_, Nn, F = [], [], []; T, W = [], []
    for g in polys(poly):
        inn = g.buffer(-border, join_style=1); pg, pi_ = shapely.prepared.prep(g), shapely.prepared.prep(inn); a0, b0, a1, b1 = g.bounds; h = bar/2
        for i in range(int(math.floor(a0/pa)), int(math.ceil(a1/pa))):
            for j in range(int(math.floor(b0/pb)), int(math.ceil(b1/pb))):
                x0, x1, y0, y1 = i*pa, (i+1)*pa, j*pb, (j+1)*pb; cell = rect(x0, y0, x1, y1)
                if pi_.contains(cell): T.append([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0+h, y0+h), (x1-h, y0+h), (x1-h, y1-h), (x0+h, y1-h)]); W.append([(x0+h, y0+h), (x1-h, y0+h), (x1-h, y1-h), (x0+h, y1-h)]); continue
                if not pg.intersects(cell): continue
                hole = rect(x0+h, y0+h, x1-h, y1-h).intersection(inn); pc = cell.intersection(g); hs = [q for q in polys(hole) if q.area > 60]
                for q in polys(pc.difference(unary_union(hs)) if hs else pc):
                    for r in split_holes(q): Nn.append(r)
                for q in hs: W.append(list(shapely.geometry.polygon.orient(q.simplify(.3)).exterior.coords)[:-1])
    fl = G.sg < 0
    if T:
        T_ = np.array(T).reshape(-1, 2); V, N = G.at(T_[:, 0], T_[:, 1]); Q = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; sh.add(V, N, [tuple(k*8+i for i in (q[::-1] if fl else q)) for k in range(len(T)) for q in Q], m, T_)
    for r in Nn: p = np.array(r); V, N = G.at(p[:, 0], p[:, 1]); sh.add(V, N, [tuple(range(len(r)))[::-1] if fl else tuple(range(len(r)))], m, p)
    flat_ = np.array([p for w in W for p in w]); V, N = G.at(flat_[:, 0], flat_[:, 1]); o = 0; vv, nn, ff = [], [], []
    for w in W:
        n = len(w)
        for i in range(n):
            a, b = o+i, o+(i+1) % n; t = V[b]-V[a]; q = np.cross(N[a], t); q /= np.linalg.norm(q)+1e-9; k = len(vv); vv += [V[a], V[b], V[b]-N[b]*depth, V[a]-N[a]*depth]; nn += [q if not fl else -q]*4; ff.append((k, k+1, k+2, k+3) if fl else (k+3, k+2, k+1, k))
        o += n
    sh.add(vv, nn, ff, m); return sh
def strip(c, w): return LineString(c).buffer(w/2, cap_style=2, join_style=1)
mirb = lambda p: affinity.scale(p, 1, -1, origin=(0, 0))
ps = lambda c, g, n, s, note='', o=(0, 0, 0): place_sheet(c, g, n, s if o == (0, 0, 0) else s.shift(o), note)
def lrp(c, g, n, f, note=''):
    s = Sheet(); f(s); ps(c, g, n+', left', s, note); ps(c, g, n+', right', mirrored(s), note)
# ---- outlines on the lid
RIM = OPEN_.difference(eggd(52)); GAP = 2.2
dl = lambda T: np.array(inv(LID, dense([q for q in T if q[1] >= 925], 20), (1, 2), lambda x, y, z, a: x > 800))
def _dooredge(T):
    e = dl(T); e0 = LID.top([(700, T[0][0]+(14 if T[0][0] < 0 else -14))])[0]; return np.vstack([[e0], e[e[:, 1] > e0[1]+30], [(e[-1][0], e[-1][1]+200)]])
DLID = Polygon(np.vstack([_dooredge(DFZ), _dooredge(DRZ)[::-1]])).buffer(0).intersection(EDGE).difference(OPEN_)
INN = [(500, -2450), (536, -2398), (600, -2345), (651, -2294), (729, -2205), (795, -2077), (875, -1940), (975, -1775), (1060, -1660)]
_inn = LID.top(spline(INN, 12)); LAMP = Polygon(np.vstack([_inn, [(-1660, 1600), (-2600, 1600), (-2600, _inn[0][1])]])).buffer(0).intersection(EDGE); LAMP = max(polys(LAMP), key=lambda q: q.area)
STRIPL = LAMP.buffer(-7).intersection(unary_union([LineString(_inn[(_inn[:, 0] < -2010)]).buffer(50), Polygon(np.vstack([_inn[_inn[:, 0] < -2320], [(-2320, 900), (-2470, 900)]])).buffer(0).intersection(LAMP.buffer(-7))]))
STRIPL = rnd(max(polys(STRIPL), key=lambda q: q.area), 3)
RIB = strip(CREASE, 13).difference(LAMP.buffer(4)).intersection(EDGE); TOPZ = Polygon(np.vstack([CREASE, (CREASE*[1, -1])[::-1]])).buffer(0)
TOPZ = unary_union([TOPZ, LID_ := EDGE.intersection(rect(-2600, -CREASE[0][1], -2320, CREASE[0][1])), EDGE.intersection(rect(2320, -CREASE[-1][1], 2600, CREASE[-1][1]))]).buffer(1)
# ---- outlines on the wall
circle = lambda yc, r=449., zc=388.: wside([(yc+r*cos(a), max(150, zc+r*sin(a))) for a in np.linspace(-.52, pi+.52, 90)], 30)
COVF, COVR = circle(-YR), circle(YR); FULL = lambda a0, a1: rect(a0, 0, a1, WALL.b[-1]-2)
BOT = WALL.b[-1]-2; low_ = lambda p: Polygon(np.vstack([p, [(p[-1][0], BOT), (p[0][0], BOT)]])).buffer(0)
SKIRT = low_(inv(WALL, spline([(-1061, 200), (-990, 255), (-922, 310), (-850, 340), (-784, 354), (-634, 366), (0, 384), (629, 399), (715, 390), (795, 371), (870, 345), (933, 316), (1020, 262), (1110, 205)], 16), (1, 2), side))
def _chin(m, z): p = inv(WALL, [(x, v) for x, v in [(q, z) for q in np.linspace(0, 640, 14)]+[(700, z-2), (790, z-18), (868, z-68), (925, z-135), (962, z-225)]], (0, 2), m); p[0, 0] = 0 if m is front else WALL_H; return spline(p, 16)
_p = _chin(front, 465); CHINF = low_(np.vstack([(_p*[-1, 1])[::-1], _p])); _p = _chin(rear, 478); CHINR = low_(np.vstack([_p[::-1], np.c_[2*WALL_H-_p[:, 0], _p[:, 1]]]))
sTA, sTB = s_y(2130), s_x(534, True); H2 = WALL_H; TB = 100.
mrr = lambda p: affinity.translate(affinity.scale(p, -1, 1, origin=(0, 0)), 2*H2, 0)                    # left tail lamp -> right
TLAMP = Polygon([(sTA, 5), (sTA+34, 40), (sTA+95, TB), (sTB-34, TB), (sTB, 5)]).buffer(-3).buffer(3); TSLOT = Polygon([(sTA+150, 42), (sTA+190, 72), (sTB+40, 72), (sTB+40, 32), (sTA+175, 32)]).buffer(-4).buffer(4); TBAND = Polygon([(sTB+3, 5), (sTB-31, TB), (2*H2-sTB+31, TB), (2*H2-sTB-3, 5)])
DW = Polygon(np.vstack([inv(WALL, dense([q for q in DFZ if q[1] <= 936], 20), (1, 2), side), inv(WALL, dense([q for q in DRZ if q[1] <= 936], 20), (1, 2), side)[::-1]])).buffer(0); _q = DW.bounds
DWALL = unary_union([DW, Polygon([(inv(WALL, [DFZ[4]], (1, 2), side)[0][0], -5), (inv(WALL, [DRZ[4]], (1, 2), side)[0][0], -5), tuple(inv(WALL, [DRZ[4]], (1, 2), side)[0]+[0, 9]), tuple(inv(WALL, [DFZ[4]], (1, 2), side)[0]+[0, 9])])]).buffer(2).buffer(-2).intersection(FULL(0, H2)).difference(SKIRT)
MF = unary_union([wx([(x, z) for x, z in ((912, 540), (946, 552), (946, 645), (912, 672))], front)]).buffer(6).buffer(-6)
def liner(a, yc):
    r = 470; TT = np.linspace(-14, 194, 40)
    p = [(yc+r*cos(radians(t)), 388+r*sin(radians(t))) for t in TT]; V, N = [], []
    for (y, z), t in zip(p, TT):
        xo = float(np.interp(abs(y), np.abs(OUT[:len(OUT)//2, 1])[::-1], OUT[:len(OUT)//2, 0][::-1]))-52-max(0, 420-z)*.12
        for x in (xo, 700): V.append((x, y, z)); N.append((0, -cos(radians(t)), -sin(radians(t))))
    Q = [(i*2, i*2+1, i*2+3, i*2+2) for i in range(len(p)-1)]; a.add(V, N, Q, 'foam'); a.add(np.array(V)-np.array(N)*4, -np.array(N), [q[::-1] for q in Q], 'foam')
def body():
    c = Comp('BODY', 'Exterior body'); G = c.group
    G('Outer shell')['shell'] = 1; G('Rotor mesh', (0, 0, 620), .1, .8)['shell'] = 1; G('Cabin rim', (0, 0, 980), .05, .75); G('Headlamps', (0, -520, 260), .05, .75); G('Tail lamps', (0, 520, 200), .05, .75); G('Lower trim', (0, 0, -330), 0, .7); G('Wheel covers left', (420, 0, 0), .1, .8)['shell'] = 1; G('Wheel covers right', (-420, 0, 0), .1, .8)['shell'] = 1; G('Air guide panels', (0, 0, 300), .2, .9); G('Wheel-arch liners', (0, 0, -160), .2, .9); G('Door frames', (0, 0, -240), .1, .8)
    cut = unary_union([COVF, COVR, DWALL, SKIRT]); F_ = rect(-3000, -10, s_y(0), 2000); front_ = FULL(-s_y(0), s_y(0)).difference(unary_union([cut, flipa(cut), CHINF, MF.buffer(5), flipa(MF).buffer(5)])); rear_ = FULL(s_y(0), 2*H2-s_y(0)).difference(unary_union([cut, mrr(cut), CHINR, TLAMP.buffer(2), mrr(TLAMP).buffer(2), TBAND.buffer(2)]))
    big = lambda p: unary_union([q for q in polys(p.buffer(-GAP, join_style=1)) if q.area > 4000])
    s = Sheet(); panel(s, WALL, big(front_), 'paint', 16, 'paintin', cell=(24, 20)); ps(c, 'Outer shell', 'Nose and front sides', s, 'One smooth graphite shell. It has no radiator grille: air goes through the mesh above.')
    s = Sheet(); panel(s, WALL, big(rear_), 'paint', 16, 'paintin', cell=(24, 20)); ps(c, 'Outer shell', 'Tail and rear sides', s, 'Mirrors the nose, so the closed shape works as a wing when the car flies on its side.')
    for ax, y0, z0, sg in ((0, -1, 660, 1), (1, 1, 672, -1)):                     # emblem on the nose and tail
        g = logo(150); pts = lambda q: inv(WALL, [(x*sg, 752+z*1.) for x, z in q], (0, 2), front if ax == 0 else rear); g = shapely.transform(g.segmentize(6), pts).buffer(0); s = Sheet(); panel(s, WALL, g, 'emblem', 2.5, off=2.6, cell=(12, 12), roll=.5); ps(c, 'Outer shell', 'Emblem, '+('front' if ax == 0 else 'rear'), s, 'The winged X seen on the nose and tail.')
    # ---- mesh
    dl_ = DLID.buffer(GAP); no = unary_union([OPEN_.buffer(2), LAMP.buffer(3), mirb(LAMP).buffer(3), dl_, mirb(dl_)]); E_ = EDGE.buffer(-2); rib2 = unary_union([RIB, mirb(RIB)]).buffer(.05); top_ = E_.intersection(TOPZ).difference(no).difference(rib2); sd = E_.difference(TOPZ).difference(no).difference(rib2)
    for nm, r, t in (('Front rotor mesh', rect(-2700, -2000, 80, 2000), 'Open carbon grid over the four front propellers. Air passes straight through it.'), ('Rear rotor mesh', rect(80, -2000, 2700, 2000), 'Open carbon grid over the four rear propellers.')): s = Sheet(); lattice(s, LID, big2(top_.intersection(r)), 'meshm'); ps(c, 'Rotor mesh', nm, s, t)
    lrp(c, 'Rotor mesh', 'Side mesh', lambda a: lattice(a, LID, big2(sd.intersection(rect(-3000, 0, 3000, 3000))), 'meshm'), 'Lets air in at the sides.')
    lrp(c, 'Rotor mesh', 'Shoulder rib', lambda a: panel(a, LID, RIB.difference(dl_), 'meshm', 24, 'meshm', off=1.2, cell=(24, 8), roll=1.5), 'Stiff rib that runs the length of the car and joins the two mesh fields.')
    s = Sheet(); _dz = rect(DFZ[0][0]+3, -9999, DRZ[0][0]-3, 9999); panel(s, LID, RIM.difference(_dz), 'rim', 46, 'dark', off=5, cell=(24, 13), roll=6); ps(c, 'Cabin rim', 'Cabin rim', s, 'Metal ring round the opening. The cabin pod sits inside it and can turn.')
    b = B()
    for a0, a1 in ((-.99, .99), (pi-.99, pi+.99)):
        P_ = egg(50, 121, a0, a1); P_ = P_[(P_[:, 1] < DFZ[0][0]+3) | (P_[:, 1] > DRZ[0][0]-3)]; za = lidz(P_[:, 0], P_[:, 1]); n = len(P_); b.add([(x, y, z-10) for (x, y), z in zip(P_, za)]+[(x, y, z-150) for (x, y), z in zip(P_, za)], [(i, i+1, i+1+n, i+n) for i in range(n-1)], 'carbon')
    c.part('Cabin rim', 'Rim inner wall', b, 0, 'Carbon wall below the rim.', smooth=60)
    # ---- carbon door frame: sill, front and rear posts
    b, e = B(), B(); sl = Polygon([(500, -600), (962, -600), (962, 600), (500, 600)]).difference(Polygon(np.vstack([segg(520, 610)*[1, 1], [(0, 700), (0, -540)]])).buffer(0)); b.prism(sl, 478, 487, 'carbong', 'z'); b.box(934, 962, -600, 600, 487, 506, 'carbong'); b.box(928, 938, -600, 600, 330, 480, 'carbong'); [b.box(x, x+5, -560, 560, 487, 490.5, 'alum') for x in (880, 896, 912)]
    for y0, y1, yy in ((-622, -600, DFZ), (600, 622, DRZ)):
        x_ = np.linspace(690, 960, 14); zt = lidz(x_, np.full(14, (y0+y1)/2))-64; zi = np.linspace(480, 1075, 24); xi = [np.interp(z, [q[0] for q in TZ][::-1], [q[1] for q in TZ][::-1])*max(0, 1-(abs((y0+y1)/2-CY)/np.interp(z, [q[0] for q in TZ][::-1], [q[2] for q in TZ][::-1]))**2.7)**(1/2.7)+22 for z in zi]; pf = Polygon([(962, 478)]+[(x, z) for x, z in zip(x_[::-1], zt[::-1])]+[(max(120, x), z) for x, z in zip(xi[::-1], zi[::-1])]).buffer(-6).buffer(6); b.prism(pf.difference(circ(656, 640, 48)) if y0 < 0 else pf, y0, y1, 'carbong'); [e.prism(rrect(905, z-36, 950, z+36, 6, 3), *((-600, -594) if y0 < 0 else (594, 600)), 'nodea') for z in ((620, 800) if y0 < 0 else (724,))]
    c.part('Door frames', 'Door frame, left', b, 2, 'Wide carbon sill and posts, as in the interior photo.'); c.part('Door frames', 'Door frame, right', mirrored(b), 2, 'Wide carbon sill and posts, as in the interior photo.'); c.part('Door frames', 'Hinge and lock plates, left', e, 1, 'Machined aluminium.'); c.part('Door frames', 'Hinge and lock plates, right', mirrored(e), 1, 'Machined aluminium.')
    # ---- lamps
    def hl(a): panel(a, LID, LAMP.buffer(-1.5), 'lamphouse', 26, 'dark', off=-9, cell=(20, 16)); panel(a, LID, LAMP.buffer(-1.5).difference(LAMP.buffer(-9)), 'gasket', 12, off=1, cell=(20, 16)); panel(a, LID, STRIPL, 'drl', 9, off=-1, cell=(16, 12), roll=1); [panel(a, LID, strip(LID.top(spline(q, 8)), 5).intersection(LAMP.buffer(-14)), 'satin', 3, off=-5, cell=(16, 8), roll=.3) for q in ([(850, -2105), (900, -2110), (925, -2080)], [(880, -2005), (935, -2010), (960, -1975)])]
    lrp(c, 'Headlamps', 'Headlamp', hl, 'Hooked white daytime light in a smoked housing, traced from the front and top photos.'); lrp(c, 'Headlamps', 'Headlamp glass', lambda a: panel(a, LID, LAMP.buffer(-9), 'lens', 3, back=False, off=2, cell=(20, 16), roll=.3), 'Clear cover.')
    lrp(c, 'Headlamps', 'Side marker light', lambda a: (panel(a, WALL, MF.buffer(3), 'gasket', 14, off=-4, cell=(14, 14)), panel(a, WALL, MF.buffer(-7), 'drl', 6, off=-1, cell=(14, 14), roll=.5)), 'Slim upright white light on each corner.')
    rd = lambda q: q; s = Sheet()
    for M_ in (rd, mrr):
        panel(s, WALL, M_(TLAMP.buffer(-1)), 'gasket', 26, off=-10, cell=(16, 10)); panel(s, WALL, M_(TLAMP.buffer(-9).difference(TSLOT)), 'red', 8, off=-1, cell=(16, 8), roll=1); panel(s, WALL, M_(TSLOT.intersection(TLAMP).buffer(-6)), 'tail', 6, off=-5, cell=(16, 8), roll=.4)
    ps(c, 'Tail lamps', 'Tail lamps', s, 'Red C-shaped lamps that wrap round the corners.'); s = Sheet(); a, d = TBAND.intersection(rect(0, 0, 9999, 44)), TBAND.intersection(rect(0, 46, 9999, 200)); panel(s, WALL, a.buffer(-1), 'gloss', 20, off=-9, cell=(24, 12)); panel(s, WALL, d.buffer(-1), 'lamphouse', 16, off=-2, cell=(24, 12)); ps(c, 'Tail lamps', 'Black band between the lamps', s)
    lrp(c, 'Tail lamps', 'Rear reflector', lambda a: panel(a, WALL, wside([(2330, 570), (2348, 580), (2348, 668), (2330, 655)]).buffer(3), 'reflector', 4, off=1.5, cell=(12, 12), roll=.8), 'Slim upright reflector.')
    # ---- lower trim, wheel covers
    s = Sheet(); panel(s, WALL, CHINF.buffer(-GAP), 'chin', 16, off=-3, cell=(26, 22)); ps(c, 'Lower trim', 'Front lower trim', s, 'Black trim that visually thins the nose.'); s = Sheet(); panel(s, WALL, CHINR.buffer(-GAP), 'chin', 16, off=-3, cell=(26, 22)); ps(c, 'Lower trim', 'Rear lower trim', s, 'Black trim, tucked under the tail.')
    bl = inv(WALL, [(-1000, 285), (1050, 285)], (1, 2), side)[0][1]; lrp(c, 'Lower trim', 'Side skirt', lambda a: (panel(a, WALL, SKIRT.buffer(-GAP).intersection(rect(0, 0, 9999, bl)), 'trim', 16, 'chin', off=-4, cell=(26, 22)), panel(a, WALL, SKIRT.buffer(-GAP).intersection(rect(0, bl+1, 9999, 2000)), 'chin', 24, off=-12, cell=(26, 22))), 'Covers the side of the chassis frame below the door.')
    for g, k in (('Wheel covers left', 1), ('Wheel covers right', 0)):
        for n, p in (('Front', COVF), ('Rear', COVR)): s = Sheet(); panel(s, WALL, p.intersection(FULL(0, H2)).buffer(-GAP), 'paint', 16, 'paintin', cell=(24, 20)); ps(c, g, n+' wheel cover', s if k else mirrored(s), 'Smooth cover over the wheel. Only the bottom of the tyre shows, as in the side photos.')
    s = Sheet(); [liner(s, y) for y in (-YR, YR)]; ps(c, 'Wheel-arch liners', 'Wheel-arch liners, left', s, 'Keep water and stones out.'); ps(c, 'Wheel-arch liners', 'Wheel-arch liners, right', mirrored(s))
    # ---- centre spine and lower mesh: they also stop you seeing straight through the car
    for n, y0, y1 in (('Front', -2330, -900), ('Rear', 1060, 2430)):
        yy = np.linspace(y0, y1, 50); zt = lidz(np.zeros(50), yy)-30; g = Polygon([(yy[0], 1010), (yy[-1], 1010)]+[(y, max(1012, z)) for y, z in zip(yy[::-1], zt[::-1])]).buffer(0); q = B(); q.prism(g.buffer(-.5), -5, 5, 'carbon', 'x'); [q.prism(rrect(-16, y-5, 16, y+5, 2, 2), 1010, lidz(np.zeros(1), np.array([y]))[0]-30, 'carbon', 'z') for y in np.linspace(y0+150, y1-150, 5)]; c.part('Air guide panels', n+' centre spine', q, 0, 'Carbon rib that holds up the middle of the mesh. '+ILL)
    xa, ya = np.arange(-700., 701., 20.), np.arange(-2500., 2501., 20.); FG = Grid(xa, ya, np.stack([np.broadcast_to(xa[:, None], (len(xa), len(ya))), np.broadcast_to(ya[None], (len(xa), len(ya))), np.broadcast_to(np.interp(np.abs(ya), [1000, 1600, 1850, 2080, 2300], [196, 205, 222, 270, 312])[None], (len(xa), len(ya)))], 2), (0, 0, 800))
    for n, y0, y1 in (('Front', -2280, -1000), ('Rear', 1000, 2280)): s = Sheet(); lattice(s, FG, rrect(-620, y0, 620, y1, 160, 8), 'chin', 62., 62., 17., 22., 12.); ps(c, 'Lower trim', n+' lower mesh', s, 'Lets the air pushed down by the propellers out at the bottom. '+ILL)
    # ---- flat panels under the mesh with one round hole per propeller
    YY = np.arange(-2130., 2300., 20.); XX = np.arange(0., 1010., 10.); lim = np.array([(lambda z: XX[np.argmax(z < 1034)] if (z < 1034).any() else 1000.)(lidz(XX, np.full(len(XX), y))) for y in YY])-14
    pl = Polygon(np.vstack([np.c_[lim, YY], np.c_[-lim, YY][::-1]])).buffer(0).buffer(-12).buffer(12)
    for n, y0, y1, q in (('Front', -2130, -500, FRONTR), ('Rear', 560, 2270, REARR)):
        b = B(); p = pl.intersection(rect(-3000, y0, 3000, y1)).buffer(0).difference(Polygon(egg(-30))).difference(unary_union([circ(x, y, 306, 96) for x, y in q])); [b.prism(p.intersection(rect(x-300, y0, x, y1)), 990, 996, 'carbon', 'z') for x in range(-900, 1500, 300)]; b.prism(unary_union([circ(x, y, 318, 96).difference(circ(x, y, 306, 96)) for x, y in q]).intersection(p.buffer(20)), 996, 1008, 'rim', 'z'); c.part('Air guide panels', n+' air guide panel', b, 0, 'Carbon panel with a round opening above each propeller, as the top photo shows.')
    return c
flipa = lambda p: affinity.scale(p, -1, 1, origin=(0, 0))
big2 = lambda p: unary_union([q for q in polys(p) if q.area > 2500])
FRONTR = [(k*x, y) for x, y in ((325, -1808), (572, -1123)) for k in (1, -1)]; REARR = [(k*x, y) for x, y in ((572, 1203), (325, 1888)) for k in (1, -1)]
def winglets():
    """shown only while the car is taken apart: the exploded picture has them, the outside photos do not"""
    c = Comp('WINGLET', 'Tail winglets'); c.group('Tail winglets', (0, 160, 300), .1, .8)
    for k, n in ((1, 'left'), (-1, 'right')):
        b = B(); w = Polygon([(420, 1960), (930, 1880), (930, 2110), (820, 2230), (600, 2290), (430, 2300)]).buffer(-30).buffer(30); e = B(); e.prism(w, 0, 16, 'paint', 'z'); e.prism(w.buffer(-14), -3, 0, 'chin', 'z'); [e.prism(Polygon([(2040, -2), (2130, -2), (2110, -96), (2060, -96)]), x, x+12, 'arm', 'x') for x in (560, 780)]; [e.cyl((x-8, 2085, -90), 13, 28, 'nickel', 'x', 20) for x in (560, 780)]
        e.v = [(x, y, z+1290-(y-1960)*.18) for x, y, z in e.v]; b = e if k > 0 else mirrored(e); c.part('Tail winglets', 'Winglet, '+n, b, 2, 'Seen only in the exploded picture. The other photos show the tail without them.')
    return c
