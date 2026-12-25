"""Exterior: wings, roof, glass, lamps, grille and bumpers. Outlines are traced from the photos (side: y, photo z; front and back: x, photo z; top: x, y)."""
from common import *
C, H = CABIN, HOOD; FG, TG = FRONT.G, TAIL.G
ARF, ARR = (-1505, 397, 475), (1508, 412, 476)                   # wheel-arch circles
cut = lambda c, y0, y1: c[(c[:, 0] >= min(y0, y1)-.1) & (c[:, 0] <= max(y0, y1)+.1)]
BELT = spline([(-1030, 1118), (-900, 1111), (-750, 1101), (-500, 1104), (-250, 1115), (0, 1130), (250, 1155), (500, 1178), (800, 1200), (1000, 1215), (1200, 1229), (1340, 1236)], 12)
TOPG = spline([(-1030, 1120), (-862, 1224), (-700, 1326), (-600, 1381), (-500, 1426), (-400, 1462), (-300, 1490), (-200, 1512), (0, 1538), (200, 1549), (400, 1547), (600, 1535), (800, 1512), (1000, 1478), (1100, 1452), (1200, 1415), (1290, 1366), (1342, 1312), (1356, 1268), (1340, 1236)], 12)
DF = dense([(-862, 1222), (-900, 1111), (-930, 1040), (-955, 950), (-965, 800), (-960, 600), (-940, 303)], 12)
MID = np.vstack([dense([(345, 1549), (252, 1158)], 12), spline([(250, 1155), (215, 1090), (190, 1000), (182, 850), (183, 650), (187, 450), (192, 303)], 12)])
DB = spline([(1342, 1234), (1362, 1212), (1342, 1110), (1296, 950), (1252, 822)], 12)
LT = spline([(1780, 1005), (1850, 1074), (1910, 1098), (2010, 1108), (2060, 1112)], 10)                  # top of the tail lamp, side view
rex = lambda y: np.interp(y, AY, REx); czs = lambda pts, step=12: Polygon(C.side(dense(pts, step))).buffer(0)
rside = lambda y0, z0, y1, z1, r: czs(rrect(y0, z0, y1, z1, r, 6).exterior.coords)
WSB = spline([(0, -1290), (200, -1283), (400, -1255), (560, -1212), (680, -1160), (765, -1106)], 12); WST = spline([(0, -480), (200, -475), (400, -452), (612, -400)], 12)
COWL = spline([(0, -1352), (250, -1342), (450, -1312), (620, -1262), (770, -1195)], 12)
HF = spline([(0, -2222), (250, -2216), (420, -2200), (570, -2130), (735, -2000)], 12); HSD = spline([(735, -2000), (750, -1900), (766, -1750), (781, -1600), (791, -1420), (792, -1290), (770, -1195)], 12)
SEAMH = [(588, 1392), (618, 1408), (642, 1440), (652, 1490), (656, 1560), (656, 2212)]                   # hatch opening, seen from above
LOBE = spline([(560, 900), (520, 962), (492, 1060), (470, 1140), (430, 1190), (380, 1205), (210, 1205), (165, 1180), (135, 1110), (112, 1060), (75, 1034), (0, 1030)], 10)
LIPY = np.r_[np.arange(2060., 2300., 8.), 2300, 2304, 2307, 2310]; LIPD = C.side([(y, 1197) for y in LIPY]); LIPX = C.at(*LIPD.T)[0][:, 0]        # ducktail edge
e3 = spline(E3, 8.)
def shapes():
    """every panel outline, in the domain of its surface"""
    S = {}; ht, ct = H.top, C.top
    S['hood'] = sym(ring(ht(HF), ht(HSD[1:]), ht(COWL[::-1])))
    a_b = 180-math.degrees(math.asin((858-397)/475.)); lampin = e3[(e3[:, 1] >= -2030) & (e3[:, 1] <= -1800)]
    S['wing'] = ring(ht(HSD), ht(dense([(770, -1195), (792, -1100), (806, -1030)])), H.side([(-1030, 1119)]), H.side(dense([(-1030, 1118), (-900, 1111)])), H.side(DF[(DF[:, 1] <= 1105)]), H.side(dense([(-940, 303), (-1042, 303)])), H.side(arc(*ARF, -11.4, a_b)), H.side(dense([(-1690, 862), (-1800, 893)])), ht(lampin[::-1]))
    S['nosetop'] = sym(ring(ht(e3[e3[:, 1] < -2030]), ht([(735, -2000)]), ht(HF[::-1])))
    S['screen'] = sym(ring(ct(WSB), ct(np.c_[rex(np.arange(-1102, -400, 12.)), np.arange(-1102, -400, 12.)]), ct(WST[::-1])))
    S['roof'] = sym(ring(ct(WST), ct(np.c_[rex(np.arange(-398, 880, 12.))-10, np.arange(-398, 880, 12.)]), ct(LOBE)))
    S['roofw'] = sym(ring(ct(LOBE[::-1]), ct(np.c_[rex(np.arange(884, 1390, 12.))-9, np.arange(884, 1390, 12.)]), [(1391, 0)]))
    
    S['hatch'] = sym(ring([(1393, 0)], ct(dense(SEAMH, 14)), LIPD[LIPX < 653], [(2311, 0)]))
    S['side'] = ring(ct(np.c_[rex(np.arange(-1100, 1390, 12.)), np.arange(-1100, 1390, 12.)]), ct(dense(SEAMH, 14)), LIPD[LIPX > 659][::-1], C.side(dense([(2056, 1196), (2056, 1112)])), C.side(LT[::-1][1:]), C.side(dense([(1780, 1005), (1640, 878)])), C.side(arc(*ARR, 73.8, 122.6)), C.side(DB[::-1]), C.side(TOPG[::-1]), ct(dense([(800, -1030), (767, -1098)])))
    S['tip'] = ring(C.side(cut(BELT, -1030, -900)), C.side([(-862, 1222)]), C.side(cut(TOPG, -1030, -866)[::-1]))
    df = DF[DF[:, 1] <= 1111]; md = MID[MID[:, 1] <= 1155]; S['doorf'] = ring(C.side(cut(BELT, -900, 246)), C.side(md), C.side(dense([(192, 303), (-940, 303)])), C.side(df[::-1]))
    S['winf'] = ring(C.side(cut(BELT, -900, 248)), C.side(MID[MID[:, 1] >= 1158][::-1]), C.side(cut(TOPG, -862, 345)[::-1]))
    S['doorb'] = ring(C.side(cut(BELT, 254, 1340)), C.side(DB), C.side(arc(*ARR, 122.6, 193.2)), C.side(dense([(1040, 303), (192, 303)])), C.side(md[::-1]))
    tb = np.vstack([t for t in TOPG if t[0] >= 345]); S['winb'] = ring(C.side(cut(BELT, 254, 1340)), C.side(tb[::-1]), C.side(MID[MID[:, 1] >= 1158]))
    S['clad'] = czs(np.vstack([[(-1034, 458)], spline([(-900, 460), (-800, 488), (-700, 520), (-550, 555), (-400, 562), (0, 580), (190, 592), (500, 600), (600, 583), (700, 550), (800, 524), (900, 508), (1062, 505)], 20), [(1050, 480), (190, 460), (-900, 436), (-1036, 432)]]))
    return S
