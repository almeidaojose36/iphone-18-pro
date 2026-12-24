"""NVLink switch tray. The front is traced from the rack's front photo (6x crop), the inside follows the tray in the exploded rack photo."""
from common import *
import tray as tr
from tray import YF, YR, H, LX, LD, cage
SR = 600/290; XR = lambda c: (c/6+385-512)*SR; ZR = lambda c: (393.5-c)/6*SR
SW = 233
FRONT = ('Front plate', 'Champagne trim', 'Black end caps', 'Link cages', 'Cage contacts', 'Management ports', 'Status lights')
def poly_(P): return Polygon([(XR(x), ZR(y)) for x, y in P])
def switch():
    c = Comp('SWITCH', 'NVLink switch tray'); N = 'Lid'; c.group(N, (0, 0, 380), 0, .7, ghost=True, rot=FLAT); c.groups[N]['shell'] = 1; C = 'Liquid cooling'; c.group(C, (0, 0, 265), .06, .85, rot=FLAT); G = 'Switch board'; c.group(G, (0, 0, 130), .2, .95, rot=FLAT); T = 'Chassis'; c.group(T); F = 'Front panel'; c.group(F, (0, -90, 0), .3, 1); V = 'Rear connections'; c.group(V, (0, 90, 0), .3, 1)
    w = 215.5; tr.lid(c, N); tr.chassis(c, T); tr.slides(c, T, w); tr.rear_panel(c, V)
    # ---- front
    cg = [rect(XR(a), ZR(439), XR(e), ZR(346)) for a, e in ((489, 751), (773, 1034))]; rj = [rect(XR(a), ZR(441), XR(e), ZR(394)) for a, e in ((386, 449), (1074, 1133))]; cu = unary_union(cg+rj); b = B(); full = rect(XR(66), -H, XR(1458), H); lo = poly_([(66, 335), (228, 387), (446, 387), (498, 341), (1026, 341), (1084, 387), (1290, 387), (1458, 335), (1458, 470), (66, 470)]).intersection(full)
    b.prism(lo.difference(cu), YF-6, YF+2, 'blk2'); b.prism(full.difference(lo).difference(cu), YF-1, YF+2, 'blk'); b.prism(full.difference(cu.buffer(1)), YF+2, YF+3, 'black'); c.part(F, 'Front plate', b, .3, 'Same width as the compute trays, so every tray slides on the same rails.')
    b = B(); b.prism(poly_([(66, 325), (130, 325), (236, 374), (440, 374), (492, 328), (1032, 328), (1088, 374), (1283, 374), (1394, 325), (1458, 325), (1458, 333), (1290, 385), (1082, 385), (1026, 340), (498, 340), (446, 385), (228, 385), (66, 333)]), YF-9, YF, 'champ'); c.part(F, 'Champagne trim', b, .7, 'The metal line tells you at a glance that this is a switch tray.')
    b = B()
    for sx in (-1, 1): Vv = [(sx*abs(XR(x)), YF-6-h, ZR(y)) for x, y, h in ((66, 336, 0), (226, 392, 17), (84, 462, 0), (66, 462, 0), (66, 400, 13))]; solidface(b, Vv, [(0, 4, 1), (4, 3, 2), (4, 2, 1)], [0, 1, 2, 3, 4], YF-5.9, 'blk2')
    c.part(F, 'Black end caps', b, .3, 'Faceted like the compute trays, in black.', recalc=True, smooth=12, ang=12)
    b, q = B(), B(); [cage(b, q, g.bounds[0], g.bounds[2], g.bounds[1], g.bounds[3], YF-6.5, 4, False) for g in cg]; c.part(F, 'Link cages', b, .1, 'Sockets for management and optical links.', seg=1); c.part(F, 'Cage contacts', q, 0)
    b = B()
    for g in rj: x0, z0, x1, z1 = g.bounds; o = unary_union([rect(x0+2.4, z0+2, x1-2.4, z1-4.6), rect(x0+6, z1-5, x1-6, z1-1.8)]); b.prism(g.difference(o), YF-6.8, YF+8, 'cagef'); b.prism(g, YF+7, YF+8, 'black'); [b.box(x0+4+i*1.3, x0+4.6+i*1.3, YF-3, YF+7, z0+2.1, z0+2.8, 'gold') for i in range(8)]
    c.part(F, 'Management ports', b, .1); b = B(); [b.box(XR(x)-.8, XR(x)+.8, YF-6.3, YF-6, ZR(429)-.7, ZR(429)+.7, 'gled') for x in (250, 262, 274, 286, 298, 326, 338, 1176, 1192, 1208, 1222, 1238, 1254, 1270)]; c.part(F, 'Status lights', b, 0, 'Green means the link is up.')
    # ---- board
    Y = 18.; bd = rrect(-204, YF+22, 204, YR-14, 2); bx = bd.bounds; TH = dict(base=(18, 40, 32), pour=(22, 48, 39), tr=(30, 62, 50), via=(110, 100, 66), silk=(160, 168, 160)); CZ = 10; bus = [([(-110+i*73, CZ+60), (-110+i*73, 200)], 60, .9) for i in range(4)]+[([(-60, CZ-60), (-60, -180)], 50, 1), ([(60, CZ-60), (60, -180)], 50, 1)]
    im = art(*bx, TH, 51, 5, bus, [], [(-190, -120, 3.4, 'NVLINK SWITCH')], 240, 120); mat('swb', 'Switch board', TH['base'], 0, .42, coat=.12, tex=img('switchboard_art', im), uv=lambda p, n: ((p[0]-bx[0])/(bx[2]-bx[0]), (p[2]-bx[1])/(bx[3]-bx[1]))); b = B(); b.prism(bd, Y, Y+.4, 'swb'); b.prism(bd.buffer(-.03), Y+.4, Y+2, 'fr4g'); c.part(G, 'Switch board', b, 0, 'Routes traffic so any GPU in the rack can talk to any other.')
    b, k, Q, used = B(), B(), [], []; CHX = (-135, -45, 45, 135)
    for x in CHX: b.prism(rrect(x-34, CZ-34, x+34, CZ+34, 1.5), Y-2.4, Y-.5, 'subst'); b.prism(outline(rrect(x-33.5, CZ-33.5, x+33.5, CZ+33.5, 1.4), 4), Y-4, Y-2.4, 'nickel'); b.prism(rrect(x-15, CZ-13, x+15, CZ+13, .4), Y-3.8, Y-2.4, 'die2'); used.append(rect(x-40, CZ-46, x+40, CZ+46)); [smd(k, x-26+i*1.6, CZ+s_*20, .4, .7, Y-2.9, Y-2.4, 'ceramic') for i in range(33) for s_ in (-1, 1)]
    c.part(G, 'NVLink switch chips', b, .12, 'The chips that connect all 72 GPUs to each other. Positions are illustrative.')
    b = B()
    for x in (-160, 160):
        for z in (-116,): b.box(x-38, x+38, Y-4, Y-1, z-34, z+34, 'anod'); [b.box(x-38+i*3.2, x-36.8+i*3.2, Y-32, Y-4, z-34, z+34, 'anod') for i in range(24)]; used.append(rect(x-39, z-35, x+39, z+35))
    x, z = 150, 130; b.box(x-44, x+44, Y-4, Y-1, z-30, z+30, 'anod'); [b.box(x-44, x+44, Y-30, Y-4, z-30+i*3.2, z-28.8+i*3.2, 'anod') for i in range(19)]; used.append(rect(x-45, z-31, x+45, z+31)); c.part(G, 'Black heatsinks', b, .1, 'Real fins over the power stages.', seg=1)
    b = B(); b.box(-190, -86, Y-34, Y-1, 100, 168, 'cagef'); used.append(rect(-192, 98, -84, 170)); [b.box(-186+i*9, -181+i*9, Y-30, Y-6, 99.6, 100, 'black') for i in range(11)]; [screw(b, x_, Y-34, z_, 2.2, 'steel') for x_ in (-184, -92) for z_ in (106, 162)]; c.part(G, 'Power module', b, .5, 'Turns the bus bar supply into the lower voltages on the board. Illustrative.')
    b, h = B(), B()
    for f in (-1, 1):
        for i in range(4): a = f*(24+i*46); a, e = min(a, a+f*40), max(a, a+f*40); b.box(a, e, Y-34, Y, 190, 214, 'black'); used.append(rect(a-1, 180, e+1, 216)); [wire(h, [(a+2+j*3.3, Y-6-m*5, 190.5), (a+2+j*3.3, Y-7-m*5, 184), (a+2+j*3.3, Y, 181-m*.0)], .7, 'wirecu', 6, 6) for j in range(12) for m in range(5)]
    c.part(G, 'NVLink headers', b, .3, 'Carry the GPU links to the rear connectors.'); c.part(G, 'Header strands', h, 0); b = B(); cb = B(); cols = ('wblue', 'wgreen', 'ydisc', 'silk')
    for i in range(16):
        x = -112+i*15; b.box(x-5.6, x+5.6, Y-9, Y, -172, -160, 'black'); used.append(rect(x-6, YF+22, x+6, -159)); gx = (cg[i//8].bounds[0]+(i % 8+.5)*(cg[i//8].bounds[2]-cg[i//8].bounds[0])/8); [wire(cb, [(x-3+j*2, Y-9, -166), (x-3+j*2, Y-19, -178), (gx-2+j*1.3, Y-20, YF+44), (gx-2+j*1.3, Y-16, YF+30)], .75, cols[(i+j) % 4], 6, 8) for j in range(4)]
    c.part(G, 'Front link headers', b, .2, 'Join the front sockets to the board.', seg=1); c.part(G, 'Front link cables', cb, 0, 'Colour coded, as in the exploded rack photo.')
    for x, z, ce, h_ in ((0, -110, 7, 11), (-60, -112, 2, 8), (60, -112, 3, 8), (0, 118, 15, 10), (-40, 120, 4, 6), (48, 120, 0, 5)): chipset(k, Q, x-h_, x+h_, z-h_, z+h_, Y, ce)
    for x in CHX: [chokes(k, Q, x-26+i*10.4, CZ+d, 4, Y, 5, 10) for i in range(6) for d in (-54, 54)]
    used += [rect(q[0]-3, q[2]-3, q[1]+3, q[3]+3) for q in Q]; s = Parts(Y, bd.buffer(-2), used); [s.ring(q) for q in Q if q[6] != 10]; [s.rows(x, CZ+d, 30, 2, 1.8, 2.2, .45, .8) for x in CHX for d in (-64, 64)]; s.cells(4, 700, bx)
    c.part(G, 'Chips and coils', k, 0, 'Control chips and power coils.'); c.part(G, 'Small parts', s.k, 0); marks(c, G, 'Chip markings', Q, 'Example markings.')
    # ---- cooling
    b, k, m, n = B(), B(), B(), B(); p = Y-4.15
    for x in CHX:
        b.box(x-16, x+16, p-1.4, p, CZ-14, CZ+14, 'cumill2'); b.prism(cham(x-39, CZ-45, x+39, CZ+45, 5), p-5, p-1.4, 'cumill2'); b.prism(rrect(x-24, CZ-28, x+24, CZ+28, 3), p-8, p-5, 'plate'); b.prism(outline(rrect(x-28, CZ-32, x+28, CZ+32, 4), 2.2), p-6, p-5, 'cumill2')
        [post(k, x+a*33, p-5, CZ+e*39, 3.4, 10) for a in (-1, 1) for e in (-1, 1)]; [ringlathe(k, [(.01, 0), (6, 0), (6, 1.6), (5, 2.2), (5, 8), (5.6, 8.6), (5.6, 10.4), (.01, 11)], 'nickel', (x, p-8, CZ+a*20), -1, 32) for a in (-1, 1)]
    c.part(C, 'Switch cold plates', b, .4, 'Copper base with a nickel cover, one per switch chip.'); c.part(C, 'Plate posts and fittings', k, 0, recalc=True)
    f = -p+8+7; r = 3.8; tb = lambda nm, P, mt, note, rr=10: c.tube(C, nm, bent([W(*q) for q in P], rr), r, mt, note, res=8); zS, zR = CZ+80, CZ-80; x0, x1 = CHX[0], CHX[3]
    tb('Supply pipe', [(-188, YR-1, 0), (-188, YR-26, 0), (-199, YR-60, 0), (-203, zS+22, 6), (-203, zS, f+5), (x1-9, zS, f+5), (x1, zS, f+5), (x1, CZ+22, f)], 'steel', 'Cool liquid in.'); tb('Return pipe', [(x0, CZ-22, f), (x0, zR, f+2), (x0+9, zR, f+2), (207, zR, f+2), (207, YR-60, 0), (188, YR-30, 0), (188, YR-1, 0)], 'copper', 'Warm liquid out.')
    for i in range(4):
        if i < 3: tb(f'Chip {i+1} supply', [(CHX[i], zS, f+5), (CHX[i], CZ+22, f)], 'steel', 'Cool liquid in.'); m.box(CHX[i]-7, CHX[i]+7, -f-9.6, -f-.4, zS-4.6, zS+4.6, 'cu')
        if i: tb(f'Chip {i+1} return', [(CHX[i], CZ-22, f), (CHX[i], zR, f+2)], 'copper', 'Warm liquid out.'); m.box(CHX[i]-7, CHX[i]+7, -f-6.6, -f+2.6, zR-4.6, zR+4.6, 'cu')
        nut(n, CHX[i], CZ+26, f+.6, 1); nut(n, CHX[i], CZ-32, f, -1)
    nut(n, -188, YR-17, 0, -1, 6.4); nut(n, 188, YR-17, 0, -1, 6.4); c.part(C, 'Copper tees', m, .5, 'Split and join the flow.'); c.part(C, 'Pipe nuts', n, .15)
    return c

def bezel():
    """champagne front that the compute trays wear in the rack photos, read from the 6x crop (row centre y = 247.5)"""
    c = Comp('BEZEL', 'Compute tray front bezel'); g = 'Bezel'; c.group(g, (0, -40, 0)); g2 = 'Mesh and latches'; c.group(g2, (0, -100, 0)); Zb = lambda q: (247.5-q)/6*SR; P = lambda L_: Polygon([(XR(x), Zb(y)) for x, y in L_]); y = YF
    mesh = P([(226, 245), (268, 199), (1256, 199), (1298, 245), (1262, 274), (1112, 274), (1004, 274), (988, 298), (534, 298), (518, 274), (408, 274), (256, 274)]); X0, X1, HH = XR(66), XR(1458), 23.6
    b = B(); body = rect(XR(262), -HH, XR(1262), HH).difference(mesh); b.prism(body, y-22, y-6, 'champ'); b.prism(rect(X0+1, -HH, X1-1, HH), y-3, y-.6, 'blk2')
    for sx in (-1, 1):
        q = lambda x, z, h: (sx*abs(XR(x)), y-h, z); Vv = [q(66, HH, 13), q(290, HH, 22), q(268, Zb(199), 22), q(226, Zb(245), 35), q(256, Zb(274), 22), q(262, -HH, 22), q(66, -HH, 13)]; solidface(b, Vv, [(0, 3, 1), (1, 3, 2), (0, 6, 3), (6, 5, 3), (5, 4, 3)], list(range(7)), y-1, 'champ')
    c.part(g, 'Champagne bezel', b, .5, 'The faceted front every compute tray wears in the rack.', recalc=True, smooth=12, ang=12); b = B(); hexmesh(b, mesh, 5.0, y-18, 'champ2', .43); b.prism(mesh.buffer(3), y-8, y-7.6, 'black'); c.part(g2, 'Bezel mesh', b, 0, 'Hexagonal holes let air reach the parts that are not liquid cooled.')
    b, k = B(), B()
    for sx in (-1, 1):
        fx = lambda L_: affinity.scale(P(L_), sx*-1, 1, origin=(0, 0)); b.prism(fx([(192, 312), (212, 297), (264, 297), (276, 290), (400, 290), (412, 278), (512, 278), (522, 288), (520, 312)]), y-27, y-10, 'blk2'); b.prism(fx([(410, 280), (512, 280), (518, 288), (512, 298), (410, 298)]), y-31, y-27, 'blk'); [k.prism(fx([(x, 281), (x+w_, 281), (x+w_, 288), (x, 288)]), y-24, y-20, 'cagef') for x, w_ in ((276, 34), (316, 30), (352, 14), (372, 18))]
    c.part(g2, 'Release latches', b, .6, 'Press to free the tray.'); c.part(g2, 'Label plates', k, .15, 'Identification tabs.')
    return c
