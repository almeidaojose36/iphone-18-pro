"""Vera Rubin compute tray, traced from the photos. Origin at the middle of the body; front face at y = -262.7, rear at +262.7."""
from common import *
import rubin as gpumod
S = 483/921                                                # front and rear photos: 921 px across the rack ears = 483 mm (19 inch)
X, Z = (lambda p: (p-512)*S), (lambda p: (512.5-p)*S)
K = 431/626; LX, LD = (lambda p: (p-513)*K), (lambda p: (513.5-p)*K)   # top photo: the 626 px wide body is the same 431 mm
YF, YR, BW, H = LD(895), LD(132), 215.5, 23.8
F4 = lambda x, y: (X(45+x/4), Z(460+y/4))                  # points read from the 4x enlargement of the front photo's left half
F5 = lambda x, y: (X(512+x/4), Z(460+(y-418)/4))           # and its right half
def R(x0, y0, x1, y1, r=0): return rrect(X(x0), Z(y1), X(x1), Z(y0), r) if r else rect(X(x0), Z(y1), X(x1), Z(y0))
def L(x0, y0, x1, y1, r=0): return rrect(LX(x0), LD(y1), LX(x1), LD(y0), r) if r else rect(LX(x0), LD(y1), LX(x1), LD(y0))
GX, GD = [LX(p) for p in (286, 434, 588, 737)], LD(344.5); CX, CD = [LX(361.5), LX(664.5)], LD(600)
MEM = [(217, 300), (424, 507), (518, 601), (724, 807)]
HG, HC, HM = -9, -9, -18                                    # height of the GPU modules, processor boards and main board
FRONT = ('Front plate', 'Gold end caps', 'Rack ears', 'Handles', 'Thumbscrews', 'Drive carriers', 'Network cages', 'Cage labels', 'Management port', 'Port lights', 'Front screws')
SHELL = ('Chassis walls', 'Side slides', 'Slide details')
UNDER = ('Controllers and small parts', 'Module sockets', 'Socket contacts', 'Copper cold plate pedestals')

def cage(b, q, x0, x1, z0, z1, y, n, lab):
    """stacked pluggable-optics cage, n wide and 2 high, seen from the front at y"""
    w = (x1-x0)/n; zm = (z0+z1)/2; hb = (z1-z0)*.115; op = [rect(x0+i*w+.7, *a, x0+(i+1)*w-.7, e) for i in range(n) for a, e in (((z0+.8,), zm-hb), ((zm+hb,), z1-.8))]; u = unary_union(op)
    b.prism(rect(x0, z0, x1, z1).difference(u), y-1.2, y+1, 'cagef'); b.prism(rect(x0+.2, z0+.2, x1-.2, z1-.2).difference(u), y+1, y+34, 'cage'); b.box(x0+.4, x1-.4, y+33, y+34, z0+.4, z1-.4, 'black')
    for i in range(n):
        xa, xb = x0+i*w+.7, x0+(i+1)*w-.7; xm = (xa+xb)/2; hw = (xb-xa)/2
        for lo, hi in ((z0+.8, zm-hb), (zm+hb, z1-.8)):
            zc = (lo+hi)/2; q.box(xa+1.2, xb-1.2, y+9, y+33, zc-.7, zc+.7, 'black'); m = int((xb-xa-3)/.9); [q.box(xa+1.6+j*.9, xa+2.1+j*.9, y+8.9, y+20, zc+.7, zc+.85, 'gold') for j in range(m)]; [q.box(xa-.1, xa+.5, y+2+j*3, y+3.6+j*3, lo+1, hi-1, 'cagef') for j in range(2)]; [q.box(xb-.5, xb+.1, y+2+j*3, y+3.6+j*3, lo+1, hi-1, 'cagef') for j in range(2)]
        if lab: [q.box(xm-hw*.52+j*hw*.29, xm-hw*.36+j*hw*.29, y-1.3, y-1.2, zm+o-.42, zm+o+.42, 'dark') for j in range(4) for o in (-.75, .75)]; [q.cyl((xm+t*hw*.78, y-1.2, zm), .75, -.1, 'dark', n=14) for t in (-1, 1)]
def slides(c, T, w, col='grey'):
    """tray half of the slide on both sides, with slots, keyholes and studs read from the side photos"""
    P = lambda p: YF+(p-100)/821*(YR-YF); b, k = B(), B()
    for sx in (-1, 1):
        a = lambda u, v: sorted((sx*(w+u), sx*(w+v))); g = rect(P(118), -11.2, P(882), 11.4); cut = [rrect(P(q0), z0, P(q1), z1, .8) for q0, q1, z0, z1 in ((172, 212, -5.4, -4.2), (172, 212, 3.8, 5), (410, 450, -5.4, -4.2), (410, 450, 3.8, 5), (743, 785, -5.4, -4.2), (743, 785, 3.8, 5), (262, 284, -1.8, 1.8), (571, 593, -1.8, 1.8))]+[circ(P(q), 1.6, 3.4, 20).union(rect(P(q)-1.8, -5, P(q)+1.8, 1.6)) for q in (322, 541, 819)]
        g = g.difference(unary_union(cut)); fr = rect(P(118), -12, P(474), 12).union(rect(P(474), -4, P(490), 4)); b.prism(g.intersection(fr), *a(2.6, 3.8), 'blk', 'x'); b.prism(g.difference(fr), *a(2.6, 3.8), col, 'x'); b.prism(rect(P(118), -11, P(882), 11), *a(1.4, 1.7), 'blk2', 'x')
        for z in (-11.4, 11.4): b.box(*a(0, 4.6), P(116), P(884), z-.6, z+.6, col); b.box(*a(3.8, 4.6), P(116), P(884), *sorted((z, z-(2.2 if z > 0 else -2.2))), col)
        for q, r in ((150, 2.4), (185, 2.2), (848, 2.4), (231, 1.8), (793, 1.4)): ringlathe(k, [(.01, 0), (r, 0), (r, .8), (r*.8, 1.3), (r*.35, 1.3), (r*.35, .7), (.01, .7)], 'steel', (sx*(w+3.8), P(q), 0), sx, 20, 'x')
        for q in (430, 764, 192): k.box(*a(3.2, 5), P(q)-3, P(q)-.6, -2.6, 2.6, 'steel'); k.box(*a(3.2, 5), P(q)+.6, P(q)+3, -2.6, 2.6, 'steel')
        for q in (187, 411, 639, 863): ringlathe(k, [(1.4, 0), (2.6, 0), (2.6, .3), (1.4, .3), (1.4, 0)], 'black_metal', (sx*w, P(q), 18.2), sx, 16, 'x'); screw(k, sx*w, P(q), 18.2, 1.9, 'steel', 'x', sx)
        [k.box(*a(0, .12), P(686+i*8.4), P(691+i*8.4), z-.9, z+.9, 'black') for i in range(19) for z in (-14, 13.4)]; k.box(*a(0, .3), P(231), P(258), 16.6, 20, 'black_metal'); [k.box(*a(.1, .9), P(233+i*13), P(243+i*13), 17.4, 19.2, 'steel') for i in range(2)]
    c.part(T, 'Side slides', b, 0, 'The tray glides out of the rack on these, like a drawer.', seg=1); c.part(T, 'Slide details', k, 0, 'Locking studs, keyholes and side screws.', recalc=True)
