"""Exterior: wings, roof, glass, lamps, bumpers and trim. Outlines are traced from the photos (side: y, z; front and back: x, z; top: x, y)."""
from common import *
C, H = CABIN, HOOD; FG, TG = FRONT.G, TAIL.G
ARF, ARR = (-1500, 370, 452), (1500, 370, 452)                   # wheel openings
cut = lambda c, y0, y1: c[(c[:, 0] >= min(y0, y1)-.1) & (c[:, 0] <= max(y0, y1)+.1)]
OAF = spline([(-2085, 353), (-2078, 440), (-2048, 555), (-1995, 660), (-1905, 780), (-1800, 850), (-1690, 896), (-1590, 914), (-1500, 918), (-1420, 912), (-1345, 892), (-1230, 838), (-1130, 755), (-1045, 640), (-995, 530), (-972, 440), (-966, 365)], 10)     # outer edge of the black arch covers
OAR = spline([(962, 445), (982, 560), (1040, 690), (1130, 800), (1240, 872), (1322, 900), (1410, 914), (1500, 919), (1620, 908), (1750, 868), (1880, 790), (1975, 692), (2040, 592), (2076, 520)], 10)
BELT = spline([(-930, 1098), (-800, 1101), (-500, 1109), (-250, 1115), (0, 1122), (250, 1137), (500, 1150), (900, 1165), (1200, 1175), (1370, 1178)], 12)
TOPG = np.vstack([spline([(-930, 1098), (-800, 1190), (-650, 1300), (-500, 1400), (-400, 1452), (-300, 1495), (-200, 1522), (-100, 1539), (0, 1547), (250, 1553), (600, 1550), (900, 1539), (980, 1530)], 12), spline([(990, 1527), (1040, 1494), (1150, 1393), (1250, 1296), (1340, 1206), (1370, 1178)], 12)])
DF = spline([(-930, 1098), (-948, 1050), (-962, 950), (-970, 800), (-972, 650), (-970, 500), (-966, 365), (-966, 250)], 12)
MID = np.vstack([dense([(268, 1552), (213, 1139)], 12), spline([(211, 1133), (205, 1090), (195, 1000), (184, 850), (180, 700), (178, 550), (166, 420), (172, 330), (186, 250)], 12)])
DB = spline([(1370, 1178), (1398, 1148), (1407, 1116), (1396, 1070), (1360, 980), (1322, 900)], 12)
rex = lambda y: np.interp(y, AY, REx); czs = lambda pts, step=12: Polygon(C.side(dense(pts, step))).buffer(0)
rside = lambda y0, z0, y1, z1, r: czs(rrect(y0, z0, y1, z1, r, 6).exterior.coords)
WSB = spline([(0, -1296), (200, -1290), (400, -1262), (560, -1220), (690, -1160), (770, -1096)], 12); WST = spline([(0, -500), (200, -495), (400, -478), (657, -440)], 12)
COWL = spline([(0, -1348), (250, -1338), (450, -1304), (620, -1244), (740, -1160), (806, -1076)], 12)
YS0 = 1187.
SEAMH = [(596, 1187), (655, 1190), (690, 1204), (704, 1246), (716, 1320), (737, 1440), (752, 1600), (764, 1800), (770, 1960), (766, 2040)]     # tailgate opening, seen from above
LIPY = np.r_[np.arange(2040., 2212., 6.), np.arange(2212., 2235.6, .8)]; LIPD = C.side([(y, ZTOP) for y in LIPY]); LIPX = C.at(*LIPD.T)[0][:, 0]                 # rear edge
e3 = spline(E3, 8.); LX = 602.                                   # LX = tailgate gap, half width
def shapes():
    """every panel outline, in the domain of its surface"""
    S = {}; ht, ct = H.top, C.top; dg = dense([(-1345, 892), (-1070, 1098)], 12)
    S['hood'] = sym(ring(ht(e3[e3[:, 1] <= -1806]), H.side(cut(OAF, -1800, -1345)), H.side(dg[1:-1]), ht(COWL[::-1])))
    S['wing'] = ring(C.side(dg), C.side(dense([(-1060, 1099), (-936, 1103)])), C.side(DF[(DF[:, 1] <= 1096) & (DF[:, 1] >= 372)]), C.side(cut(OAF, -1345, -966)[::-1]))
    S['screen'] = sym(ring(ct(WSB), ct(np.c_[rex(np.arange(-1086, -444, 12.)), np.arange(-1086, -444, 12.)]), ct(WST[::-1])))
    S['roof'] = sym(ring(ct(WST), ct(np.c_[rex(np.arange(-436, 1186, 12.))-8, np.arange(-436, 1186, 12.)]), [(YS0, 0)]))
    S['hatch'] = sym(ring([(YS0, 0)], ct(dense(SEAMH, 14)), LIPD[LIPX < 764], [(YTOP, 0)]))
    LL = C.side(dense([(2120, 1058), (2078, 945), (1975, 740)], 12)); S['side'] = ring(ct(np.c_[rex(np.arange(-1084, 1186, 12.)), np.arange(-1084, 1186, 12.)]), ct(dense(SEAMH, 14)), LIPD[(LIPX < 764) & (LIPY < 2112)], LL, C.side(cut(OAR, 1322, 1972)[::-1]), C.side(DB[::-1]), C.side(TOPG[::-1]), C.side(dense([(-936, 1106), (-1060, 1103)])))
    df = DF; md = MID[MID[:, 1] <= 1134]; S['doorf'] = ring(C.side(cut(BELT, -930, 210)), C.side(md), C.side(dense([(186, 250), (-966, 250)])), C.side(df[::-1]))
    S['winf'] = ring(C.side(cut(BELT, -930, 210)), C.side(MID[MID[:, 1] >= 1138][::-1]), C.side(cut(TOPG, -930, 268)[::-1]))
    S['doorb'] = ring(C.side(cut(BELT, 214, 1370)), C.side(DB), C.side(cut(OAR, 962, 1322)[::-1]), C.side(dense([(962, 440), (962, 250), (186, 250)])), C.side(md[::-1]))
    tb = np.vstack([t for t in TOPG if t[0] >= 268]); S['winb'] = ring(C.side(cut(BELT, 214, 1370)), C.side(tb[::-1]), C.side(MID[MID[:, 1] >= 1138]))
    S['clad'] = czs([(-990, 353), (-966, 366), (-700, 482), (180, 520), (505, 550), (962, 446), (990, 440), (990, 200), (-990, 200)])
    return S