S = shapes()
def grown(p, k=2.2): return p.buffer(-k, join_style=1)
def decal(sh, G, g, m, off=.7, cell=(20, 20)): return panel(sh, G, g, m, 0, off=off, cell=cell)
fp, tp = FRONT.pts, lambda p: TAIL.pts([(x, float(rz(z))) for x, z in p])
fpoly = lambda p, r=0: rnd(Polygon(fp(dense(p, 14))).buffer(0), r) if r else Polygon(fp(dense(p, 14))).buffer(0)
tpoly = lambda p, r=0: rnd(Polygon(tp(dense(p, 14))).buffer(0), r) if r else Polygon(tp(dense(p, 14))).buffer(0)
ez = H.at(*H.top(e3).T)[0][:, 2]/ZS                                # photo height of the hood edge along the nose
def front_shapes():
    F = {}; es = np.c_[[float(FRONT.s_of_y(y)) if x > 500 else float(FRONT.s_of_x(x)) for x, y in e3], ez-1]; F['edge'] = es
    sA = [(float(FRONT.s_of_y(y)), z) for y, z in arc(*ARF, 180-math.degrees(math.asin((858-397)/475.)), 194.6)]; F['arch'] = sA
    top = es[e3[:, 1] <= -1800]; F['skin'] = bothx(ring(top, FRONT.ypts([(-1798, 893), (-1692, 860)]), sA, [(0, sA[-1][1])]))
    lt = es[(e3[:, 0] >= 500) & (e3[:, 1] <= -1800)]; F['lamp'] = ring(lt, FRONT.ypts(spline([(-1800, 890), (-1850, 862), (-1920, 812), (-1980, 782), (-2050, 764)], 14)), fp(spline([(780, 757), (650, 738), (592, 730), (553, 752), (500, 812)], 14)))
    F['grille'] = rnd(bothx(fpoly(spline([(0, 850), (200, 848), (370, 841), (432, 822), (452, 780), (450, 700), (430, 620), (390, 562), (300, 530), (150, 516), (0, 512)], 14).tolist()+[(0, 850)])), 6)
    F['vent'] = fpoly([(780, 688), (800, 694), (850, 693), (872, 680), (866, 600), (850, 520), (820, 472), (790, 452), (780, 470), (780, 688)], 8)
    F['strip'] = ring(fp([(0, 475), (380, 475), (470, 450), (600, 410), (760, 414)]), FRONT.ypts([(-2030, 432), (-1985, 436), (-1985, 400), (-2060, 398)]), fp([(850, 388), (825, 352), (800, 340), (540, 330), (0, 320)]))
    F['mesh2'] = ring(fp([(0, 450), (330, 450), (430, 440), (525, 385), (525, 338), (0, 326)]))
    F['chin'] = ring(fp([(0, 287), (790, 298), (845, 274)]), FRONT.ypts([(-2040, 288), (-1985, 296)]), FRONT.ypts([(-1985, 215), (-2150, 235)]), fp([(700, 212), (480, 200), (0, 200)])); return F
