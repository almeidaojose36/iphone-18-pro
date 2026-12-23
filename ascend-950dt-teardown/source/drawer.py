"""Atlas 950 compute drawer, traced from the photos. Origin at the middle of the body, front face at y = -324."""
from common import *
import chip as chipmod
S = 540/922                                                # front and rear photos: 922 px across the rack ears = 540 mm
X, Z = (lambda p: (p-512)*S), (lambda p: (512-p)*S)
K = 478/592; LX, LZ = (lambda p: (p-512)*K), (lambda p: (511-p)*K)   # top photo: the 592 px wide body is the same 478 mm
YF, YR, W, H = -324, 324, 239, 58.5
ROWS, COLX = [-208, -99, 10, 119], 103.5                   # accelerator positions
BRD = 42                                                   # the main board's top face sits 42 mm below the middle
MODY = 33.6                                                # module depth inside the flat groups (local y = -height)
def R(x0, y0, x1, y1, r=0, f=X): a = sorted((f(x0), f(x1))); return rrect(a[0], Z(y1), a[1], Z(y0), r*S) if r else rect(a[0], Z(y1), a[1], Z(y0))
def L(x0, y0, x1, y1, r=0): return rrect(LX(x0), LZ(y1), LX(x1), LZ(y0), r*K) if r else rect(LX(x0), LZ(y1), LX(x1), LZ(y0))
OUTER = ('Lid panels', 'Lid ribs and latches', 'Lid screws', 'Chassis tray', 'Side rails', 'Rail studs and side screws', 'Front plates', 'Front ventilation mesh', 'Optical port cages', 'Port labels and latches', 'Rack ears', 'Blue handles', 'Front coolant couplings', 'Status lights', 'Port lights', 'Front screws', 'Rear plates', 'Rear ventilation mesh', 'Rear coolant couplings', 'Power connector', 'Guide pins', 'Rear screws')

