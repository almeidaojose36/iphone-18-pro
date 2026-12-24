"""Ascend 950DT accelerator module, traced from the front and back photos. The board's front face is y = 0."""
from common import *
S = 165/820                                                # mm per photo pixel: module 820 px wide
X, Z = (lambda p: (p-512)*S), (lambda p: (512-p)*S)
def R(x0, y0, x1, y1, r=0): a = sorted((X(x0), X(x1))); b = sorted((Z(y0), Z(y1))); return rrect(a[0], b[0], a[1], b[1], r*S, 3 if r == 5 else 6) if r else rect(a[0], b[0], a[1], b[1])
def T(p): return Polygon([(X(x), Z(y)) for x, y in p])
HBM = [(a, y0, b, y1) for y0, y1 in ((333, 410), (615, 692)) for a, b in ((362, 432), (440, 508), (517, 585), (594, 662))]
IO = [(331, 457, 390, 567), (634, 457, 693, 567)]; CORE = [(402, 433, 511.2, 591), (512.8, 433, 622, 591)]
SUB, TOP = -2.9, -5.9                                       # underside and top of the package substrate
HOLES = [(a, b) for a in (131, 893) for b in (278, 746)]; RS = [(265, 281), (759, 281), (265, 743), (759, 743), (127, 512), (897, 512)]
OUT = round_in(T([(102, 249), (279, 249), (283, 275), (741, 275), (745, 249), (922, 249), (922, 775), (745, 775), (741, 749), (283, 749), (279, 775), (102, 775)]), 1.2)
SHOW = ('Front frame', 'Memory stacks', 'Input and output dies', 'Compute dies', 'Underfill', 'Package substrate', 'Substrate capacitors', 'Module circuit board', 'Power inductors', 'Large ceramic capacitors', 'Power stages and small parts', 'Edge contacts', 'Mounting bushes')