F = front_shapes()
def rear_shapes():
    T = {}; yp = TAIL.ypts; ar = yp(arc(*ARR, 73.8, -14)); T['arch'] = ar; s55 = lambda z: tp([(655, z)])[0]
    T['gate'] = unary_union([rnd(bothx(ring(tp([(0, 1210), (655, 1210), (655, 678), (0, 678)]))), 40), bothx(ring(tp([(0, 1210), (655, 1210), (655, 1000), (0, 1000)])))])
    T['white'] = bothx(ring([(0, 1199)], yp([(2060, 1199), (2060, 1112)]), yp(LT[::-1]), yp([(1642, 878)]), [q for q in ar if q[1] > 540], [(0, 540)]))
    T['lampo'] = ring(yp(LT), tp([(655, 1073)]), tp([(655, 955), (738, 958)]), yp(spline([(2060, 1006), (1950, 1006), (1782, 1003)], 14)))
    T['lampi'] = ring(tp([(651, 1073), (350, 1072), (330, 1060), (400, 1000), (440, 980), (560, 965), (600, 955), (651, 955)]))
    T['trap'] = bothx(ring(tp([(0, 673), (300, 673), (492, 478), (0, 478)]))); T['low'] = bothx(ring([(0, 537)], yp([(1980, 531)]), [q for q in ar if q[1] < 531 and q[1] > 292], yp([(2140, 300), (2200, 300)]), tp([(560, 215), (0, 205)])))
    T['tab'] = ring(yp([(1992, 512), (2130, 508), (2095, 392), (2060, 376), (1998, 366)])); T['refl'] = tpoly([(575, 380), (765, 378), (740, 353), (595, 355), (575, 380)]); T['vent'] = tpoly([(805, 612), (780, 604), (786, 560), (826, 508), (832, 516), (806, 580), (805, 612)], 3)
    T['diff'] = bothx(ring(tp([(0, 332), (440, 332), (492, 308), (582, 212), (0, 206)]))); return T
T = rear_shapes()
def hexes(x0, z0, x1, z1, px, pz, t):
    """honeycomb lines: flat-topped cells"""
    L = []; w1, i = px*.32, 0
    for i in range(int((x1-x0)/px)+2):
        for j in range(int((z1-z0)/pz)+2):
            cx, cz = x0+i*px, z0+(j+.5*(i % 2))*pz; P = [(cx-w1, cz-pz/2), (cx+w1, cz-pz/2), (cx+px-w1, cz), (cx+w1, cz+pz/2)]; L += [LineString(P[:3]), LineString([(cx+px-w1, cz), (cx+w1, cz+pz/2)])]
    return unary_union([q.buffer(t/2, cap_style=2, join_style=1, quad_segs=1) for q in L])
FO = (0, 0, 0)
def liner(a, yc, zc, r, a0, a1, G):
    TT = np.linspace(a0, a1, 44); V, N = [], []; ps = [(yc+r*cos(radians(t)), (zc+r*sin(radians(t)))*ZS) for t in TT]; xo = [float(G.at(y, G.b_of(y, max(z, 300), 2)[0])[0][0, 0]) for y, z in ps]
    for (y, z), x, t in zip(ps, xo, TT):
        for xx in (x-10, x-60, 560): V.append((xx, y, z)); N.append((0, -cos(radians(t)), -sin(radians(t))))
    Q = [[i*3+j, i*3+j+1, i*3+j+4, i*3+j+3] for i in range(43) for j in range(2)]; a.add(V, N, Q, 'foam'); a.add(np.array(V)-np.array(N)*3, -np.array(N), [f[::-1] for f in Q], 'foam')
    o = len(ps); z0 = zc*ZS; V = [(560, y, z) for y, z in ps]+[(560, yc+(y-yc)*.45, z0+(z-z0)*.45) for y, z in ps]; a.add(V, [(1, 0, 0)]*len(V), [[i, i+1, i+1+o, i+o][::-1] for i in range(o-1)], 'foam'); a.add(V, [(-1, 0, 0)]*len(V), [[i, i+1, i+1+o, i+o] for i in range(o-1)], 'foam')