S = shapes()
def grown(p, k=2.2): return p.buffer(-k, join_style=1)
def decal(sh, G, g, m, off=.7, cell=(20, 20)): return panel(sh, G, g, m, 0, off=off, cell=cell)
KX = .86                                                         # photo x -> true x: nose and tail are nearer to the camera than the wheels
kx = lambda x, z: math.copysign(float(np.interp(abs(x), [0, 400, 605, 790, 940, 1050], [0, 344, 495, 588, 628, 752])), x) if z < 700 else x*KX      # low on the corners the side and top photos give a narrower nose than the front photo
fp, tp = lambda p: FRONT.pts([(kx(x, z), float(fz(z))) for x, z in p]), lambda p: TAIL.pts([(x*KX, float(rz(z))) for x, z in p])
fpoly = lambda p, r=0: rnd(Polygon(fp(dense(p, 14))).buffer(0), r) if r else Polygon(fp(dense(p, 14))).buffer(0)
tpoly = lambda p, r=0: rnd(Polygon(tp(dense(p, 14))).buffer(0), r) if r else Polygon(tp(dense(p, 14))).buffer(0)
ez = H.at(*H.top(e3).T)[0][:, 2]/ZS                                # height of the hood edge along the nose
def front_shapes():
    F = {}; yp = FRONT.ypts; es = np.c_[[float(FRONT.s_of_y(y)) if x > 500 else float(FRONT.s_of_x(x)) for x, y in e3], ez-1]; top = es[e3[:, 1] <= -1806]; ar = yp(cut(OAF, -2086, -1806)[::-1])
    F['band'] = ring(top[e3[e3[:, 1] <= -1806][:, 1] <= -1850], yp(spline([(-1862, 846), (-1920, 822), (-2010, 768), (-2085, 757)], 12)), fp([(700, 806), (520, 799), (300, 785), (0, 775)]))
    F['lamp'] = F['band'].intersection(rect(515*KX+6, 0, 3000, 2000)); F['black'] = bothx(F['band']).intersection(rect(-515*KX-4, 0, 515*KX+4, 2000))
    F['strip'] = ring(yp(spline([(-1834, 856), (-1862, 846), (-1920, 822), (-2010, 768), (-2085, 757)], 12)), fp([(700, 806), (520, 799), (300, 785), (0, 775), (0, 697), (200, 714), (500, 748), (700, 768), (850, 788)]), yp(spline([(-2020, 733), (-1970, 757), (-1900, 812), (-1834, 850)], 12)))
    F['low'] = ring(fp([(0, 555), (400, 555), (938, 553)]), yp([(-2085, 354), (-1990, 354), (-1990, 214)]), [(0, 214)])
    F['skid'] = ring(fp([(0, 467), (605, 467), (790, 356)]), yp([(-2055, 326), (-1995, 325), (-1995, 305), (-2055, 305)]), fp([(805, 330), (735, 330), (790, 258), (0, 258)]))
    F['intake'] = fpoly([(34, 418), (560, 418), (645, 341), (34, 341), (34, 418)], 5)
    F['skin'] = bothx(ring(top, ar, yp([(-2085, 354)]), fp([(938, 553), (400, 555), (0, 555)])))
    F['radar'] = rnd(ring(yp([(-2204, 684), (-2060, 690), (-2085, 530), (-2196, 530)])), 14); return F
F = front_shapes()
def rear_shapes():
    T = {}; yp = TAIL.ypts; ar = yp(cut(OAR, 1978, 2077)); LS = [(2120, 1058), (2078, 945)]
    T['gate'] = unary_union([rnd(rect(tp([(-700, 800)])[0][0], rz(697), tp([(700, 800)])[0][0], 1099), 10), rect(tp([(-700, 800)])[0][0], 900, tp([(700, 800)])[0][0], ZTOP-1.5)]).intersection(rect(-3000, 0, 3000, ZTOP-1.5))
    T['skin'] = bothx(ring([(0, ZTOP-1.5)], yp([(2118, ZTOP-1.5), (2078, 945), (1978, 742)]), ar, tp([(930, 502), (0, 502)])))
    T['lampo'] = ring(yp([(2116, ZTOP-2), (2080, 948)]), tp([(702, 953), (702, 1062)])).intersection(rect(0, 0, 3000, ZTOP-2)); T['lampi'] = ring(tp([(698, 1062), (698, 946), (0, 940), (0, 1062)])).intersection(rect(-1, 0, 3000, ZTOP-2))
    T['stripe'] = ring(tp([(0, 939), (700, 945)]), yp([(2077, 945), (2070, 928)]), tp([(700, 915), (0, 884)]))
    T['refl'] = ring(tp([(1012, 682), (932, 503), (0, 503), (0, 697), (556, 692), (590, 680)])); T['frame'] = tpoly([(732, 712), (732, 878), (944, 878), (944, 712), (732, 712)], 9)
    T['low'] = bothx(ring([(0, float(rz(500)))], tp([(930, 500)]), yp([(2075, 518), (1992, 470), (1992, 300), (2050, 268)]), tp([(850, 246), (0, 250)])))
    T['line'] = ring(yp([(1994, 458), (1994, 443)]), tp([(960, 441), (690, 441), (628, 499), (655, 499), (712, 458), (960, 457)])); T['corner'] = ring(yp([(1994, 436), (1994, 300), (2050, 270)]), tp([(960, 257), (872, 250), (696, 434), (960, 434)]))
    T['skid'] = ring(tp([(0, 490), (588, 490), (838, 256), (0, 262)])); T['slot'] = tpoly([(84, 432), (572, 432), (595, 408), (84, 408), (84, 432)], 3); return T
T = rear_shapes()
def letters(txt, w, bold=True, gap=1.):
    """lettering as shapes: w mm wide, centred"""
    cu = bpy.data.curves.new('t', 'FONT'); cu.font = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-%s.otf' % ('SemiBold' if bold else 'Regular'), check_existing=True); cu.body = txt; cu.space_character = gap; cu.resolution_u = 6; o = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    g = unary_union([Polygon([me.vertices[i].co[:2] for i in p.vertices]).buffer(1e-5) for p in me.polygons]); fo = cu.font; bpy.data.objects.remove(o); bpy.data.curves.remove(cu); bpy.data.fonts.remove(fo); x0, z0, x1, z1 = g.bounds; k = w/(x1-x0); return affinity.scale(affinity.translate(g, -(x0+x1)/2, -(z0+z1)/2), k, k, origin=(0, 0)).simplify(w*.0006)
def above_line():
    """side area above the shoulder line that runs through the door handles"""
    ys = np.arange(-960., 2131., 14.); return Polygon(C.side(np.r_[np.c_[ys, CRZ(ys)], np.c_[ys[::-1], CRZ(ys[::-1])+700]])).buffer(0)
def emblem(w):
    """the oval H badge, traced from the front photo"""
    q = [(262, 60), (335, 54), (298, 116), (330, 127), (420, 117), (572, 76), (612, 82), (490, 216), (443, 222), (478, 168), (455, 148), (400, 149), (300, 166), (185, 212), (152, 198)]; h = Polygon([((x-376)/345, (147-y)/107) for x, y in q]).buffer(0); el = Point(0, 0).buffer(1, 48)
    k = w/2; s = lambda g: affinity.scale(g, k, k*.5, origin=(0, 0)); o = s(el); return unary_union([o.difference(o.buffer(-k*.075)), rnd(s(h), k*.012).intersection(o)])