def drawer(CH):
    c = Comp('DRAWER', 'Atlas 950 compute drawer')
    c.group('Lid', (0, 0, 740), 0, .75, rot=FLAT); c.groups['Lid']['shell'] = 1; c.group('Cooling loop', (0, 0, 520), .08, .82, rot=FLAT); c.group('Accelerator modules', (0, 0, 345), .16, .9, rot=FLAT); G = 'Main board'; c.group(G, (0, 0, 180), .25, .95, rot=FLAT); T = 'Chassis'; c.group(T); F = 'Front panel'; c.group(F, (0, -90, 0), .3, 1); V = 'Rear panel'; c.group(V, (0, 110, 0), .3, 1)
    # ================= lid (flat group: local z runs to the rear)
    N = 'Lid'; b = B(); y0, y1 = -H, -H+1.4
    b.prism(rect(-W+.4, YF+1, W-.4, YR-.4), y1, y1+.8, 'gund')
    pan = [L(216, 110, 808, 342).difference(L(459, 112, 659, 325, 8).buffer(.35)), L(459, 112, 659, 325, 8).buffer(-.35), L(216, 344, 808, 701), L(216, 703, 808, 886), L(216, 888, 808, 912)]
    lat = [L(234, 366, 334, 412, 8), L(690, 366, 790, 412, 8)]; pan[2] = pan[2].difference(unary_union(lat)); [b.prism(g.buffer(-.25, join_style=2), y0, y1, 'gun') for g in pan]; b.box(-W, -W+1.2, y1, y1+9, YF+2, YR-2, 'gun'); b.box(W-1.2, W, y1, y1+9, YF+2, YR-2, 'gun')
    c.part(N, 'Lid panels', b, .25, 'Brushed metal covers. The middle one slides off for access to the electronics.')
    b = B()
    for x0, x1, a, e in ((312, 327, 423, 676), (440, 455, 373, 676), (568, 583, 373, 676), (697, 712, 423, 676)): b.prism(L(x0, a, x1, e, 7), y0-1.1, y0+.2, 'gun')
    for i, g in enumerate(lat):
        x0, z0, x1, z1 = g.bounds; b.prism(g.buffer(-.3), y0+1.2, y0+1.6, 'black_metal'); b.prism(outline(g, 1.6), y0-.8, y0+1.3, 'gund'); s_ = L(274, 376, 318, 402, 4) if i == 0 else L(706, 376, 750, 402, 4); b.prism(L(256, 374, 320, 404, 4) if i == 0 else L(704, 374, 768, 404, 4), y0+.7, y0+1.2, 'dark'); b.prism(s_, y0-.6, y0+.7, 'grey'); a0, c0, a1, c1 = s_.bounds; [b.box(a0+4+j*2.6, a0+5.2+j*2.6, y0-1.3, y0-.6, c0+2, c1-2, 'steel') for j in range(int((a1-a0-7)/2.6))]
    c.part(N, 'Lid ribs and latches', b, .35, 'Pressed ribs stiffen the sheet. The two sliding latches lock it.')
    b = B(); sc = [(x, y) for x in (227, 797) for y in (177, 245, 297, 331, 435, 545, 670, 721, 797, 873)]+[(x, y) for x in (447, 671) for y in (141, 177, 245, 297, 331)]+[(x, y) for x in (322, 447, 561, 678) for y in (721, 797, 873)]+[(x, y) for x, y in ((323, 121), (407, 121), (470, 121), (648, 121), (784, 121), (247, 355), (319, 355), (448, 355), (577, 355), (705, 355), (778, 355), (247, 691), (334, 691), (447, 691), (577, 691), (678, 691), (778, 691), (337, 898), (561, 898))]
    [flatscrew(b, LX(x), y0, LZ(y), 2.3, 'steel') for x, y in sc]; c.part(N, 'Lid screws', b, 0, 'Close spacing keeps the thin lid sealed and rigid.', recalc=True)
    # ================= chassis
    b = B(); b.box(-W, W, YF+2, YR-2, -H, -H+1.6, 'gun')
    for sx in (-1, 1): b.box(*sorted((sx*W, sx*(W-1.6))), YF+2, YR-2, -H+1.6, H-10.6, 'gun'); b.box(*sorted((sx*(W-1.6), sx*(W-9))), YF+2, YR-2, H-12.2, H-10.8, 'gun')
    [b.box(x-6, x+6, YF+30, YR-30, -H+1.6, -H+3, 'gund') for x in (-140, 0, 140)]; [b.cyl((x, y, -H+1.6), 3.4, 13.6, 'brass', 'z', 6) for x in (-222, -12, 222) for y in (-255, -150, -45, 60, 180, 300)]; c.part(T, 'Chassis tray', b, .3, 'A folded steel tray with threaded posts for the main board.')
    b, k = B(), B()
    for sx in (-1, 1):
        P = lambda a, e: sorted((sx*(W+a), sx*(W+e))); b.box(*P(0, 5), YF+34, YR-30, -10, 10, 'gund'); b.box(*P(5, 6.4), YF+34, YR-30, 6, 10, 'grey'); b.box(*P(5, 6.4), YF+34, YR-30, -10, -6, 'grey')
        for y in (-262, -90, 215): ringlathe(k, [(.01, 5), (4, 5), (4, 8), (6.4, 8.6), (6.4, 10.6), (5.6, 11.4), (.01, 11.4)], 'steel', (sx*W, y, 0), sx, 18, 'x')
        [k.cyl((sx*(W+5), y, 0), 2.4, sx*.4, 'dark', 'x', 20) for y in (-280, -235, -200, -110, -70, 195, 240, 275)]; [flatscrew_x(k, sx*W, y, z, sx) for y in (-290, -130, 0, 130, 300) for z in (32, -34)]
    c.part(T, 'Side rails', b, .2, 'Sliding rails and mushroom studs let the drawer glide out of the cabinet.'); c.part(T, 'Rail studs and side screws', k, 0, 'The studs hook into the slides.', recalc=True)
    # ================= front panel
    b = B(); yb = YF+2.2; pl = [R(109, 416, 243, 608), R(247, 416, 917, 511.4), R(247, 513.6, 917, 608)]
    BL = [(270, 419), (427, 574), (588, 737), (743, 892)]; RW = [(437, 494), (531, 588)]; HS = [(269, 569, 418.5, 430), (592, 890, 418.5, 430), (269, 569, 503.5, 510.3), (592, 890, 503.5, 510.3), (269, 569, 514.6, 521), (592, 890, 514.6, 521), (269, 569, 595, 605.5), (592, 890, 595, 605.5)]
    cut = unary_union([R(x0, y0_, x1, y1_) for x0, x1 in BL for y0_, y1_ in RW]+[R(x0, a, x1, e) for x0, x1, a, e in HS]); [b.prism(g.difference(cut), YF, yb, 'gun') for g in pl]; b.box(-W, W, YF+2.2, YF+3, -H, -H+2, 'gund'); b.box(-W, W, YF+2.2, YF+3, H-3, H-1, 'gund'); b.box(X(243), X(247), YF+1, YF+3, -H+1, H-2, 'black_metal'); b.box(X(247), X(917), YF+1.2, YF+3, Z(513.6), Z(511.4), 'black_metal'); c.part(F, 'Front plates', b, .2, 'Brushed panels. The left one holds the coolant couplings, the right ones hold the optical ports.')
    b = B(); [honey(b, X(x0)-1, X(x1)+1, Z(e)-1, Z(a)+1, 3.5, YF+.7, YF+1.4, 'gund') for x0, x1, a, e in HS]; c.part(F, 'Front ventilation mesh', b, 0, 'Air for the parts the liquid does not reach.')
    b, q = B(), B()
    for x0, x1 in BL:
        for a, e in RW:
            m = (a+e)/2; w = (x1-x0)/4; op = [R(x0+i*w+.8, *t, x0+(i+1)*w-.8, u) for i in range(4) for t, u in (((a+.9,), m-6.6), ((m+6.6,), e-.9))]; b.prism(R(x0, a, x1, e).difference(unary_union(op)), YF-.9, YF+1, 'steel'); b.prism(R(x0+.2, a+.2, x1-.2, e-.2).difference(unary_union(op)), YF+1, YF+52, 'cage'); b.prism(R(x0+.5, a+.5, x1-.5, e-.5), YF+50, YF+51, 'black')
            for i in range(4):
                xa, xb = X(x0+i*w+.8), X(x0+(i+1)*w-.8); xm = (xa+xb)/2
                for up in (1, -1):
                    zc = Z(m-up*(6.6+(e-a)/2-.9)/2); q.box(xm-7.6, xm+7.6, YF+14, YF+50, zc-.8, zc+.8, 'black'); [q.box(xm-7+j*1.6, xm-6.2+j*1.6, YF+13.9, YF+30, zc+.8, zc+.95, 'gold') for j in range(9)]
                    q.box(xm-4.5, xm+4.5, YF-1.8, YF-.9, *sorted((Z(m-up*5), Z(m-up*8))), 'steel')
                [q.box(xm-6+j*3, xm-4.6+j*3, YF-1.0, YF-.9, Z(m)+o-.6, Z(m)+o+.6, 'dark') for j in range(5) for o in (-1.2, 1.2)]; [q.box(xm+t*8.6-.8, xm+t*8.6+.8, YF-1.0, YF-.9, Z(m)-1.6, Z(m)+1.6, 'dark') for t in (-1, 1)]
    c.part(F, 'Optical port cages', b, 0, 'Sixty-four sockets for optical transceivers, the light-based links to the rest of the system.'); c.part(F, 'Port labels and latches', q, 0, 'Contacts, spring latches and port markings.')
    b = B(); k = B(); m = B()
    for sx in (-1, 1):
        x = (lambda p: p) if sx < 0 else (lambda p: 1024-p); g = R(52, 413, 105, 611, 9).difference(unary_union([affinity.scale(circ(X(67), Z(y), 3.7), 1.35, 1) for y in (424, 600)])); g = g if sx < 0 else affinity.scale(g, -1, 1, origin=(0, 0)); b.prism(g, YF, YF+3, 'gun'); b.box(*sorted((sx*(W-2), sx*(W+1.5))), YF+1, YF+34, -H, H, 'gund')
        xc = X(x(83)); pf = rrect(-36, -48, 0, 48, 13); pf = pf.difference(rrect(-28, -36, 9, 36, 8)); e_ = B(); e_.prism(affinity.translate(pf, YF, 0), xc-8.4, xc+8.4, 'blue', 'x'); [e_.box(xc-8.4+(15 if sx < 0 else -7), xc+8.4-(-7 if sx < 0 else 15), YF-5, YF, *sorted((s_*36.5, s_*20)), 'blue') for s_ in (-1, 1)]; k.join(e_); [flatscrew(m, X(x(90)), YF-5, s_*28, 2., 'steel') for s_ in (-1, 1)]
        ringlathe(m, [(.01, 0), (6.4, 0), (6.4, 2), (5.2, 2.4), (5.2, 4), (6.6, 4.4), (6.6, 9), (6, 9.8), (.01, 9.8)], 'nickel', (X(x(58)), YF, 0), -1, 36); screw(m, X(x(58)), YF-9.8, 0, 3, 'steel')
    c.part(F, 'Rack ears', b, .3, 'Bolt the drawer to the cabinet rails.'); c.part(F, 'Blue handles', k, .9, 'Anodised aluminium pulls. The whole drawer slides out on these.')
    b = B(); coupling(b, (X(165), YF, Z(470)), 'blue', -1); coupling(b, (X(165), YF, Z(556)), 'red', -1); c.part(F, 'Front coolant couplings', b, 0, 'Blue lets cool liquid in, red lets warm liquid out. They seal themselves when unplugged.', recalc=True)
    b = B(); [b.cyl((X(229), YF, Z(y)), 1.7, -.5, 'sled', n=20) for y in (482, 497, 512, 528, 543)]; c.part(F, 'Status lights', b, 0, 'Power, health, storage, network and cluster status.')
    b = B()
    for j, y in enumerate((482, 497, 512, 528, 543)):       # simple icons beside the lights
        ax, az = X(216), Z(y); r0 = circ(ax, az, 2.3, 24); g = [r0.difference(circ(ax, az, 1.8, 24)).difference(rect(ax-.7, az, ax+.7, az+4)).union(rect(ax-.25, az-.2, ax+.25, az+2.7)), r0.difference(circ(ax, az, 1.8, 24)).union(rect(ax-.3, az-1.1, ax+.3, az+1.1)), unary_union([outline(rect(ax-1.6, az+o, ax+1.6, az+o+1.3), .3) for o in (-2.2, -.65, .9)]), unary_union([rect(ax-2.3, az+.6, ax+1.4, az+1.1), rect(ax-1.4, az-1.1, ax+2.3, az-.6), Polygon([(ax+1.2, az+1.8), (ax+2.4, az+.85), (ax+1.2, az)]), Polygon([(ax-1.2, az-1.8), (ax-2.4, az-.85), (ax-1.2, az)])]), unary_union([outline(rect(ax+o-.8, az+q_-.8, ax+o+.8, az+q_+.8), .3) for o, q_ in ((0, 1.4), (-1.6, -1.4), (1.6, -1.4))]+[rect(ax-.15, az-.6, ax+.15, az+.6)])][j]; b.prism(g, YF-.06, YF, 'silk')
    c.part(F, 'Panel icons', b, 0)
    b = B()
    for x0, x1 in BL:
        w = (x1-x0)/4; [b.cyl((X(x0+(i+t)*w), YF, Z(y)), .75, -.25, 'pled', n=10) for i in range(4) for t in (.3, .7) for y in (433, 499.5, 526, 592)]
    c.part(F, 'Port lights', b, 0, 'One light per port shows that its link is up.')
    b = B(); [flatscrew(b, X(x), YF, Z(y), 2.4) for x, y in [(120, 433), (231, 433), (120, 591), (231, 591)]+[(x, y) for x in (257, 905) for y in (434, 494, 530, 590)]+[(x, y) for x in (580.5,) for y in (427, 503, 521, 597)]]; c.part(F, 'Front screws', b, 0, recalc=True)
    # ================= rear panel. Rear photo pixels run the other way in X
    Q = lambda p: (512-p)*S; b = B(); wn = [(236, 363), (374, 500), (523, 650), (661, 786)]; wy = [(424, 504), (520, 599)]; ct = unary_union([R(a, y0_, e, y1_, 0, Q) for a, e in wn for y0_, y1_ in wy]); pc = R(847, 452, 893, 575, 3, Q)
    [b.prism(g, YR-2.2, YR, 'gun') for g in (R(108, 416, 213, 608, 0, Q), R(217, 416, 809, 511.4, 0, Q).difference(ct), R(217, 513.6, 809, 608, 0, Q).difference(ct), R(813, 416, 917, 608, 0, Q).difference(pc))]; c.part(V, 'Rear plates', b, .2, 'Rear cover plates.')
    b = B(); [honey(b, *sorted((Q(e)-1, Q(a)+1)), Z(y1_)-1, Z(y0_)+1, 5.2, YR-1.6, YR-.7, 'gund', .44) for a, e in wn for y0_, y1_ in wy]; c.part(V, 'Rear ventilation mesh', b, 0, 'Warm air leaves here.')
    b = B(); coupling(b, (Q(165), YR, Z(470)), 'blue', 1); coupling(b, (Q(165), YR, Z(556)), 'red', 1); c.part(V, 'Rear coolant couplings', b, 0, 'Connect to the cabinet\'s coolant pipes.', recalc=True)
    b = B(); g = round_in(unary_union([R(836, 450, 905, 577, 4, Q), R(846, 424, 890, 602, 9, Q)]), 1.5); ins = R(849, 456, 891, 570, 3, Q); b.prism(g.difference(ins), YR, YR+9, 'black'); b.prism(ins, YR-14, YR-12, 'black'); b.prism(ins.buffer(1).difference(ins.buffer(-.4)), YR-14, YR+.5, 'dark')
    for x in (859, 878):
        for a, e in ((467, 505), (520, 558)): [b.box(*sorted((Q(x+o-3.4), Q(x+o+3.4))), YR-13, YR+6, Z(e), Z(a), 'cu') for o in (-4.4, 4.4)]
    [ringlathe(b, [(.01, 9), (5, 9), (5, 10), (3.6, 10.4), (3.6, 13), (.01, 13)], 'steel', (Q(867), YR, Z(y)), 1, 28) for y in (436, 589)]; c.part(V, 'Power connector', b, .15, 'Thick copper blades plug on to the cabinet\'s power bar.', recalc=True)
    b = B(); [ringlathe(b, [(.01, 0), (7, 0), (7, 4), (5, 5), (5, 26), (3.6, 32), (1.2, 39), (.01, 40)], 'nickel', (x, YR, 0), 1, 32) for x in (LX(437), LX(670))]; c.part(V, 'Guide pins', b, 0, 'Line the drawer up before the power and coolant connect.', recalc=True)
    b = B(); [flatscrew(b, Q(x), YR, Z(y), 2.4, d=1) for x, y in [(120, 433), (200, 433), (120, 591), (200, 591)]+[(x, y) for x in (225, 799) for y in (434, 494, 530, 590)]+[(512, y) for y in (427, 501, 523, 597)]+[(823, 428), (905, 428), (823, 596), (905, 596)]]; c.part(V, 'Rear screws', b, 0, recalc=True)
    # ================= main board (flat group)
    Y = BRD; bx = (-233, -262, 233, 319); MH = [(x, z) for x in (-222, -12, 222) for z in (-255, -150, -45, 60, 180, 300)]
    bus = [([(sx*COLX, r+30), (sx*COLX, r+78)], 40, 1.3) for sx in (-1, 1) for r in ROWS]+[([(sx*(COLX-84), r-20), (sx*8, r-20), (sx*8, r+40)], 9, 1.2) for sx in (-1, 1) for r in ROWS]+[([(sx*75, 190), (sx*75, 150)], 34, 1.5) for sx in (-1, 1)]+[([(sx*100, 235), (sx*160, 235)], 40, 1.4) for sx in (-1, 1)]
    por = [[(sx*188, -250), (sx*230, -250), (sx*230, 165), (sx*188, 165)] for sx in (-1, 1)]+[[(-232, 200), (-172, 200), (-172, 316), (-232, 316)]]
    th = dict(GREEN, via=(120, 116, 76)); im = art(*bx, th, 31, 4, bus, por, [(-60, 312, 4, 'ATLAS 950 COMPUTE DRAWER')], 260, 170); mat('mbt', 'Main board', GREEN['base'], .05, .36, coat=.3, tex=img('mainboard_art', im), uv=lambda p, n: ((p[0]-bx[0])/(bx[2]-bx[0]), (p[2]-bx[1])/(bx[3]-bx[1])))
    b = B(); pg = rrect(*bx, 3).difference(unary_union([circ(x, z, 2, 20) for x, z in MH])); b.prism(pg, Y, Y+.4, 'mbt'); b.prism(pg.buffer(-.03), Y+.4, Y+2.4, 'fr4g'); c.part(G, 'Main board', b, 0, 'Links eight accelerators, two processors, memory, power and the optical ports.')
    b = B(); [screw(b, x, Y, z, 3, 'steel') for x, z in MH]; c.part(G, 'Board screws', b, 0)
    b, k = B(), B()
    for sx in (-1, 1):
        for r in ROWS:
            for dz in (33.8, -33.8):
                x = sx*COLX; z = r+dz; b.prism(rrect(x-37.4, z-7.2, x+37.4, z+7.2, 1).difference(rect(x-34.6, z-5, x+34.6, z+5)), Y-6, Y, 'black'); b.box(x-34.6, x+34.6, Y-2, Y, z-5, z+5, 'black'); [k.box(x-33.6+i*2.1, x-32.4+i*2.1, Y-5, Y-2, z+o-.5, z+o+.5, 'gold') for i in range(32) for o in (-3, 0, 3)]
    c.part(G, 'Module sockets', b, .15, 'Two sockets under each accelerator.', seg=1); c.part(G, 'Socket contacts', k, 0)
    L_, k, Q_ = B(), B(), []
    for sx in (-1, 1):
        for i in range(22): z = -240+i*18.; chokes(L_, Q_, sx*199, z, 6, Y, 9); can(k, sx*214, z-3, Y, 4, 9, 'can', 'chip'); can(k, sx*224.5, z+4, Y, 4, 9, 'can', 'chip'); k.box(sx*199-3, sx*199+3, Y-1, Y, z+7.6, z+10.4, 'chip')
    c.part(G, 'Power inductors', L_, .3, 'Convert the cabinet supply down for each module.'); c.part(G, 'Capacitors', k, 0, 'Smooth the supply to the modules.')
    b = B()
    for sx in (-1, 1): x, z = sx*76, 236; b.prism(rrect(x-41, z-39, x+41, z+39, 2), Y-4, Y, 'black'); b.prism(outline(rrect(x-41, z-39, x+41, z+39, 2), 5), Y-5.4, Y-4, 'steel'); b.prism(rrect(x-34, z-32, x+34, z+32, 1), Y-6, Y-4, 'subst'); b.prism(rrect(x-30, z-28, x+30, z+28, 3), Y-9, Y-6, 'nickel')
    c.part(G, 'Host processors', b, .3, 'Two CPUs run the operating system and feed work to the accelerators. Package shape is illustrative.')
    b, k = B(), B()
    for sx in (-1, 1):
        for i in range(5):
            x = sx*(124+i*9.6); k.box(x-3.2, x+3.2, Y-8, Y, 165, 309, 'black'); [k.box(x-3, x+3, Y-19, Y-8, z, z+5, 'grey') for z in (165, 304)]; b.box(x-.65, x+.65, Y-33, Y-3, 170.6, 303.4, 'fr4'); b.box(x-.7, x+.7, Y-32.9, Y-7, 170.7, 303.3, 'pcbk')
            for j in range(10): b.box(x-2, x+2, Y-28, Y-12, 175+j*12.8+(6 if j > 4 else 0)-1, 175+j*12.8+(6 if j > 4 else 0)+7.5, 'chip')
            [b.box(x-.75, x+.75, Y-6.9, Y-4, 172+j*1.7, 173+j*1.7, 'gold') for j in range(77)]
    c.part(G, 'Memory sticks', b, 0, 'Working memory for the two CPUs. Count is illustrative.'); c.part(G, 'Memory sockets', k, .1)
    b, k = B(), B()
    for x0, x1, z0, z1, ce in ((-14, 14, 252, 280, 12), (-9, 9, -30, -14, 7), (-9, 9, -138, -122, 7), (-9, 9, 78, 94, 7), (-13, 13, -252, -226, 12), (178, 194, 200, 216, 3), (178, 190, 230, 242, 5), (204, 214, 232, 242, 4), (180, 192, 258, 270, 2), (-226, -212, 180, 194, 0)): k.box(x0, x1, Y-2.2, Y, z0, z1, 'chip'); leads(k, x0, x1, z0, z1, Y, 1.4, 1.2); Q_.append((x0+1, x1-1, z0+1, z1-1, Y-2.23, -1, ce))
    r = random.Random(9); bz = unary_union([rect(sx*COLX-84, z-55, sx*COLX+84, z+55) for sx in (-1, 1) for z in ()]+[rect(sx*COLX-38, z+d-8.5, sx*COLX+38, z+d+8.5) for sx in (-1, 1) for z in ROWS for d in (33.8, -33.8)]+[rect(q[0]-3, q[2]-3, q[1]+3, q[3]+3) for q in Q_]+[rect(30, 160, 172, 314), rect(-172, 160, -30, 314)]+[rect(188, -255, 232, 165), rect(-232, -255, -188, 165)]+[circ(x, z, 5) for x, z in MH]+[rect(-226, 205, -176, 318), rect(176, 280, 232, 318)]); n = 0
    while n < 620:
        x, z = r.uniform(-228, 228), r.uniform(-257, 314)
        if bz.contains(Point(x, z)): continue
        w_, h_ = r.choice([(1.6, .9), (.9, 1.6), (1.1, .6), (2.2, 1.4)]); smd(k, x, z, w_, h_, Y-1.1, Y, r.choice(['ceramic', 'ceramic', 'chip'])); n += 1
    c.part(G, 'Controllers and small parts', k, 0, 'Management chip, clock, link chips and small support parts.')
    b.prism(rrect(-224, 262, -178, 318, 2), Y-34, Y, 'black'); [b.box(-220+i*6, -217+i*6, Y-34.4, Y-6, 266, 314, 'cu') for i in range(7)]; [can(b, -218+i*11.5, 212+j*13, Y, 5.4, 22, 'can', 'chip') for i in range(4) for j in range(4)]; c.part(G, 'Power entry', b, .2, 'Heavy copper blades and storage capacitors where power enters the drawer.')
    b = B(); [b.prism(rrect(182+i*17, 284, 197+i*17, 318, .6), Y-14, Y, 'steel') for i in range(3)]; [b.box(184+i*17, 195+i*17, Y-12, Y-2, 317.9, 318.2, 'dark') for i in range(3)]; c.part(G, 'Service ports', b, .2, 'Ports for managing the machine.'); marks(c, G, 'Chip markings', Q_, 'Example markings.')
    # ================= accelerator modules: linked copies of the chip
    for i, (sx, z) in enumerate([(sx, z) for z in ROWS for sx in (-1, 1)]): embed(c, 'Accelerator modules', CH, chipmod.SHOW, (sx*COLX, MODY, z), f'Accelerator {i+1}')
    # ================= cooling loop
    N = 'Cooling loop'; TOPY = MODY-6.95; b, k, m = B(), B(), B()
    def plate(x, z, w, h, y):
        b.prism(rrect(x-w, z-h, x+w, z+h, 3), y, y-6, 'cumill2'); b.prism(cham(x-w+7, z-h+5, x+w-7, z+h-5, 6), y-6, y-15, 'cumill2'); hs = [(x+a*(w-5), z+e*(h-5)) for a in (-1, 1) for e in (-1, 1)]
        for u, v in hs: ringlathe(k, [(.01, 0), (4.2, 0), (4.2, 1), (3, 1.4), (3, 9), (3.8, 9.4), (3.8, 11.4), (3.2, 12), (.01, 12)], 'steel', (u, y-6, v), -1, 24); screw(k, u, y-18, v, 2.6, 'nickel')
    mat('cumill2', 'Machined copper plate', (230, 146, 112), 1, .2, tex=IMG['copper_machined'], uv=lambda p, n: (p[0]/62, p[2]/62))
    HB, HR = -22, -22; TX = 9.5                            # height of the trunk pipes, half their spacing
    def link(x, z, sx, y, name, h0):
        for col, t, dz in (('blue', -1, 17), ('red', 1, -17)):
            px = t*TX; ex = x-sx*20; far = (px*sx) < 0; yy = HB-7.; top = yy-(16 if far else 6)
            ringlathe(k, [(.01, 0), (7, 0), (7, 2.4), (5.6, 3), (5.6, 8), (.01, 8)], 'nickel', (ex, h0, z+dz), -1, 32)
            pts = bent([(px, yy+3, z+dz), (px, top, z+dz), (ex, top, z+dz), (ex, h0-4, z+dz)], 11)
            c.tube(N, f'{name} {"supply" if t < 0 else "return"} pipe', pts, 3.7, 'steel', 'Cool liquid goes in at the blue band.' if t < 0 else 'Warm liquid leaves at the red band.', res=8); a = (px+sx*(26 if far else 14)+ex-sx*8)/2; m.cyl((a-6, top, z+dz), 4.15, 12, col, 'x', 28)
    for i, (sx, z) in enumerate([(sx, z) for z in ROWS for sx in (-1, 1)]): plate(sx*COLX, z, 62, 48, TOPY); link(sx*COLX, z, sx, TOPY, f'Accelerator {i+1}', TOPY-15)
    for sx in (-1, 1): plate(sx*76, 236, 44, 40, BRD-9.05); link(sx*76, 236, sx, 0, f'Processor {1 if sx < 0 else 2}', BRD-24.05)
    c.part(N, 'Copper cold plates', b, .5, 'Eight large plates sit on the accelerators and two smaller ones on the CPUs. Water carries heat far better than air.'); c.part(N, 'Plate screws and fittings', k, 0, 'Spring screws press each plate down evenly.', recalc=True)
    b = B(); [b.cyl((t*TX, HB, -262), 7, 546, 'steel', 'z', 40) for t in (-1, 1)]
    for z0, z1 in ((-268, -246), (278, 300)): b.prism(rrect(-40, z0, 40, z1, 2), HB-12, HB+12, 'nickel'); [b.cyl((t*28, HB-12, (z0+z1)/2), 3.4, -1.6, 'steel', n=6) for t in (-1, 1)]
    c.part(N, 'Trunk pipes and manifold blocks', b, .4, 'Two main pipes run the length of the drawer, one cool and one warm.'); c.part(N, 'Colour bands', m, 0, 'Blue for cool, red for warm.')
    for fr, x, z in ((1, X(165), -257), (0, -X(165), 289)):
        for col, hy in (('blue', -Z(470)), ('red', -Z(556))):
            end = YF+4 if fr else YR-4; s_ = -1 if fr else 1; sg = x/abs(x); dz = 5 if col == 'blue' else -5
            c.tube(N, f'{"Front" if fr else "Rear"} {"supply" if col == "blue" else "return"} pipe', bent([(sg*38, HB, z+dz), (x-sg*22, HB, z+dz), (x-sg*22, hy, z+dz), (x, hy, z+dz), (x, hy, end)] if abs(hy-HB) > 9 else [(sg*38, HB, z+dz), (x, hy, z+dz), (x, hy, end)], 14), 6, 'steel', 'Joins the couplings to the main pipes.', res=10)
    b = B(); fr = rrect(-186, -264, 186, 178, 3); b.prism(fr.difference(rrect(-182.5, -260.5, 182.5, 174.5, 2)), TOPY-13, TOPY-1, 'grey'); [b.prism(rrect(sx*194-9, z-7, sx*194+9, z+7, 2).difference(circ(sx*198, z, 2.4, 20)), TOPY-3, TOPY-1, 'grey') for sx in (-1, 1) for z in (-240, -40, 150)]; c.part(N, 'Carrier frame', b, .3, 'Lets the whole cooling loop lift out in one piece.')
    return c

def flatscrew_x(b, x, y, z, d): ringlathe(b, [(2.1, 0), (3, 0), (3, .25), (2.1, .25), (2.1, 0)], 'black_metal', (x, y, z), d, 14, 'x'); screw(b, x, y, z, 2.2, 'gunscrew', 'x', d)
