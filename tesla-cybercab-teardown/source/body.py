"""Exterior: hood, wings, roof, glass, bumpers, light bar. Outlines are traced from the photos (side view: y, z; top view: x, y)."""
from common import *
arc = lambda yc, zc, r, a0, a1, n=60: [(yc+r*cos(radians(a)), zc+r*sin(radians(a))) for a in np.linspace(a0, a1, n)]
ARF, ARR = (-1325, 350, 415), (1328, 385, 443)                   # wheel-arch circles
BELT = spline([(-868, 904), (-700, 921), (-600, 932), (-400, 953), (0, 993), (300, 1016), (600, 1042), (800, 1068), (950, 1098), (1060, 1140), (1148, 1197)], 12)
TOPG = spline([(-868, 905), (-780, 966), (-700, 1022), (-600, 1090), (-500, 1156), (-400, 1214), (-300, 1262), (-200, 1299), (-100, 1325), (0, 1339), (100, 1345), (200, 1346), (300, 1341), (450, 1329), (600, 1310), (885, 1262), (1148, 1198)], 12)
DR = spline([(634, 1306), (596, 1180), (555, 1040), (520, 920), (430, 650), (334, 336)], 12)       # rear shut line of the door
SEAM = np.c_[np.arange(1148, 2076, 12.), np.interp(np.arange(1148, 2076, 12.), AY, P4z)]
cut = lambda c, y0, y1: c[(c[:, 0] >= min(y0, y1)-.1) & (c[:, 0] <= max(y0, y1)+.1)]
HSEAM = spline([(790, -1022), (788, -1120), (780, -1230), (764, -1340), (738, -1455), (702, -1575), (655, -1695), (600, -1810), (541, -1916)], 12)
barc = spline(BAR, 8)                                            # (x, y)
COWL = spline([(0, -1176), (170, -1171), (330, -1153), (500, -1117), (640, -1066), (755, -1002)], 12)
WSB = spline([(0, -1066), (300, -1056), (500, -1038), (640, -1012), (738, -978)], 12); WST = spline([(0, -212), (200, -207), (380, -196), (546, -172)], 12)
rex = lambda y: np.interp(y, AY, REx)
sym = lambda p: unary_union([p.buffer(.01), flipb(p).buffer(.01)])
def shapes():
    """every panel outline, in the domain of its surface"""
    S = {}; H, C = HOOD, CABIN; q = lambda G, *p: ring(*p)
    bar_h = H.top(barc); S['hood'] = sym(ring(H.top(barc[barc[:, 0] <= 541]), H.top(HSEAM[::-1]), H.top(COWL[::-1])))
    tip = float(H.at(*bar_h[-1])[0][0, 2]); a0 = 180-math.degrees(math.asin((688-350)/415.)); S['tipz'] = tip
    af = [(y, z) for y, z in arc(*ARF, 118 if 0 else a0, 44.2)]       # front arch, from the seam behind the headlamp over the top to the door
    S['wing'] = ring(H.top(HSEAM), H.top(barc[barc[:, 0] >= 541]), H.side(dense([(-1712, tip), af[0]])), H.side(arc(*ARF, a0, -5)), H.side(arc(-1325, 350, 438, -5, 41.5)), H.side(dense([(-990, 662), (-955, 770), (-868, 903)])), H.top(dense([(802, -880), (795, -925), (752, -1001)])))
    S['screen'] = sym(ring(C.top(WSB), C.top(np.c_[rex(np.arange(-976, -172, 12.)), np.arange(-976, -172, 12.)]), C.top(WST[::-1])))
    S['roof'] = sym(ring(C.top(WST), C.top(np.c_[rex(np.arange(-170, 886, 12.)), np.arange(-170, 886, 12.)]), [(886, 0)]))
    S['rail'] = ring(C.top(np.c_[rex(np.arange(-976, 886, 12.)), np.arange(-976, 886, 12.)]), C.side(cut(TOPG, -868, 886)[::-1]), C.top(dense([(795, -925), (755, -985)])))
    lt = C.side(np.vstack([cut(TOPG, 890, 1148), SEAM[1:]])); tail = C.top([(x, y-3) for x, y in spline(TAILP, 10) if x < 742]); S['hatch'] = sym(ring([(890, 0)], tail[tail[:, 0] > 0], lt[::-1]))
    S['quarter'] = ring(C.side(cut(BELT, 556, 1148)), C.side(SEAM), C.side(dense([(2076, 912), (2040, 525)])), C.side(dense([(2040, 525), (1762, 488)])), C.side(arc(*ARR, math.degrees(math.asin(103/443)), 180.+2.5)), C.side(dense([(886, 366), (340, 342)])), C.side([p for p in DR[::-1] if p[1] < 1038]))
    S['door'] = ring(C.side(cut(BELT, -868, 553)), C.side([p for p in DR if p[1] < 1038]), C.side(dense([(332, 339), (-902, 301)])), C.side(arc(-1325, 350, 441, -4, 41.5)), C.side(dense([(-986, 668), (-955, 770), (-868, 903)])))
    S['window'] = ring(C.side(cut(BELT, -868, 553)), C.side([p for p in DR[::-1] if p[1] > 1042]), C.side(cut(TOPG, -868, 630)[::-1])); S['qglass'] = ring(C.side(cut(BELT, 558, 1148)), C.side(cut(TOPG, 638, 1148)[::-1]), C.side([p for p in DR+[4, 0] if p[1] > 1042]))
    return S