def chip():
    c = Comp('CHIP', 'Ascend 950DT module')
    c.group('Cold plate', (0, 0, 205), .0, .7, ghost=True, rot=FLAT); c.group('Front frame', (0, 0, 156), .0, .75, rot=FLAT); c.group('Silicon dies', (0, 0, 121), .1, .85, rot=FLAT); c.group('Package substrate', (0, 0, 92), .15, .9, rot=FLAT); G = 'Module circuit board'; c.group(G, (0, 0, 58), .2, .95, rot=FLAT); K = 'Rear frame'; c.group(K, rot=FLAT); c.group('Board connectors', (0, 0, 26), .25, 1, rot=FLAT)
    # ---- front frame
    q = Polygon([(126, 512), (126, 322), (133, 312), (150, 309), (160, 300), (165, 290), (166, 279), (172, 273), (256, 273), (263, 281), (268, 294), (276, 298), (512, 298), (512, 512)]); q = Polygon([(X(x), Z(y)) for x, y in q.exterior.coords]); inn = round_in(mirror4(q.buffer(.02)), .8); f = OUT.difference(inn)
    b = B(); b.prism(f.difference(unary_union([circ(X(x), Z(y), 2.6, 32) for x, y in HOLES])), -6, -.05, 'alu'); c.part('Front frame', 'Front frame', b, .45, 'Machined aluminium. It keeps the board flat and sets the height the cold plate rests at.')
    b = B(); [ringlathe(b, [(1.9, 0), (3.7, 0), (3.7, .35), (3.3, .5), (2.5, .5), (2.3, .2), (1.9, .2), (1.9, 0)], 'nickel', (X(x), -6, Z(y)), -1, 40) for x, y in HOLES]; [ringlathe(b, [(1.5, -5.8), (2.5, -5.8), (2.5, 0), (1.5, 0), (1.5, -5.8)], 'steel', (X(x), -6, Z(y)), -1, 32) for x, y in HOLES]; c.part('Front frame', 'Mounting bushes', b, 0, 'Steel sleeves that take the clamping screws.', recalc=True)
    # ---- dies
    D = 'Silicon dies'; b = B(); [b.prism(R(x0, y0, x1, y1), TOP-1, TOP, 'hbm') for x0, y0, x1, y1 in HBM]; c.part(D, 'Memory stacks', b, .1, 'High-bandwidth memory. Eight stacks sit millimetres from the processor, which is why it is so fast.')
    b = B(); [b.prism(R(*p), TOP-1, TOP, 'die') for p in IO]; c.part(D, 'Input and output dies', b, .08, 'Handle the links to the other chips in the system. Role inferred from their position.')
    b = B(); [b.prism(R(*p), TOP-1, TOP, 'die2') for p in CORE]; c.part(D, 'Compute dies', b, .06, 'Two halves of the processor side by side, joined to work as one.')
    b = B(); g = unary_union([R(x0-4.5, y0-4.5, x1+4.5, y1+4.5, 5) for x0, y0, x1, y1 in HBM+IO+[(402, 433, 622, 591)]]).difference(unary_union([R(*p).buffer(.02) for p in HBM+IO+[(402, 433, 622, 591)]])); b.prism(g, TOP-.8, TOP, 'fillet'); c.part(D, 'Underfill', b, .55, 'Resin that locks each die to the substrate.', seg=3)
    # ---- substrate
    P = 'Package substrate'; box = (X(293), Z(717), X(731), Z(307)); TEAL = dict(base=(14, 50, 44), pour=(17, 60, 52), tr=(20, 70, 61), via=(40, 80, 68), silk=(18, 62, 54))
    bus = [([(X(x), Z(y0)), (X(x), Z(y1))], 26, .42) for x in (397, 474, 551, 628) for y0, y1 in ((400, 445), (580, 625))]+[([(X(x0), Z(512)), (X(x1), Z(512))], 34, .42) for x0, x1 in ((380, 412), (612, 645))]
    im = art(*box, TEAL, 5, 14, bus, [], [], 90, 0); d = ImageDraw.Draw(im); w = lambda x, z: ((x-box[0])*14, (box[3]-z)*14)
    for x0, y0, x1, y1 in HBM+IO+CORE:                      # gold landing pads, seen once the dies lift off
        a0, a1, z0, z1 = X(x0)+1, X(x1)-1, Z(y1)+1, Z(y0)-1; n, m = int((a1-a0)/.72), int((z1-z0)/.72)
        for i in range(n):
            for j in range(m): u, v = w(a0+(i+.5)*(a1-a0)/n, z0+(j+.5)*(z1-z0)/m); d.ellipse((u-2.6, v-2.6, u+2.6, v+2.6), fill=(212, 176, 104))
    for sx, sz in ((-1, 1), (-1, -1), (1, -1)): x, z = sx*(box[2]-.5), sz*(box[3]-.5); d.polygon([w(x, z), w(x-sx*2, z), w(x, z-sz*2)], fill=(222, 182, 100))
    bk = Image.new('RGB', im.size, TEAL['base']); e = ImageDraw.Draw(bk)
    for i in range(54):
        for j in range(50): u, v = 34+i*21.6, 34+j*21.8; e.ellipse((u-6, v-6, u+6, v+6), fill=(214, 206, 188))
    board_mat('sub', 'Package substrate', *box, im, bk, TEAL['base']); b = B(); b.prism(rect(*box).buffer(-.4).buffer(.4), TOP+.55, TOP, 'sub'); b.prism(rect(*box).buffer(-.45).buffer(.4), SUB-.55, TOP+.55, 'lami'); b.prism(rect(*box).buffer(-.4).buffer(.4), SUB, SUB-.55, 'sub'); c.part(P, 'Package substrate', b, 0, 'A dense miniature board. It fans the microscopic die contacts out to the solder balls underneath.')
    b = B(); s = lambda x, y, a, h, m='ceramic': smd(b, X(x), Z(y), a, h, TOP-.45, TOP, m)
    for sx in (-1, 1):
        x = lambda p: 512+sx*(512-p)
        for j in range(26): s(x(311.6), 442+j*5.65, .72, .4)
        for j in range(5): s(x(342), 349+j*11.4, .4, .75); s(x(342), 676-j*11.4, .4, .75)
        for i, yy in ((323, 405), (333, 393), (333, 406)): s(x(i), yy, .45, 1); s(x(i), 1024-yy, .45, 1)
        for i in range(5):
            for yy in (429, 436): s(x(320+i*11), yy, .75, .45); s(x(320+i*11), 1024-yy, .75, .45)
        for i in range(3): [b.prism(rect(X(x(320+i*10.5)-3.6), Z(y+4), X(x(320+i*10.5)+3.6), Z(y)), TOP-.06, TOP, 'pads') for y in (419, 601)]
    for y in (321, 703):
        for g0 in (366, 446, 520, 600):
            for i in range(6): s(g0+i*10.4, y, .8, .42)
        for x in (432, 439, 585, 592): s(x, y+.5, .4, .7)
    c.part(P, 'Substrate capacitors', b, 0, 'Tiny capacitors as close to the silicon as possible, to steady the supply when billions of switches flip together.')
    b = B(); [b.cyl((X(312+i*400/25), 0, Z(326+j*372/23)), .62, SUB, 'solder', n=6) for i in range(26) for j in range(24)]; c.part(P, 'Solder balls', b, 0, 'Hundreds of solder joints carry power and data into the board. Number is illustrative.')
    # ---- board
    pcb = rrect(X(103.5), Z(772.5), X(920.5), Z(251.5), 1.8); H = [circ(X(x), Z(y), 2.7, 32) for x, y in HOLES]+[circ(X(x), Z(y), 1.3, 20) for x, y in RS]; pcb = pcb.difference(unary_union(H)).difference(unary_union([rect(X(x-2.5), Z(y+13), X(x+2.5), Z(y-13)) for x in (285, 739) for y in (251, 773)])); bx = (-82.5, -53, 82.5, 53)
    bus = [([(X(x(255)), Z(y0)), (X(x(272)), Z(y0)), (X(x(290)), Z(y1))], 9, .75) for x in (lambda p: p, lambda p: 1024-p) for y0, y1 in ((370, 430), (425, 465), (480, 495), (540, 530), (600, 560), (650, 600))]
    fr = art(*bx, COAL, 21, 9, bus, [[(X(p), Z(q_)) for p, q_ in ((a, 340), (b_, 340), (b_, 690), (a, 690))] for a, b_ in ((215, 252), (772, 809))], [], 90, 14); d = ImageDraw.Draw(fr); w = lambda x, z: ((x+82.5)*9, (53-z)*9)
    for i in range(56):                                     # landing pads for the package
        for j in range(52):
            u, v = w(X(312+i*400/55), Z(326+j*372/51)); core = abs(i-27.5) < 12 and abs(j-25.5) < 11; k = 4 if core else 3; d.ellipse((u-k, v-k, u+k, v+k), fill=(222, 176, 96) if core else (188, 150, 88))
    rr = art(*bx, COAL, 22, 9, [([(X(150+i*50), Z(400)), (X(190+i*50), Z(440)), (X(330), Z(440+i*20))], 8, .8) for i in range(3)]+[([(X(870-i*50), Z(620)), (X(840-i*50), Z(585)), (X(690), Z(585-i*18))], 8, .8) for i in range(3)], [], [(X(560), Z(330), 1.6, 'ASCEND 950DT')], 100, 24)
    board_mat('modpcb', 'Module circuit board', *bx, fr, rr, COAL['base']); b = B(); b.prism(pcb, 0, .35, 'modpcb'); b.prism(pcb.buffer(-.02), .35, 1.85, 'fr4g'); b.prism(pcb, 1.85, 2.2, 'modpcb'); c.part(G, 'Module circuit board', b, 0, 'A thick board with many copper layers, because it carries a very large current at a very low voltage.')
    b = B(); n = 60
    for y0, y1 in ((254, 269), (755, 770)):
        for i in range(n): x0 = X(292+i*441/n+1.1); x1 = X(292+(i+1)*441/n-1.1); [b.box(x0, x1, a, e, Z(y1), Z(y0), 'gold') for a, e in ((-.07, 0), (2.2, 2.27))]
    [b.prism(circ(X(x), Z(y), r1, 28).difference(circ(X(x), Z(y), r0, 28)), a, e, 'pads') for x, y in HOLES for r0, r1 in ((2.7, 4.4),) for a, e in ((-.05, 0), (2.2, 2.25))]; [b.cyl((X(x), 0, Z(y)), .75, -.06, 'pads', n=20) for x in (180, 844) for y in (289, 736)]
    c.part(G, 'Edge contacts', b, 0, 'Gold-plated fingers along the top and bottom edges.')
    L, C, Q, k = B(), B(), [], B(); rows = [357+i*46.7 for i in range(8)]
    for sx in (-1, 1):
        x = lambda p: X(512+sx*(512-p)); dx = lambda p: sx*p*S*-1
        for y in rows:
            L.prism(rrect(x(197)-4.1, Z(y)-4., x(197)+4.1, Z(y)+4., .9, 3), -3.7, -.25, 'choke'); [L.box(*sorted((x(197)+t*4.1, x(197)+t*4.75)), -2.4, 0, Z(y)-2.4, Z(y)+2.4, 'solder') for t in (-1, 1)]
            k.box(x(158.5)-2.5, x(158.5)+2.5, -.9, 0, Z(y)-2.6, Z(y)+2.6, 'chip'); leads(k, x(158.5)-2.5, x(158.5)+2.5, Z(y)-2.6, Z(y)+2.6, 0, .8, .45); Q.append((x(158.5)-2.2, x(158.5)+2.2, Z(y)-2.2, Z(y)+2.2, -.93, -1, 1))
            smd(k, x(138), Z(y+17), .5, .95, -.8, 0, 'ceramic'); smd(k, x(151), Z(y+24), 1, .6, -.8, 0, 'ceramic'); smd(k, x(166), Z(y+21), .55, 1.2, -.9, 0, 'ceramic'); [smd(k, x(138.5), Z(y-12+i*4), .42, .22, -.35, 0, 'chip') for i in range(6)]
        for i in range(13):
            for a in (229.5, 244.5): smd(C, x(a), Z(345+i*27.4), 1.2, 2.3, -2.1, 0, 'ceramic')
            smd(k, x(257), Z(367+i*25.2), .5, .9, -.7, 0, 'ceramic')
        for a, y, w_, h_ in ((186, 322, .8, 1.8), (199, 322, .8, 1.8), (230, 290, .7, 1.6), (241, 290, .7, 1.6), (252, 290, .7, 1.6), (152, 325, 1.7, .8), (152, 336, 1.7, .8), (177, 712, 1.7, 1), (238, 694, 1.9, 1.1), (246, 738, 1.9, 1)): smd(k, x(a), Z(y), w_, h_, -1, 0, 'ceramic')
        for a, y, ce in ((211, 301, 0), (207, 731, 2)): k.box(x(a)-2, x(a)+2, -.8, 0, Z(y)-2, Z(y)+2, 'chip'); leads(k, x(a)-2, x(a)+2, Z(y)-2, Z(y)+2, 0, .7, .4); Q.append((x(a)-1.7, x(a)+1.7, Z(y)-1.7, Z(y)+1.7, -.83, -1, ce))
        for i in range(4):
            for j in range(3): smd(k, x(202+i*5), Z(285+j*4-6), .42, .22, -.35, 0, 'chip'); smd(k, x(213+i*5), Z(321+j*4), .42, .22, -.35, 0, 'chip'); smd(k, x(195+i*7), Z(707+j*5), .5, .3, -.4, 0, 'ceramic')
        for i in range(2):
            for y in (494, 502, 516, 524): smd(k, x(267+i*5), Z(y), .4, .6, -.5, 0, 'ceramic')
    c.part(G, 'Power inductors', L, .32, 'Sixteen coils in moulded blocks. They turn chopped power into the smooth low voltage the silicon needs.'); c.part(G, 'Large ceramic capacitors', C, 0, 'Four columns of capacitors hold a reserve of charge next to the package.'); c.part(G, 'Power stages and small parts', k, 0, 'Fast electronic switches, their controllers and hundreds of tiny support parts.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    # ---- rear of the board
    b, Q2 = B(), []
    for i in range(13):
        for j in range(12): smd(b, X(441+i*11.8), Z(449+j*11.4), 1., .62, 2.2, 3., 'ceramic')
    for j in range(14): [smd(b, X(a), Z(443+j*10.6), .9, .55, 2.2, 2.9, 'ceramic') for a in (411, 427, 597, 613)]
    for i in range(10): [smd(b, X(445+i*15), Z(y), .9, .55, 2.2, 2.9, 'ceramic') for y in (437, 588)]
    for sx, x0, y0, s_, ce in ((1, 826, 353, 3.4, 2), (1, 805, 695, 3.2, 0), (1, 878, 677, 2.6, 5), (1, 732, 479, 2.2, 4), (1, 732, 554, 2.2, 4), (1, 215, 715, 2.6, 6), (1, 222, 318, 2.8, 14), (1, 243, 677, 2, 15)):
        x, z = -X(x0), Z(y0); b.box(x-s_, x+s_, 2.2, 3.2, z-s_, z+s_, 'chip'); [b.box(x+t*s_*1.05-.3, x+t*s_*1.05+.3, 2.2, 2.45, z-s_+.5+i*.9-.2, z-s_+.5+i*.9+.2, 'solder') for t in (-1, 1) for i in range(int(s_*2/.9))]; Q2.append((x-s_*.85, x+s_*.85, z-s_*.85, z+s_*.85, 3.23, 1, ce))
    r = random.Random(4); keep = unary_union([R(290, 300, 735, 395), R(290, 629, 735, 724), R(391, 423, 634, 602)]+[Polygon([(q[0]-1, q[2]-1), (q[1]+1, q[2]-1), (q[1]+1, q[3]+1), (q[0]-1, q[3]+1)]) for q in Q2]+[circ(X(x), Z(y), 5) for x, y in HOLES+RS]); n = 0
    while n < 210:
        x, z = r.uniform(-76, 76), r.uniform(-46, 46)
        if keep.contains(Point(x, z)): continue
        w_, h_ = r.choice([(.8, .45), (.45, .8), (.5, .3), (1.2, .8)]); smd(b, x, z, w_, h_, 2.2, 2.75, r.choice(['ceramic', 'ceramic', 'chip'])); n += 1
    c.part(G, 'Rear capacitors and controllers', b, 0, 'The dense block sits directly behind the processor and answers its sudden demands for current.'); marks(c, G, 'Rear chip markings', Q2, 'Example markings.')
    # ---- rear frame
    o1 = T([(126, 326), (134, 315), (156, 309), (166, 292), (170, 273), (243, 273), (247, 288), (257, 302), (257, 412), (268, 424), (352, 424), (360, 432), (360, 498), (146, 498), (138, 492), (126, 488)]); wins = unary_union([round_in(mirror4(o1), .7), R(283, 297, 742, 395, 8), R(283, 629, 742, 727, 8), R(391, 423, 634, 602, 9)])
    wins = wins.difference(unary_union([circ(X(x), Z(y), 3.3, 32) for x, y in RS])); g = OUT.difference(wins).difference(unary_union([circ(X(x), Z(y), 2.6, 32) for x, y in HOLES]))
    b = B(); b.prism(g, 4.2, 5.9, 'alu'); c.part(K, 'Rear frame', b, .3, 'A stiffening skeleton. Without it the clamping force would bend the board and crack solder joints.')
    b = B(); [ringlathe(b, [(2.7, 2.2), (4.2, 2.2), (4.2, 4.2), (2.7, 4.2), (2.7, 2.2)], 'steel', (X(x), 0, Z(y)), 1, 32) for x, y in HOLES]; [ringlathe(b, [(1.9, 5.9), (3.6, 5.9), (3.6, 6.3), (3.2, 6.5), (2.4, 6.5), (2.2, 6.1), (1.9, 6.1), (1.9, 5.9)], 'nickel', (X(x), 0, Z(y)), 1, 40) for x, y in HOLES]
    c.part(K, 'Spacers and bushes', b, 0, 'Hold the rear frame clear of the parts on the board.', recalc=True); b = B(); [screw(b, X(x), 5.9, Z(y), 2.2, 'steel', 'y', 1) for x, y in RS]; [b.cyl((X(x), 2.2, Z(y)), 2, 2, 'steel', n=20) for x, y in RS]; c.part(K, 'Frame screws', b, 0, 'Six screws pull the sandwich together.')
    # ---- mezzanine connectors
    J = 'Board connectors'; b, m, p = B(), B(), B()
    for y in (344, 680):
        b.prism(R(327, y-35, 697, y+35, 3).difference(R(339, y-28, 685, y+28, 2)), 2.2, 8.4, 'black'); b.prism(R(338, y-29, 686, y+29), 2.2, 5.4, 'black')
        for j in range(5): z = Z(y-22+j*11); b.box(X(341), X(683), 5.4, 8, z-.38, z+.38, 'black'); [b.box(X(343+i*338/64), X(343+(i+.55)*338/64), 5.6, 8.06, z+t*.38, z+t*.62, 'gold') if t > 0 else b.box(X(343+i*338/64), X(343+(i+.55)*338/64), 5.6, 8.06, z-.62, z-.38, 'gold') for i in range(64) for t in (-1, 1)]
        for x0, x1 in ((295, 327), (697, 729)): x = (x0+x1)/2; m.prism(R(x0, y-35, x1, y+35, 3).difference(unary_union([circ(X(x+4*(1 if x < 512 else -1)*-1), Z(y+t), 1.1, 20) for t in (-24, 24)])), 2.2, 4.4, 'steel'); ringlathe(p, [(.01, 4.4), (2, 4.4), (2, 5.6), (1.2, 6), (1.2, 8.6), (.8, 9.2), (.01, 9.2)], 'nickel', (X(x), 0, Z(y)), 1, 24)
    c.part(J, 'High-speed connectors', b, 0, 'Two connectors with hundreds of gold contacts join the module to the drawer\'s main board.'); c.part(J, 'Connector brackets', m, .2, 'Steel ends that keep the connector flat.'); c.part(J, 'Guide pins', p, 0, 'Line the module up before the contacts touch.', recalc=True)
    # ---- cold plate, from the exploded photo
    F = 'Cold plate'; Y0 = TOP-1.25; pl = round_in(cham(-60, -43, 60, 43, 5), 1.5); hs = [(a*54, b_*37.5) for a in (-1, 1) for b_ in (-1, 1)]; b = B(); b.prism(pl.difference(unary_union([circ(x, z, 2.3, 28) for x, z in hs])), Y0, Y0-4.5, 'nickel'); up = rrect(-60, -43, 60, 43, 2).difference(unary_union([rrect(x-9, z-9, x+9, z+9, 2.5) for x, z in hs])).intersection(rrect(-58.5, -41.5, 58.5, 41.5, 2)); b.prism(up, Y0-4.5, Y0-9, 'nickel')
    c.part(F, 'Cold plate body', b, .5, 'Nickel-plated metal pressed on to the silicon. Coolant flows through channels inside.')
    b = B(); [b.box(-34+i*1.7, -33.2+i*1.7, Y0-9.35, Y0-9, -26, 26, 'nickel') for i in range(41)]; c.part(F, 'Machined top pattern', b, 0, 'Fine grooves above the internal channels.')
    b = B(); [ringlathe(b, [(1.6, 0), (4.4, 0), (4.4, .8), (3.8, 1.2), (1.6, 1.2), (1.6, 0)], 'steel', (x, Y0-4.5, z), -1, 32) for x, z in hs]
    for sx in (-1, 1):
        x, z = sx*44, sx*20; y = Y0-9; ringlathe(b, [(.01, 0), (8.4, 0), (8.4, 2), (7, 2.6), (6.4, 5), (6.4, 6), (.01, 6)], 'nickel', (x, y, z), -1, 40); b.prism(rrect(x-6.4, z-6.4, x+6.4, z+6.4, 1.6), y-6, y-18, 'nickel')
        ringlathe(b, [(2.6, 0), (5, 0), (5, 3), (4, 3.5), (4, 6), (5.2, 6.6), (4.2, 10), (4.2, 10.6), (5.2, 11.2), (4.2, 14.6), (4.2, 15.2), (5.2, 15.8), (4, 20), (3.4, 20.6), (2.6, 20.6), (2.6, 0)], 'nickel', (x+sx*6.4, y-12, z), sx, 40, 'x')
    c.part(F, 'Hose fittings', b, .15, 'Barbed elbows for the coolant hoses, one in and one out.', recalc=True)
    return c