def body():
    c = Comp('BODY', 'Exterior body'); G = c.group
    G('Front wings', (0, -200, 330), .1, .7); G('Headlamps', (0, -760, 260), 0, .7); G('Front bumper', (0, -700, 0), 0, .7); G('Grille and lower intake', (0, -1080, -120), .05, .75); G('Grille sensors', (0, -1500, 40), .1, .8); G('Windscreen', (0, -330, 900), .1, .8); G('Glass roof', (0, 80, 1050), .15, .85); G('Rear roof panel', (0, 330, 800), .15, .85); G('Body sides', (0, 60, 520), .1, .8); G('Rear bumper', (0, 900, -60), .1, .8); G('Tail lamps', (0, 1250, 120), .1, .8); G('Rear lower trim', (0, 1150, -330), .1, .8); G('Side sills', (0, 0, -420), 0, .7); G('Wheel-arch liners', (0, 0, -160), .2, .9)
    for g in ('Front wings', 'Front bumper', 'Rear roof panel', 'Body sides', 'Rear bumper'): c.groups[g]['shell'] = 1
    ps = lambda g, n, s, note='': place_sheet(c, g, n, s, note)
    # ---- wings, windscreen, roof
    flapp = Polygon(H.side(dense(spline([(-1290, 940), (-1270, 1000), (-1230, 1018), (-1080, 1020), (-1045, 1000), (-1048, 930), (-1068, 862), (-1095, 842), (-1155, 842), (-1270, 905)], 12).tolist()+[(-1290, 940)], 12))).buffer(0)
    for k, nm in ((1, 'left'), (-1, 'right')): s = Sheet(); p = grown(S['wing']); panel(s, H, p.difference(flapp) if k > 0 else p, 'paint', 15, 'paintin', cell=(22, 20)); ps('Front wings', 'Front wing, '+nm, s if k > 0 else mirrored(s), 'Aluminium panel over the front wheel.')
    s = Sheet(); panel(s, H, grown(flapp, 1.6), 'paint', 8, 'paintin', cell=(20, 20)); panel(s, H, flapp.buffer(4), 'trimdk', 3, off=-20, cell=(30, 30)); ps('Front wings', 'Charge port flap', s, 'The car charges here, on the left front wing.')
    b = B()
    s = Sheet(); cowl = sym(ring(H.top(COWL-[0, 14]), H.top([(792, -1100)]), [(-1080, H.top([(560, -1080)])[0, 1]), (-1080, 0)])); panel(s, H, cowl, 'trimdk', 8, off=-26, cell=(26, 26)); ps('Windscreen', 'Cowl panel', s, 'Black tray that drains rain and feeds cabin air.')
    cz = lambda x, y: float(C.at(y, C.top([(abs(x), y)])[0, 1])[0][0, 2])
    for px, py, qx, qy in ((560, -1236, -90, -1262), (-120, -1300, -690, -1130)):
        P = [(px+(qx-px)*t, py+(qy-py)*t, 0) for t in np.linspace(0, 1, 16)]; P = [(x, y, max(cz(x, y)+11, 1078)) for x, y, _ in P]; sweep(b, P, [(-6, 0), (6, 0), (3, 10), (-3, 10)], 'trimdk'); sweep(b, [(x, y-9, z-5) for x, y, z in P], [(-1.5, -4), (1.5, -4), (1.5, 4), (-1.5, 4)], 'rubber'); q = P[0]; b.cyl((q[0], q[1], q[2]-24), 17, 34, 'trimdk', 'z', 24)
    c.part('Windscreen', 'Wipers', b, .6, 'Two wipers parked under the hood edge.')
    fr = S['screen'].buffer(-50, join_style=1); s = Sheet(); top_ = S['screen'].intersection(rect(-560, -900, 0, 900)); ed = unary_union([S['screen'].difference(fr), top_]); panel(s, C, ed, 'gloss', 5, 'trimdk', cell=(26, 26)); ps('Windscreen', 'Printed black border', s, 'Hides the glue line and the camera area behind the mirror.'); s = Sheet(); panel(s, C, fr.difference(top_).buffer(.2), 'glass', 4.5, back=False, cell=(26, 26), roll=.2); ps('Windscreen', 'Windscreen glass', s, 'Laminated safety glass.')
    s = Sheet(); panel(s, C, grown(S['roof'], 1), 'piano', 5, 'trimdk', cell=(26, 26)); ps('Glass roof', 'Panoramic glass roof', s, 'One dark pane from the windscreen to the rear seats.')
    s = Sheet(); panel(s, C, grown(S['roofw']), 'paint', 14, 'paintin', cell=(24, 24)); ps('Rear roof panel', 'Rear roof panel', s, 'White panel with the scalloped edge seen from above.')
    b = B(); V = []; A = np.linspace(0, 2*pi, 28, endpoint=False)
    for h, k in ((0, 1), (18, .92), (34, .74), (44, .45), (47, .12)): V += [(30*k*cos(a), 1200+34*(1-k)+92*k*sin(a), cz(0, 1200+92*k*sin(a))-3+h) for a in A]
    b.add(V, [[i*28+j, i*28+(j+1) % 28, (i+1)*28+(j+1) % 28, (i+1)*28+j] for i in range(4) for j in range(28)]+[list(range(112, 140))], 'paint'); c.part('Rear roof panel', 'Antenna fin', b, 0, 'Radio, phone and satellite antennas.', recalc=True)
    # ---- one-piece body side: pillar, roof rail, rear quarter
    pair(c, 'Body sides', 'Body side', lambda a: panel(a, C, grown(S['side'], 1.2), 'paint', 15, 'paintin', cell=(22, 20)), 'One long pressing: windscreen pillar, roof rail and rear quarter.'); pair(c, 'Body sides', 'Black corner trim', lambda a: panel(a, C, grown(S['tip'], 1), 'gloss', 14, 'trimdk', off=-1, cell=(18, 18)), 'Gloss black corner ahead of the front door glass.')
    # ---- nose
    lamps = bothx(F['lamp']); vents = bothx(F['vent']); strip = bothx(F['strip']); chin = bothx(F['chin']); hole = F['grille']
    s = Sheet(); panel(s, H, grown(S['nosetop'], 1.2), 'paint', 15, 'paintin', cell=(20, 20)); panel(s, FG, F['skin'].difference(unary_union([lamps.buffer(1.5), vents, strip, chin, hole])), 'paint', 16, 'paintin', cell=(20, 16)); ps('Front bumper', 'Front bumper skin', s, 'White cover round the grille, from wheel arch to wheel arch.')
    s = Sheet(); panel(s, FG, unary_union([strip, chin]).difference(bothx(F['mesh2'])).buffer(1), 'trim', 26, 'trimdk', off=-5, cell=(22, 14), roll=2.5); ps('Grille and lower intake', 'Black lower trim', s, 'Unpainted plastic, cheap to replace after a scrape.')
    pair(c, 'Grille and lower intake', 'Side air slot', lambda a: panel(a, FG, F['vent'].buffer(1), 'trimdk', 8, off=-26, cell=(16, 16)), 'Leads air round the front wheel.')
    s = Sheet(); panel(s, FG, hole.buffer(3).difference(hole.buffer(-20)), 'grille', 44, off=2, cell=(18, 14), roll=5); ps('Grille and lower intake', 'Grille frame', s, 'Gloss black surround.')
    yg = -2282; gx = lambda p: Polygon([(float(np.interp(abs(a), FG.a[len(FG.a)//2:], FG.P[len(FG.a)//2:, 60, 0]))*(1 if a >= 0 else -1), z*ZS) for a, z in p.exterior.coords]).buffer(0)
    b = B(); b.prism(gx(hole).buffer(-6).intersection(hexes(-460, 490, 460, 850, 57, 33, 5.2)), yg-10, yg+12, 'grille'); c.part('Grille and lower intake', 'Honeycomb grille', b, 0, 'Air for the radiator comes through here.', smooth=20)
    b = B(); b.prism(gx(hole).buffer(8), yg+52, yg+56, 'dark'); m2 = gx(bothx(F['mesh2'])); b.prism(m2.buffer(8), yg+30, yg+34, 'dark'); c.part('Grille and lower intake', 'Dark backing', b); b = B(); b.prism(m2.intersection(hexes(-540, 310, 540, 450, 57, 33, 5.2)), yg-22, yg-4, 'grille'); c.part('Grille and lower intake', 'Lower honeycomb', b, 0, 'Second air intake.', smooth=20)
    yp = -2362; b = B(); b.prism(rrect(-163, 312, 163, 488, 8, 5), yp, yp-6, 'trimdk'); b.box(-120, 120, yp, yp+40, 340, 460, 'trimdk'); [screw(b, x, yp-6, z, 5, 'grey') for x in (-90, 90) for z in (330, 466)]; b.prism(rrect(112, 440, 136, 468, 3, 3), yp-6, yp-9, 'dark'); c.part('Grille and lower intake', 'Number plate holder', b, 1, 'Empty plate carrier, as in the photo.')
    b = B()
    for x, z in ((-328, 497), (328, 497), (-805, 433), (805, 433)): p, n = [q[0] for q in FG.at(*np.array(fp([(x, z)])).T)]; e = B(); e.cyl((0, 0, 0), 10, -3, 'paint', 'y', 28); e.cyl((0, -3, 0), 6.5, -1, 'grey', 'y', 24); b.join(e, onto(Vector(p)-Vector(n)*1.5, n))
    c.part('Front bumper', 'Parking sensors', b, .3, 'Short-range ultrasonic sensors.')
    # ---- headlamps
    L = F['lamp']; Lz = lambda p: Polygon(fp(dense(p, 10))).buffer(0).intersection(L)
    pair(c, 'Headlamps', 'Headlamp housing', lambda a: panel(a, FG, L, 'gloss', 8, 'trimdk', off=-34, cell=(16, 12)), 'Black inner shell.'); pair(c, 'Headlamps', 'Clear lens', lambda a: panel(a, FG, L.buffer(-1), 'lens', 5, off=-.5, cell=(16, 12), back=False), 'Scratch-resistant clear cover.')
    j1, j2 = [(716, 860), (730, 860), (712, 772), (700, 742), (596, 730), (582, 744), (690, 758), (702, 776)], [(873, 912), (889, 912), (862, 800), (836, 775), (724, 756), (720, 770), (828, 788), (850, 808)]
    def drl(a): [panel(a, FG, Lz(q+q[:1]), 'ledw', 10, off=-9, cell=(14, 10), roll=2) for q in (j1, j2)]
    pair(c, 'Headlamps', 'Daytime running lights', drl, 'Two hook-shaped white light guides.'); pair(c, 'Headlamps', 'Amber side marker', lambda a: panel(a, FG, ring(FRONT.ypts([(-1972, 905), (-1905, 905), (-1832, 868), (-1990, 762), (-2010, 768)])).intersection(L.buffer(-6)), 'amber', 10, off=-9, cell=(14, 12)), 'Turn signal and side marker.')
    b = B()
    for x, z, w_ in ((640, 795, 50), (790, 822, 50)):
        p, n = [q[0] for q in FG.at(*np.array(fp([(x, z)])).T)]; e = B(); r_ = rrect(-w_, -20, w_, 20, 5, 4); e.prism(outline(r_, 3), 0, -16, 'nickel'); [e.box(-w_+3+i*(2*w_-6)/3+2, -w_+3+(i+1)*(2*w_-6)/3-2, -9, -2, -16, 16, 'proj') for i in range(3)]; e.prism(r_, 0, -2, 'dark'); b.join(e, onto(Vector(p)-Vector(n)*32, n) @ Matrix.Rotation(radians(-5), 4, 'Y'))
    pairb(c, 'Headlamps', 'LED projector modules', b, 0, 'Two lens blocks per side make the road beam.')
    # ---- sensors in the grille
    b = B(); y0 = yg-6; b.prism(rrect(-57, 676, 57, 792, 34, 8), y0, y0-62, 'gloss'); b.prism(rrect(-44, 700, 44, 770, 18, 6), y0-62, y0-66, 'radome'); b.prism(rrect(-26, 684, 26, 691, 3, 3), y0-62, y0-65, 'ledw'); b.prism(rrect(-29, 580, 29, 678, 7, 4), y0-4, y0-48, 'trimdk'); lens(b, 0, y0-48, 640, 11); b.prism(Polygon([(-38, 544), (38, 544), (26, 582), (-26, 582)]), y0, y0-40, 'trimdk'); c.part('Grille sensors', 'Front radar and camera', b, 2, 'Radar and camera look straight ahead, close to the road.')
    # ---- tail
    s = Sheet(); lampo = bothx(T['lampo']); vt = bothx(T['vent']); panel(s, TG, T['white'].difference(unary_union([T['gate'].buffer(2.4), lampo.buffer(1.4), T['trap'], vt])), 'paint', 15, 'paintin', cell=(20, 16)); panel(s, TG, bothx(T['tab']), 'paint', 14, 'paintin', off=2, cell=(18, 14)); ps('Rear bumper', 'Rear bumper skin', s, 'White cover with sharp corners that let the air break away cleanly.')
    s = Sheet(); low = T['low'].difference(bothx(T['tab']).buffer(1)).difference(T['diff']); panel(s, TG, low, 'trim', 24, 'trimdk', cell=(20, 16), roll=2.5); panel(s, TG, T['trap'].buffer(3), 'trim', 10, 'trimdk', off=-14, cell=(24, 18)); ps('Rear lower trim', 'Black lower bumper', s, 'Unpainted lower section and plate panel.')
    s = Sheet(); panel(s, TG, T['diff'].buffer(4), 'trimdk', 8, off=-46, cell=(24, 18)); panel(s, TG, T['diff'].difference(T['diff'].buffer(-11)).intersection(rect(-3000, 290, 3000, 420)), 'gloss', 40, off=-4, cell=(20, 14), roll=2); ps('Rear lower trim', 'Diffuser', s, 'Guides the air out from under the car.')
    b = B(); [b.prism(Polygon([(2180, 286), (2290, 300), (2290, 376), (2200, 376)]), x-5, x+5, 'trimdk', 'x') for x in (-300, 300)]; c.part('Rear lower trim', 'Diffuser fins', b, 1); pair(c, 'Rear lower trim', 'Rear reflector', lambda a: panel(a, TG, T['refl'], 'reflector', 8, off=2, cell=(18, 12)), 'Red reflector.'); pair(c, 'Rear lower trim', 'Side vent', lambda a: panel(a, TG, T['vent'], 'dark', 6, off=-18, cell=(12, 12)))
    yq = 2296; b = B(); q0, q1 = [float(rz(z))*ZS for z in (488, 640)]; b.prism(rrect(-163, q0, 163, q1, 8, 5), yq, yq+5, 'trimdk'); [screw(b, x, yq+5, z, 5, 'grey', 'y', 1) for x in (-90, 90) for z in (q0+16, q1-16)]; c.part('Rear lower trim', 'Rear plate holder', b, 1); b = B()
    for x, z in ((-720, 418), (720, 418), (-335, 415), (335, 415)): p, n = [q[0] for q in TG.at(*np.array(tp([(x, z)])).T)]; e = B(); e.cyl((0, 0, 0), 11, -3, 'trim', 'y', 28); b.join(e, onto(Vector(p), n))
    c.part('Rear lower trim', 'Rear parking sensors', b, .3); taillamp(c, 'Tail lamps', T['lampo'], [(655, 966), (712, 968), (752, 997), (870, 998), (870, 1006), (748, 1006), (706, 978), (655, 976)])
    # ---- sills and liners
    ya = np.arange(-1030, 1031, 12.); wv = np.interp(ya, AY, w)-tuck(ya, 310.); rows = [np.stack([wv+a, np.full_like(ya, z*ZS)], 1) for a, z in ((-30, 303), (-9, 302), (-2, 290), (-3, 262), (-10, 236), (-26, 224), (-120, 222), (-260, 222))]
    Q = bspline_rows(np.stack(rows, 1), 80, False); LL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=1), axis=2).mean(0))]; bb = np.linspace(0, LL[-1], 80); P = np.stack([np.stack([np.interp(bb, LL, r[:, 0]), np.full(80, y), np.interp(bb, LL, r[:, 1])], 1) for r, y in zip(Q, ya)]); SG = Grid(ya, bb, P, (0, 0, 300)); pair(c, 'Side sills', 'Side sill', lambda a: panel(a, SG, rect(-1030, 0, 1030, LL[-1]), 'trim', 12, 'trimdk', cell=(48, 10), roll=2.5), 'Dark cover over the strong beam beside the battery.')
    pair(c, 'Wheel-arch liners', 'Front liner', lambda a: liner(a, *ARF[:2], 470, -9, 190, H), 'Felt-like liner that keeps spray and noise out.'); pair(c, 'Wheel-arch liners', 'Rear liner', lambda a: liner(a, *ARR[:2], 471, -4, 192, C), 'Felt-like liner that keeps spray and noise out.'); return c
def taillamp(c, g, poly, line, o=None):
    ln = Polygon(tp(dense(line+line[:1], 10))).buffer(0); z = poly.bounds
    pair(c, g, 'Red tail lamp', lambda a: panel(a, TG, poly, 'tail', 22, 'trimdk', off=1, cell=(18, 10)), 'Deep red cover.', o); pair(c, g, 'Tail light strip', lambda a: panel(a, TG, ln.intersection(poly.buffer(-2)), 'ledred', 3, off=3.4, cell=(14, 8), roll=.8), 'Bright strip with the kinked shape from the photo.', o)
    bl = unary_union([rect(q, rz(1030), q+9, rz(1058)) for q in np.arange(z[0]+12, z[2]-14, 13)]).intersection(poly.buffer(-9)); pair(c, g, 'LED blocks', lambda a: panel(a, TG, bl, 'red', 1.5, off=2, cell=(40, 40), roll=.4) if not bl.is_empty else a, 'Small LEDs for brake and turn signals.', o)

HP = (0, 1402, 1470)                                             # tailgate hinge line
TRL = [(0, 1702), (200, 1690), (400, 1646), (545, 1576), (620, 1500), (650, 1446)]                     # rear edge of the spoiler, from above
def hatch():
    c = Comp('HATCH', 'Tailgate'); G = c.group; o = tuple(-v for v in HP); G('Spoiler', (0, 120, 520), 0, .6)['shell'] = 1; G('Rear window', (0, 220, 330), .05, .65); G('Outer panel', (0, 420, 60), 0, .7)['shell'] = 1; G('Lamps', (0, 760, 60), .05, .75); G('Rear camera', (0, 900, 160), .1, .8); G('Inner frame'); G('Inner trim', (0, -140, -400), .2, .9)
    put = lambda g, n, s, note='': place_sheet(c, g, n, s.shift(o), note)
    def pb(g, n, b, bev=0, note='', **k): b.v = [(x+o[0], y+o[1], z+o[2]) for x, y, z in b.v]; return c.part(g, n, b, bev, note, **k)
    gl = sym(ring(C.top(spline([(0, 1628), (300, 1612), (500, 1545), (580, 1490), (640, 1450)], 14)), C.top(spline([(645, 1490), (650, 1600), (646, 1700), (628, 1790), (570, 1905), (460, 2020), (310, 2112), (150, 2166), (0, 2188)], 14))))
    s = Sheet(); panel(s, C, rnd(grown(S['hatch']).difference(gl), 3).intersection(rect(1560, -900, 2400, 900)), 'paint', 14, 'paintin', cell=(20, 20)); panel(s, TG, grown(T['gate']).intersection(rect(-3000, 600, 3000, 1199)).difference(bothx(T['lampi']).buffer(1.4)), 'paint', 14, 'paintin', cell=(20, 16)); put('Outer panel', 'Tailgate skin', s, 'White outer panel with a small ducktail edge.')
    s = Sheet(); band = rnd(gl, 4).buffer(-1); clear = sym(ring(C.top(spline([(0, 1668), (300, 1656), (450, 1640)], 14)), C.top(spline([(520, 1700), (500, 1850), (430, 1980), (290, 2085), (140, 2134), (0, 2152)], 14)))); panel(s, C, band.difference(clear), 'gloss', 5, 'trimdk', cell=(22, 22)); put('Rear window', 'Black window border', s, 'Black print round the glass.'); s = Sheet(); panel(s, C, clear.buffer(.3), 'glassdk', 5, back=False, cell=(24, 24), roll=.2); put('Rear window', 'Rear window glass', s, 'Tinted, with fine heating wires.')
    s = Sheet(); [panel(s, C, rect(y, -470, y+1.4, 470).intersection(clear.buffer(-16)), 'cuacc', 0, off=-6, cell=(40, 40)) for y in range(1690, 2130, 34)]; put('Rear window', 'Heating wires', s, 'Clear mist from the glass.')
    # spoiler: carries the roof line backwards over the glass
    a, bx = np.linspace(0, 400, 81), np.arange(-650, 651, 5.); yt = np.interp(np.abs(bx), *zip(*spline(TRL, 6.))); t = a/400; P = np.zeros((81, len(bx), 3)); zf = np.array([float(C.at(1392, C.top([(abs(x), 1392)])[0, 1])[0][0, 2]) for x in bx]); zt = (1500-(np.abs(bx)/600)**2.4*88)*ZS
    P[..., 0] = bx; P[..., 1] = 1392+(yt-1392)*t[:, None]; slope = (np.interp(1400, AY, sil)-np.interp(1360, AY, sil))/40*ZS; L_ = (yt-1392); tt = t[:, None]; P[..., 2] = zf*(2*tt**3-3*tt**2+1)+(tt**3-2*tt**2+tt)*L_*slope+zt*(3*tt**2-2*tt**3)+(tt**3-tt**2)*L_*-.14; SP = Grid(a, bx, P, (0, 1500, 0))
    out = rrect(2, -646, 398, 646, 10, 4); slot = rnd(Polygon([(30, -405), (30, 405), (118, 372), (128, 0), (118, -372)]), 14); s = Sheet(); panel(s, SP, out.difference(slot), 'paint', 20, 'paintin', cell=(16, 22), roll=4); put('Spoiler', 'Roof spoiler', s, 'Air flows through the slot and over the window, which helps keep the glass clean.'); s = Sheet(); panel(s, SP, slot.buffer(4), 'gloss', 4, off=-26, cell=(20, 24)); put('Spoiler', 'Spoiler slot', s)
    s = Sheet(); panel(s, C, rrect(1640, -190, 1650, 190, 4, 3), 'tail', 5, off=6, cell=(20, 20)); put('Spoiler', 'High brake light', s, 'Third brake light under the spoiler.')
    taillamp(c, 'Lamps', T['lampi'], [(650, 966), (596, 966), (548, 997), (440, 1000), (436, 1008), (552, 1006), (600, 976), (650, 976)], o)
    b = B(); q = lambda z: float(rz(z))*ZS; y0 = 2288; b.prism(rrect(-68, q(828), 68, q(960), 44, 8), y0-10, y0+8, 'paint'); b.prism(rrect(-76, q(950), 76, q(1104), 24, 6), y0-10, y0+74, 'paint'); b.prism(rrect(-34, q(842), 34, q(950), 9, 4), y0+8, y0+56, 'paint'); b.prism(rrect(-15, q(862), 15, q(928), 7, 4), y0+56, y0+59, 'paintin'); b.prism(rrect(-38, q(998), 38, q(1054), 8, 5), y0+74, y0+79, 'gloss'); R = Matrix.Rotation(pi, 4, 'Z'); lens(b, 0, -(y0+78), q(1026), 19, R); b.cyl((0, y0+74, q(974)), 6, 2, 'grey', 'y', 20); pb('Rear camera', 'Rear camera and radar', b, 5, 'Looks backwards. The lower box is a second sensor.')
    # inside
    inn = S['hatch'].buffer(-24).difference(gl.buffer(-34)).intersection(rect(1380, -900, 2180, 900)); s = Sheet(); panel(s, C, inn, 'trimdk', 24, off=-20, cell=(26, 26), roll=5); ga = grown(T['gate'], 22).intersection(rect(-3000, 700, 3000, 1185)); panel(s, TG, ga, 'trimdk', 12, off=-22, cell=(28, 24), roll=5); put('Inner frame', 'Inner frame', s, 'Stiff black frame that carries hinges, latch and struts.')
    s = Sheet(); panel(s, TG, bothx(tpoly([(0, 1130), (520, 1130), (560, 1060), (500, 780), (420, 730), (0, 730), (0, 1130)], 20)), 'trimdk', 14, off=-40, cell=(28, 24), roll=7); [panel(s, TG, bothx(tpoly([(x, 768), (x+46, 768), (x+46, 750), (x, 750), (x, 768)])), 'reverse', 3, off=-56, cell=(20, 20)) for x in (120, 300)]; put('Inner trim', 'Inner lining', s, 'Moulded lining with two boot lights.')
    b = B(); b.prism(cham(-44, 716, 44, 768, 8), 2238, 2206, 'body2'); sweep(b, [(-20, 2222, 716), (-20, 2222, 690), (20, 2222, 690), (20, 2222, 716)], [(5*cos(a), 5*sin(a)) for a in np.arange(8)*pi/4], 'steel', up=(0, 1, 0)); pb('Inner trim', 'Latch', b, 1, 'Locks onto the body.'); b = B()
    for x in (-430, 430): sweep(b, spline([(x, 1402, 1470), (x, 1440, 1452), (x, 1500, 1428), (x, 1560, 1406)], 14), [(-16, -4), (16, -4), (16, 4), (-16, 4)], 'body2'); b.cyl((x-24, 1402, 1470), 9, 48, 'steel', 'x', 24)
    pb('Inner frame', 'Hinges', b, .6, 'The tailgate turns about this line at the rear edge of the roof.'); return c

HH = (0, -1262, 1092); HANG = -58.; 
hoodz = lambda x, y: float(H.at(y, H.top([(abs(x), y)])[0, 1])[0][0, 2])
HX = 700.; HP_ = (-1700., hoodz(HX, -1700)-44); HL_ = (-1335., 842.)                            # hood strut: side position, hood end, body end
def bonnet():
    c = Comp('BONNET', 'Hood'); G = c.group; o = tuple(-v for v in HH); G('Hood skin', (0, -60, 420), 0, .6)['shell'] = 1; G('Inner frame'); G('Sound pad', (0, -20, -260), .15, .8); G('Latch and stops', (0, -40, -430), .2, .9); put = lambda g, n, s, note='': place_sheet(c, g, n, s.shift(o), note)
    def pb(g, n, b, bev=0, note='', **k): b.v = [(x+o[0], y+o[1], z+o[2]) for x, y, z in b.v]; return c.part(g, n, b, bev, note, **k)
    vent = sym(ring(H.top(spline([(0, -1892), (200, -1885), (325, -1862), (360, -1838)], 10)), H.top(spline([(352, -1822), (240, -1842), (0, -1856)], 10)))); s = Sheet(); panel(s, H, grown(S['hood']).difference(vent), 'paint', 12, 'paintin', cell=(22, 22)); put('Hood skin', 'Hood', s, 'Aluminium hood with a sunken centre.'); s = Sheet(); panel(s, H, vent.buffer(5), 'dark', 4, off=-16, cell=(24, 24)); [panel(s, H, rect(-1900, q-2, -1810, q+2).intersection(vent), 'grille', 10, off=-3, cell=(40, 40)) for q in range(-320, 321, 40)]; put('Hood skin', 'Hood air slot', s, 'Air from the nose flows out here and over the windscreen.')
    inn = S['hood'].buffer(-22); pad = rnd(inn.buffer(-88).intersection(rect(-2110, -900, -1440, 900)), 30); hol = unary_union([rnd(inn.buffer(-60).intersection(rect(-1405, a, -1330, b_)), 14) for a, b_ in ((-640, -350), (-310, -20), (20, 310), (350, 640))]); s = Sheet(); panel(s, H, inn.difference(pad.buffer(-24)).difference(hol), 'white2p', 14, off=-13, cell=(28, 28), roll=4); put('Inner frame', 'White inner frame', s, 'Pressed frame that stiffens the skin and folds in a crash.')
    s = Sheet(); panel(s, H, pad, 'foam', 12, off=-28, cell=(28, 28), roll=6); put('Sound pad', 'Black sound pad', s, 'Quietens the motor and pumps.'); s = Sheet(); [panel(s, H, rrect(-1474, q-36, -1456, q+36, 3, 3), 'white2p', 5, off=-38, cell=(40, 40)) for q in (-520, -260, 0, 260, 520)]; put('Sound pad', 'Pad clips', s)
    b = B(); at_ = lambda x, y, d: Vector((x, y, hoodz(x, y)-d))
    for x, y in ((-600, -2030), (600, -2030), (-300, -2160), (300, -2160), (-712, -1600), (712, -1600)): p = at_(x, y, 26); rod(b, p, p+Vector((0, 0, -24)), 11, 'rubber', 18, 14)
    for x in (-250, 250): p = at_(x, -2140, 28); b.box(x-40, x+40, p.y-18, p.y+18, p.z-6, p.z+4, 'trimdk'); sweep(b, [(x-20, p.y, p.z), (x-20, p.y, p.z-32), (x+20, p.y, p.z-32), (x+20, p.y, p.z)], [(4*cos(a), 4*sin(a)) for a in np.arange(8)*pi/4], 'steel', up=(0, 1, 0))
    for k in (-1, 1): b.cyl((k*HX-9, *HP_), 9, 18, 'steel', 'x', 20); b.box(k*HX-12, k*HX+12, HP_[0]-16, HP_[0]+16, HP_[1]+4, HP_[1]+16, 'trimdk')
    pb('Latch and stops', 'Latches and rubber stops', b, .5, 'Two loops drop into latches at the nose.'); b = B()
    for k in (-1, 1): x = k*730; beam(b, (x, -1256, 1080), (x, -1400, 1078), 26, 12, 'white2p', 3); b.cyl((x-20, -1262, 1080), 9, 40, 'steel', 'x', 20)
    pb('Inner frame', 'Hinge arms', b, .8, 'The hood turns about this line, just ahead of the windscreen.'); return c