S = shapes()
def decal(sh, G, g, m, off=.7, cell=(20, 20)):
    """lettering laid on a surface"""
    return panel(sh, G, g, m, 0, off=off, cell=cell)
def two(f):
    """build the +X side (the car's left) with f(sheet), then mirror it"""
    a = Sheet(); f(a); return a, mirrored(a)
def pair(c, g, name, f, note=''):
    a, b = two(f); place_sheet(c, g, name+', left', a, note); place_sheet(c, g, name+', right', b, note)

def edge3(n=140):
    """the hood's front edge as a 3D line, centre to tip: the light bar follows it exactly"""
    p = HOOD.top(barc); return HOOD.at(p[:, 0], p[:, 1])[0]
def body():
    c = Comp('BODY', 'Exterior body'); G = c.group
    G('Hood', (0, -260, 620), .0, .6); G('Front wings', (0, -200, 330), .1, .7); G('Light bar', (0, -900, 260), .0, .7); G('Front bumper', (0, -700, 0), .0, .7); G('Front lip and grille', (0, -780, -330), .05, .75)
    G('Windscreen', (0, -330, 1050), .1, .8); G('Roof panel', (0, 80, 1120), .15, .85); G('Side rails', (0, 40, 780), .1, .8); G('Quarter panels', (0, 420, 220), .15, .85); G('Quarter windows', (0, 330, 520), .2, .9); G('Rear bumper', (0, 900, -160), .1, .8); G('Side sills', (0, 0, -420), .0, .7); G('Wheel-arch liners', (0, 0, -160), .2, .9)
    for g in ('Hood', 'Front wings', 'Front bumper', 'Roof panel', 'Side rails', 'Quarter panels'): c.groups[g]['shell'] = 1
    # ---- hood
    s = Sheet(); panel(s, HOOD, S['hood'], 'gold', 16, 'goldin', gap=2.2, cell=(25, 25)); place_sheet(c, 'Hood', 'Hood', s, 'One wide pressing. Two soft ridges run from the light bar to the windscreen.')
    inn = S['hood'].buffer(-55); holes = unary_union([affinity.translate(rrect(-130, -95, 130, 95, 50, 6), -1330+x, y) for x in (-190, 110) for y in (-450, -160, 160, 450)]); s = Sheet(); panel(s, HOOD, inn.difference(holes), 'body', 9, off=-19, cell=(30, 30)); place_sheet(c, 'Hood', 'Hood inner frame', s, 'Stiffens the skin and folds under impact. '+ILL)
    pw = HOOD.top(COWL); cowl = sym(ring(pw, HOOD.top([(738, -978)]), [(-1040, HOOD.top([(500, -1040)])[0, 1]), (-1040, 0)])); s = Sheet(); panel(s, HOOD, cowl, 'trimdk', 8, off=-20, cell=(20, 20)); place_sheet(c, 'Windscreen', 'Cowl panel', s, 'Black tray between hood and glass that drains rain and feeds cabin air.')
    b = B()
    for px, py, qx, qy in ((-560, -1085, 60, -1122), (150, -1128, 640, -1035)):
        z = lambda x, y: float(CABIN.at(y, CABIN.top([(abs(x), y)])[0, 1])[0][0, 2]); P = [(px+(qx-px)*t, py+(qy-py)*t+18*sin(pi*t)*-.4, 0) for t in np.linspace(0, 1, 14)]; P = [(x, y, 903-.00004*x*x+max(0, (y+1062)*.55)) for x, y, _ in P]
        sweep(b, P, [(-5, 0), (5, 0), (3, 9), (-3, 9)], 'trimdk'); sweep(b, [(x, y-9, z_-3) for x, y, z_ in P], [(-1.5, -4), (1.5, -4), (1.5, 4), (-1.5, 4)], 'rubber'); b.cyl((px, py, 885), 14, 26, 'trimdk', 'z', 24)
    c.part('Windscreen', 'Wipers', b, .6, 'Two blades parked below the glass.')
    # ---- wings
    pair(c, 'Front wings', 'Front wing', lambda a: panel(a, HOOD, S['wing'], 'gold', 16, 'goldin', gap=2.2, cell=(20, 20)), 'Wraps from the hood seam over the wheel arch.')
    cam = B(); prof = [(-1100, 757, 3), (-1070, 764, 30), (-1040, 762, 38), (-1012, 768, 30), (-985, 772, 6)]
    V = []; F = []                                           # side camera blister behind the front arch
    for y, z, h in prof:
        x = float(HOOD.at(y, HOOD.b_of(y, z, 2)[0])[0][0, 0]); V += [(x-6, y, z+10), (x+h, y+h*.35, z+2), (x+h*.72, y+h*.35, z-10), (x-6, y, z-26-h*.25)]
    n = 4; F = [[i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j] for i in range(len(prof)-1) for j in range(n-1)]+[[0, 1, 2, 3], [16, 19, 18, 17]]; cam.add(V, F, 'gold'); x = V[9][0]; cam.cyl((x-9, -1030, 757), 8, 12, 'gloss', 'x', 20); both(cam); c.part('Front wings', 'Side cameras', cam, 1.2, 'Camera housings on both flanks. There are no door mirrors.', recalc=True)
    # ---- light bar and lamps
    K = edge3(); sK = FRONT.s_of_x(K[:, 0]); top = np.c_[sK, K[:, 2]-3]; hgt = np.interp(K[:, 0], [0, 360, 520, 640, 775], [21, 22, 30, 52, 72]); low = np.c_[sK, K[:, 2]-3-hgt]; mirs = lambda p: affinity.scale(p, -1, 1, origin=(0, 0))
    lens = ring(top, low[::-1]); lens = unary_union([lens.buffer(.01), mirs(lens).buffer(.01)]); FG = FRONT.G
    s = Sheet(); panel(s, FG, lens, 'gloss', 6, off=-34, cell=(16, 12)); place_sheet(c, 'Light bar', 'Lamp housing', s, 'Black carrier behind the lens.')
    s = Sheet(); panel(s, FG, lens, 'lens', 5, off=-1, cell=(16, 12), back=False, gap=.8); place_sheet(c, 'Light bar', 'Clear lens', s, 'One continuous cover, headlamp to headlamp.')
    m_ = np.clip((K[:, 0]-430)/200, 0, 1); drl = ring(np.c_[sK, K[:, 2]-5], np.c_[sK, K[:, 2]-5-np.interp(K[:, 0], [0, 520, 775], [14, 13, 9])][::-1]); drl = unary_union([drl.buffer(.01), mirs(drl).buffer(.01)]); s = Sheet(); panel(s, FG, drl, 'drl', 9, off=-9, cell=(16, 7)); place_sheet(c, 'Light bar', 'White light strip', s, 'LED light guide across the whole nose.')
    b = B()
    for x in (560, 614, 668, 718):
        i = int(np.argmin(abs(K[:, 0]-x))); t = Vector(K[min(i+2, len(K)-1)]-K[max(i-2, 0)]); t.normalize(); n = Vector((t.y*-1, t.x, 0)); n = -n if n.y > 0 else n; h = hgt[i]-14; p = Vector(K[i])-Vector((0, 0, 14+h/2+2)); mx = Matrix.Translation(p-n*30) @ Matrix((Vector((0, 0, 1)).cross(n)*-1, -n, Vector((0, 0, 1)))).transposed().to_4x4()
        e = B(); r = max(7, min(17, h*.36)); e.prism(outline(rrect(-24, -h/2, 24, h/2, 5, 4), 2.2), 0, -20, 'nickel'); e.prism(rrect(-23, -h/2+1, 23, h/2-1, 5, 4), 0, -3, 'gloss'); e.lathe([(r+3, 0), (r+3, -12), (r, -14), (r-1.5, -10), (r-1.5, 0)], 'nickel', n=28); e.lathe([(r-1.5, -9), (r*.7, -14), (r*.35, -16.5), (.01, -17)], 'proj', n=28); b.join(e, mx)
    both(b); c.part('Light bar', 'Projector modules', b, 0, 'Four small headlamp projectors on each side.', recalc=True)
    # ---- front bumper
    seam = dense([(-1712, S['tipz']), (-1567, 687)], 10); sa = lambda p, r=415: [(float(FRONT.s_of_y(y)), z) for y, z in arc(-1325, 350, r, *p)]; A0, A1 = 180-math.degrees(math.asin(337/415)), 180+math.degrees(math.asin(50/415))
    x33, x30 = float(FRONT.s_of_x(603)), float(FRONT.s_of_x(642)); up = np.vstack([low-[0, 2], [(float(FRONT.s_of_y(y)), z-3) for y, z in seam[2:]]]); fas = ring([(0, up[0, 1])], up, sa((A0, A1)), [(x30, 299), (x33, 331), (0, 331)]); amb = ring(sa((160.5, 187), 418.), sa((187, 161.5), 441.)); fas = unary_union([fas.difference(amb.buffer(2)).buffer(.01), mirs(fas.difference(amb.buffer(2))).buffer(.01)])
    s = Sheet(); panel(s, FG, fas, 'gold', 16, 'goldin', gap=1.2, cell=(22, 22)); place_sheet(c, 'Front bumper', 'Front bumper skin', s, 'Painted cover, wing to wing, with no upper grille.')
    s = Sheet(); panel(s, FG, amb, 'amber', 8, off=1.5, cell=(12, 12)); s2 = mirrored(s); [place_sheet(c, 'Front bumper', n, q, 'Amber side marker along the wheel arch.') for n, q in (('Side marker, left', s), ('Side marker, right', s2))]
    yp = -2030; b = B(); b.prism(rrect(-162, 366, 162, 520, 10, 6), yp, yp-4, 'trimdk'); [b.box(x-20, x+20, yp+38, yp, 380, 505, 'trimdk') for x in (-120, 120)]; [screw(b, x, yp-4, z, 5, 'grey') for x in (-96, 96) for z in (382, 505)]; c.part('Front bumper', 'Number plate', b, 1.2, 'Plate carrier.'); b = B(); b.prism(logo(282, 0, 443), yp-4, yp-5, 'letterw'); c.part('Front bumper', 'Plate lettering', b, 0, 'Traced from the photos.')
    # ---- lip, grille
    LG = LIP.G; Y0 = -1712; xl = float(LIP.s_of_x(652)); lo = ring([(0, 262), (float(LIP.s_of_x(630)), 262), (xl, 297)], [(float(LIP.s_of_y(y)), z) for y, z in arc(-1325, 350, 415, 187, 206)], [(0, 167)]); lo = unary_union([lo.buffer(.01), mirs(lo).buffer(.01)])
    s = Sheet(); panel(s, LG, lo, 'trim', 24, 'trimdk', cell=(22, 14), roll=2.5); place_sheet(c, 'Front lip and grille', 'Front lip', s, 'Unpainted plastic, cheap to replace after a scrape.')
    gr = Wall(NOSE, lambda s, z: np.full_like(s, -100.), 200, 380, (0, 0, 300)); sx = lambda x: float(gr.s_of_x(x)); b = Sheet(); panel(b, gr.G, rect(-sx(640), 205, sx(640), 370), 'trimdk', 6, cell=(30, 20)); place_sheet(c, 'Front lip and grille', 'Grille backing', b, 'Radiator air comes in here.')
    sl = Wall(NOSE, lambda s, z: np.full_like(s, -58.), 200, 380, (0, 0, 300)); g_ = [rect(-sx(600), z, sx(600), z+5) for z in (268, 283, 298, 313, 327)]+[rect(sx(x)-2.5, 262, sx(x)+2.5, 336) for x in (-440, -330, -220, -110, 0, 110, 220, 330, 440)]; b = Sheet(); panel(b, sl.G, unary_union(g_), 'trim', 26, cell=(40, 40), roll=1); place_sheet(c, 'Front lip and grille', 'Grille slats', b, 'Fixed slats in front of the cooling pack.')
    b = B(); b.prism(cham(-40, 296, 40, 342, 10), -1950, -1992, 'trimdk'); ringlathe(b, [(17, 0), (17, 5), (13, 6), (12, 2), (.01, 2)], 'gloss', (0, -1992, 316), -1); ringlathe(b, [(9, 2), (6, 4.5), (.01, 5.5)], 'proj', (0, -1992, 316), -1); c.part('Front lip and grille', 'Bumper camera', b, .8, 'Low forward camera in the middle of the grille.')
    b = Sheet(); w_ = ring([(sx(600), 334), (sx(652), 297), (sx(640), 258), (sx(585), 258)]); panel(b, FG, w_, 'trimdk', 60, off=-22, cell=(16, 16)); s2 = mirrored(b); [place_sheet(c, 'Front lip and grille', 'Grille end, '+n, q) for n, q in (('left', b), ('right', s2))]
    # ---- glass, roof, rails
    s = Sheet(); fr = S['screen'].buffer(-62, join_style=1); panel(s, CABIN, S['screen'].difference(fr.buffer(.5)), 'gloss', 5, 'trimdk', gap=0, cell=(24, 24)); panel(s, CABIN, S['screen'], 'gloss', 0, off=0) if 0 else None; place_sheet(c, 'Windscreen', 'Printed black border', s, 'Ceramic print that hides the glue line.')
    s = Sheet(); panel(s, CABIN, fr, 'glass', 4.5, back=False, cell=(24, 24), roll=.2); place_sheet(c, 'Windscreen', 'Windscreen glass', s, 'Laminated glass with a shallow 28 degree rake.')
    s = Sheet(); panel(s, CABIN, S['roof'], 'gold', 14, 'goldin', gap=2, cell=(24, 24)); place_sheet(c, 'Roof panel', 'Roof panel', s, 'Two pressed ridges stiffen the panel and guide air to the tail.')
    pair(c, 'Side rails', 'Roof rail', lambda a: panel(a, CABIN, S['rail'], 'gold', 16, 'goldin', gap=2, cell=(20, 18)), 'Single pressing from the windscreen base to the hatch.')
    # ---- rear quarters
    pair(c, 'Quarter panels', 'Rear quarter', lambda a: panel(a, CABIN, S['quarter'], 'gold', 16, 'goldin', gap=2.2, cell=(22, 20)), 'Carries the wide rear shoulder that tapers to the tail.')
    qi = S['qglass'].buffer(-13, join_style=1)
    pair(c, 'Quarter windows', 'Quarter glass', lambda a: panel(a, CABIN, qi, 'gloss', 5, 'trimdk', off=-1, cell=(20, 20)), 'Fixed dark glass beside the cargo bay.'); pair(c, 'Quarter windows', 'Quarter glass seal', lambda a: panel(a, CABIN, S['qglass'].buffer(-1.5).difference(qi.buffer(1)), 'rubber', 12, cell=(20, 20)), 'Rubber seal.')
    # ---- rear bumper
    RG = REAR.G; ys = lambda y: float(REAR.s_of_y(y)); smax = REAR.sa[-1]; ar = [(ys(y), z) for y, z in arc(1328, 385, 443, 14, -21)]; tp = [(0, 497), (REAR.s_of_x(400), 496), (ys(2090), 488), (ys(1845), 466), (ys(1768), 466)]; bot = [(ys(1742), 228), (ys(2000), 236), (REAR.s_of_x(600), 232), (0, 226)]; main = ring(tp, ar[2:], bot); ins = rrect(-REAR.s_of_x(700), 272, REAR.s_of_x(700), 446, 14, 5); both_ = unary_union([main.buffer(.01), mirs(main).buffer(.01)])
    s = Sheet(); panel(s, RG, both_.difference(ins), 'trim', 26, 'trimdk', cell=(22, 18), roll=3); place_sheet(c, 'Rear bumper', 'Rear bumper', s, 'Unpainted moulding with a sharp upper lip that trims the airflow.')
    s = Sheet(); panel(s, RG, ins.buffer(5), 'trimdk', 5, off=-20, cell=(26, 26)); place_sheet(c, 'Rear bumper', 'Bumper inset', s); s = Sheet(); f_l = rrect(-REAR.s_of_x(685), 296, -REAR.s_of_x(590), 432, 6, 4); panel(s, RG, outline(f_l, 1.6), 'rubber', 0, off=-19.2); place_sheet(c, 'Rear bumper', 'Access flap line', s, 'Small flap on the left of the inset, as in the photo.')
    s = Sheet(); shelf = Wall(BUMP, lambda s_, z: -3-(z-495)*np.interp(s_, [0, 640, 900], [2.2, 1.6, .5]), 490, 536, (0, 0, 400)); pol = ring([(0, 496), (REAR.s_of_x(400), 496), (ys(2090), 494)], [(ys(2090), 522), (0, 526)]); panel(s, shelf.G, unary_union([pol.buffer(.01), mirs(pol).buffer(.01)]), 'trim', 8, cell=(22, 10)); place_sheet(c, 'Rear bumper', 'Bumper top step', s)
    ST = Wall(BUMP, lambda s_, z: np.interp(s_, [0, 640, 800, 900], [-38, -28, -9, -7]), 460, 545, (0, 0, 400)); y_ = lambda y: float(ST.s_of_y(y)); low_ = lambda s_: np.interp(s_, [0, y_(2090), y_(1845)], [498, 490, 469]); hi_ = lambda s_: np.interp(s_, [0, y_(2040), y_(1845)], [533, 522, 497]); seg = lambda a, b_: ring([(q, low_(q)) for q in np.linspace(a, b_, 30)], [(q, hi_(q)) for q in np.linspace(b_, a, 30)])
    s0, s1, s2_, s3 = ST.s_of_x(300), ST.s_of_x(600), y_(1845), y_(1772)
    s = Sheet(); mid_ = seg(-s0+2, s0-2); panel(s, ST.G, mid_, 'gloss', 20, 'trimdk', cell=(20, 12)); place_sheet(c, 'Rear bumper', 'Centre strip', s); pair(c, 'Rear bumper', 'Reversing lamp', lambda a: panel(a, ST.G, seg(s0, s1-2), 'reverse', 20, 'trimdk', cell=(18, 12)), 'White reversing light in a low strip.'); pair(c, 'Rear bumper', 'Rear reflector', lambda a: (panel(a, ST.G, seg(s1, s2_), 'reflector', 20, 'trimdk', cell=(18, 12)), panel(a, ST.G, seg(s2_+2, s3), 'trim', 20, 'trimdk', cell=(18, 12))), 'Red reflector that wraps round the corner.')
    bk = Sheet(); panel(bk, Wall(BUMP, lambda s_, z: np.interp(s_, [0, 640, 860], [-62, -48, -26]), 440, 580, (0, 0, 400)).G, rect(-y_(1960), 455, y_(1960), 562), 'trimdk', 6, cell=(26, 26)); place_sheet(c, 'Rear bumper', 'Tail sill', bk, 'Closes the gap under the hatch.')
    yp = 2138; b = B(); b.prism(rrect(-162, 296, 162, 450, 10, 6), yp, yp+4, 'trimdk'); [screw(b, x, yp+4, z, 5, 'grey', 'y', 1) for x in (-96, 96) for z in (310, 437)]; b.prism(logo(282, 0, 373, True), yp+4, yp+5, 'letterw'); c.part('Rear bumper', 'Rear number plate', b, 0, 'Plate carrier.')
    b = B(); b.prism(cham(-26, 450, 26, 470, 5), 2150, 2164, 'trimdk'); ringlathe(b, [(8, 0), (8, 3), (6, 4), (.01, 4.5)], 'gloss', (0, 2164, 459), 1, 20); c.part('Rear bumper', 'Rear camera', b, .8, 'Camera above the rear plate.')
    # ---- sills, liners
    ya = np.arange(-906, 907, 12.); zt = np.interp(ya, [-906, 906], [299, 364]); wx = np.interp(ya, AY, w); prof = [(-34, 0), (-17, -1), (-9, -8), (-7, -24), (-9, -32), (-20, -46), (-23, -90), (-30, -130), None, (-190, None)]; rows = [np.stack([wx-34, zt], 1), np.stack([wx-17, zt-1], 1), np.stack([wx-8, zt-9], 1), np.stack([wx-6, zt-27], 1), np.stack([wx-19, zt-44], 1), np.stack([wx-22, zt*.4+240*.6], 1), np.stack([wx-30, np.full_like(ya, 190)], 1), np.stack([wx-46, np.full_like(ya, 166)], 1), np.stack([wx-90, np.full_like(ya, 163)], 1), np.stack([wx-260, np.full_like(ya, 163)], 1)]
    Q = bspline_rows(np.stack(rows, 1), 90, False); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=1), axis=2).mean(0))]; bb = np.linspace(0, L[-1], 90); P = np.stack([np.stack([np.interp(bb, L, r[:, 0]), np.full(90, y), np.interp(bb, L, r[:, 1])], 1) for r, y in zip(Q, ya)]); SG = Grid(ya, bb, P, (0, 0, 300)); pair(c, 'Side sills', 'Side sill', lambda a: panel(a, SG, rect(-906, 0, 906, L[-1]), 'trim', 12, 'trimdk', cell=(40, 9), roll=2.5), 'Dark plastic cover over the crash structure beside the battery.')
    def liner(a, yc, zc, r, a0, a1, G):
        T = np.linspace(a0, a1, 60); V, N, F = [], [], []; ps = [(yc+r*cos(radians(t)), zc+r*sin(radians(t))) for t in T]; X = [float(G.at(y, G.b_of(y, max(z, 300), 2)[0])[0][0, 0]) for y, z in ps]
        for (y, z), x, t in zip(ps, X, T):
            for xx in (x-10, x-30, x-60, x-120, 540): V.append((xx, y, z)); N.append((0, -cos(radians(t)), -sin(radians(t))))
        F = [[i*5+j, i*5+j+1, i*5+j+6, i*5+j+5] for i in range(59) for j in range(4)]; a.add(V, N, F, 'foam'); a.add(np.array(V)-np.array(N)*3, -np.array(N), [f[::-1] for f in F], 'foam')
        o = len(ps); V = [(540, y, z) for y, z in ps]+[(540, yc+(y-yc)*.45, zc+(z-zc)*.45) for y, z in ps]; a.add(V, [(1, 0, 0)]*len(V), [[i, i+1, i+1+o, i+o][::-1] for i in range(o-1)], 'foam'); a.add(V, [(-1, 0, 0)]*len(V), [[i, i+1, i+1+o, i+o] for i in range(o-1)], 'foam')
    pair(c, 'Wheel-arch liners', 'Front liner', lambda a: liner(a, *ARF[:2], 412, -8, 205, HOOD), 'Felt-like liner that keeps spray and noise out.'); pair(c, 'Wheel-arch liners', 'Rear liner', lambda a: liner(a, *ARR[:2], 440, -20, 192, CABIN), 'Felt-like liner that keeps spray and noise out.')
    return c