FO = (0, 0, 0)
def plate(b, mx, w=317*KX*2, h=138):
    e = B(); r = rrect(-w/2, -h/2, w/2, h/2, 12, 6); e.prism(r, 0, 8, 'trimdk'); e.prism(outline(r, 5), -4, 0, 'satin'); e.prism(r.buffer(-5), -2.4, 0, 'platew'); e.prism(outline(r.buffer(-9), 2), -3, -2, 'letter'); [e.prism(g, -3.6, -2.3, 'letter') for g in polys(letters('ROBOTAXI', w*.84))]; b.join(e, mx); return b
def liner(a, yc, zc, r, a0, a1, G):
    TT = np.linspace(a0, a1, 44); V, N = [], []; ps = [(yc+r*cos(radians(t)), (zc+r*sin(radians(t)))*ZS) for t in TT]; xo = [float(G.at(y, G.b_of(y, max(z, 300), 2)[0])[0][0, 0]) for y, z in ps]
    for (y, z), x, t in zip(ps, xo, TT):
        for xx in (x-10, x-60, 560): V.append((xx, y, z)); N.append((0, -cos(radians(t)), -sin(radians(t))))
    Q = [[i*3+j, i*3+j+1, i*3+j+4, i*3+j+3] for i in range(43) for j in range(2)]; a.add(V, N, Q, 'foam'); a.add(np.array(V)-np.array(N)*3, -np.array(N), [f[::-1] for f in Q], 'foam')
    o = len(ps); z0 = zc*ZS; V = [(560, y, z) for y, z in ps]+[(560, yc+(y-yc)*.45, z0+(z-z0)*.45) for y, z in ps]; a.add(V, [(1, 0, 0)]*len(V), [[i, i+1, i+1+o, i+o][::-1] for i in range(o-1)], 'foam'); a.add(V, [(-1, 0, 0)]*len(V), [[i, i+1, i+1+o, i+o] for i in range(o-1)], 'foam')
