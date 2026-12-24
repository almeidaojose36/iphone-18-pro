"""Rubin GPU module, traced from the top-down photo (4x crop: 575 px wide = 99 mm). The board's front face is y = 0; the module lies face up."""
from common import *
S = .6885/4
X, Z = (lambda p: (p-366)*S), (lambda p: (1080-p)*S)
def R(x0, y0, x1, y1, r=0): return rrect(X(x0), Z(y1), X(x1), Z(y0), r) if r else rect(X(x0), Z(y1), X(x1), Z(y0))
BX = (X(78), Z(1521), X(655), Z(639)); RINGS = [(107, 673), (622, 673), (107, 1488), (622, 1488)]; HOLES = [(112, 800), (617, 800), (112, 1360), (617, 1360)]; LOBE = [(178, 845), (548, 845), (178, 1308), (548, 1308)]
HBM = [(a, 962+i*59.2, b, 962+i*59.2+57) for i in range(4) for a, b in ((236, 295), (431, 490))]; CORE = [(298, 962, 428, 1078.8), (298, 1080.2, 428, 1197)]
HIDDEN = ('Compute dies', 'Memory stacks', 'Underfill', 'Package substrate', 'Substrate capacitors', 'Underside contacts', 'Frame screws')

def gpu():
    c = Comp('GPU', 'Rubin GPU module')
    c.group('Cold plate', (0, 0, 190), 0, .7, ghost=True, rot=FLAT); F = 'Gold frame'; c.group(F, (0, 0, 128), .05, .75, rot=FLAT); D = 'Compute dies and memory'; c.group(D, (0, 0, 88), .12, .85, rot=FLAT); P = 'Package substrate'; c.group(P, (0, 0, 48), .2, .95, rot=FLAT); G = 'Module board'; c.group(G, rot=FLAT); K = 'Board connectors'; c.group(K, (0, 0, -46), .2, .95, rot=FLAT)
    b, k = B(), B(); gpu_plate(b, k, 0, 0, -3.95); c.part('Cold plate', 'Copper cold plate', b, .4, 'Liquid runs through fine channels inside this plate and carries the heat away. It appears when you take the module apart.'); c.part('Cold plate', 'Plate posts and fittings', k, 0, 'Spring posts press the plate down evenly.', recalc=True)
    # ---- frame
    g = unary_union([R(152, 866, 574, 1291)]+[circ(X(x), Z(y), 4.7, 40) for x, y in LOBE]+[R(152, 845, 204, 900), R(522, 845, 574, 900), R(152, 1260, 204, 1308), R(522, 1260, 574, 1308)]); g = round_in(g, 1.6).difference(R(192, 912, 532, 1246, 2.6)); b = B(); b.prism(g.difference(unary_union([circ(X(x), Z(y), 1.6, 20) for x, y in LOBE])), -3.4, -.1, 'goldf'); c.part(F, 'Gold frame', b, .4, 'Keeps the large package flat, so the cold plate touches every chip evenly.')
    b = B(); [screw(b, X(x), -3.4, Z(y), 3, 'steel') for x, y in LOBE]; c.part(F, 'Frame screws', b, 0)
    # ---- dies
    T = -3.9; b = B(); [b.prism(R(*p), T, T+1, 'rubin') for p in CORE]; c.part(D, 'Compute dies', b, .05, 'Two processor dies side by side that work as one GPU.')
    b = B(); [b.prism(R(*p), T, T+1, 'hbmg') for p in HBM]; c.part(D, 'Memory stacks', b, .08, 'Eight stacks of HBM4 memory, right next to the processor so data travels only millimetres.')
    b = B(); b.prism(R(225, 951, 501, 1208, .8).difference(unary_union([R(*p).buffer(.02) for p in HBM+CORE])), T+.35, T+1, 'fillet'); c.part(D, 'Underfill', b, 0, 'Resin that locks the dies in place.')
    # ---- substrate
    bx = (X(192)+.15, Z(1246)+.15, X(532)-.15, Z(912)-.15); TEAL = dict(base=(14, 66, 74), pour=(18, 76, 84), tr=(30, 98, 104), via=(44, 104, 106), silk=(170, 190, 184)); k_ = 16
    im = art(*bx, TEAL, 5, k_, [([(X(q), Z(900)), (X(q), Z(1260))], 24, .5) for q in (209, 517)]+[([(X(180), Z(q)), (X(545), Z(q))], 20, .5) for q in (931, 1228)], [], [], 60, 0); d = ImageDraw.Draw(im); w = lambda x, z: ((x-bx[0])*k_, (bx[3]-z)*k_)
    for x0, y0, x1, y1 in HBM+CORE:
        a0, a1, z0, z1 = X(x0)+.4, X(x1)-.4, Z(y1)+.4, Z(y0)-.4; n, m = int((a1-a0)/.55), int((z1-z0)/.55)
        for i in range(n):
            for j in range(m): u, v = w(a0+(i+.5)*(a1-a0)/n, z0+(j+.5)*(z1-z0)/m); d.ellipse((u-2.4, v-2.4, u+2.4, v+2.4), fill=(214, 180, 108))
    d.polygon([w(bx[0]+.6, bx[1]+.6), w(bx[0]+2.6, bx[1]+.6), w(bx[0]+.6, bx[1]+2.6)], fill=(220, 184, 104)); bk = Image.new('RGB', im.size, TEAL['base']); e = ImageDraw.Draw(bk); n, m = im.size
    [e.ellipse((u-5, v-5, u+5, v+5), fill=(212, 204, 186)) for u in range(16, n-8, 18) for v in range(16, m-8, 18)]
    board_mat('sub', 'Package substrate', *bx, im, bk, TEAL['base']); b = B(); b.prism(rrect(*bx, 1), T+1, T+1.5, 'sub'); b.prism(rrect(*bx, 1).buffer(-.05), T+1.5, -.7, 'subst'); [b.box(X(q)-.35, X(q)+.35, -.7, -.02, Z(v)-.35, Z(v)+.35, 'solder') for q in range(200, 530, 11) for v in range(920, 1244, 11)]; c.part(P, 'Package substrate', b, 0, 'A dense miniature circuit board that spreads thousands of tiny die contacts out to the solder balls below.')
    b = B(); [smd(b, X(x), Z(y), .28, .5, T+.55, T+1, 'ceramic') for x in np.linspace(236, 490, 34) for y in (936, 1223)]; [smd(b, X(x), Z(y), .5, .28, T+.55, T+1, 'ceramic') for x in (210, 515) for y in np.linspace(962, 1196, 30)]; c.part(P, 'Substrate capacitors', b, 0, 'Smooth the supply right at the edge of the chip.')
    # ---- board
    Y = 0.; bus = [([(X(366+s*q), Z(1246)), (X(366+s*q), Z(1500))], 40, .8) for s in (-1, 1) for q in (90,)]+[([(X(366+s*q), Z(912)), (X(366+s*q), Z(650))], 40, .8) for s in (-1, 1) for q in (90,)]+[([(X(190), Z(q)), (X(85), Z(q))], 26, .8) for q in (1080,)]+[([(X(540), Z(q)), (X(648), Z(q))], 26, .8) for q in (1080,)]
    TH = dict(base=(19, 20, 23), pour=(25, 27, 31), tr=(40, 44, 50), via=(74, 66, 50), silk=(176, 180, 182)); A = [art(*BX, TH, i, 12, bus, [[(X(200), Z(780)), (X(530), Z(780)), (X(530), Z(700)), (X(200), Z(700))]], [(X(480), Z(1420), 2, 'RUBIN')] if i == 7 else [], 90, 46) for i in (7, 8)]; w = lambda x, z: ((x-BX[0])*12, (BX[3]-z)*12); d = ImageDraw.Draw(A[0]); d.rectangle((*w(X(186), Z(906)), *w(X(538), Z(1252))), fill=(24, 26, 29))
    [d.ellipse((*[q_-4 for q_ in w(X(p), Z(q))], *[q_+4 for q_ in w(X(p), Z(q))]), fill=(196, 158, 92)) for p in np.arange(194, 531, 6.6) for q in np.arange(914, 1246, 6.6)]
    board_mat('gpub', 'GPU module board', *BX, *A, TH['base'])
    ho = unary_union([circ(X(x), Z(y), 1.7, 24) for x, y in HOLES]); g = rrect(*BX, 1.6).difference(ho); b = B(); b.prism(g, Y, Y+.4, 'gpub'); b.prism(g.buffer(-.04), Y+.4, Y+1.6, 'fr4g'); b.prism(g, Y+1.6, Y+2, 'gpub'); c.part(G, 'Module board', b, 0, 'Carries the GPU package and turns the tray\'s supply into the very high current it needs.')
    b = B(); [ringlathe(b, [(1.7, 0), (4, 0), (4, .35), (1.7, .35), (1.7, 0)], 'copper', (X(x), Y, Z(y)), -1, 40) for x, y in HOLES+RINGS]; [screw(b, X(x), Y-.3, Z(y), 2.7, 'steel') for x, y in RINGS]; c.part(G, 'Mounting rings and screws', b, 0, 'Copper rings around the mounting points.', recalc=True)
    b, Q = B(), []
    for y in (800, 1357): [chokes(b, Q, X(230.5+i*52.6), Z(y), 4.1, Y, 3.6, 10) for i in range(6)]
    c.part(G, 'Power inductors', b, .3, 'Coils that smooth the supply current.')
    b, k = B(), B()
    for y0, y1 in ((645, 690), (1467, 1510)):
        [b.prism(R(x0, y0, x1, y1, .4), Y-4, Y, 'black') for x0, x1 in ((145, 197), (268, 325), (405, 460), (530, 582))]; [k.prism(R(x0, y0-1, x1, y1, .3), Y-3.6, Y, 'cumill2') for x0, x1 in ((212, 243), (341, 385), (479, 508))]; [k.box(X(x0-7), X(x0-2), Y-1.4, Y, Z(y0+6+j*8)-.5, Z(y0+6+j*8)+.5, 'gold') for x0 in (212, 341, 479) for j in range(5)]; [k.box(X(x1+2), X(x1+7), Y-1.4, Y, Z(y0+6+j*8)-.5, Z(y0+6+j*8)+.5, 'gold') for x1 in (243, 385, 508) for j in range(5)]
    c.part(G, 'Edge connectors', b, .15, 'Power and signals enter at the two short edges.'); c.part(G, 'Copper terminals', k, 0, 'Solid copper carries the heavy current.')
    k = B()
    for x0, y0, x1, y1 in ((82, 940, 142, 1022), (82, 1138, 142, 1222), (585, 940, 648, 1022), (585, 1138, 648, 1222)): chipset(k, Q, X(x0)+.8, X(x1)-.8, Z(y1), Z(y0), Y, 14, 1.3, .9)
    for y in (745, 1413): [chipset(k, Q, X(x)-3, X(x)+3, Z(y)-3, Z(y)+3, Y, 1 if 0 < i < 6 else 0, 1, .8) for i, x in enumerate((176, 232, 283, 334, 387, 440, 496, 553))]
    used = [rect(q[0]-2, q[2]-2, q[1]+2, q[3]+2) for q in Q]+[R(145, 640, 582, 695), R(145, 1462, 582, 1515), g and R(150, 815, 576, 1338)]+[circ(X(x), Z(y), 4.3) for x, y in HOLES+RINGS]; s = Parts(Y, rrect(*BX, 1).buffer(-.8), used)
    for x in (112, 617):
        for y in (870, 900, 1045, 1062, 1080, 1098, 1116, 1245, 1272, 1300): s.rows(X(x), Z(y), 7, 1, 1.45, 1, .42, .75)
        for y in (720, 745, 1415, 1440): s.rows(X(x), Z(y), 5, 2, 1.6, 2, .45, .7)
    for y in (710, 768, 1392, 1448, 1330, 826): s.rows(X(366), Z(y), 44, 1, 1.3, 1, .4, .75)
    s.cells(3, 160, BX); c.part(G, 'Controllers and small parts', s.k, 0, 'Voltage control chips and hundreds of tiny capacitors.'); k_ = B(); k_.join(k); c.part(G, 'Power stages', k_, 0, 'Switch the supply on and off many thousands of times a second.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    b, k = B(), B()
    for y in (738, 1422): z = Z(y); b.prism(rrect(-36, z-6, 36, z+6, .8), Y+2, Y+5.4, 'black'); [k.box(-34.6+i*1.25, -33.9+i*1.25, Y+5.2, Y+5.7, z+o-.8, z+o+.8, 'gold') for i in range(56) for o in (-3.4, 0, 3.4)]
    c.part(K, 'Board connectors', b, .15, 'Plug the module into the tray without a single cable. Illustrative.'); c.part(K, 'Underside contacts', k, 0)
    return c