def rear_panel(c, V, w=BW):
    """blind-mate rear: coolant couplings, high-speed connectors and power clip, read from the rear photo"""
    Q = lambda p: X(1024-p); RR = lambda x0, y0, x1, y1, r=0: R(1024-x1, y0, 1024-x0, y1, r); y = YR
    blocks = [(208+i*95.5, 472, 303+i*95.5, 509.5) for i in range(3)]+[(208+i*95.5, 513, 303+i*95.5, 551) for i in range(2)]; blocks += [(1024-d, a, 1024-x, e) for x, a, d, e in blocks]
    cut = unary_union([RR(*q).buffer(-.4) for q in blocks]+[RR(416, 517, 608, 556)]); b = B(); b.prism(rect(-w, -H, w, H).difference(cut), y-2, y, 'blk2'); [b.prism(RR(x0, 470, x1, 555, .6), y, y+1.4, 'blk') for x0, x1 in ((105, 204), (820, 919))]; b.prism(RR(206, 469.5, 818, 472, .2), y, y+1, 'grey'); b.prism(RR(505, 472, 519, 516, .3), y, y+1, 'grey'); c.part(V, 'Rear plate', b, .25, 'Everything on this side connects by itself as the tray slides home.')
    b, k = B(), B()
    for q in blocks:
        g = RR(*q); x0, z0, x1, z1 = g.bounds; inn = rect(x0+7.4, z0+1.6, x1-7.4, z1-1.6); b.prism(g.buffer(-.3).difference(inn), y-9, y+5, 'black'); b.prism(inn, y-10, y-8, 'black'); [b.box(x0+7.6+i*3.58, x0+8.3+i*3.58, y-8, y+3.6, z0+1.8, z1-1.8, 'black') for i in range(11)]
        for sx in (x0+3.6, x1-3.6): ringlathe(k, [(1.7, 0), (3, 0), (3, .8), (1.7, .8), (1.7, -6), (.01, -6), (.01, -6.1), (3, -6.1)][:5], 'black_metal', (sx, y+5, (z0+z1)/2), 1, 24)
        for i in range(10):
            for j in range(6): px, pz = x0+9.9+i*3.58, z0+3.4+j*(z1-z0-6.8)/5; k.box(px-.75, px-.35, y-8, y+2.4, pz-.6, pz+.6, 'gold'); k.box(px+.35, px+.75, y-8, y+2.4, pz-.6, pz+.6, 'gold')
        [k.box(x0+o-1, x0+o+1, y+4.9, y+5.4, z1-1.6, z1-.4, 'nickel') for o in (3.6,)]; [k.box(x1+o-1, x1+o+1, y+4.9, y+5.4, z0+.4, z0+1.6, 'nickel') for o in (-3.6,)]
    c.part(V, 'NVLink connectors', b, .2, 'Ten blocks that plug into the copper NVLink spine and join all 72 GPUs in the rack.', seg=1); c.part(V, 'Gold contacts', k, 0, 'Paired contacts for the high-speed signals.')
    b, k = B(), B(); b.prism(RR(414, 516, 610, 556, 1), y-14, y+1, 'blk2')
    for x0, x1 in ((456, 505), (519, 568)):
        for z0, z1 in ((523, 533.5), (541, 550)): g = RR(x0, z0, x1, z1); a, e, a1, e1 = g.bounds; m = (e+e1)/2; k.prism(Polygon([(y-12, m-2.4), (y+7, m-2.4), (y+9.4, m-1.2), (y+9.4, m+1.2), (y+7, m+2.4), (y-12, m+2.4)]), a, a1, 'cu', 'x')
        [k.box(Q((x0+x1)/2)+o*5-1.8, Q((x0+x1)/2)+o*5+1.8, y-10, y+3, Z(541), Z(533), 'copper') for o in (-2, -1, 0, 1, 2)]
    for a, e in ((446, 455), (506, 518), (569, 578)): k.prism(RR(a, 523, e, 550), y-12, y+3, 'cu')
    [screw(b, Q(p), y+1, Z(536), 2.4, 'steel', 'y', 1) for p in (437, 587)]; c.part(V, 'Power clip housing', b, .2); c.part(V, 'Copper power clips', k, .25, 'Grip the rack\'s copper bus bar. All of the tray\'s power comes in here.')
    b = B()
    for p in (153.5, 870.5):
        x, z = Q(p), 0; o = (x, y+1.4, z); ringlathe(b, [(9, 0), (19.2, 0), (19.4, .4), (19.4, 3.2), (18.8, 3.8), (13.4, 3.8), (13, 4.4), (13, 9), (12.4, 9.8), (11.6, 9.8), (11.6, 15), (10.6, 16), (9.4, 16), (9.4, 12), (9, 12), (9, 0)], 'steel', o, 1, 64); ringlathe(b, [(9, 5), (9.4, 5), (9.4, 20), (8.6, 21), (7.4, 21), (7.4, 18), (6.6, 17), (6.6, 6), (9, 6), (9, 5)], 'nickel', o, 1, 56); ringlathe(b, [(.01, 6), (6.6, 6), (6.6, 7), (3.2, 9), (3.2, 17), (2.2, 18.4), (.01, 18.4)], 'steel', o, 1, 36); ringlathe(b, [(5.2, 12), (6.5, 12), (6.5, 13.2), (5.2, 13.2), (5.2, 12)], 'seal', o, 1, 36)
        [screw(b, x+a*16.2*.7, y+5.2, z+e*16.2*.7*1.0, 1.9, 'steel', 'y', 1) for a in (-1, 1) for e in (-1, 1)]; [screw(b, x+a*17.6, y+1.4, z-a*(16 if p < 500 else -16), 2.1, 'steel', 'y', 1) for a in (-1, 1)]
    c.part(V, 'Coolant couplings', b, 0, 'Self-sealing couplings: one brings cool liquid in, the other sends warm liquid out. They connect without tools.', recalc=True)
    b = B()
    for sx in (-1, 1):
        g = rrect(X(52), -H, X(98), H, 3).difference(unary_union([line([(X(64), z), (X(73), z)], 5.4, 1) for z in (17.4, -17.4)])); g = g if sx < 0 else affinity.scale(g, -1, 1, origin=(0, 0)); b.prism(g, y-1.6, y, 'grey'); b.box(*sorted((sx*(w-1), sx*(w+2))), y-16, y, -H, H, 'grey'); ringlathe(b, [(.01, 0), (3.4, 0), (3.4, 6), (2.4, 8), (.01, 8)], 'steel', (sx*X(958), y, 0), 1, 24)
    c.part(V, 'Rear brackets', b, .2, 'Guide the tray over the last few millimetres.', recalc=True)