def body():
    c = Comp('BODY', 'Exterior body'); G = c.group
    G('Front wings', (0, -200, 330), .1, .7); G('Headlamps', (0, -760, 260), 0, .7); G('Front bumper', (0, -700, 0), 0, .7); G('Front sensors', (0, -1300, 120), .05, .8); G('Skid plate and intakes', (0, -1080, -160), .05, .75); G('Windscreen', (0, -330, 900), .1, .8); G('Roof panel', (0, 80, 1050), .15, .85); G('Body sides', (0, 60, 520), .1, .8); G('Rear bumper', (0, 900, -60), .1, .8); G('Tail lamps', (0, 1250, 120), .1, .8); G('Rear sensors', (0, 1600, 0), .1, .85); G('Rear lower trim', (0, 1150, -330), .1, .8); G('Arch covers', (0, 0, -240), 0, .7); G('Side sills', (0, 0, -480), 0, .7); G('Wheel-arch liners', (0, 0, -160), .2, .9)
    for g in ('Front wings', 'Front bumper', 'Roof panel', 'Body sides', 'Rear bumper'): c.groups[g]['shell'] = 1
    ps = lambda g, n, s, note='': place_sheet(c, g, n, s, note)
    fpt = lambda x, z, d=0: onto(*(lambda q: (Vector(q[0][0])+Vector(q[1][0])*d, q[1][0]))(FG.at(*np.array(fp([(x, z)])).T))); tpt = lambda x, z, d=0: onto(*(lambda q: (Vector(q[0][0])+Vector(q[1][0])*d, q[1][0]))(TG.at(*np.array(tp([(x, z)])).T)))
    # ---- wings, windscreen, roof
    pair(c, 'Front wings', 'Front wing', lambda a: panel(a, C, grown(S['wing']), 'paint', 15, 'paintin', cell=(20, 18)), 'Small panel behind the front wheel. The side lidar bolts onto it.')
    s = Sheet(); cowl = sym(ring(H.top(COWL-[0, 14]), H.top([(762, -1080)]), [(-1060, H.top([(560, -1060)])[0, 1]), (-1060, 0)])); panel(s, H, cowl, 'trimdk', 8, off=-26, cell=(26, 26)); ps('Windscreen', 'Cowl panel', s, 'Black tray that drains rain and feeds cabin air.'); b = B(); cz = lambda x, y: float(C.at(y, C.top([(abs(x), y)])[0, 1])[0][0, 2])
    for px, py, qx, qy in ((560, -1236, -90, -1268), (-120, -1304, -690, -1130)):
        P = [(px+(qx-px)*t, py+(qy-py)*t, 0) for t in np.linspace(0, 1, 16)]; P = [(x, y, max(cz(x, y)+11, 1090)) for x, y, _ in P]; sweep(b, P, [(-6, 0), (6, 0), (3, 10), (-3, 10)], 'trimdk'); sweep(b, [(x, y-9, z-5) for x, y, z in P], [(-1.5, -4), (1.5, -4), (1.5, 4), (-1.5, 4)], 'rubber'); q = P[0]; b.cyl((q[0], q[1], q[2]-24), 17, 34, 'trimdk', 'z', 24)
    c.part('Windscreen', 'Wipers', b, .6, 'Two wipers parked at the foot of the windscreen.')
    fr = S['screen'].buffer(-46, join_style=1); s = Sheet(); top_ = S['screen'].intersection(rect(-610, -900, 0, 900)); ed = unary_union([S['screen'].difference(fr), top_]); panel(s, C, ed, 'gloss', 5, 'trimdk', cell=(26, 26)); ps('Windscreen', 'Printed black border', s, 'Hides the glue line and the camera area behind the mirror.'); s = Sheet(); panel(s, C, fr.difference(top_).buffer(.2), 'glass', 4.5, back=False, cell=(26, 26), roll=.2); ps('Windscreen', 'Windscreen glass', s, 'Laminated safety glass.')
    s = Sheet(); panel(s, C, grown(S['roof'], 1.4), 'paint', 14, 'paintin', cell=(24, 24)); ps('Roof panel', 'Roof', s, 'Painted, as in the side, three-quarter and exploded photos. The top photo shows black glass instead.')
    b = B(); F_ = spline([(985, 0), (1040, 30), (1100, 66), (1124, 70), (1122, 44), (1136, 0)], 6); n = 24                         # shark fin
    V = []
    for i, t in enumerate(np.linspace(0, 1, 9)):
        h = 66*t; y0 = 985+110*t**1.05; y1 = 1136-14*t; hw = 30*(1-t)**.75+2.2
        for j in range(n): a = 2*pi*j/n; y = (y0+y1)/2-(y1-y0)/2*cos(a); V.append((hw*sin(a)*(1-.35*cos(a)), y, cz(0, (y0+y1)/2)-3+h))
    b.add(V, [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(8) for j in range(n)]+[list(range(8*n, 9*n))], 'trimdk'); c.part('Roof panel', 'Antenna fin', b, 0, 'Radio, phone and satellite antennas.', recalc=True)
    ys = np.arange(900., 2160., 14.); belt = Polygon(C.side(np.r_[np.c_[ys, CRZ(ys)], np.c_[ys[::-1], ys*0+330]])).buffer(0)          # below the shoulder line
    pair(c, 'Body sides', 'Body side', lambda a: [panel(a, C, q, 'paint', 15, 'paintin', cell=(20, 16)) for q in (grown(S['side'], 1.2).difference(belt.buffer(4)), grown(S['side'], 1.2).intersection(belt))]+[panel(a, C, grown(S['side'], 1.2).intersection(LineString(C.side(np.c_[np.arange(900., 2160., 14.), CRZ(np.arange(900., 2160., 14.))])).buffer(3, cap_style=2)), 'trim', 5, 'trimdk', off=-3, cell=(20, 9))], 'One long pressing: windscreen pillar, roof rail and rear quarter.')
    # ---- black arch covers and sills
    arch = lambda yc, zc, r, a0, a1: arc(yc, zc, r, a0, a1, 70); af = ring(H.side(OAF), H.side([(-966, 216), (-1036, 216), (-1052, 300)]), H.side(arch(*ARF, -4, 182))); ar_ = ring(C.side(OAR), C.side(arch(*ARR, 8, 184)), C.side([(1052, 300), (1036, 216), (962, 216)]))
    pair(c, 'Arch covers', 'Front arch cover', lambda a: panel(a, H, grown(af, 1), 'trim', 26, 'trimdk', off=5, cell=(20, 18), roll=3), 'Moulded guard against stones and scrapes.'); pair(c, 'Arch covers', 'Rear arch cover', lambda a: panel(a, C, grown(ar_, 1), 'trim', 26, 'trimdk', off=5, cell=(20, 18), roll=3), 'Moulded guard against stones and scrapes.')
    ya = np.arange(-962, 961, 12.); wv = np.interp(ya, AY, w)-tuck(ya, 252.); rows = [np.stack([wv+a, np.full_like(ya, z)], 1) for a, z in ((-30, 249), (-5, 248), (3, 243), (3, 232), (-4, 221), (-20, 215), (-120, 213), (-260, 213))]
    Q = bspline_rows(np.stack(rows, 1), 80, False); LL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=1), axis=2).mean(0))]; bb = np.linspace(0, LL[-1], 80); P = np.stack([np.stack([np.interp(bb, LL, r[:, 0]), np.full(80, y), np.interp(bb, LL, r[:, 1])], 1) for r, y in zip(Q, ya)]); SG = Grid(ya, bb, P, (0, 0, 300)); pair(c, 'Side sills', 'Side sill', lambda a: panel(a, SG, rect(-962, 0, 960, LL[-1]), 'trim', 12, 'trimdk', cell=(48, 10), roll=2.5), 'Dark cover over the strong beam beside the battery.')
    pair(c, 'Wheel-arch liners', 'Front liner', lambda a: liner(a, *ARF[:2], 449, -6, 184, H), 'Felt-like liner that keeps spray and noise out.'); pair(c, 'Wheel-arch liners', 'Rear liner', lambda a: liner(a, *ARR[:2], 449, -4, 186, C), 'Felt-like liner that keeps spray and noise out.')
    # ---- nose
    strip = bothx(F['strip']); rad = bothx(F['radar']); band = bothx(F['band']); s = Sheet(); panel(s, FG, F['skin'].difference(unary_union([strip.buffer(1), band.buffer(1), rad.buffer(-3)])), 'paint', 16, 'paintin', cell=(18, 14)); ps('Front bumper', 'Front bumper skin', s, 'Painted cover from wheel arch to wheel arch.')
    s = Sheet(); notch = rect(-14, 0, 14, 3000); panel(s, FG, strip.difference(notch).buffer(-1), 'satin', 14, 'trimdk', off=1.5, cell=(18, 12), roll=2); ps('Front bumper', 'Satin silver strip', s, 'Bright line under the lamps, with a black joint in the middle.'); s = Sheet(); panel(s, FG, strip.intersection(notch).buffer(1), 'trimdk', 12, off=0, cell=(14, 12)); ps('Front bumper', 'Centre joint', s)
    skid, slot = bothx(F['skid']), bothx(F['intake']); s = Sheet(); low = bothx(F['low']); panel(s, FG, low.difference(skid).buffer(-.8), 'trim', 22, 'trimdk', cell=(20, 14), roll=2.5); ps('Skid plate and intakes', 'Black lower bumper', s, 'Unpainted plastic, cheap to replace after a scrape.')
    s = Sheet(); panel(s, FG, skid.difference(slot).buffer(-1), 'silver', 30, 'trimdk', off=9, cell=(18, 14), roll=3.5); ps('Skid plate and intakes', 'Silver skid plate', s, 'Silver guard that runs up into the bumper corners.')
    s = Sheet(); panel(s, FG, slot.buffer(3), 'dark', 4, off=-46, cell=(24, 20)); [panel(s, FG, slot.buffer(1).intersection(rect(-900, z, 900, z+3.5)), 'grille', 14, off=-26, cell=(24, 14), roll=.8) for z in np.arange(301, 364, 11.)]; [panel(s, FG, slot.buffer(1).intersection(rect(k*u-4, 0, k*u+4, 900)), 'grille', 26, off=-14, cell=(20, 14), roll=1) for k in (-1, 1) for u in (190, 350)]; ps('Skid plate and intakes', 'Lower air intakes', s, 'Shutters behind these openings let cooling air in only when it is needed.')
    def ribs(a): [panel(a, FG, fpoly([(684+i*21, 487-i*17), (972-i*7, 487-i*17), (969-i*7, 479-i*17), (694+i*21, 479-i*17), (684+i*21, 487-i*17)]), 'gloss', 8, off=4.5, cell=(24, 12), roll=1.5) for i in range(5)]
    pair(c, 'Skid plate and intakes', 'Corner ribs', ribs, 'Five slats in each bumper corner.')
    b = B(); p = FG.at(0, 562)[0][0]; plate(b, Matrix.Translation((0, p[1]-16, 562))); c.part('Front bumper', 'ROBOTAXI front plate', b, .5, 'As in the front photo.')
    b = B()
    for x, z in ((-422, 525), (422, 525), (-785, 530), (785, 530)): e = B(); e.cyl((0, 0, 0), 12, -3, 'trim', 'y', 28); e.cyl((0, -3, 0), 8, -1, 'trimdk', 'y', 24); b.join(e, fpt(x, z))
    c.part('Skid plate and intakes', 'Parking sensors', b, .3, 'Short-range ultrasonic sensors.')
    # ---- headlamps: two U-shaped lights a side
    L = F['lamp']; pair(c, 'Headlamps', 'Headlamp housing', lambda a: panel(a, FG, L, 'gloss', 8, 'trimdk', off=-34, cell=(16, 12)), 'Black inner shell.'); pair(c, 'Headlamps', 'Clear lens', lambda a: panel(a, FG, L.buffer(-1), 'lens', 5, off=-.5, cell=(16, 12), back=False), 'Scratch-resistant clear cover.')
    U1 = [(536, 900), (558, 900), (558, 851), (725, 855), (725, 905), (748, 906), (748, 833), (536, 829), (536, 900)]; U2 = [(772, 908), (794, 908), (795, 867), (945, 878), (945, 921), (970, 923), (970, 858), (775, 845), (772, 908)]
    def drl(a): [panel(a, FG, fpoly(q).intersection(L.buffer(-2)), 'ledw', 12, off=-8, cell=(14, 10), roll=1.5) for q in (U1, U2)]
    pair(c, 'Headlamps', 'Pixel daytime lights', drl, 'Two U-shaped light guides per side.')
    def dots(a): [panel(a, FG, rect(x, z, x+3, z+3).intersection(L.buffer(-5)), 'grey', 0, off=-30, cell=(40, 40)) for x in np.arange(452, 1000, 9.) for z in np.arange(757, 850, 9.)]
    pair(c, 'Headlamps', 'Dotted background', dots, 'Fine dot pattern behind the lens.'); b = B()
    for x, z in ((642, 884), (862, 899)): e = B(); r_ = rrect(-40, -12, 40, 12, 3, 3); e.prism(rrect(-62, -20, 62, 20, 4, 3), 4, 0, 'dark'); e.prism(outline(r_, 3), 0, -14, 'nickel'); e.prism(rrect(-32, -8, 32, 8, 3, 3), -4, -10, 'proj'); e.prism(r_, 0, -2, 'dark'); b.join(e, fpt(x, z, -30))
    pairb(c, 'Headlamps', 'LED projector modules', b, 0, 'Two lens blocks per side make the road beam.')
    s = Sheet(); panel(s, FG, F['black'].buffer(-1), 'gloss', 14, 'trimdk', off=-2, cell=(18, 14)); ps('Front sensors', 'Black sensor band', s, 'Covers the front sensors. It looks solid to us, but radar passes through.')
    # ---- front sensors
    pr = lambda x0, z0, x1, z1, r=8: fpoly([(x0, z0), (x1, z0), (x1, z1), (x0, z1), (x0, z0)], r)
    q = pr(300, 803, 462, 893); pair(c, 'Front sensors', 'Front radar cover', lambda a: (panel(a, FG, q.difference(q.buffer(-7)), 'trimdk', 18, off=14, cell=(18, 12), roll=3), panel(a, FG, q.buffer(-7.5), 'radome', 8, off=9, cell=(18, 12), roll=1.5)), 'Flat cover, clear to radar.')
    def rboard(e, w_=110, h_=62): e.box(-w_/2, w_/2, 0, 3, -h_/2, h_/2, 'slot'); [e.box(x-3, x+3, -1, 0, z-3, z+3, 'cuacc') for x in np.arange(-w_/2+8, w_/2-6, 11) for z in np.arange(-h_/2+8, h_/2-6, 9)]; e.box(-w_/2+3, w_/2-3, 3, 22, -h_/2+3, h_/2-3, 'casing'); [e.box(x, x+3, 22, 32, -h_/2+4, h_/2-4, 'casing') for x in np.arange(-w_/2+6, w_/2-6, 9)]; return e
    b = B(); b.join(rboard(B()), fpt(381, 848, -22)); pairb(c, 'Front sensors', 'Front radar', b, .3, 'Measures the distance and speed of what is ahead. '+ILL)
    b = B(); e = B(); e.prism(rrect(-46, -44, 46, 46, 14, 6), 30, -26, 'trimdk'); e.prism(rrect(-38, -36, 38, 0, 6, 4), -26, -29, 'gloss'); lens(e, 0, -26, 26, 12); lens(e, 0, -29, -16, 13); b.join(e, fpt(0, 845)); c.part('Front sensors', 'Front camera pod', b, 1.5, 'Two cameras, one above the other, look straight ahead.')
    qr = F['radar']; pair(c, 'Front sensors', 'Corner radar cover', lambda a: (panel(a, FG, qr.difference(qr.buffer(-17)), 'paint', 16, off=13, cell=(14, 12), roll=6), panel(a, FG, qr.buffer(-18), 'paint', 12, off=11, cell=(14, 12), roll=3)), 'Painted panel on each front corner.')
    b = B(); b.join(rboard(B(), 80, 90), onto(*(lambda q: (Vector(q[0][0])-Vector(q[1][0])*18, q[1][0]))(FG.at(FRONT.s_of_y(-2136), 608)))); pairb(c, 'Front sensors', 'Corner radar', b, .3, 'Watches crossing traffic. '+ILL)
    # ---- tail
    lampo, stripe, refl = bothx(T['lampo']), bothx(T['stripe']), bothx(T['refl']); gate = T['gate']; frame_ = bothx(T['frame']); s = Sheet(); panel(s, TG, T['skin'].difference(unary_union([gate.buffer(2.4), lampo.buffer(1.4), stripe.buffer(1), refl.buffer(1), frame_.buffer(-3)])), 'paint', 15, 'paintin', cell=(18, 14)); ps('Rear bumper', 'Rear bumper skin', s, 'Sharp corners let the air break away cleanly.')
    s = Sheet(); panel(s, TG, stripe.difference(gate.buffer(2)), 'satin', 12, 'trimdk', off=1, cell=(18, 10), roll=1.6); ps('Rear bumper', 'Silver strip ends', s, 'The strip carries on across the tailgate.')
    s = Sheet(); panel(s, TG, refl.buffer(-.6), 'silver', 16, 'trimdk', off=-2, cell=(20, 14), roll=2); ps('Rear bumper', 'Silver rear panel', s, 'Satin recess for the plate and reflector stripes.')
    def strp(a):
        for i, z in enumerate((655, 635, 615, 596, 576)): panel(a, TG, tpoly([(586, z), (975-i*8, z), (972-i*8, z-8), (586, z-8), (586, z)]), 'reflector' if i < 3 else 'letter', 6, off=1.5, cell=(24, 10), roll=.8)
    pair(c, 'Tail lamps', 'Reflector stripes', strp, 'Three red reflector stripes and two dark ones.')
    s = Sheet(); lw = T['low']; ln, cn, sk, sl = [bothx(T[k]) for k in ('line', 'corner', 'skid', 'slot')]; box_ = rect(-74*KX, 0, 74*KX, 498); panel(s, TG, lw.difference(unary_union([ln, cn, sk])), 'trimdk', 22, off=-4, cell=(20, 14), roll=2); panel(s, TG, cn.buffer(-1), 'trim', 24, 'trimdk', off=0, cell=(20, 14), roll=2.5); ps('Rear lower trim', 'Black lower bumper', s, 'Unpainted lower section.')
    s = Sheet(); panel(s, TG, ln.buffer(-.6), 'satin', 14, off=2.5, cell=(18, 10), roll=2); panel(s, TG, sk.difference(sl).buffer(-1), 'silver', 26, 'trimdk', off=4, cell=(18, 14), roll=3); ps('Rear lower trim', 'Silver rear skid plate', s, 'Mirrors the shape of the front guard.'); s = Sheet(); panel(s, TG, sl.buffer(2), 'dark', 5, off=-20, cell=(24, 20)); ps('Rear lower trim', 'Black slot', s)
    R180 = Matrix.Rotation(pi, 4, 'Z'); yq = float(TG.at(0, 604)[0][0, 1]); b = B(); plate(b, Matrix.Translation((0, yq+14, 604)) @ R180); c.part('Rear bumper', 'ROBOTAXI rear plate', b, .5, 'As in the rear photo.'); b = B()
    for x in (-170, 170): b.prism(rrect(x*KX-26, 686, x*KX+26, 694, 3, 3), yq-6, yq+14, 'ledw')
    b.prism(rrect(-16, 678, 16, 700, 6, 4), yq-10, yq+18, 'trimdk'); lens(b, 0, -(yq+18), 689, 8, R180); c.part('Rear bumper', 'Plate lights and reversing camera', b, .5, 'Two small lamps with a camera between them.'); b = B()
    for x, z in ((-402, 453), (402, 453), (-785, 480), (785, 480)): e = B(); e.cyl((0, 0, 0), 12, -3, 'silver' if abs(x) < 500 else 'trim', 'y', 28); e.cyl((0, -3, 0), 8, -1, 'grey', 'y', 24); b.join(e, tpt(x, z, 3))
    c.part('Rear lower trim', 'Rear parking sensors', b, .3); lamp_panel(c, 'Tail lamps', T['lampo'], 'left', (716, 894), None)
    # ---- rear sensors
    qf = T['frame']; pair(c, 'Rear sensors', 'Rear radar cover', lambda a: (panel(a, TG, qf.difference(qf.buffer(-11)), 'gloss', 18, off=11, cell=(16, 12), roll=3), panel(a, TG, qf.buffer(-12), 'paint', 12, off=9, cell=(16, 12), roll=2.5)), 'Painted panel in a black frame. The radar sits behind it.')
    b = B(); b.join(rboard(B(), 130, 100), tpt(838, 795, -14)); pairb(c, 'Rear sensors', 'Rear corner radar', b, .3, 'Watches traffic coming from behind. '+ILL)
    yb = float(TG.at(0, 460)[0][0, 1]); b = B(); b.prism(rrect(-62, 402, 62, 498, 16, 6), yb-40, yb+26, 'silver'); b.prism(Polygon([(-60, 408), (60, 408), (58, 340), (62, 262), (-62, 262), (-58, 340)]).difference(rrect(-50, 288, 50, 352, 6, 4)), yb-90, yb+18, 'silver'); b.prism(Polygon([(-62, 262), (62, 262), (140, 276), (62, 314), (-62, 314), (-140, 276)]).difference(rrect(-50, 288, 50, 352, 6, 4)), yb-90, yb-8, 'silver'); c.part('Rear sensors', 'Rear sensor housing', b, 4, 'Stands in the middle of the rear guard.')
    b = B(); b.prism(rrect(-46, 414, 46, 476, 9, 5), yb+26, yb+30, 'gloss'); lens(b, 0, -(yb+30), 446, 11, R180); c.part('Rear sensors', 'Rear camera', b, .6, 'Looks backwards.'); b = B(); b.cyl((0, yb-34, 291), 46, 58, 'lidarb', 'z', 56); c.part('Rear sensors', 'Rear lidar window', b, 0, 'Blue-tinted window, clear to laser light.', smooth=60)
    b = B(); b.cyl((0, yb-34, 296), 30, 48, 'casing', 'z', 40); lens(b, 0, -(yb-4), 320, 14, R180); c.part('Rear sensors', 'Rear lidar core', b, .4, ILL); return c
