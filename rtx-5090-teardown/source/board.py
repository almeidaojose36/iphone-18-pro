from common import *
import lib
MEM = [(GX+s*38.5-6.8, GX+s*38.5+6.8, GZ-20.4+i*13.6-5.9, GZ-20.4+i*13.6+5.9) for s in (-1, 1) for i in range(4)]+[(GX-20.4+i*13.6-5.9, GX-20.4+i*13.6+5.9, GZ+s*37.6-6.6, GZ+s*37.6+6.6) for s in (-1, 1) for i in range(4)]
PORTS = [('DP 1', 391, 375), ('DP 2', 391, 495), ('DP 3', 391, 615), ('HDMI 1', 391, 734), ('', 506, 734)]
def board():
    c = Comp('BOARD', 'Circuit board'); G = 'Circuit board'; c.group(G); c.group('I/O bracket', (-62, 0, 0), .1, .9); c.group('X bracket', (0, 45, 0), .0, .8); Y, Z_ = PCB0, PCB1; box = (-178, -83, 62, 68)
    pcb = Fg([(97,343),(673,343),(673,683),(457,683),(457,690),(472,695),(470,707),(438,707),(438,692),(431,692),(431,715),(245,715),(245,693),(241,693),(241,715),(210,715),(210,684),(207,684),(207,704),(181,704),(181,682),(131,682),(131,703),(84,703),(84,682),(97,682)])
    MH = [(GX+sx*31.5, GZ+sz*35) for sx in (-1, 1) for sz in (-1, 1)]; H = MH+[(-165, 58), (52, -60), (52, 40), (-100, -62), (14, 60), (-150, -62)]; pcb = pcb.difference(unary_union([circ(x, z, 1.9, 24) for x, z in H]+[circ(-165.3, -73, 1.8, 24)]))
    bus = [([(GX+sx*20, GZ-21+i*14), (GX+sx*28, GZ-21+i*14), (GX+sx*36, GZ-21+i*14)], 15, .7) for i in range(4) for sx in (-1, 1)]+[([(GX-21+i*14, GZ+s*20), (GX-21+i*14, GZ+s*36)], 15, .7) for i in range(4) for s in (-1, 1)]+[([(-116+i*9.5, -77), (-116+i*9.5, -66), (GX-20+i*5, GZ-46), (GX-20+i*5, GZ-28)], 6, .7) for i in range(8)]+[([(20, 20-i*9), (30, 20-i*9), (38, 12-i*7)], 7, .8) for i in range(5)]
    pour = [[(-138, 54), (-112, 54), (-112, -56), (-138, -56)], [(-18, 54), (24, 54), (24, -56), (-18, -56)], [(26, 66), (55, 66), (55, 46), (26, 46)], [(-156, 50), (-146, 50), (-146, -50), (-156, -50)]]
    f = art(*box, DARK, 11, 7, bus, pour, [(-60, -56, 3.4, 'ROG ASTRAL'), (-34, 62, 2, 'GEFORCE RTX 5090')], 150, 130); m = art(*box, DARK, 12, 7, [([(60-i*18, 30), (60-i*18, 0), (40-i*18, -30)], 9, .9) for i in range(6)], [[(-10, 50), (130, 50), (130, -50), (-10, -50)]], [(-50, 60, 3, 'ROG ASTRAL RTX 5090')], 190, 180)
    board_mat('pcb', 'Graphics card PCB', *box, f, m, DARK['base']); b = B(); b.prism(pcb, Y, Z_, 'pcb'); c.part(G, 'Printed circuit board', b, 0, 'Many copper layers deep. Thick copper feeds the GPU and short tracks link it to the memory.')
    b = B()                                                # copper rings, PCI Express contacts, outlined label
    for x, z in H: r = 3.6 if (x, z) in MH else 3.1; g = circ(x, z, r, 32).difference(circ(x, z, 1.9, 24)); b.prism(g, Y, Y-.06, 'copper'); b.prism(g, Z_, Z_+.06, 'copper')
    g = circ(-165.3, -73, 3.6, 32).difference(circ(-165.3, -73, 1.8, 24)); b.prism(g, Y, Y-.06, 'copper')
    for x0, x1 in ((-126.1, -114.4), (-112, -39.2)):
        n = round((x1-x0)/1.); [b.box(x0+(i+.16)*(x1-x0)/n, x0+(i+.84)*(x1-x0)/n, a, d, -81.6, -75.6 if i % 9 else -76.4, 'gold') for i in range(n) for a, d in ((Y-.07, Y), (Z_, Z_+.07))]
    lab = Fg(outline(shapely.box(284, 681, 388, 691), .7).union(text('PCI Express 5.0', 336, 686, 4, 'Inter-Medium', None, 'm'))); b.prism(lab, Y, Y-.05, 'silk')
    for mp, y0, y1 in ((lambda g_: Fg(affinity.translate(g_, 454.5, 699.5)), Y, Y-.08), (lambda g_: affinity.translate(affinity.scale(g_, -S, -S, origin=(0, 0)), (454.5-528)*S, (509-699.5)*S), Z_, Z_+.08)): b.prism(mp(text('ASUS', 0, 0, 8, 'Inter-BlackItalic', 26, 'm')), y0, y1, 'gold')
    c.part(G, 'Contacts and copper rings', b, 0, 'Gold-plated PCI Express x16 edge contacts, and bare copper around the screw holes for grounding.')
    b = B(); w = 27.; pk = rrect(GX-w, GZ-w, GX+w, GZ+w, .8); b.prism(pk, Y, Y-1.2, 'subst'); b.prism(pk.difference(rrect(GX-w+4.6, GZ-w+4.6, GX+w-4.6, GZ+w-4.6, .8)), Y-1.2, Y-2.6, 'nickel'); b.prism(rect(GX-12.4, GZ-15, GX+12.4, GZ+15), Y-1.2, Y-3.4, 'die')
    for i in range(14):
        for s_ in (-1, 1): smd(b, GX-17+i*2.6, GZ+s_*19.6, .8, .45, Y-1.8, Y-1.2, 'ceramic'); smd(b, GX+s_*17.4, GZ-17+i*2.6, .45, .8, Y-1.8, Y-1.2, 'ceramic')
    c.part(G, 'GPU package', b, .06, 'The graphics processor (GB202). The bare silicon presses straight on to the vapour chamber, and the metal frame keeps it flat.')
    Q = []; b = B()
    for x0, x1, z0, z1 in MEM: b.box(x0, x1, Y-1.2, Y, z0, z1, 'chip'); Q.append((x0+.5, x1-.5, z0+.5, z1-.5, Y-1.23, -1, 0))
    c.part(G, 'GDDR7 memory', b, .15, 'Sixteen 2 GB chips make up the 32 GB. They surround the GPU so every connection stays short.')
    b, s = B(), B(); ZS = [44-i*11.2 for i in range(9)]
    for x, dx in ((-120, -1), (-4, 1)):
        for z in ZS:
            chokes(b, Q, x, z, 4.3, Y, 4.8); px = x+dx*12; s.box(px-3, px+3, Y-1.1, Y, z-3, z+3, 'chip'); leads(s, px-3, px+3, z-3, z+3, Y, 1.1, .7, 'x'); Q.append((px-2.7, px+2.7, z-2.7, z+2.7, Y-1.13, -1, 3)); can(s, x+dx*22, z, Y, 3.4, 6.6, 'chip', 'can')
            smd(s, px+dx*5, z-3, .5, .9, Y-.8, Y, 'ceramic'); smd(s, px+dx*5, z, .5, .9, Y-.8, Y, 'ceramic'); smd(s, px+dx*5, z+3, .5, .9, Y-.8, Y, 'ceramic')
    for z in ZS: s.box(-17.2, -11.4, Y-1.1, Y, z-2.6, z+2.6, 'chip'); leads(s, -17.2, -11.4, z-2.6, z+2.6, Y, 1.1, .6, 'x')
    for x, z in ((-118, 58), (-106, 58), (-22, 58), (-10, 58), (-128, -63), (-31, -55)): chokes(b, Q, x, z, 3.2, Y, 4, 11)
    c.part(G, 'Power inductors', b, .15, 'Coils in moulded iron blocks. They smooth switched 12 volts into the roughly 1 volt the GPU needs.'); c.part(G, 'Power stages and capacitors', s, 0, 'Each power stage switches on and off hundreds of thousands of times a second, and the capacitors catch the ripple.')
    k = B(); R = random.Random(5)                          # control corner: chips, headers, small parts
    for x0, x1, z0, z1, ce in ((31, 41, -8, 2, 2), (44, 50, 12, 18, 13), (30, 35, 22, 27, 14), (44, 51, -26, -19, 5), (30, 36, -30, -24, 15), (-60, -54, -60, -54, 7), (-152, -146, 54, 60, 4)): k.box(x0, x1, Y-1, Y, z0, z1, 'chip'); leads(k, x0, x1, z0, z1, Y, .8, .7); Q.append((x0+.4, x1-.4, z0+.4, z1-.4, Y-1.03, -1, ce))
    for x, z, n in ((36, -47, 4), (49, -47, 4), (48, 32, 5)):
        L = n*2+1.6; k.box(x-L/2, x+L/2, Y-6, Y, z-2.8, z+2.8, 'black'); k.box(x-L/2+.7, x+L/2-.7, Y-6.05, Y-5.9, z-1.9, z+1.9, 'dark'); [k.box(x-n+1+i*2-.3, x-n+1+i*2+.3, Y-6.8, Y-5, z-.4, z+.4, 'gold') for i in range(n)]
    busy = unary_union([rect(a-1.2, d-1.2, b_+1.2, e+1.2) for a, b_, d, e, *_ in Q]+[pk.buffer(1.5)]+[circ(x, z, 5) for x, z in H]+[rect(x-5, -53, x+5, 50) for x in (-142, 18, -12)]+[rect(27, 47, 56, 68), rect(28, -52, 57, -42), rect(41, 27, 56, 37), rect(-182, -68, -160, 25), rect(-182, -90, 60, -67)]); n = 0
    while n < 380:
        x, z = R.uniform(-170, 56), R.uniform(-66, 64); w_, h_ = R.choice([(.9, .5), (.5, .9), (1.2, .7), (.7, 1.2)])
        if busy.intersects(rect(x-w_, z-h_, x+w_, z+h_)): continue
        smd(k, x, z, w_, h_, Y-.65, Y, R.choice(['ceramic', 'ceramic', 'chip'])); busy = busy.union(rect(x-w_-.5, z-h_-.5, x+w_+.5, z+h_+.5)) if n % 4 == 0 else busy; n += 1
    c.part(G, 'Controllers, headers and small parts', k, 0, 'Power controller, firmware chip, fan and light headers, and hundreds of tiny capacitors and resistors.')
    b = B(); g = rrect(30.4, 18.2, 51.6, 29.5, .8); b.prism(g, 50, 66.6, 'black', 'z'); b.prism(g.buffer(-1), 66.6, 66.75, 'dark', 'z'); b.box(37, 45, 16.8, 18.4, 56, 65, 'black')
    for i in range(6):
        for y in (21.8, 25.8): x = 33.5+i*3; b.prism(rrect(x-1.3, y-1.6, x+1.3, y+1.6, .5), 66.7, 67.1, 'black', 'z'); b.prism(rrect(x-.85, y-1.1, x+.85, y+1.1, .3), 67.1, 67.16, 'dark', 'z'); b.box(x-.4, x+.4, y-.4, y+.4, 67.1, 67.3, 'gold')
        b.box(33.1+i*3, 33.9+i*3, 27, 29.6, 45.5, 50.2, 'gold')
    for i in range(4): b.box(37.2+i*2.4, 37.8+i*2.4, 28.2, 28.8, 66.7, 67.3, 'gold')
    c.part(G, '16-pin power connector', b, .12, 'Twelve power contacts and four sensing contacts. One cable delivers up to 600 watts.')
    b = B()                                                # rear face, seen through the X-shaped opening
    for i in range(4):
        for j in range(5): [smd(b, GX-4.4+i*2.9, GZ+o+j*2.7, 1.2, .9, Z_, Z_+1, 'ceramic') for o in (-13, 2.4)]
    for sx in (-1, 1):
        for sz in (-1, 1): smd(b, GX+sx*10.4, GZ+sz*7.5, 1.9, 4.6, Z_, Z_+1.7, 'chip')
    for i in range(15):
        for s_ in (-1, 1): smd(b, GX-15+i*2.15, GZ+s_*15.4, .45, .9, Z_, Z_+.7, 'ceramic'); smd(b, GX+s_*15.4, GZ-14+i*2., .9, .45, Z_, Z_+.7, 'ceramic')
    hole = rect(GX-18, GZ-18, GX+18, GZ+18).union(unary_union([circ(x, z, 6) for x, z in H])); n = 0
    while n < 190:
        x, z = R.uniform(-168, 54), R.uniform(-62, 62); w_, h_ = R.choice([(.9, .5), (.5, .9), (1.6, 1.1)])
        if not hole.contains(Point(x, z)): smd(b, x, z, w_, h_, Z_, Z_+.8, R.choice(['ceramic', 'chip'])); n += 1
    c.part(G, 'Rear capacitors', b, 0, 'These sit directly behind the GPU and answer its sudden demands for current.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    # ---- bracket and ports, traced from the left view
    X0, X1 = -183.6, -182.1; I = 'I/O bracket'; pl = Lg([(340,262),(563,262),(563,298),(580,312),(580,885),(556,912),(556,964),(548,972),(500,972),(492,964),(492,935),(470,910),(455,910),(438,935),(438,964),(430,972),(384,972),(376,964),(376,935),(355,908),(355,312),(340,290)]); sh = []; cut = []
    for n_, px, py in PORTS:
        dp = n_.startswith('DP'); w_, h_ = 16.5, (46 if dp else 42); P_ = [(px-w_+8,py-h_),(px+w_,py-h_),(px+w_,py+h_),(px-w_,py+h_),(px-w_,py-h_+11)] if dp else [(px-w_+3,py-h_),(px+w_,py-h_),(px+w_,py+h_),(px-w_+3,py+h_),(px-w_-1,py+h_-13),(px-w_-1,py-h_+13)]; q = Lg(P_); sh.append((n_, dp, q)); cut.append(q.buffer(.25, join_style=2))
    vent = [Lg(shapely.box(464, 325+i*45.3, 554, 357+i*45.3)).buffer(-.6).buffer(.6) for i in range(7)]+[Lg(shapely.box(464, 796, 554, 823)).buffer(-.6).buffer(.6)]; b = B(); keep, lib.split_holes = lib.split_holes, tidy; b.prism(pl.difference(unary_union(cut+vent)), X0, X1, 'gun', 'x'); lib.split_holes = keep; c.part(I, 'Steel bracket', b, 0, 'Fixes the card to the case. The upper slots let warm air out of the back of the computer.'); b = B()
    tab = Tg([(76,452),(64,452),(60,437),(46,437),(46,452),(52,456),(52,470),(46,474),(46,505),(52,508),(52,520),(46,524),(46,540),(76,540)]).difference(Tg(circ(62, 494, 5, 24))); b.prism(tab, 32.5, 33.9, 'gun', 'z'); b.prism(Lg([(576,312),(580,312),(580,880),(576,880)]), X0, X0+6, 'gun', 'x'); c.part(I, 'Bracket tab and edge', b, .25, 'The folded tab takes the case screw.')
    b, k = B(), B()
    for n_, dp, q in sh:
        t = q.buffer(-.5, join_style=2); b.prism(q.difference(t), X0-.5, -163, 'aup', 'x'); b.prism(q, -163, -162, 'steel', 'x'); k.prism(t, -170, -169, 'black', 'x'); k.prism(outline(t, .7), X0+.5, -169, 'black', 'x'); cy, cz = (q.bounds[0]+q.bounds[2])/2, (q.bounds[1]+q.bounds[3])/2; hz = 5.8 if dp else 5.2; k.box(X0+1.2, -169, cy-.55, cy+.55, cz-hz, cz+hz, 'dark'); [k.box(X0+1.6, -170, cy+s_*.55, cy+s_*.7, cz-hz+.6+i*(2*hz-1.2)/9-.2, cz-hz+.6+i*(2*hz-1.2)/9+.2, 'gold') for i in range(10) for s_ in (-1, 1)]
    b.box(-162, -158, 0, 29.5, -62, -48, 'pcbk')
    c.part(I, 'Port shells', b, .1, 'Three DisplayPort 2.1b and two HDMI 2.1b outputs.'); c.part(I, 'Port contacts', k, 0, 'Gold contacts either side of each tongue.')
    b = B(); [screw(b, X0, 38-(x-333)*.211, (435-y)*.1878, 2.7, 'steel', 'x', -1) for x, y in ((429,296),(508,296),(434,376),(434,496),(434,615),(508,657),(434,734),(549,734))]; c.part(I, 'Bracket screws', b, 0)
    b = B(); L = [Lg(text(n_, px+2, py+58, 11, 'Inter-Medium', None, 'm')) for n_, px, py in PORTS if n_]; b.prism(unary_union(L), X0, X0-.08, 'slot', 'x'); c.part(I, 'Port labels', b, 0)
    b = B(); b.prism(Bg(shapely.box(917, 687, 950, 703)), Z_+.1, Z_+1.4, 'copper'); screw(b, (499-927)*S, Z_+1.4, (510-695)*S, 2, 'steel', 'y', 1); c.part(I, 'Copper foot', b, .2, 'Screws the bracket to the circuit board.')
    # ---- spring bracket behind the GPU
    b = B(); oc = cham(GX-24.8, GZ-24.8, GX+24.8, GZ+24.8, 7.5); hol = rrect(GX-16.6, GZ-16.6, GX+16.6, GZ+16.6, 2.4); arms = unary_union([line([(GX+sx*17, GZ+sz*17), (GX+sx*31.5, GZ+sz*35)], 7.4) for sx in (-1, 1) for sz in (-1, 1)]+[circ(x, z, 4.7, 32) for x, z in MH]); b.prism(oc.union(arms).difference(hol), 33.2, 35., 'xbr'); b.prism(cham(GX-21.6, GZ-21.6, GX+21.6, GZ+21.6, 6.4).difference(hol), 35, 36.6, 'xbr'); c.part('X bracket', 'X-shaped spring bracket', b, .55, 'Pulls the heatsink on to the GPU with even pressure at four corners.')
    b = B()
    for x, z in MH: b.cyl((x, 35, z), 3.9, .5, 'nickel', 'y', 32); screw(b, x, 35.5, z, 3.1, 'steel', 'y', 1); b.cyl((x, 21.4, z), 1.5, 14, 'steel', 'y', 16); b.lathe([(3.1, 31.4), (3.1, 33.1), (2.2, 33.1), (2.2, 31.4), (3.1, 31.4)], 'brass', (x, 0, z), 28)
    c.part('X bracket', 'Spring screws', b, .08, 'Tightened evenly, so the bare silicon is never pressed on one corner.')
    return c