def chassis(c, T, w=BW):
    b = B(); b.box(-w, w, YF+2, YR-2, -H, -H+1.2, 'blk'); ys = lambda p: YR-(p)*(YR-YF)
    for sx in (-1, 1):
        g = rect(YF+2, -H+1.2, YR-2, H-1.2)
        for q in (.17, .42, .68, .9): g = g.difference(rect(ys(q)-3, H-5.4, ys(q)+3, H)).difference(rect(ys(q)-3, H-5.4, ys(q)+9, H-3.4))
        b.prism(g, *sorted((sx*(w-1.2), sx*(w-.35))), 'blk', 'x'); b.prism(g, *sorted((sx*(w-.35), sx*w)), 'grey', 'x')
    b.box(-w, w, YR-14, YR-2, H-2.2, H-1.2, 'blk'); b.box(-w, w, YF+2, YF+15, H-2.2, H-1.2, 'blk'); [b.box(-200, 200, y-2, y+2, -H+1.2, -H+2, 'blk') for y in (-150, 0, 120)]
    c.part(T, 'Chassis walls', b, 0, 'Folded steel, black inside and brushed outside, only 48 mm tall.')
def lid(c, N, w=BW):
    """pressed lid with the X-shaped ribs of the exploded photo"""
    b = B(); b.prism(rect(-w+.2, YF+4, w-.2, YR-.5), -H, -H+1, 'blk'); [b.box(*sorted((sx*w, sx*(w+.9))), -H, -H+11, YF+24, YR-6, 'blk') for sx in (-1, 1)]; c.part(N, 'Lid', b, .2, 'Closes the tray. Shown only when exploded, because the photos show the tray open.')
    b = B(); L_ = [[(-178, -170), (-60, -60), (-60, 60), (-178, 170)], [(178, -170), (60, -60), (60, 60), (178, 170)], [(-40, -190), (-40, -70), (40, -70), (40, -190)], [(-40, 190), (-40, 70), (40, 70), (40, 190)], [(-60, 0), (60, 0)]]; [b.prism(LineString(p).buffer(2, join_style=1), -H-.9, -H+.1, 'blk') for p in L_]; c.part(N, 'Pressed ribs', b, .7, 'Stiffen the thin sheet.', seg=3)
    b = B(); [flatscrew(b, x, -H, z, 1.9, 'lidscrew') for x in (-205, 205) for z in np.linspace(YF+30, YR-14, 6)]; [flatscrew(b, x, -H, z, 1.9, 'lidscrew') for x in (-120, 0, 120) for z in (YF+12, YR-8)]; c.part(N, 'Lid screws', b, 0, recalc=True)