def lamp_panel(c, g, poly, nm, lit, o):
    """black pixel panel. lit = photo x-range of the glowing C-shape"""
    pn = 'Black panel made of square light pixels.'
    if nm == 'left': pair(c, g, 'Pixel tail lamp', lambda a: panel(a, TG, poly.buffer(-1), 'gloss', 18, 'trimdk', off=0, cell=(18, 12)), pn, o)
    else: s = Sheet(); panel(s, TG, bothx(poly).buffer(-1), 'gloss', 18, 'trimdk', off=0, cell=(18, 12)); place_sheet(c, g, 'Pixel tail lamp', s.shift(o or (0, 0, 0)), pn)
    X = np.arange(9, 890, 18.2); Z = (1034, 1015.5, 997, 978.5); rows = {}
    for x in X:
        for r, z in enumerate(Z):
            q = tpoly([(x-7.5, z-7.5), (x+7.5, z-7.5), (x+7.5, z+7.5), (x-7.5, z+7.5), (x-7.5, z-7.5)])
            if not poly.buffer(-3).contains(q): continue
            on = lit[0] < x < lit[1] and (r in (0, 2) or (r == 1 and (x < lit[0]+20 or x > lit[1]-22)) if nm != 'left' else r in (0, 2) or (r == 1 and (x < lit[0]+20 or x > lit[1]-22))); rows.setdefault('red' if on else 'pixel', []).append(q)
    rows.setdefault('red', []); f = lambda a, m, of: [panel(a, TG, q, m, 0, off=of, cell=(60, 60)) for q in rows.get(m, [])]
    pair(c, g, 'Glowing pixels', lambda a: f(a, 'red', 1.6), 'Two bright C-shapes per side.', o); pair(c, g, 'Dark pixels', lambda a: f(a, 'pixel', 1.2) if rows.get('pixel') else None, 'Unlit pixels.', o)
    ln = Polygon(tp(dense([(0, 953), (700, 959), (900, 966), (900, 962), (700, 955), (0, 949), (0, 953)], 14))).buffer(0).intersection(poly.buffer(-4)); pair(c, g, 'Thin red line', lambda a: panel(a, TG, ln, 'red', 2, off=2, cell=(18, 8), roll=.5), '', o)