HP = (0, 905, 1262)                                              # hatch hinge line
def hatch():
    """opens upwards with the painted tail panel attached, as in the cargo photo"""
    c = Comp('HATCH', 'Rear hatch'); G = c.group; o = tuple(-v for v in HP); G('Hatch skin', (0, 0, 420), 0, .6)['shell'] = 1; G('Light and spoiler band', (0, 420, 160), 0, .6); G('Tail panel', (0, 620, -60), .1, .7)['shell'] = 1; G('Inner frame'); G('Inner trim', (0, -40, -380), .2, .9); put = lambda g, n, s, note='': place_sheet(c, g, n, s.shift(o), note)
    s = Sheet(); panel(s, CABIN, S['hatch'], 'gold', 14, 'goldin', gap=2.2, cell=(24, 24)); put('Hatch skin', 'Hatch skin', s, 'There is no rear window: cameras do the looking.')
    p = CABIN.top([(0.01, 1690)])[0]; g = logo(880); g = Polygon([(0, 0), (1, 0), (1, 1)]) if g.is_empty else affinity.rotate(g, 0); s = Sheet(); g = shapely.transform(g, lambda q: np.c_[1640-q[:, 1]*1.04, -q[:, 0]]); decal(s, CABIN, g, 'letter'); put('Hatch skin', 'Hatch lettering', s, 'Graffiti-style name, traced from the photos.')
    T = TAIL.G; sc = float(TAIL.s_of_x(741)); mirs = lambda q: unary_union([q.buffer(.01), affinity.scale(q, -1, 1, origin=(0, 0)).buffer(.01)]); ztop = lambda q: CABIN.at(2134, 0)[0][0, 2]-3-(abs(q)/sc)**2*14
    band = mirs(ring([(q, ztop(q)) for q in np.linspace(0, sc, 40)], [(sc+6, 846), (0, 848)])); s = Sheet(); panel(s, T, band, 'gloss', 26, 'trimdk', gap=.8, off=4, cell=(20, 12), roll=3); put('Light and spoiler band', 'Black tail band', s, 'Gloss panel under a small spoiler edge.')
    slot = rrect(-180, 906, 180, 914, 3, 3); s = Sheet(); panel(s, T, slot, 'satin', 0, off=5); put('Light and spoiler band', 'High brake light', s, 'Third brake light, off in the photos.')
    s = Sheet(); panel(s, T, mirs(rect(0, 831, sc+4, 845)), 'red', 12, off=-10, cell=(20, 7)); put('Light and spoiler band', 'Red light strip', s, 'Full-width tail light.')
    b = B(); b.box(-18, 18, 2142, 2146, 878, 890, 'nickel'); [b.v.__setitem__(i, (v[0], v[1]+o[1], v[2]+o[2])) for i, v in enumerate(b.v)]; c.part('Light and spoiler band', 'Release button', b, .8)
    tl = mirs(ring([(0, 829), (sc+3, 827), (sc+13, 540), (0, 538)])); s = Sheet(); panel(s, T, tl, 'gold', 16, 'goldin', gap=1.5, cell=(24, 24)); put('Tail panel', 'Tail panel', s, 'Painted lower section. It lifts with the hatch.')
    inn = S['hatch'].buffer(-38); s = Sheet(); wide = lambda y, h, k: rect(y-h, -k, y+h, k); win = unary_union([wide(1180, 150, 170), affinity.translate(wide(1180, 150, 90), 0, 350), affinity.translate(wide(1180, 150, 90), 0, -350), wide(1620, 170, 230), affinity.translate(wide(1620, 170, 100), 0, 400), affinity.translate(wide(1620, 170, 100), 0, -400)]).buffer(-30).buffer(30); panel(s, CABIN, inn.difference(win), 'body', 22, off=-16, cell=(26, 26)); put('Inner frame', 'Hatch inner frame', s, 'Pressed frame that carries hinges, latch and struts.')
    s = Sheet(); panel(s, T, mirs(rect(0, 560, sc-20, 900)), 'body', 20, off=-20, cell=(30, 30)); put('Inner frame', 'Tail inner frame', s)
    b = B()
    for x in (-430, 430): b.prism(rrect(885, 1205, 975, 1222, 6), x-22, x+22, 'body2', 'x') ; b.cyl((x-26, 905, 1236), 13, 52, 'steel', 'x', 24)
    b.v = [(x, y+o[1], z+o[2]) for x, y, z in b.v]; c.part('Inner frame', 'Hinges', b, 1, 'The hatch turns about this line, just behind the cabin.')
    tr = S['hatch'].buffer(-70); s = Sheet(); panel(s, CABIN, tr, 'trimdk', 6, off=-46, cell=(26, 26)); put('Inner trim', 'Hatch lining', s, 'Moulded lining with a raised centre.'); s = Sheet(); panel(s, CABIN, rrect(1240, -230, 1900, 230, 60, 6), 'dash2', 20, off=-58, cell=(26, 26), roll=6); put('Inner trim', 'Raised centre', s)
    b = B(); b.prism(cham(-40, 556, 40, 600, 8), 2092, 2050, 'satin'); b.box(-12, 12, 2040, 2060, 540, 565, 'steel'); b.v = [(x, y+o[1], z+o[2]) for x, y, z in b.v]; c.part('Inner trim', 'Power latch', b, 1.5, 'Pulls the hatch shut. '+ILL)
    return c