def tray(GP):
    c = Comp('TRAY', 'Vera Rubin compute tray')
    N = 'Lid'; c.group(N, (0, 0, 455), 0, .7, ghost=True, rot=FLAT); c.groups[N]['shell'] = 1; C = 'Liquid cooling'; c.group(C, (0, 0, 345), .06, .8, rot=FLAT); GR = 'Rubin GPU modules'; c.group(GR, (0, 0, 230), .14, .88, rot=FLAT); PB = 'Vera processor boards'; c.group(PB, (0, 0, 230), .14, .88, rot=FLAT); G = 'Main board'; c.group(G, (0, 0, 115), .24, .96, rot=FLAT); T = 'Chassis'; c.group(T); F = 'Front panel'; c.group(F, (0, -70, 0), .3, 1); DR = 'Drives'; c.group(DR, (0, -190, 0), .2, .9); V = 'Rear connections'; c.group(V, (0, 90, 0), .3, 1)
    lid(c, N); chassis(c, T); slides(c, T, BW); rear_panel(c, V)
    # ================= front panel
    dr = R(219, 467, 317, 556); cg = [R(414.5, 489.5, 497, 543.7), R(527.5, 489.5, 610, 543.7)]; rj = R(662.7, 515.8, 700, 543.5); cuts = unary_union([dr]+cg+[rj]); scr = [(346, 539.3), (736, 539.6)]
    keep = unary_union([dr.buffer(1.4), R(210, 460, 325, 560)]+[q.buffer(1.2) for q in cg]+[R(652, 507, 709, 552), R(706, 528, 748, 552), R(334, 527, 358, 552), R(405, 474, 620, 489)]); plate = rect(X(100), -H, X(924), H); b = B()
    for x0, x1 in ((428, 487), (539, 599)): cuts = cuts.union(unary_union([circ(X(q), Z(479.5), 1.15, 14) for q in np.linspace(x0, x1, 6)]))
    sqmesh(plate, (X(167), Z(551), X(857), Z(476)), 3.47, 2.25, keep, b, YF, YF+1.4, 'blk2', cuts); b.box(-BW, BW, YF+1.4, YF+6, H-1.6, H, 'blk'); b.box(-BW, BW, YF+1.4, YF+6, -H, -H+1.6, 'blk'); b.prism(plate.buffer(-2).difference(unary_union([q.buffer(1) for q in cg+[rj, dr]])), YF+9, YF+9.4, 'black'); c.part(F, 'Front plate', b, 0, 'Hundreds of real square holes.')
    b = B()
    for sx in (-1, 1):
        P = [(230, 25, 5), (568, 35, .8), (568, 45, .8), (485, 90, 11), (485, 325, 11), (568, 375, .8), (568, 385, .8), (230, 385, 5), (325, 122, 17), (325, 292, 17)]; Vv = [(-sx*F4(x, y)[0]*-1 if sx > 0 else F4(x, y)[0], YF-h, F4(x, y)[1]) for x, y, h in P]; Vv = [(abs(v[0])*sx, v[1], v[2]) for v in Vv]
        FF = [(0, 8, 9, 7), (8, 3, 4, 9), (0, 1, 8), (1, 2, 3), (1, 3, 8), (7, 9, 6), (6, 4, 5), (6, 9, 4)]; solidface(b, Vv, FF, [0, 1, 2, 3, 4, 5, 6, 7], YF+1, 'champ')
    c.part(F, 'Gold end caps', b, .5, 'Faceted metal in NVIDIA\'s champagne colour.', recalc=True, smooth=12, ang=12)
    b, k, m = B(), B(), B()
    for sx in (-1, 1):
        g = rrect(X(52), Z(557), X(98), Z(467), 2.6).difference(unary_union([line([(X(64), z), (X(73), z)], 5.6, 1) for z in (17.2, -17.2)])); g = g if sx < 0 else affinity.scale(g, -1, 1, origin=(0, 0)); b.prism(g, YF-1.6, YF+.6, 'champ'); b.box(*sorted((sx*(BW-1.6), sx*(BW+1.2))), YF-1.6, YF+26, -H, H, 'champ')
        y0 = YF-1.6; g = Polygon([(y0, -20.6), (y0-16, -20.6), (y0-25.5, -13.5), (y0-25.5, 13.5), (y0-16, 20.6), (y0, 20.6)]).difference(Polygon([(y0+.1, -14.6), (y0-13.4, -14.6), (y0-19.4, -10), (y0-19.4, 10), (y0-13.4, 14.6), (y0+.1, 14.6)])); k.prism(g, *sorted((sx*abs(X(45+100/4)), sx*abs(X(45+168/4)))), 'champ', 'x'); k.prism(rect(y0-3, -13, y0, 13), *sorted((sx*abs(X(45+160/4)), sx*abs(X(45+222/4)))), 'champ', 'x')
        ringlathe(m, [(.01, 0), (3, 0), (3, 3), (5.3, 3.4), (5.5, 4), (5.5, 11), (5, 12), (2.6, 12), (2.6, 11), (.01, 11)], 'nickel', (sx*abs(X(61.5)), y0, 0), -1, 40)
    c.part(F, 'Rack ears', b, .3, 'Line the tray up with the rack.'); c.part(F, 'Handles', k, .8, 'Pull these to slide the tray out.'); c.part(F, 'Thumbscrews', m, 0, 'Lock the tray in the rack by hand.', recalc=True)
    b, q = B(), B(); [cage(b, q, *(lambda o: (o[0], o[2], o[1], o[3]))(g.bounds), YF, 2, True) for g in cg]; c.part(F, 'Network cages', b, .1, 'Eight sockets for the optical modules that link this rack to others.', seg=1); c.part(F, 'Cage labels', q, 0, 'Spring fingers and contacts inside each socket.')
    b, k = B(), B(); x0, z0, x1, z1 = rj.bounds; ho = unary_union([rect(x0+2.6, z0+2.4, x1-2.6, z1-5), rect(x0+6.4, z1-5.2, x1-6.4, z1-1.6)]); b.prism(rj.difference(ho), YF-.8, YF+16, 'cagef'); b.prism(rj, YF+15, YF+16, 'black'); [b.box(x0+4.4+i*1.35, x0+5+i*1.35, YF+3, YF+15, z0+2.6, z0+3.4, 'gold') for i in range(8)]; k.box(x0+1, x0+4.8, YF-1, YF-.7, z1-3.4, z1-1.4, 'aled'); k.box(x1-4.8, x1-1, YF-1, YF-.7, z1-3.4, z1-1.4, 'gled'); c.part(F, 'Management port', b, .1, 'A normal network socket for looking after the machine.'); c.part(F, 'Port lights', k, 0, 'Show link and activity.')
    b = B(); [flatscrew(b, X(p), YF, Z(q_), 2.6, 'gunscrew') for p, q_ in scr]; b.cyl((X(713.5), YF, Z(536.4)), 1.2, -.3, 'black', n=18); c.part(F, 'Front screws', b, 0, recalc=True)
    # ================= drives (front face read from the 4x crop; body length from the top photo)
    b, k = B(), B(); b.prism(dr.difference(unary_union([R(222.6+i*23.2, 469, 242.6+i*23.2, 552.5) for i in range(4)])), YF-1, YF+4, 'black')
    for i in range(4):
        x0, x1 = X(223+i*23.2), X(242.4+i*23.2); xm = (x0+x1)/2; a, e = Z(551.5), Z(470); mid = rect(x0+1, Z(532), x1-1, Z(493)); vents = unary_union([rect(xm+o-1.1, z-.95, xm+o+1.1, z+.95) for o in (-1.75, 1.75) for z in np.linspace(Z(530), Z(497), 7)]); b.prism(rect(x0, a, x1, e).difference(vents), YF-2.4, YF+2, 'blk2'); b.box(x0+.5, x1-.5, YF-3.6, YF-2.4, Z(490), Z(471), 'blk'); b.box(x0+.3, x1-.3, YF-6, YF-2.4, Z(494), Z(490), 'gund'); b.box(x0+.6, x1-.6, YF-3.2, YF-2.4, Z(551), Z(533), 'blk')
        k.box(xm-1.3, xm+1.3, YF-3.75, YF-3.6, Z(476.5), Z(475.6), 'silk'); d0, d1 = YF+3, LD(742); b.box(x0+.3, x1-.3, d0, d1, a+1, e-2, 'blk'); [b.box(x0+1.2, x1-1.2, d0+12+j*11, d0+19+j*11, e-2, e-1.6, 'blk2') for j in range(8)]; k.box(xm-3.2, xm+3.2, d1, d1+5, -8, 8, 'fr4g'); [k.box(xm-3.3, xm+3.3, d1+1, d1+4.8, -7+j*1.6, -6.2+j*1.6, 'gold') for j in range(9)]
    c.part(DR, 'Drive carriers', b, .25, 'Four solid-state drives that pull straight out of the front.', seg=1); c.part(DR, 'Drive contacts and lights', k, 0)
    b = B(); dk = B(); x0, x1 = X(219), X(317); [b.box(x0-1+i*(x1-x0+2)/4-.5, x0-1+i*(x1-x0+2)/4+.5, YF+8, LD(738), -H+1.4, -4, 'blk') for i in range(5)]; b.box(x0-3, x1+3, LD(736), LD(732), -H+1.4, 14, 'pcbk'); [b.box(X(233+i*23.2)-4, X(233+i*23.2)+4, LD(741), LD(736), -9, 9, 'black') for i in range(4)]; c.part(T, 'Drive bay', b, .15, 'Guides the drives into their sockets.')
    b = B(); [b.prism(rrect(LX(p)-3.6, LD(q_)-7, LX(p)+3.6, LD(q_)+7, 2.4), -H+1.2, -H+5, 'blk', 'z') for p in (228, 289) for q_ in (767, 827)]; [b.cyl((LX(p), LD(q_), -H+1.2), 2.6, 4.2, 'brass', 'z', 6) for p in (214, 511, 812) for q_ in (180, 320, 470, 600, 715)]; c.part(T, 'Standoffs', b, .3, 'Brass posts hold the main board.')
    # ================= main board: lower layer that joins everything
    Y = -HM; bd = unary_union([L(210, 150, 816, 728), L(376, 728, 806, 874)]); bd = round_in(bd, 1.5); bx = bd.bounds; TH = dict(base=(17, 18, 20), pour=(22, 24, 27), tr=(36, 40, 45), via=(118, 100, 66), silk=(150, 154, 156))
    bus = [([(gx, LD(230)), (gx, LD(170))], 60, .9) for gx in GX]+[([(LX(p), LD(460)), (LX(p), LD(500))], 60, 1) for p in (258, 465, 560, 766)]+[([(LX(p), LD(716)), (LX(p), LD(770))], 40, 1) for p in (464, 545, 640, 740)]+[([(LX(690), LD(830)), (LX(690), LD(775)), (LX(740), LD(745))], 24, 1)]
    im = art(*bx, TH, 31, 5, bus, [[(LX(690), LD(860)), (LX(780), LD(860)), (LX(780), LD(790)), (LX(690), LD(790))]], [(LX(392), LD(744), 3, 'VERA RUBIN COMPUTE TRAY')], 260, 90); mat('mbt', 'Main board', TH['base'], 0, .42, coat=.12, tex=img('mainboard_art', im), uv=lambda p, n: ((p[0]-bx[0])/(bx[2]-bx[0]), (p[2]-bx[1])/(bx[3]-bx[1])))
    b = B(); b.prism(bd, Y, Y+.4, 'mbt'); b.prism(bd.buffer(-.03), Y+.4, Y+2, 'fr4g'); c.part(G, 'Main board', b, 0, 'Joins the GPUs, processors, network and power. It replaces the cables that older trays needed.')
    b, k = B(), B(); used = []
    for gx in GX:
        for y in (738, 1422): z = GD+gpumod.Z(y); b.prism(rrect(gx-37.5, z-7.4, gx+37.5, z+7.4, 1).difference(rect(gx-36.2, z-6.1, gx+36.2, z+6.1)), Y-3.8, Y, 'black'); b.box(gx-36, gx+36, Y-.8, Y, z-6, z+6, 'black'); [k.box(gx-34.6+i*1.25, gx-33.9+i*1.25, Y-2.6, Y-.8, z+o-.8, z+o+.8, 'gold') for i in range(56) for o in (-3.4, 0, 3.4)]; used.append(rect(gx-38, z-8, gx+38, z+8))
    for x, z in [(LX(p), LD(q_)) for p in (258, 465, 560, 766) for q_ in (520, 700)]: b.prism(rrect(x-22, z-4, x+22, z+4, .8), Y-6.4, Y, 'black'); [k.box(x-20+i*1.6, x-19.2+i*1.6, Y-6.7, Y-6.2, z+o-.7, z+o+.7, 'gold') for i in range(26) for o in (-1.8, 1.8)]; used.append(rect(x-23, z-5, x+23, z+5))
    c.part(G, 'Module sockets', b, .15, 'The GPU modules and processor boards press straight into these.', seg=1); c.part(G, 'Socket contacts', k, 0)
    b, k, Q = B(), B(), []                                  # rear edge: power headers and copper flyover blocks
    for x0, x1, n in ((299, 327, 4), (334, 365, 4), (372, 399, 3)):
        for f in (0, 1):
            a, e = (LX(x0), LX(x1)) if not f else (-LX(x1), -LX(x0)); z0, z1 = LD(169), LD(152); b.box(a, e, Y-17, Y, z0, z1, 'black'); used.append(rect(a, LD(188), e, z1)); [wire(k, [(a+(i+.5)*(e-a)/n, Y-9, z0+.5), (a+(i+.5)*(e-a)/n, Y-9, z0-6), (a+(i+.5)*(e-a)/n, Y-7, z0-10), (a+(i+.5)*(e-a)/n, Y, z0-11)], 1., 'nickel', 8, 10) for i in range(n)]
    c.part(G, 'Power headers', b, .3, 'Bring power from the bus bar clip on to the board.'); c.part(G, 'Header pins', k, 0)
    b, k = B(), B()
    for x0, x1 in ((427, 463), (466.5, 502.5), (521, 557), (561, 598)):
        a, e, z0, z1 = LX(x0), LX(x1), LD(193), LD(153); b.box(a, e, Y-3, Y, z0-1, z1, 'black'); b.box(a, e, Y-34, Y-3, z0, z0+1.4, 'black'); used.append(rect(a-1, z0-3, e+1, z1)); n = 12
        for i in range(n): x = a+(i+.5)*(e-a)/n; [wire(k, [(x, Y-6-j*4.2, z0+1.2), (x, Y-7-j*4.2, (z0+z1)/2), (x, Y-6-j*4.2, z1)], .72, 'wirecu', 6, 6) for j in range(7)]
    c.part(G, 'Copper link blocks', k, 0, 'Bundles of copper strands carry NVLink signals from the board to the rear connectors.'); c.part(G, 'Link block bases', b, .15)
    b, k = B(), B()                                        # front: network section
    def fins(x0, y0, x1, y1, along, h=15):
        a, z0, e, z1 = L(x0, y0, x1, y1).bounds; b.box(a, e, Y-3.4, Y-.8, z0, z1, 'heatcu')
        if along == 'z': n = int((e-a-1)/1.75); [b.box(a+.5+i*1.75, a+1.3+i*1.75, Y-h, Y-3.4, z0+5.5, z1-5.5, 'heatcu') for i in range(n)]
        else: n = int((e-a-15)/1.75); [b.box(a+7.5+i*1.75, a+8.3+i*1.75, Y-h, Y-3.4, z0+.6, z1-.6, 'heatcu') for i in range(n)]
        for u, v in ((a+3.4, z0+3.2), (e-3.4, z0+3.2), (a+3.4, z1-3.2), (e-3.4, z1-3.2)): screw(k, u, Y-3.4, v, 2.4, 'steel')
        used.append(rect(a-1, z0-1, e+1, z1+1))
    fins(381, 781, 435, 857, 'z'); fins(600, 756, 678, 808, 'x'); c.part(G, 'Copper heatsinks', b, .08, 'Cool the network and data processing chips. Real cut fins.', seg=1)
    b2, pf = B(), B()
    for g, (tx0, tx1) in zip(cg, ((437, 499), (524, 586))):
        x0, z0, x1, z1 = g.bounds; a, e = x0+.3, x1-.3; d0, d1 = YF+36, LD(805); b2.box(a, e, -z1+.6, -z0-.4, d0, d1, 'cagef'); used.append(rect(a-1, YF, e+1, d1+1)); n, m = 6, 7
        [pf.cyl((a+(i+.5+.25*(-1)**j)*(e-a)/n, -z1-.35, d0-28+(j+.5)*(d1-d0+28)/m), 1.05, -.06, 'black', n=14) for i in range(n) for j in range(m)]; b2.box(a, e, -z1-.35, -z1+.6, YF+3, d1, 'cagef'); [b2.box(a+(e-a)*t-2, a+(e-a)*t+2, -z1-.8, -z1-.3, d1-6-q_*12, d1-3-q_*12, 'cagef') for t in (.5,) for q_ in range(3)]
    c.part(G, 'Cage covers', b2, .15, 'Shield the optical modules from interference.'); c.part(G, 'Cage vents', pf, 0)
    b = B(); [b.prism(L(x0, 741, x1, 758, .8), Y-9, Y, 'black') or b.prism(L(x0+3, 746, x1-3, 753), Y-9.3, Y-9, 'gund') for x0, x1 in ((440, 491), (498, 549), (711, 763))]; used += [L(x0-2, 739, x1+2, 760) for x0, x1 in ((440, 491), (498, 549), (711, 763))]; b.prism(L(626, 853, 653, 874), Y-14, Y, 'cagef'); used.append(L(624, 850, 655, 876)); b.prism(L(787, 838, 795, 871), Y-12, Y, 'cagef'); b.prism(L(587, 712, 599, 734), Y-9, Y, 'white3'); used += [L(785, 836, 797, 873), L(585, 710, 601, 736)]; c.part(G, 'Board to board connectors', b, .2, 'Plug the front section to the rest of the tray without cables.')
    for x0, y0, x1, y1, ce in ((595, 820, 615, 838, 7), (596, 854, 616, 866, 5), (632, 824, 645, 837, 0), (727, 855, 743, 868, 2), (460, 778, 474, 794, 3), (516, 780, 532, 796, 7), (397, 760, 409, 773, 4), (693, 848, 704, 859, 5), (748, 790, 757, 800, 4), (690, 790, 716, 816, 9)): chipset(k, Q, LX(x0), LX(x1), LD(y1), LD(y0), Y, ce)
    for x, y in ((430, 763), (430, 775), (537, 776), (583, 757), (581, 776), (767, 794), (670, 845), (700, 768)): chokes(k, Q, LX(x), LD(y), 3.6, Y, 4, 10)
    for x, y in ((757, 837), (742, 822), (770, 822)): can(k, LX(x), LD(y), Y, 3.2, 7)
    for x, y in ((386, 751), (700, 749), (791, 752), (790, 866), (220, 240), (806, 240), (220, 470), (806, 470)): ringlathe(k, [(1.6, 0), (3.8, 0), (3.8, .3), (1.6, .3), (1.6, 0)], 'copper', (LX(x), Y, LD(y)), -1, 32); screw(k, LX(x), Y-.3, LD(y), 2.6, 'steel'); used.append(circ(LX(x), LD(y), 4.5))
    used += [rect(q[0]-3, q[2]-3, q[1]+3, q[3]+3) for q in Q]; s = Parts(Y, bd.buffer(-1.5), used); [s.ring(q) for q in Q]; s.cells(5, 420, (LX(376), LD(872), LX(806), LD(728))); s.cells(6, 200, (LX(212), LD(236), LX(814), LD(170)))
    s.cells(8, 420, (LX(212), LD(726), LX(814), LD(240)))
    for x in range(400, 800, 26): s.rows(LX(x), LD(815), 5, 3, 1.5, 2.2, .42, .75); s.rows(LX(x), LD(845), 4, 3, 1.5, 2.2, .42, .75)
    c.part(G, 'Chips, coils and screws', k, 0, 'Network, management and power chips.'); c.part(G, 'Controllers and small parts', s.k, 0, 'Hundreds of small support parts.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    # ================= processor boards: one Vera CPU with its memory on each
    Y = -HC; bd = L(215, 490, 508, 715, 2); bx = L(215, 490, 508, 715).bounds; cx0 = (bx[0]+bx[2])/2; PX = lambda p: LX(p); im = art(*bx, TH, 41, 8, [([(LX(300), LD(q_)), (LX(330), LD(q_))], 60, .7) for q_ in (560, 640)]+[([(LX(400), LD(q_)), (LX(430), LD(q_))], 60, .7) for q_ in (560, 640)], [], [(LX(330), LD(700), 2.4, 'VERA')], 130, 90); mat('cpub', 'Processor board', TH['base'], 0, .4, coat=.14, tex=img('cpuboard_art', im), uv=lambda p, n: (((p[0]-(0 if p[0] < 0 else LX(517)-LX(215)))-bx[0])/(bx[2]-bx[0]), (p[2]-bx[1])/(bx[3]-bx[1])))
    dxs = [0, LX(517)-LX(215)]; b, sk = B(), B(); [b.prism(affinity.translate(bd, d), Y, Y+.4, 'cpub') or b.prism(affinity.translate(bd, d).buffer(-.03), Y+.4, Y+1.8, 'fr4g') for d in dxs]; c.part(PB, 'Processor boards', b, 0, 'One board for each Vera CPU and its memory.')
    b, k, m = B(), B(), B(); Q = []; used = []
    for cx in CX:                                           # package: teal substrate, stiffener ring, large nickel lid
        b.prism(rrect(cx-33, CD-33, cx+33, CD+33, 1.5), Y-2, Y-.6, 'cpus' if 'cpus' in M else 'subst'); b.prism(outline(rrect(cx-32.6, CD-32.6, cx+32.6, CD+32.6, 1.4), 4), Y-3.4, Y-2, 'steel'); b.prism(rrect(cx-25, CD-22, cx+25, CD+22, .5), Y-3.6, Y-2, 'die2'); used.append(rect(cx-37.5, CD-50.5, cx+37.5, CD+50.5)); [smd(k, cx-27+i*1.5, CD+s_*25, .4, .7, Y-2.5, Y-2, 'ceramic') for i in range(37) for s_ in (-1, 1)]
    c.part(PB, 'Vera processors', b, .15, 'Each Vera CPU has 88 Arm cores. It runs the software and keeps the GPUs fed. The package shape is illustrative.')
    b, ch = B(), B(); [b.prism(L(x0, 507, x1, 694, .8), Y-3.4, Y-2.2, 'dimm') for x0, x1 in MEM]
    for x0, x1 in MEM:
        a, e = LX(x0), LX(x1); w = (e-a-2)/4; used.append(L(x0-1, 506, x1+1, 695))
        for z0, z1 in ((520.5, 589), (611.5, 681)):
            h = (LD(z0)-LD(z1))/4
            for i in range(4):
                for j in range(4): u, v = a+1+i*w, LD(z1)+j*h; ch.box(u+.5, u+w-.5, Y-4.5, Y-3.4, v+.5, v+h-.7, 'chip'); [smd(k, u+1.4+q_*1.75, v+h-.1, .4, .22, Y-3.8, Y-3.4, 'ceramic') for q_ in range(7)]
                Q.append((a+1+i*w+2.5, a+1+i*w+w-2.5, LD(z1)+(i % 4)*h+4, LD(z1)+(i % 4)*h+h-4, Y-4.53, -1, 8))
        for q_ in (512, 600, 689): xm = (a+e)/2; ringlathe(m, [(1.4, 0), (3.6, 0), (3.6, .5), (1.4, .5), (1.4, 0)], 'copper', (xm, Y-3.4, LD(q_)), -1, 32); screw(m, xm, Y-3.9, LD(q_), 2.5, 'steel')
        for o in (-14.5, 14.5): xm = (a+e)/2+o; ch.box(xm-6.6, xm+6.6, Y-4.4, Y-3.4, LD(604), LD(596), 'chip'); [k.box(xm-6.2+i*1, xm-5.7+i*1, Y-3.6, Y-3.4, LD(604)-1, LD(596)+1, 'gold') for i in range(13)]
        [smd(k, a+3+i*2.1, LD(q_), .45, .8, Y-3.9, Y-3.4, 'ceramic') for i in range(25) for q_ in (510, 516, 607, 593, 685, 691) if abs(a+3+i*2.1-(a+e)/2) > 5 and (q_ not in (607, 593) or abs(abs(a+3+i*2.1-(a+e)/2)-14.5) > 7.5)]
    c.part(PB, 'Memory boards', b, .1, 'Slim, replaceable memory boards that lie flat beside each processor.'); c.part(PB, 'Memory chips', ch, .1, 'Low-power LPDDR5X memory. The number of chips follows the photo.', seg=1); c.part(PB, 'Memory screws', m, 0, 'Undo these to swap the memory.', recalc=True)
    ind = B()
    for d in (0, 1):
        o = dxs[d]; xs = lambda p: LX(p)+o
        for p, q_ in ((319, 512), (332, 512), (386, 512), (399, 512), (274, 703), (341, 703), (370, 703), (383, 703), (397, 703), (355, 703)): chokes(ind, Q, xs(p), LD(q_), 3.8, Y, 4, 10)
        chipset(k, Q, xs(296), xs(305), LD(706), LD(697), Y, 0); b_ = L(253, 492, 285, 503); ind.prism(affinity.translate(b_, o), Y-8, Y, 'black'); [ind.box(xs(257+i*4)-.4, xs(257+i*4)+.4, Y-8.4, Y-8, LD(498)+t-.4, LD(498)+t+.4, 'gold') for i in range(7) for t in (-1.6, 1.6)]; used.append(affinity.translate(b_, o))
        for p, q_ in ((223, 498), (416, 504), (500, 498), (223, 706), (500, 706)): ringlathe(k, [(1.6, 0), (3.8, 0), (3.8, .3), (1.6, .3), (1.6, 0)], 'copper', (xs(p), Y, LD(q_)), -1, 32); screw(k, xs(p), Y-.3, LD(q_), 2.6, 'steel'); used.append(circ(xs(p), LD(q_), 4.5))
    c.part(PB, 'Power inductors', ind, .25, 'Smooth the processor supply.'); used += [rect(q[0]-2.6, q[2]-2.6, q[1]+2.6, q[3]+2.6) for q in Q if q[6] != 8]; s = Parts(Y, unary_union([affinity.translate(bd, d) for d in dxs]).buffer(-1.2), used); [s.ring(q) for q in Q if q[6] in (0, 1)]
    s.cells(9, 700, (bx[0], bx[1], bx[2]+dxs[1], bx[3])); [s.rows(cx, LD(q_), 34, 2, 1.7, 2.2, .45, .8) for cx in CX for q_ in (522, 680, 690)]; k.join(s.k); c.part(PB, 'Small parts and screws', k, 0, 'Power control and support parts.'); marks(c, PB, 'Memory markings', Q, 'Example markings.')
    # ================= GPU modules, linked copies
    for i, x in enumerate(GX): embed(c, GR, GP, [o['label'] for o in GP.objs if o.parent.get('label') != 'Cold plate'], (x, -HG, GD), f'GPU {i+1}')
    # ================= liquid cooling
    b, k, m = B(), B(), B(); [gpu_plate(b, k, x, GD, -HG-3.95) for x in GX]
    c.part(C, 'GPU cold plates', b, .4, 'One copper plate for each GPU. Liquid flowing inside takes the heat away, so the tray needs no fans.')
    b = B(); pt = -HC-3.65                                  # processor plates: nickel with a copper channel ring
    for cx in CX:
        g = rect(cx-36.8, CD-49.5, cx+36.8, CD+49.5); cn = unary_union([cham(cx+a*36.8-(0 if a > 0 else 0)-(19 if a > 0 else 0), CD+e*49.5-(14.5 if e > 0 else 0), cx+a*36.8+(0 if a > 0 else 19), CD+e*49.5+(0 if e > 0 else 14.5), 3) for a in (-1, 1) for e in (-1, 1)]); rg = rrect(cx-27.6, CD-29.5, cx+27.6, CD+29.5, 8).difference(rrect(cx-22.6, CD-24.5, cx+22.6, CD+24.5, 5)); b.box(cx-25, cx+25, pt-1.2, pt, CD-22, CD+22, 'cumill2'); b.prism(g.difference(cn), pt-6.4, pt-1.2, 'plate'); b.prism(cn.intersection(g), pt-5.8, pt-1.2, 'cumill2'); b.prism(rg, pt-7, pt-6.4, 'cumill2'); b.prism(rrect(cx-22.2, CD-24.1, cx+22.2, CD+24.1, 5), pt-6.9, pt-6.4, 'plate')
        for a in (-1, 1):
            for e in (-1, 1): post(k, cx+a*31, pt-5.8, CD+e*43.6, 3.7, 6.5); screw(k, cx+a*22, pt-5.8, CD+e*40, 2.3, 'steel')
            [screw(k, cx+a*33, pt-6.4, CD+z, 2.1, 'steel') for z in (-30, 0, 30)]
        for t in (-1, 1): z = LD(600); m.prism(line([(cx+t*10.3, z-3), (cx+t*10.3, z+5)], 11, 1), pt-15.4, pt-6.9, 'cu'); prim(m, circ(0, 0, 5.4, 32).difference(circ(0, 0, 3, 24)), 0, 9, 'cu', (cx+t*10.3, pt-11, z+8), 1, 'z')
    c.part(C, 'Processor cold plates', b, .35, 'Nickel-plated, with a copper channel you can see as a ring.'); c.part(C, 'Plate screws and posts', k, 0, 'Spring-loaded, so the pressure is even.', recalc=True)
    r = 3.5; hp = -pt+11; fz = HG+3.95+7.4+7; dS, dR, dS2, cS = LD(212), LD(470), LD(481.5), LX(511); xc = abs(X(153.5))
    tb = lambda nm, pts, mt, note='', rr=9: c.tube(C, nm, bent([W(*p) for p in pts], rr), r, mt, note, res=8); sup, ret = 'Cool liquid in.', 'Warm liquid out, in copper so it is easy to follow.'
    def fit_(x, d, s_): prim(m, circ(0, 0, 4.6, 32), 0, 6, 'nickel', W(x, d, fz), 1, 'z') if s_ > 0 else prim(m, circ(0, 0, 4.6, 32), 0, 6, 'nickel', W(x, d-6, fz), 1, 'z'); nut(k2, x, d+(6 if s_ > 0 else -12), fz, s_)
    k2 = B(); tb('Supply header', [(-xc, YR-1, 0), (-xc, YR-26, 0), (-xc, dS, fz), (GX[3]-7, dS, fz), (GX[3], dS, fz), (GX[3], GD+46, fz)], 'steel', sup); [tb(f'GPU {i+1} supply', [(GX[i], dS, fz), (GX[i], GD+46, fz)], 'steel', sup) for i in range(3)]
    tb('Processor supply', [(cS, dS, fz), (cS, dS-40, fz), (cS, dR+24, fz+2.5), (cS, dS2, fz+2.5)], 'steel', sup); tb('Processor supply loop', [(CX[0]-10.3, CD+12, hp), (CX[0]-10.3, dS2-16, fz+2.5), (CX[0]-10.3, dS2, fz+2.5), (CX[1]+10.3, dS2, fz+2.5), (CX[1]+10.3, dS2-16, fz+2.5), (CX[1]+10.3, CD+12, hp)], 'steel', sup)
    wl = 208.6; tb('Return header', [(GX[0], GD-46, fz), (GX[0], dR+5, fz), (GX[0], dR, -1), (GX[0]+16, dR, -1), (wl, dR, -1), (wl, YR-52, -1), (xc, YR-30, 0), (xc, YR-1, 0)], 'copper', ret); [tb(f'GPU {i+1} return', [(GX[i], GD-46, fz), (GX[i], dR+9, fz), (GX[i], dR+1, -1)], 'copper', ret, 5) for i in (1, 2, 3)]
    [tb(f'Processor {i+1} return', [(CX[i]+t*10.3, dR, -1), (CX[i]+t*10.3, dR-14, -1), (CX[i]+t*10.3, dR-30, hp), (CX[i]+t*10.3, CD+12, hp)], 'copper', ret) for i, t in ((0, 1), (1, -1))]
    for x in GX: fit_(x, GD+36+3, 1); fit_(x, GD-36-3, -1)
    tee = lambda x, d, h, mt='cu': (m.box(x-7, x+7, -h-4.6, -h+4.6, d-4.6, d+4.6, mt), [prim(m, circ(0, 0, 4.4, 28), 0, 3.4, mt, W(x+a*(7 if a > 0 else 10.4)*1.0 if a > 0 else x-10.4, d, h), 1, 'x') for a in (-1, 1)])
    for i in range(3): tee(GX[i], dS, fz)
    tee(cS, dS, fz); tee(cS, dS2, fz+2.5); [tee(GX[i], dR, -1) for i in (1, 2, 3)]; [tee(CX[i]+t*10.3, dR, -1) for i, t in ((0, 1), (1, -1))]; nut(k2, -xc, YR-17, 0, -1, 6.4); nut(k2, xc, YR-17, 0, -1, 6.4)
    c.part(C, 'Copper tees and elbows', m, .4, 'Split and join the flow so every chip gets fresh, cool liquid.'); c.part(C, 'Pipe nuts', k2, .15, 'Hold the pipes to the plates.')
    return c
