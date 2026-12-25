"""Rear of the 2U motherboard tray, traced from the port figure in NVIDIA's DGX B200 user guide (dgx-b200-port-view.png, 919 px wide).
OSFP module (four cages), BlueField-3 card (slots 1 and 2), 100 Gb card (slot 3) and the tray panel with the management ports. Faces look towards -Y, bodies run towards +Y."""
from common import *
K = .5755                                                 # millimetres per figure pixel
TX = lambda u: (u-457)*K
TZ = lambda v: (196-v)*K
def R(u0, v0, u1, v1, r=0): return rrect(TX(u0), TZ(v1), TX(u1), TZ(v0), r) if r else rect(TX(u0), TZ(v1), TX(u1), TZ(v0))
SLOT = {1: (206.5, 183), 2: (665.5, 183), 3: (206.5, 148), 4: (665.5, 148), 5: (206.5, 219.5), 6: (665.5, 219.5)}      # centres of the card brackets in the figure
OSF = (452.5, 171)
def org(c): return TX(c[0]), TZ(c[1])
def shift(g, c): x, z = org(c); return affinity.translate(g, -x, -z)
def text(b, s, x, z, h, y, m='print'):
    """raised print, readable from -Y, centred on x, z"""
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = s; cu.size = h*1.38; cu.resolution_u = 4; cu.align_x = 'CENTER'; o = bpy.data.objects.new('t', cu); me = o.to_mesh(); V = [(v.co.x, v.co.y) for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]
    if V: b.add([(x+p, y, z+q-h*.5) for p, q in V], [f if Polygon([V[i] for i in f]).exterior.is_ccw else f[::-1] for f in F], m)
    o.to_mesh_clear(); bpy.data.objects.remove(o); bpy.data.curves.remove(cu)
def rj45(b, q, deep=20):
    """network socket: metal shield, stepped plastic opening, eight contacts, two lights"""
    x0, z0, x1, z1 = q.bounds; b.prism(q.buffer(.8, join_style=2).difference(q), -.6, deep, 'cagef'); b.prism(q, deep-1, deep, 'black'); b.box(x0, x1, .4, deep-1, z1-2.4, z1, 'black'); [b.box(*sorted((x, x+s*2.4)), .4, deep-1, z0, z1-2.4, 'black') for x, s in ((x0, 1), (x1, -1))]
    n = (x1-x0-5.6)/8; [b.box(x0+2.9+i*n, x0+2.9+i*n+.5, 2, deep-6, z1-3, z1-2.5, 'gold') for i in range(8)]; [b.box(x-1.1, x+1.1, .1, .5, z1-1.8, z1-.6, kk) for x, kk in ((x0+2, 'aled'), (x1-2, 'gled'))]
def cage(b, k, q, deep, wall=.45, lip=True):
    """transceiver cage: folded steel tube, dark throat, contact tongue"""
    x0, z0, x1, z1 = q.bounds; b.prism(q.difference(q.buffer(-wall, join_style=2)), -1.4, deep, 'cagef'); i = q.buffer(-wall); k.prism(i, deep*.72, deep*.72+1, 'black'); zc = (z0+z1)/2-.6; k.box(x0+2.4, x1-2.4, 15, deep*.72, zc-.8, zc+.8, 'black'); n = int((x1-x0-6)/1.1); [k.box(x0+3+j*1.1, x0+3.6+j*1.1, 14.9, 28, zc+s*.8-.08, zc+s*.8+.08, 'gold') for j in range(n) for s in (-1, 1)]
    if lip: [b.box(x0+a*(x1-x0)-1, x0+a*(x1-x0)+1, -1.7, 5, z+s*.05-.2, z+s*.05+.2, 'steel') for a in (.25, .5, .75) for z, s in ((z1+.2, 1), (z0-.2, -1))]
def bracket(b, c, holes, k0=103, k1=310, v0=None, v1=None):
    """card bracket with its latch tab on the left"""
    pl = R(k0, v0, k1, v1, .8); sheet(b, shift(pl, c).difference(holes), 0, 1.1, 'psuface'); t = shift(R(k0+1, v0+1, k0+23, v1-1, .6), c); b.prism(t, -1.1, 0, 'psuface'); h = shift(R(k0+11.5, v0+3, k0+20.5, v1-3), c); x0, z0, x1, z1 = h.bounds; b.box(x0, x1, -1.5, -1.05, z0, z1, 'steel'); [b.box(x0+1, x1, -1.7, -1.05, *sorted((z, z+s*1)), 'dark') for z, s in ((z0, 1), (z1, -1))]; zc = (z0+z1)/2; x = TX(k0+6)-org(c)[0]; [b.cyl((x, -1.12, zc+j*4.3), 1.35, -1.0, 'dark', n=14) for j in (-1, 0, 1)]