HP = (0, 1196, 1556)                                             # tailgate hinge line
TRL = [(0, 1678), (280, 1660), (468, 1622), (600, 1572), (660, 1500), (712, 1392)]                     # rear edge of the spoiler, from above
def hatch():
    c = Comp('HATCH', 'Tailgate'); G = c.group; o = tuple(-v for v in HP); G('Spoiler', (0, 120, 520), 0, .6)['shell'] = 1; G('Rear window', (0, 220, 330), .05, .65); G('Outer panel', (0, 420, 60), 0, .7)['shell'] = 1; G('Lamps', (0, 760, 60), .05, .75); G('Inner frame'); G('Inner trim', (0, -140, -400), .2, .9)
    put = lambda g, n, s, note='': place_sheet(c, g, n, s.shift(o), note)
    def pb(g, n, b, bev=0, note='', **k): b.v = [(x+o[0], y+o[1], z+o[2]) for x, y, z in b.v]; return c.part(g, n, b, bev, note, **k)
    sx = lambda y: np.interp(y, [q[1] for q in SEAMH], [q[0] for q in SEAMH]); yy = np.arange(1420, 1836, 16.); GB = spline([(sx(1838)-3, 1838), (655, 1905), (468, 1990), (281, 2040), (94, 2062), (0, 2065)], 14)
    dark = sym(ring([(1420, 0)], C.top(np.c_[sx(yy)-3, yy]), C.top(GB))); gl = sym(ring([(1420, 0)], C.top(dense([(600, 1420), (668, 1600), (700, 1800), (690, 1870)], 14)), C.top(cut(GB[:, ::-1], 1880, 2066)[:, ::-1]))); clear = rnd(gl.buffer(-1).intersection(sym(ring([(1470, 0)], C.top([(560, 1470), (600, 1600), (628, 1760), (600, 1880), (440, 1965), (260, 2010), (0, 2030)])))), 30)
    s = Sheet(); panel(s, C, grown(S['hatch']).difference(dark.buffer(1)).intersection(rect(1700, -900, 2400, 900)), 'paint', 14, 'paintin', cell=(18, 18)); st = bothx(T['stripe']); lp = bothx(T['lampi']); panel(s, TG, grown(T['gate']).difference(unary_union([lp.buffer(1.4), st.buffer(1)])), 'paint', 14, 'paintin', cell=(18, 14)); put('Outer panel', 'Tailgate skin', s, 'Painted outer panel.')
    s = Sheet(); q = st.intersection(grown(T['gate'], 2)); nt = rect(-14, 0, 14, 3000); panel(s, TG, q.difference(nt), 'satin', 12, 'trimdk', off=1, cell=(18, 10), roll=1.6); panel(s, TG, q.intersection(nt).buffer(1), 'trimdk', 10, off=0, cell=(14, 10)); put('Outer panel', 'Silver V-strip', s, 'Mirrors the strip on the nose.')
    s = Sheet(); em = lambda G_, y0, k: shapely.transform(emblem(152), lambda p: np.c_[y0-p[:, 1]*1.15, -p[:, 0]]).buffer(0); panel(s, C, em(C, 2142, 1), 'nickel', 5, off=5, cell=(9, 9), roll=1.4); put('Outer panel', 'Hyundai emblem', s, 'Traced from the photo.')
    s = Sheet(); panel(s, C, dark.difference(clear), 'gloss', 5, 'trimdk', cell=(20, 20)); put('Rear window', 'Black window border', s, 'Black print round the glass.'); s = Sheet(); panel(s, C, clear.buffer(.3), 'glassdk', 5, back=False, cell=(22, 22), roll=.2); put('Rear window', 'Rear window glass', s, 'Tinted, with fine heating wires. The rear photo shows no wiper.')
    s = Sheet(); [panel(s, C, rect(y, -470, y+1.4, 470).intersection(clear.buffer(-16)), 'cuacc', 0, off=-6, cell=(40, 40)) for y in range(1560, 2010, 34)]; put('Rear window', 'Heating wires', s, 'Clear mist from the glass.')
    ys = np.linspace(1428, 1866, 34); czs_ = lambda x, y: C.at(y, C.top(np.c_[x, y])[:, 1])[0][:, 2]; xb = sx(ys)-7; Pt = np.stack([np.interp(ys, [1428, 1500, 1562, 1610, 1690, 1790, 1866], v) for v in ([706, 664, 612, 622, 676, 728, 756], [1444, 1482, 1507, 1492, 1398, 1298, 1212])], 1); zb_ = czs_(xb, ys)-4; xi = np.minimum(xb-34, Pt[:, 0]-20); zi = czs_(np.maximum(xi, 560), ys)-8; V = []
    for i, y in enumerate(ys): xt, zt_ = Pt[i]; zt_ = max(zt_, zb_[i]+5); V += [(xb[i], y, zb_[i]), (xb[i]*.5+xt*.5+5, y, zb_[i]*.5+zt_*.5+2), (xt+2, y, zt_-3), (xt-5, y, zt_+1), (xt-13, y, zt_-3), (xi[i], y, zi[i])]
    b = B(); b.add(V, [[i*6+j, i*6+(j+1) % 6, (i+1)*6+(j+1) % 6, (i+1)*6+j] for i in range(33) for j in range(6)]+[list(range(6)), list(range(33*6, 34*6))[::-1]], 'trimdk'); b.v = [(x, y+o[1], z+o[2]) for x, y, z in b.v]; pairb(c, 'Spoiler', 'Side fin', b, 0, 'Black blade beside the glass, joined to the spoiler. It tidies the air flow.', recalc=True, smooth=50)
    # spoiler: carries the roof line backwards over the glass
    a, bx = np.linspace(0, 400, 81), np.linspace(-703, 703, 283); yt = np.interp(np.abs(bx), *zip(*spline(TRL, 6.))); y0 = np.interp(np.abs(bx), [0, 596, 655, 690, 703], [1187, 1187, 1190, 1204, 1244])+2.5; t = a/400; P = np.zeros((81, len(bx), 3)); czb = lambda x, y: C.at(np.full(np.shape(x), 1.)*y, C.top(np.c_[np.abs(x), np.full(np.shape(x), 1.)*y])[:, 1])[0][:, 2]
    zf = czb(bx, y0); z1 = czb(bx, y0+20.); zt = np.interp(np.abs(bx), [0, 280, 468, 600, 660, 703], [1543, 1541, 1535, 1518, 1488, 1444]); k = np.exp(-.5*(np.arange(-9, 10)/4.)**2); k /= k.sum(); zt = np.convolve(np.pad(zt, 9, 'edge'), k, 'valid')
    P[..., 0] = bx; P[..., 1] = y0+(yt-y0)*t[:, None]; slope = (z1-zf)/20.; L_ = (yt-y0); tt = t[:, None]; P[..., 2] = zf*(2*tt**3-3*tt**2+1)+(tt**3-2*tt**2+tt)*L_*slope+zt*(3*tt**2-2*tt**3)+(tt**3-tt**2)*L_*-.10; SP = Grid(a, bx, P, (0, 1400, 0))
    out = rect(.5, -701, 398, 701); bowl = bothb(rnd(Polygon([(12, 44), (12, 556), (60, 545), (120, 505), (168, 420), (192, 280), (204, 120), (206, 44)]), 22)); mouth = bowl.difference(affinity.translate(bowl, -26, 0)); s = Sheet(); panel(s, SP, out.difference(bowl), 'paint', 16, 'paintin', cell=(14, 20), roll=3); put('Spoiler', 'Roof spoiler', s, 'Long roof spoiler. Air dives into the two scoops and comes out over the window.')
    s = Sheet(); panel(s, SP, bowl.buffer(6), 'paint', 5, off=-13, cell=(16, 22)); panel(s, SP, mouth.buffer(-1), 'gloss', 6, off=-9, cell=(16, 22), roll=2); put('Spoiler', 'Air scoops', s, 'Two shallow scoops in front of dark slots.'); b = B(); V = SP.at(np.full(60, 392.), np.linspace(-640, 640, 60), -13)[0]; sweep(b, [(x, y-14, z-10) for x, y, z in V], [(-16, -14), (12, -9), (16, 8), (-16, 8)], 'trimdk'); V = SP.at(np.full(30, 394.), np.linspace(-272, 272, 30), -20)[0]; sweep(b, [(x, y-2, z-3) for x, y, z in V], [(-4, -5), (4, -5), (4, 5), (-4, 5)], 'tail'); pb('Spoiler', 'Spoiler underside and brake light', b, .5, 'The slim third brake light sits under the rear edge.', recalc=True)
    lamp_panel(c, 'Lamps', T['lampi'], 'in', (478, 692), o); s = Sheet(); lt = letters('IONIQ 5', 384*KX, False, 2.05); lt = affinity.scale(lt, 1, 1.05, origin=(0, 0)); panel(s, TG, shapely.transform(lt, lambda p: np.c_[-p[:, 0], p[:, 1]+float(rz(1001))]).buffer(.4), 'letterw', 2, off=3.4, cell=(12, 12), roll=.4); put('Lamps', 'IONIQ 5 lettering', s, 'Traced from the photo.')
    # inside
    inn = S['hatch'].buffer(-24).difference(clear.buffer(-14)).intersection(rect(1200, -900, 2120, 900)); s = Sheet(); panel(s, C, inn, 'trimdk', 24, off=-34, cell=(26, 26), roll=5); ga = grown(T['gate'], 22).intersection(rect(-3000, 715, 3000, 1040)); panel(s, TG, ga, 'trimdk', 12, off=-26, cell=(28, 24), roll=5); put('Inner frame', 'Inner frame', s, 'Stiff black frame that carries hinges, latch and struts.')
    s = Sheet(); panel(s, TG, bothx(tpoly([(0, 1030), (560, 1030), (590, 980), (540, 780), (460, 735), (0, 735), (0, 1030)], 20)), 'trimdk', 14, off=-44, cell=(28, 24), roll=7); [panel(s, TG, bothx(tpoly([(x, 768), (x+46, 768), (x+46, 750), (x, 750), (x, 768)])), 'reverse', 3, off=-60, cell=(20, 20)) for x in (120, 300)]; panel(s, TG, bothx(rrect(120, 800, 330, 826, 10, 5)), 'dark', 6, off=-58, cell=(20, 20)); put('Inner trim', 'Inner lining', s, 'Moulded lining with two boot lights and grab slots.')
    b = B(); yl = float(TG.at(0, 720)[0][0, 1])-50; b.prism(cham(-44, 706, 44, 764, 8), yl, yl-32, 'body2'); sweep(b, [(-20, yl-16, 706), (-20, yl-16, 684), (20, yl-16, 684), (20, yl-16, 706)], [(5*cos(a), 5*sin(a)) for a in np.arange(8)*pi/4], 'steel', up=(0, 1, 0)); pb('Inner trim', 'Latch', b, 1, 'Locks onto the body.'); b = B()
    for x in (-430, 430): z_ = lambda y: float(czb(np.array([x]), y)[0]); sweep(b, spline([(x, HP[1], HP[2]-8), (x, 1240, z_(1240)-52), (x, 1300, z_(1300)-58), (x, 1370, z_(1370)-60)], 14), [(-16, -4), (16, -4), (16, 4), (-16, 4)], 'body2'); b.cyl((x-24, HP[1], HP[2]-8), 9, 48, 'steel', 'x', 24)
    pb('Inner frame', 'Hinges', b, .6, 'The tailgate turns about this line at the rear edge of the roof.'); return c