def card(c, F, G, spec, seed, bluefield):
    """circuit board with cages, edge connector and cooling plate, lying flat behind its bracket"""
    o, cg, rj, Y = spec['c'], [shift(R(*q), spec['c']) for q in spec['cages']], spec.get('rj'), spec['Y']; x0, x1 = -51, 57; deep = 168 if bluefield else 128; b, k = B(), B()
    for q in cg: cage(b, k, q, 52)
    c.part('Port cages', 'QSFP112 cages' if bluefield else 'QSFP cages', b, 0, 'Two cages for optical transceivers or copper cables. Port 2 is on the left, port 1 on the right.'); c.part('Port cages', 'Port contacts', k, 0)
    bx = (x0, 3, x1, deep); nm = 'BLUEFIELD-3 DPU' if bluefield else '100 GbE'; im = [art(*bx, GREEN, s, 8, [([(x, 58), (x, 80), (x*.6, 94)], 12, 1.) for x in (36, 12)], [[(-24, 70), (40, 70), (40, 116), (-24, 116)]], [(x0+12, deep-3, 3, nm)], 130, 70) for s in (seed, seed+1)]; key = 'bfpcb' if bluefield else 'nicpcb'; board_mat(key, nm+' board', *bx, *im, GREEN['base'])
    b = B(); b.prism(rect(*bx).difference(rect(x0, 96, x0+8, 99)), Y, Y+1.6, key); c.part(G, 'Card circuit board', b, 0, 'A small computer of its own: it moves, encrypts and checks network data so the main processors do not have to.' if bluefield else 'Ethernet card for managing the server over the network.')
    b = B(); [b.box(x0+.2, x0+6.5, y0, y1, 34+i*2, 35.2+i*2, 'gold') for i in range(62 if bluefield else 44) if not 29 <= i <= 33 and 34+i*2 < deep-6 for y0, y1 in ((Y-.06, Y), (Y+1.6, Y+1.66))]; c.part(G, 'PCIe edge contacts', b, 0, 'Plug sideways into the slot of the tray.')
    b, Q, L_ = B(), [], B(); used = [rect(x0+9, 3, x1, 58), rect(x0, 3, x0+9, deep)]; h = 17 if bluefield else 13; zc = 92; b.prism(rrect(4-h, zc-h-4, 12+h, zc+h+4, 1), Y-1.6, Y, 'subst'); b.prism(rrect(8-h, zc-h, 8+h, zc+h, 1), Y-3.4, Y-1.6, 'nickel'); used.append(rect(2-h, zc-h-6, h+14, zc+h+6))
    M_ = [(-44+i*13, -33+i*13, 128, 139, 8) for i in range(6)]+[(30, 41, 70+i*14, 81+i*14, 8) for i in range(3)] if bluefield else [(-44, -34, 82, 92, 5), (28, 36, 84, 92, 4)]
    for a, e, f, g, ce in [(6-e, 6-a, f, g, ce) for a, e, f, g, ce in M_+[(-46, -38, 66, 74, 6)]]: chipset(b, Q, a, e, f, g, Y, ce); used.append(rect(a-2, f-2, e+2, g+2))
    for i in range(5 if bluefield else 3): x, z = 46-i*13, deep-14; chokes(L_, Q, x, z, 4.2, Y, 4.6); used.append(rect(x-6, z-6, x+6, z+6))
    P = Parts(Y, rect(*bx).buffer(-2), used); [P.ring(q) for q in Q if q[6] not in (10, 11)]; P.cells(seed, 170, (x0+10, 60, x1-2, deep-3)); b.join(P.k); c.part(G, 'Power coils', L_, .2); c.part(G, 'Card chips and small parts', b, 0, 'The network processor with its memory. Layout is illustrative.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    b = B(); H = 'Cooling plate'
    if bluefield:                                          # low flat cover over the whole card, as in NVIDIA's network figure
        pl = rrect(x0+9, 54, x1-1, deep-2, 1.5).difference(unary_union([rect(36, 54, x1-1, 78), rect(x0+9, deep-26, -22, deep-2)])); sheet(b, pl, Y-9.4, Y-7.4, 'alu'); [b.box(x-.4, x+.4, Y-11.6, Y-9.4, 82, deep-30, 'alu') for x in np.arange(-19, 33, 2.6)]; b.prism(rect(8-h, zc-h, 8+h, zc+h), Y-7.4, Y-3.5, 'alu'); [screw(b, x, Y-9.4, z, 1.8, 'steel') for x, z in ((52, 84), (52, deep-8), (-36, 60), (-16, deep-8), (-36, 120))]
    else: b.box(4-h, 12+h, Y-5, Y-3.5, zc-h-4, zc+h+4, 'black_metal'); [b.box(4-h+i*2.4, 4.8-h+i*2.4, Y-11, Y-5, zc-h-4, zc+h+4, 'black_metal') for i in range(int((2*h+8)/2.4)+1)]
    c.part(H, 'Card heatsink', b, .1, 'Spreads the heat of the network processor into the passing air.')
SPEC = {1: dict(c=SLOT[1], cages=[(165, 173.5, 200.5, 191), (203.5, 173.5, 239, 191)], rj=(269.5, 174, 300.5, 193), Y=4.9), 3: dict(c=SLOT[3], cages=[(166, 137, 201, 153.5), (202.5, 137, 237.5, 153.5)], Y=3.4)}
def net():
    c = Comp('NET', 'BlueField-3 card'); F, G, s = 'Card bracket', 'Card board', SPEC[1]; o = s['c']; c.group(F, (0, -70, 0), 0, .6); c.group('Port cages', (0, -30, 0), .1, .7); c.group(G, rot=FLAT); c.group('Cooling plate', (0, 0, 46), .1, .85, rot=FLAT)
    sq = lambda U, W_, w, h: [R(u-w/2, v-h/2, u+w/2, v+h/2) for u in U for v in W_]; H = sq((141, 150.3, 159.5), (184.8, 192.3), 6.8, 4.6)+sq((141,), (177.4,), 6.8, 4.6)+sq((150.3, 159.5), (178.8,), 6.8, 1.6)+sq((243.5, 252.5, 261.5), (186,), 6.6, 2.8)+sq((243.5, 252.5, 261.5), (192.5,), 6.6, 4.8)+sq((305.6,), (178.3, 185, 191.7), 5.6, 3.2)
    b = B(); bracket(b, o, shift(unary_union([R(*q) for q in s['cages']]+[R(*s['rj'])]+H), o), 103, 310, 171.5, 196.3); c.part(F, 'Card bracket', b, 0, 'Steel plate that holds the card in its slot.')
    b = B(); [b.cyl((TX(u)-org(o)[0], -.5, TZ(178)-org(o)[1]), 1.9, .4, 'nickel', n=20) for u in (249.3, 261)]; [b.box(TX(u)-org(o)[0]-.5, TX(u)-org(o)[0]+.5, -.1, .05, TZ(v)-org(o)[1]-.5, TZ(v)-org(o)[1]+.5, k) for u in (243.4, 255.2) for v, k in ((175.4, 'gled'), (180.8, 'aled' if u > 250 else 'gled'))]; c.part(F, 'Round sockets and lights', b, 0, 'Small round sockets and link lights, as drawn in the guide. The function of the round sockets is not stated.')
    card(c, F, G, s, 21, True); b = B(); q = shift(R(*s['rj']), o).buffer(-1.5); rj45(b, q, 17); x0, z0, x1, z1 = q.buffer(1.4).bounds; b.prism(q.buffer(1.45, join_style=2).difference(q.buffer(.75, join_style=2)), -.5, 1, 'cagef'); c.part('Port cages', 'Card management socket', b, 0, 'RJ45 socket for managing the card itself.'); return c
def nic():
    c = Comp('NIC', '100 Gb Ethernet card'); F, G, s = 'Card bracket', 'Card board', SPEC[3]; o = s['c']; c.group(F, (0, -70, 0), 0, .6); c.group('Port cages', (0, -30, 0), .1, .7); c.group(G, rot=FLAT); c.group('Cooling plate', (0, 0, 46), .1, .85, rot=FLAT)
    H = [R(u-2.8, v-h/2, u+2.8, v+h/2) for u in [133.4, 142.2, 151, 159.8]+[244+i*8.75 for i in range(8)] for v, h in ((142.6, 7), (153, 7.6))]+[R(u-2.5, 156, u+2.5, 160) for u in [168.5+i*8.7 for i in range(4)]+[206+i*8.7 for i in range(4)]]
    b = B(); bracket(b, o, shift(unary_union([R(*q) for q in s['cages']]+H), o), 103, 310, 135, 161.2); c.part(F, 'Card bracket', b, 0, 'Steel plate that holds the card in its slot.'); card(c, F, G, s, 31, False); return c

def m2c():
    """slot 4: carrier for the two boot drives. The plain back of the board faces up and the drives hang underneath, as in the tray figure"""
    c = Comp('M2C', 'Boot drive carrier'); F, G, D = 'Card bracket', 'Carrier board', 'Boot drives'; c.group(F, (0, -70, 0), 0, .6); c.group(G, rot=FLAT); c.group(D, (0, 0, -42), .1, .8, rot=FLAT); u, v = o = SLOT[4]; Y, t = -2., 1.5; V = Y+t
    b = B(); bracket(b, o, hexes(shift(R(u-77, v-11, u+101, v+11), o), 3.4, .4), u-103.3, u+103.3, v-13, v+13); c.part(F, 'Card bracket', b, 0, 'Perforated, because no port is needed here.')
    pl = rrect(-46, 2, 54, 152, 1).union(rect(-51, 42, -45, 98)); DX = (-17, 27); PZ = (21, 41); hl = [(x, z) for x in DX for z in PZ]+[(-34, 144), (46, 144)]; bx = (-51, 2, 54, 152)
    im = [art(*bx, GREEN, 91, 8, [], [], [(-40, 12, 2.6, 'BOOT DRIVE CARRIER')], 0, 0), art(*bx, GREEN, 92, 8, [([(x, 104), (x, 122), (-44, 122)], 8, 1.) for x in DX], [], [], 60, 40)]; board_mat('m2pcb', 'Boot carrier board', *bx, *im, GREEN['base'])
    b = B(); b.prism(pl.difference(unary_union([circ(*q, 1.7, 14) for q in hl])), Y, V, 'm2pcb'); c.part(G, 'Carrier board', b, 0, 'The plain back faces up. The drives are fixed to the underside.')
    b = B(); [b.box(-50.8, -45.2, y0, y1, 44+i*2, 45.2+i*2, 'gold') for i in range(26) for y0, y1 in ((Y-.06, Y), (V, V+.06))]; c.part(G, 'PCIe edge contacts', b, 0, 'Plug sideways into the riser that slots 2 and 4 share.')
    b = B(); [screw(b, x, Y, z, 2.7, 'steel') for x, z in hl]; [ringlathe(b, [(.01, 0), (2.6, 0), (2.6, 2.2), (.01, 2.2)], 'brass', (x, V, z), 1, 6) for x, z in hl[:4]]; c.part(G, 'Standoffs and screws', b, 0, 'The second pair of standoffs fits shorter drives.', recalc=True)
    b, k, P = B(), B(), Parts(0, rect(-40, 112, 50, 148), []); [k.box(x-11, x+11, V, V+4.2, 99, 107, 'black') for x in DX]; e = B(); [chipset(e, [], x-3, x+3, 116, 122, 0, 6) for x in (-30, 5, 40)]; P.cells(8, 40, (-38, 126, 48, 146)); e.join(P.k); k.join(e, Matrix.Translation((0, V, 262)) @ Matrix.Rotation(pi, 4, 'X')); c.part(G, 'Drive sockets and small parts', k, 0, 'M.2 sockets. Small-part layout is illustrative.')
    y = V+2.2; q = B()
    for x in DX:
        b.prism(rect(x-11, 19, x+11, 100).difference(circ(x, 19.6, 2, 14)), y, y+.8, 'pcbk'); [b.box(x-8, x+8, y+.8, y+2.1, z, z+17, 'chip') for z in (27, 46)]; b.box(x-7, x+7, y+.8, y+2.1, 80, 94, 'nickel'); b.box(x-8, x+8, y+.8, y+2., 67, 76, 'chip'); b.prism(rect(x-9.6, 29, x+9.6, 64), y+2.14, y+2.2, 'sticker'); [b.box(x-9+i*1.1, x-8.4+i*1.1, y+.8, y+.86, 97, 99, 'gold') for i in range(17)]
        e = B(); text(e, '1.92 TB', x, 0, 4, 0, 'inkd'); text(e, 'M.2 NVMe', x, -7, 2.6, 0, 'inkd'); text(e, 'BOOT DRIVE', x, 6.4, 2.2, 0, 'inkd'); q.join(e, Matrix.Translation((0, y+2.24, 46.5)) @ Matrix.Rotation(pi, 4, 'X'))
        ringlathe(q, [(.01, 0), (2.7, 0), (2.7, 1.2), (.01, 1.2)], 'steel', (x, y+.8, 21), 1, 16)
    c.part(D, 'M.2 boot drives', b, 0, 'Two 1.92 TB NVMe drives hold the operating system. Two, so one can fail without taking the server down.'); c.part(D, 'Drive labels and screws', q, 0, 'Label design is illustrative.'); return c

CAG = [(375.3, 177, 416.3, 196.6), (417.3, 177, 458.3, 196.6), (464.6, 177, 505.4, 196.6), (506.3, 177, 547.2, 196.6)]
def osfp():
    c = Comp('OSFP', 'OSFP port module'); F, G, H = 'Module face', 'Carrier board', 'Cage heatsinks'; c.group(F, (0, -80, 0), 0, .6); c.group('Port cages', (0, 0, 0)); c.group(G, (0, 0, -40), .15, .9, rot=FLAT); c.group(H, (0, 0, 44), .1, .85, rot=FLAT); c.group('Tray'); o = OSF; ox, oz = org(o); T = lambda u, v: (TX(u)-ox, TZ(v)-oz)
    q4 = [shift(R(*q), o) for q in CAG]; pl = shift(R(354.5, 130.5, 550.5, 211.5, .8), o); dots = [circ(*T(u, v), 1.35, 12) for u, v in [(u, 205.5) for u in (376.5, 408, 416.7, 425.5, 449.8, 457.6, 465.4, 473.2, 497, 505.8, 514.6, 539.4)]+[(u, v) for u in (370.5,) for v in (139, 146, 153, 160, 174, 181, 188, 195)]]
    b = B(); sheet(b, pl.difference(unary_union(q4+dots+[hexes(shift(R(*q), o), 3.5, .4) for q in ((381, 134, 457, 173.5), (466, 134, 543, 173.5))])), 0, 1.2, 'psuface'); [b.box(*sorted((s*(pl.bounds[2]), s*(pl.bounds[2]-1))), 1.2, 12, pl.bounds[1], pl.bounds[3], 'psuface') for s in (-1, 1)]; c.part(F, 'Module face', b, 0, 'Carries the four OSFP cages, with vents above them.')
    b = B(); [text(b, f'OSFP{i+1}', *T(u, 205.6), 1.9, -.05, 'inkd') for i, u in enumerate((396.5, 437.5, 485, 526.8))]; [text(b, s, *T(u, 200.2), 1.6, -.05, 'inkd') for s, u in zip(('P1', 'P2')*4, (380, 411.5, 422, 453.7, 469, 500.5, 511, 542))]; c.part(F, 'Port names', b, 0, 'Each OSFP port carries two links, P1 and P2.')
    b = B(); [recess_screw(b, *(lambda p: (p[0], 0, p[1]))(T(361, v)), 1.5) for v in (148.5, 191.5)]; c.part(F, 'Module screws', b, 0, recalc=True)
    b, k = B(), B(); [cage(b, k, q, 96, .6) for q in q4]
    for q in q4: x0, z0, x1, z1 = q.bounds; k.box(x0+7, x1-7, 1, 10, z1-3.4, z1-1, 'cage'); k.box(x0+2, x1-2, 3, 20, z0+2.2, z0+3.2, 'cage')
    c.part('Port cages', 'OSFP cages', b, 0, 'Four cages, each for one 800 Gb/s transceiver. Each serves two ConnectX-7 cards at 400 Gb/s, eight links in all.'); c.part('Port cages', 'Port contacts', k, 0)
    z0, z1 = q4[0].bounds[1], q4[0].bounds[3]; b = B()
    for q in q4: a, e = q.bounds[0]+1.2, q.bounds[2]-1.2; b.box(a, e, -z1-3, -z1-.1, 14, 88, 'alu'); [b.box(a+i*2.35, a+.7+i*2.35, -z1-19, -z1-3, 14, 88, 'alu') for i in range(int((e-a)/2.35)+1)]
    c.part(H, 'Cage heatsinks', b, 0, 'Rest on the transceivers and carry their heat away.')
    Y = -z0+.3; bx = (-55.5, 4, 55.5, 150); im = [art(*bx, GREEN, s, 8, [([(x, 94), (x, 108), (x*.92, 124)], 16, .9) for x in (-41, -17, 10, 34)], [], [(-52, 148, 3, 'OSFP CARRIER BOARD')], 90, 60) for s in (41, 42)]; board_mat('osfppcb', 'OSFP carrier board', *bx, *im, GREEN['base']); b = B(); b.prism(rect(*bx), Y, Y+1.6, 'osfppcb'); c.part(G, 'OSFP carrier board', b, 0, 'Links the four cages to the DensiLink cables that lead to the ConnectX-7 network modules.')
    b, Q, L_ = B(), [], B(); used = [rect(-56, 4, 56, 98)]
    for x in (-42, -16, 10, 36): b.prism(rrect(x-9, 122, x+9, 134, .8), Y-6.5, Y, 'black'); b.box(x-7.6, x+7.6, Y-6.7, Y-6.5, 123.4, 132.6, 'cagef'); [b.box(x-7+i*1.2, x-6.4+i*1.2, Y-6.9, Y-6.7, 125, 131, 'gold') for i in range(12)]; [b.box(*sorted((x+s*9, x+s*10.4)), Y-8, Y, 125, 131, 'steel') for s in (-1, 1)]; used.append(rect(x-12, 120, x+12, 136))
    for x, z, ce in ((-29, 108, 2), (0, 108, 4), (26, 108, 5)): chipset(b, Q, x-4, x+4, z-4, z+4, Y, ce); used.append(rect(x-6, z-6, x+6, z+6))
    for x in (-44, 44): chokes(L_, Q, x, 108, 4.2, Y, 4.6); used.append(rect(x-6, 102, x+6, 114))
    P = Parts(Y, rect(*bx).buffer(-2), used); [P.ring(q) for q in Q if q[6] not in (10, 11)]; P.cells(6, 160, (-53, 98, 53, 148)); b.join(P.k); c.part(G, 'Power coils', L_, .2); c.part(G, 'Cable connectors and small parts', b, 0, 'Four connectors for the internal DensiLink cables. Their exact place is illustrative.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    b = B(); x1, zb = pl.bounds[2], pl.bounds[1]; b.box(-x1, x1, 1.2, 156, zb, zb+.9, 'galv'); [b.box(*sorted((s*x1, s*(x1-.9))), 12, 156, zb+.9, zb+20, 'galv') for s in (-1, 1)]; [ringlathe(b, [(.01, 0), (2.2, 0), (2.2, -Y-1.6-zb-.9), (.01, -Y-1.6-zb-.9)], 'nickel', (x, z, zb+.9), 1, 12, 'z') for x in (-50, 50) for z in (12, 142)]; c.part('Tray', 'Module bracket', b, .1, 'Steel bracket.'); return c

VG, SE = (274, 246), (688, 246.5)
def io():
    c = Comp('IO', 'Motherboard tray panel'); F, G = 'Panel face', 'Port board'; c.group(F, (0, -46, 0), 0, .7); c.group(G); dsub = lambda u, v, w, h: poly([(TX(u-w), TZ(v-h)), (TX(u+w), TZ(v-h)), (TX(u+w*.86), TZ(v+h)), (TX(u-w*.86), TZ(v+h))]).buffer(-.7).buffer(1.1); vg, se = dsub(*VG, 13.6, 7), dsub(*SE, 14.6, 7)
    usb = [R(u-11.2, 241.5, u+11.2, 250.8, .4) for u in (179.8, 215.3)]; r45 = [R(358.8, 230.5, 387, 252.5), R(394.5, 234, 425.3, 253)]; bt = [(441.7, 247, 4.7, 'nickel'), (479.3, 247.6, 3.8, 'lime'), (495.7, 247.6, 3.8, 'redb')]; cd = R(504.5, 227.5, 565, 255)
    ln = lambda us, vs: [(u, v) for u in us for v in vs]; ar = lambda a, n, p: [a+i*p for i in range(n)]
    D = [(u, v) for v in (166.6, 202) for a in (134.8, 595) for u in ar(a, 18, 8.72)+[a+168.2]]+ln(ar(98, 10, 7), (242.5, 254.5))+ln(ar(101.5, 9, 7), (248.5,))+ln((236.7, 309), (240.3, 247.3, 254.3))+ln((323, 332, 340.5, 349.5), (246, 254.5))+ln((334.3,), (153, 163, 202, 212, 221.5, 231))+ln((97.6,), (177.6, 184.7))+ln(ar(359.3, 11, 7), (217,))+ln(ar(499.3, 8, 7.95), (217,))+ln(ar(397.5, 5, 7), (223.5,))+ln((570.5, 579, 588, 597), (239, 247.8, 256.4))+ln(ar(608.5, 7, 7), (242.3, 254.7))+ln(ar(612, 6, 7), (248.6,))+ln(ar(726, 7, 7), (242.3,))+ln(ar(726, 15, 7), (254.7,))+ln(ar(722.5, 15, 7), (248.6,))+ln((817.5, 824.5), (212, 219, 226, 242.3))+ln((794.5,), (153, 163, 202, 212, 221.5, 231))+ln((820,), (192,))
    cut = [R(k-103.4, SLOT[i][1]-h, k+103.4+.2, SLOT[i][1]+h+.2) for i, h in ((1, 12.6), (2, 12.6), (3, 13.4), (4, 13.4), (5, 12.9), (6, 12.9)) for k in (SLOT[i][0],)]+[R(354, 130, 551, 212)]
    b = B(); sheet(b, rrect(TX(93.5), TZ(268), TX(820.5+6), TZ(124), .8).difference(unary_union(usb+r45+cut+[vg.buffer(-.3), se.buffer(-.3), cd.buffer(-.3)]+[circ(TX(u), TZ(v), r*K+.15, 24) for u, v, r, _ in bt]+[circ(TX(u), TZ(v), 1.38, 10) for u, v in D])), 0, 1.4, 'psuface')
    [b.box(TX(94), TX(826), 1.4, 9, *q, 'psuface') for q in ((TZ(124)-1, TZ(124)), (TZ(268), TZ(268)+1))]; c.part(F, 'Tray panel', b, 0, 'Rear of the motherboard tray. Port positions follow NVIDIA\'s user guide.')
    b = B()
    for i in (5, 6):                                       # perforated covers
        u, v = SLOT[i]; hh = 12.5; o = (u, v); e = B(); bracket(e, o, hexes(shift(R(u-77, v-hh+2, u+101, v+hh-2), o), 3.4, .4), u-103.3, u+103.3, v-hh, v+hh); b.join(e, Matrix.Translation((TX(u), 0, TZ(v))))
    c.part(F, 'Perforated slot covers', b, 0, 'Let air through.')
    b = B()
    for u in (334, 794.8):
        for v in (138.5, 183): x, z = TX(u), TZ(v); ringlathe(b, [(2.7, 0), (4.9, 0), (4.9, 3.4), (4.4, 3.9), (3., 3.9), (2.7, 3.4), (2.7, 0)], 'black_metal', (x, 0, z), -1, 28); screw(b, x, -1.6, z, 2.7, 'steel')
    for u in (443.2, 483.3): x, z = TX(u), TZ(226.3); b.prism(rrect(x-6.6, z-6, x+6.6, z+6, 1), -1.2, 0, 'psuface'); ringlathe(b, [(3.4, 0), (5.3, 0), (5.3, 4), (4.8, 4.5), (3.7, 4.5), (3.4, 4), (3.4, 0)], 'lime', (x, -1.2, z), -1, 32); screw(b, x, -3.4, z, 3.4, 'steel')
    c.part(F, 'Thumbscrews', b, 0, 'The green ones release the tray levers.', recalc=True)
    b = B(); [b.box(TX(u)-1.9, TX(u)+1.9, -4.6, -.05, TZ(268), TZ(216), 'psuface') for u in (459.4, 467.2)]; c.part(F, 'Tray levers', b, .4, 'Two levers push the tray home and pull it out again.')
    b = B(); [b.cyl((TX(u), -1.3, TZ(v)), r*K-.1, 5, m, n=32) for u, v, r, m in bt]; c.part(F, 'UID, power and BMC reset buttons', b, 0, 'UID lights up so you can find this server in a full rack. Green is power. Red restarts the management controller.', recalc=True)
    b = B(); x0, z0, x1, z1 = cd.bounds; b.prism(cd.buffer(-.4), -.5, 8, 'glassk'); w, h = 4.4, 8.6
    for i in range(4):
        x, z = x0+5.4+i*8, (z0+z1)/2; s = lambda a, e, f, g: b.box(x+a, x+e, -.56, -.5, z+f, z+g, 'segoff'); s(-w/2+.5, w/2-.5, h/2-.4, h/2+.4); s(-w/2+.5, w/2-.5, -.4, .4); s(-w/2+.5, w/2-.5, -h/2-.4, -h/2+.4); [s(a-.4, a+.4, f, f+h/2-1) for a in (-w/2, w/2) for f in (.5, -h/2+.5)]
    c.part(F, 'Code display', b, 0, 'Four digits that show start-up and fault codes. Shown switched off.')
    b = B(); [text(b, s, TX(u), TZ(v), h, -.05, 'inkd') for s, u, v, h in (('USB', 197.5, 256.8, 2.3), ('VGA', 250.5, 256.8, 2.3), ('BMC', 373, 258.6, 2.4), ('LAN', 410, 258.6, 2.4), ('UID', 441.5, 258.6, 2.4), ('PWR', 479, 258.6, 2.4), ('BMC', 495.6, 256.4, 1.6), ('RESET', 495.6, 260.4, 1.6), ('CODE DISPLAY', 534, 260.4, 2.1), ('COM', 688, 258.2, 2.1), ('3', 323.6, 156.5, 2.4), ('SLOT', 322.4, 166.5, 2.1), ('1', 323.6, 176.5, 2.4), ('4', 784.5, 156.5, 2.4), ('SLOT', 783.4, 166.5, 2.1), ('2', 784.5, 176.5, 2.4))]; [b.add([(TX(u-1.6), -.05, TZ(v)), (TX(u+1.6), -.05, TZ(v+2.2)), (TX(u+1.6), -.05, TZ(v-2.2))], [(0, 1, 2)], 'inkd') for u, v in ((318, 156.5), (318, 176.5), (778.8, 156.5), (778.8, 176.5))]; c.part(F, 'Printed labels', b, 0)
    b = B()
    for q in usb: x0, z0, x1, z1 = q.bounds; b.prism(q.buffer(.5).difference(q), -.6, 14, 'cagef'); b.box(x0+.8, x1-.8, 1, 13, z1-2.3, z1-.7, 'black'); [b.box(x0+2+i*2.6, x0+3.2+i*2.6, 1.6, 10, z1-2.4, z1-2.3, 'gold') for i in range(4)]; b.prism(q, 13, 14, 'black')
    c.part(G, 'USB ports', b, 0, 'Two USB ports for a keyboard or a storage stick.')
    b = B(); [rj45(b, q.buffer(-.9)) for q in r45]; c.part(G, 'BMC and LAN sockets', b, 0, 'BMC, 1 Gb/s: remote management that works even when the server is off. LAN, 10 Gb/s: remote access to the operating system.')
    b = B()
    for g, k, rows, (u, v), hw in ((vg, 'vga', 3, VG, 21.8), (se, 'black', 2, SE, 21.8)):
        b.prism(g.buffer(.8).difference(g), -4.6, 8, 'cagef'); b.prism(g, 1 if k == 'black' else -3.8, 7, k); b.prism(rrect(TX(u-hw-6.5), TZ(v+5.4), TX(u+hw+6.5), TZ(v-5.4), 2.6).difference(g), -.8, 0, 'cagef')
        for s in (-1, 1): ringlathe(b, [(1.2, 0), (2.3, 0), (2.3, 4.2), (1.2, 4.2), (1.2, 0)], 'nickel', (TX(u+s*hw), -.8, TZ(v)), -1, 6); ringlathe(b, [(.01, 0), (1.2, 0), (1.2, 1), (.01, 1)], 'dark', (TX(u+s*hw), -.8, TZ(v)), -1, 12)
        for j in range(rows):
            n = 5 if rows == 3 or j == 0 else 4; [b.cyl((TX(u)+(i-(n-1)/2)*(2.1 if rows == 3 else 2.5)+(.6 if rows == 3 and j == 1 else 0), -3.85 if rows == 3 else -3, TZ(v)+(1-j)*2 if rows == 3 else TZ(v)+1.3-j*2.6), .45, -.1 if rows == 3 else 5, 'dark' if rows == 3 else 'gold', n=10) for i in range(n)]
    c.part(G, 'VGA and serial ports', b, 0, 'Blue is for a monitor. COM is a serial console, still the port that works when nothing else does.', recalc=False)
    Y = 35.2; bx = (-204, 8, 204, 118); im = [art(*bx, GREEN, s, 6, [([(x, 30), (x, 54), (x*.9, 80)], 10, 1.1) for x in (-160, -104, -46, -24, 14, 134)], [], [(-200, 116, 3, 'MOTHERBOARD REAR EDGE')], 150, 90) for s in (61, 62)]; board_mat('iopcb', 'Port board', *bx, *im, GREEN['base'])
    c.group('Port board flat', (0, 0, 0), rot=FLAT); J = 'Port board flat'; b = B(); b.prism(rect(*bx), Y, Y+1.6, 'iopcb'); c.part(J, 'Port board', b, 0, 'Rear edge of the motherboard with the management controller, a small computer that watches over the big one. Layout is illustrative.')
    b, Q, L_ = B(), [], B(); used = [rect(-204, 8, 204, 32)]
    for x0, x1, z0, z1, ce in ((-52, -30, 56, 78, 3), (-18, -6, 56, 66, 8), (-18, -6, 72, 82, 5), (-88, -76, 58, 70, 7), (-116, -106, 62, 72, 12), (22, 32, 44, 54, 4), (128, 138, 50, 60, 6), (-160, -150, 50, 60, 6)): chipset(b, Q, x0, x1, z0, z1, Y, ce); used.append(rect(x0-2, z0-2, x1+2, z1+2))
    [(chokes(L_, Q, 60+i*13, 84, 4.6, Y, 6), used.append(rect(54+i*13, 77, 66+i*13, 91))) for i in range(3)]; ringlathe(b, [(.01, 5.4), (9.2, 5.4), (10, 4.8), (10, 2), (.01, 2)][::-1], 'steel', (-184, Y, 92), -1, 36); ringlathe(b, [(10.4, 0), (12, 0), (12, 4), (10.4, 4), (10.4, 0)], 'black', (-184, Y, 92), -1, 36); used.append(rect(-197, 79, -171, 105)); b.box(-60, 60, Y-7, Y, 106, 117, 'black'); [b.box(-58+i*2.8, -56.8+i*2.8, Y-6.4+j*3, Y-5.6+j*3, 117, 117.4, 'gold') for i in range(42) for j in range(2)]; used.append(rect(-62, 103, 62, 118))
    P = Parts(Y, rect(*bx).buffer(-2), used); [P.ring(q) for q in Q if q[6] not in (10, 11)]; P.cells(4, 420, (-201, 34, 201, 114)); b.join(P.k); c.part(J, 'Power coils', L_, .2); c.part(J, 'Service chips and small parts', b, 0); marks(c, J, 'Chip markings', Q, 'Example markings.')
    b = B(); b.box(-205, 205, 1.4, 126, -41.3, -40.4, 'galv'); [b.box(*sorted((s*205, s*204)), 1.4, 126, -40.4, 36, 'galv') for s in (-1, 1)]; c.part(G, 'Tray floor', b, .15); return c