bothb = lambda p: unary_union([p, affinity.scale(p, 1, -1, origin=(0, 0))])

HH = (0, -1082, 1066); HANG = -46.
hoodz = lambda x, y: float(H.at(y, H.top([(abs(x), y)])[0, 1])[0][0, 2])
HX = 700.; HP_ = (-1640., hoodz(HX, -1640)-46); HL_ = (-1290., 800.)                            # hood strut: side position, hood end, body end
def bonnet():
    c = Comp('BONNET', 'Hood'); G = c.group; o = tuple(-v for v in HH); G('Hood skin', (0, -60, 420), 0, .6)['shell'] = 1; G('Inner frame'); G('Sound pad', (0, -20, -260), .15, .8); G('Latch and stops', (0, -40, -430), .2, .9); put = lambda g, n, s, note='': place_sheet(c, g, n, s.shift(o), note)
    def pb(g, n, b, bev=0, note='', **k): b.v = [(x+o[0], y+o[1], z+o[2]) for x, y, z in b.v]; return c.part(g, n, b, bev, note, **k)
    s = Sheet(); panel(s, H, grown(S['hood']), 'paint', 12, 'paintin', cell=(20, 18)); put('Hood skin', 'Hood', s, 'One big panel that wraps down over both front wheels.')
    s = Sheet(); panel(s, H, shapely.transform(emblem(196), lambda p: np.c_[-2206+p[:, 1]*1.05, p[:, 0]]).buffer(0), 'nickel', 5, off=5, cell=(9, 9), roll=1.4); put('Hood skin', 'Hyundai emblem', s, 'Traced from the photo.')
    inn = S['hood'].buffer(-24).intersection(sym(ring(H.top([(0, -2400), (520, -2400), (640, -2050), (740, -1800), (782, -1500), (782, -1000), (0, -1000)])))); pad = rnd(inn.buffer(-84).intersection(rect(-2090, -900, -1440, 900)), 30); hol = unary_union([rnd(inn.buffer(-50).intersection(rect(-1410, a, -1362, b_)), 10) for a, b_ in ((-590, -330), (-290, -20), (20, 290), (330, 590))]); s = Sheet(); panel(s, H, inn.difference(pad.buffer(-24)).difference(hol), 'white2p', 14, off=-13, cell=(28, 28), roll=4); put('Inner frame', 'Inner frame', s, 'Pressed frame that stiffens the skin and folds in a crash. '+ILL)
    s = Sheet(); panel(s, H, pad, 'foam', 12, off=-28, cell=(28, 28), roll=6); put('Sound pad', 'Black sound pad', s, 'Quietens the motor and pumps. '+ILL); s = Sheet(); [panel(s, H, rrect(-1474, q-36, -1456, q+36, 3, 3), 'white2p', 5, off=-38, cell=(40, 40)) for q in (-520, -260, 0, 260, 520)]; put('Sound pad', 'Pad clips', s)
    b = B(); at_ = lambda x, y, d: Vector((x, y, hoodz(x, y)-d))
    for x, y in ((-520, -2040), (520, -2040), (-300, -2130), (300, -2130), (-712, -1560), (712, -1560)): p = at_(x, y, 26); rod(b, p, p+Vector((0, 0, -24)), 11, 'rubber', 18, 14)
    for x in (-250, 250): p = at_(x, -2110, 28); b.box(x-40, x+40, p.y-18, p.y+18, p.z-6, p.z+4, 'trimdk'); sweep(b, [(x-20, p.y, p.z), (x-20, p.y, p.z-32), (x+20, p.y, p.z-32), (x+20, p.y, p.z)], [(4*cos(a), 4*sin(a)) for a in np.arange(8)*pi/4], 'steel', up=(0, 1, 0))
    for k in (-1, 1): b.cyl((k*HX-9, *HP_), 9, 18, 'steel', 'x', 20); b.box(k*HX-12, k*HX+12, HP_[0]-16, HP_[0]+16, HP_[1]+4, HP_[1]+16, 'trimdk')
    pb('Latch and stops', 'Latches and rubber stops', b, .5, 'Two loops drop into latches at the nose.'); b = B()
    for k in (-1, 1): x = k*752; beam(b, (x, HH[1], HH[2]-20), (x, -1330, 1040), 26, 12, 'white2p', 3); b.cyl((x-20, HH[1], HH[2]-20), 9, 40, 'steel', 'x', 20)
    pb('Inner frame', 'Hinge arms', b, .8, 'The hood turns about this line near the foot of the windscreen.'); return c
