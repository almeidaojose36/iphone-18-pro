"""Optical switch tray, one row of the stack. Origin at its middle, ports at y = -300, fans at y = +300."""
from shared import *
HW, HH = 236, 21.5
INNER = ('Optical modules', 'Module fins', 'Switch board', 'Switch chips', 'Chip pins', 'Chip markings', 'Capacitors and resistors', 'Power inductors', 'Connectors', 'Memory and control chips', 'Black heatsink', 'Chip heatsinks', 'Heatsink screws', 'Power capacitors', 'Board screws')
def tray():
    c = Comp('TRAY', 'Optical switch tray'); C, H, G, T, F, R_ = 'Half cover', 'Chip heatsinks', 'Switch board', 'Chassis', 'Port panel', 'Fan row'
    c.group(C, (0, 0, 330), 0, .75, rot=FLAT); c.groups[C]['shell'] = 1; c.group(H, (0, 0, 215), .1, .85, rot=FLAT); c.group(G, (0, 0, 105), .2, .95, rot=FLAT); c.group(T); c.group(F, (0, -150, 0), .3, 1); c.group(R_, (0, 170, 0), .3, 1)
    # ---- cover: the front half only, as in the exploded photo (flat group: local z runs to the rear, local y = -height)
    b = B(); b.prism(rect(-HW-1.4, -298, HW+1.4, -10), -HH, -HH+1.2, 'alu'); [b.box(*sorted((s*(HW+1.4), s*(HW+.3))), -HH+1.2, -HH+8, -298, -10, 'alu') for s in (-1, 1)]; b.box(-HW, HW, -HH+1.2, -HH+5, -11.2, -10, 'alu'); c.part(C, 'Cover plate', b, .35, 'Covers only the front half, over the switch chips, so air can sweep the open rear half.')
    b = B(); [flatscrew(b, x, -HH, z, 2.4, 'lidscrew') for x in (-215, -110, 0, 110, 215) for z in (-280, -150, -30)]; c.part(C, 'Cover screws', b, 0, recalc=True)
    # ---- chassis
    b = B(); b.box(-HW+1.2, HW-1.2, -296, 296, -HH, -HH+1.2, 'alu')
    for s in (-1, 1):
        for y0, y1 in ((-296, -122), (-120, 54), (56, 296)): g = rect(y0, -HH, y1, HH-2.4); g = g.difference(unary_union([rrect(y1-14, -3+o, y1-6, 1+o, 1.5) for o in (-7, 7)])); b.prism(g, *sorted((s*HW, s*(HW-1.4))), 'alu', 'x')
        b.box(*sorted((s*HW, s*(HW-6))), 56, 296, HH-3.4, HH-2.4, 'alu')
    c.part(T, 'Chassis', b, .25, 'A shallow aluminium tray, one row high.', seg=1)
    b = B(); [screw(b, s*HW, y, z, 2.2, 'gunscrew', 'x', s) for s in (-1, 1) for y in (-280, -140, -100, 30, 80, 280) for z in (-11, 11)]; c.part(T, 'Side screws', b, 0)
    # ---- port panel
    b, q, l = B(), B(), B(); port_face(b, q, l, -300); [b.box(x0, x1, -300, -299, -20.4, 20.4, 'gun') for x0, x1 in ((-172.5, -167), (-87, -82), (-2.5, 2.5), (82, 87), (167, 172.5))]; b.box(-HW, HW, -299.4, -297, 20, 21.4, 'gun'); b.box(-HW, HW, -299.4, -297, -21.4, -20, 'gun')
    c.part(F, 'Optical ports', b, .15, 'Four blocks of ports for light-based links to the other cabinets. Port count follows the photo.', seg=1); c.part(F, 'Port inserts and labels', q, 0, 'Each opening holds one optical connector.'); c.part(F, 'Port lights', l, 0, 'One light per port shows that its link is up.')
    b, k = B(), B(); ends(b, k, -300, -1); c.part(F, 'Fibre brackets', b, .15, 'Hold the fibre ends and support them so they never bend too sharply.', seg=1); c.part(F, 'Fibre connectors', k, 0, 'Push-in connectors line up glass cores thinner than a hair.')
    b = B()
    for s in (-1, 1): g = rrect(min(s*HW, s*268), -HH+.6, max(s*HW, s*268), HH-.6, 1.5).difference(unary_union([rrect(s*258-4, z-3, s*258+4, z+3, 2.9) for z in (-13, 13)])); b.prism(g, -302, -299.6, 'cagef'); screw(b, s*258, -302, 0, 4.2, 'steel')
    c.part(F, 'Rack ears', b, .3, 'Bolt the tray to the rack.', seg=1)
    # ---- fan row
    b, n, f = B(), B(), B()
    for x0, x1 in BL:
        cc = [x0+20.6, x1-20.6]; b.prism(rrect(x0, -20.4, x1, 20.4, 1).difference(unary_union([squircle_at(x, 0, 17.2) for x in cc])), 298, 300, 'cagef'); b.prism(rect(x0+.5, -20, x1-.5, 20).difference(unary_union([circ(x, 0, 17.8, 32) for x in cc])), 262, 298, 'black')
        for x in cc: honey(n, x-17, x+17, -17, 17, 5.6, 299, 299.2, 'gund', .4); rotor(f, x, 280, 0, 17.2, 14); [screw(n, x+a*17.3, 300, e*17.3, 1.5, 'steel', 'y', 1) for a in (-1, 1) for e in (-1, 1)]
        b.box((x0+x1)/2-2, (x0+x1)/2+2, 300, 303, -7, 7, 'black_metal')
    [b.box(x0, x1, 298, 299, -20.4, 20.4, 'gun') for x0, x1 in ((-172.5, -167), (-87, -82), (-2.5, 2.5), (82, 87), (167, 172.5))]
    c.part(R_, 'Fan housings', b, .2, 'Four plug-in units with two fans each, so one can be swapped while the tray runs.', seg=1); c.part(R_, 'Fan grilles', n, 0, 'Keep fingers out and let air through.', recalc=False); c.part(R_, 'Fans', f, 0, 'Pull air from the front of the cabinet to the back.', recalc=True)
    b, k = B(), B(); ends(b, k, 300, 1); c.part(R_, 'Rear fibre brackets', b, .15, 'Same fibre supports at the back.', seg=1); c.part(R_, 'Rear fibre connectors', k, 0, 'These fibres join the thick trunks at the back of the cabinet.')
    # ---- board (flat group, parts grow towards -y)
    bx = (-228, -288, 228, 252); Y = 13; R = random.Random(5); buses = [([(s*(40+i*38), -262), (s*(40+i*38), -215), (s*(76+i*20), -185)], 12, .9) for s in (-1, 1) for i in range(4)]+[([(-70, -110), (70, -110)], 26, .9), ([(-105, -60), (-105, 0), (-135, 40)], 18, .9), ([(105, -60), (105, 20), (135, 60)], 18, .9)]
    GR = dict(base=(17, 62, 42), pour=(24, 80, 54), tr=(44, 112, 74), via=(150, 128, 78), silk=(214, 222, 214)); ft = art(*bx, GR, 7, 4, buses, [[(-60, 70), (70, 70), (90, 120), (90, 240), (-60, 240)], [(-220, 30), (-165, 30), (-165, 235), (-220, 235)], [(100, 110), (222, 110), (222, 235), (100, 235)], [(-30, -200), (30, -200), (30, -70), (-30, -70)]], n=420, refs=220); bk = art(*bx, GR, 8, 4, n=160, refs=60)
    board_mat('swb', 'Switch board', bx[0], bx[1], bx[2], bx[3], ft, bk, (17, 62, 42)); b = B(); g = rect(*bx).difference(unary_union([circ(x, z, 2.2, 14) for x in (-218, 0, 218) for z in (-275, -20, 240)])); b.prism(g, Y, Y+2, 'swb'); c.part(G, 'Switch board', b, 0, 'Copper tracks carry the signals from every port to the switch chips.')
    b = B(); [screw(b, x, Y, z, 3.2, 'steel') for x in (-218, 0, 218) for z in (-275, -20, 240)]; c.part(G, 'Board screws', b, 0)
    A = [(-105, -130), (105, -130)]; b, k = B(), B()
    for x, z in A: b.prism(rect(x-33, z-33, x+33, z+33), Y, Y-1.6, 'subst'); b.prism(rrect(x-29, z-29, x+29, z+29, 2), Y-1.6, Y-2.2, 'fillet'); b.prism(rect(x-14, z-15, x+14, z+15), Y-2, Y-3, 'die2'); [b.prism(rect(x+a*20.5-4.5, z+o-7, x+a*20.5+4.5, z+o+7), Y-2, Y-3, 'die') for a in (-1, 1) for o in (-9, 9)]
    c.part(G, 'Switch chips', b, .15, 'These chips read where each packet is going and send it out of the right port. Two per tray is an assumption; the photo hides them.')
    mk, chp, ld = [], B(), B()
    def ic(x, z, w, h, t, cell): chp.prism(rrect(x-w, z-h, x+w, z+h, .5, 2), Y, Y-t, 'chip'); leads(ld, x-w, x+w, z-h, z+h, Y, 1.4, 1.2); mk.append((x-w*.8, x+w*.8, z-h*.8, z+h*.8, Y-t-.04, -1, cell))
    ic(-135, 70, 25, 25, 4, 7); ic(148, 80, 21, 21, 4, 13); ic(-35, 20, 9, 9, 2, 2); ic(35, 18, 12, 8, 2, 5); ic(-190, 20, 8, 8, 2, 4); ic(195, 10, 8, 11, 2, 12); [ic(-190, 60+i*22, 8, 6, 1.6, 8) for i in range(4)]; [ic(0+i*24-24, -45, 8, 6, 1.6, 3) for i in range(3)]; ic(80, 200, 9, 9, 2, 6); c.part(G, 'Chip pins', ld, 0, 'Solder joints between the chips and the board.'); c.part(G, 'Memory and control chips', chp, .12, 'Start the tray, watch its temperature and report faults.')
    chk = B()
    for x, z in A: [chokes(chk, mk, x+o, z+52, 5.2, Y, 7) for o in (-42, -28, -14, 0, 14, 28, 42)]
    for i in range(5): chokes(chk, mk, -42+i*15, 206, 5.6, Y, 7, 11)
    c.part(G, 'Power inductors', chk, .4, 'Smooth the supply for the chips.'); marks(c, G, 'Chip markings', mk)
    s_ = B()
    for x, z in A:
        for i in range(17): o = -32+i*4; [smd(s_, x+o, z+e*37, .9, 1.6, Y-1.4, Y, 'ceramic') for e in (-1, 1)]; [smd(s_, x+e*37, z+o, 1.6, .9, Y-1.4, Y, 'ceramic') for e in (-1, 1)]
        [smd(s_, x+o, z+41, 2, 2.6, Y-2.4, Y, 'ceramic') for o in (-42, -28, -14, 0, 14, 28, 42)]
    for x, z, w, h in ((-135, 70, 25, 25), (148, 80, 21, 21), (35, 18, 12, 8), (80, 200, 9, 9)):
        for i in range(int(w*2/3.4)): [smd(s_, x-w+1.7+i*3.4, z+e*(h+4.5), .8, 1.4, Y-1.2, Y, 'ceramic') for e in (-1, 1)]
        for i in range(int(h*2/3.4)): [smd(s_, x+e*(w+4.5), z-h+1.7+i*3.4, 1.4, .8, Y-1.2, Y, 'ceramic') for e in (-1, 1)]
    for i in range(30): [smd(s_, -200+i*13.8, zz, 1.4, .8, Y-1.1, Y, 'ceramic') for zz in (-196, -190)]
    for x0, z0, n_, m_ in ((-70, 95, 6, 5), (-210, 160, 5, 8), (60, 120, 7, 4), (195, 120, 4, 9), (-30, 170, 5, 3), (-150, 130, 9, 3)): [smd(s_, x0+i*4, z0+j*3.6, 1.2, .7, Y-1, Y, 'ceramic') for i in range(n_) for j in range(m_)]
    for x, z in A:                                         # supply parts in ordered rows on both sides of each switch chip
        for a in (-1, 1):
            for i in range(9): [smd(s_, x+a*(46+j*5), z-30+i*7.4, 1.9, 1.2, Y-1.6, Y, 'ceramic') for j in range(3)]; [smd(s_, x+a*66, z-32+i*7.4+j*2.4, 1, .6, Y-.9, Y, 'ceramic') for j in range(2)]
    for x0, z0 in ((-215, -10), (-160, -10), (-60, -15), (60, -15), (150, 25), (205, 40)): [smd(s_, x0+i*4.2, z0+j*3.4, 1.3, .7, Y-1, Y, 'ceramic') for i in range(5) for j in range(4)]
    c.part(G, 'Capacitors and resistors', s_, 0, 'Tiny reserves of charge beside every chip.')
    b = B(); [can(b, x, z, Y, 4.6, 11) for x, z in [(-60+i*13, 224) for i in range(8)]+[(-95, 150+i*13) for i in range(4)]]; c.part(G, 'Power capacitors', b, 0, 'Hold a reserve for sudden loads.', recalc=True)
    b = B()
    for x, z, w, h in ((150, 170, 32, 6), (172, 205, 30, 6.5), (-160, 215, 26, 6)):
        b.prism(rrect(x-w, z-h, x+w, z+h, .8).difference(unary_union([rect(x-w+2.5+i*4.4, z+o-1.3, x-w+5.5+i*4.4, z+o+1.3) for i in range(int((w*2-4)/4.4)) for o in (-2.6, 2.6)])), Y, Y-13, 'slot'); b.prism(rect(x-w+1, z-h+1, x+w-1, z+h-1), Y-2, Y-3, 'cav'); b.box(x-6, x+6, Y-12, Y-3, z+h, z+h+2, 'slot')
    c.part(G, 'Connectors', b, .2, 'Power and fan plugs.', seg=1)
    b, k = B(), B()                                        # one optical module behind each half block of ports
    for x0, x1 in BL:
        for e in (0, 1):
            xa = x0+e*(x1-x0)/2+2; xb = xa+(x1-x0)/2-4; b.box(xa, xb, Y-22, Y, -284, -204, 'cagef'); b.box(xa+2, xb-2, Y-6, Y-1, -204, -199, 'black'); [k.box(xa+3+i*3.4, xa+4.2+i*3.4, Y-31, Y-22, -276, -212, 'fin') for i in range(int((xb-xa-5)/3.4)+1)]
    c.part(G, 'Optical modules', b, .4, 'Turn flashes of light into electrical signals, and back again. Illustrative.'); c.part(G, 'Module fins', k, 0, 'Lasers work best when they stay cool.')
    b = B(); b.box(-10, 88, Y-1, Y-7, 82, 118, 'black_metal'); [b.box(-10, 88, Y-25, Y-7, 83+i*3.35, 84.4+i*3.35, 'black_metal') for i in range(11)]; c.part(G, 'Black heatsink', b, .25, 'Cools the tray\'s own power converters.')
    b, k = B(), B()
    for x, z in A:
        b.box(x-48, x+48, 9.8, 6, z-46, z+46, 'cumill2'); [b.box(x-48+i*3.2, x-47+i*3.2, 6, -19, z-46, z+46, 'fin') for i in range(31)]
        for a in (-1, 1):
            for e in (-1, 1): k.cyl((x+a*43, 6, z+e*52), 2.2, 7, 'steel', 'y', 16); k.box(x+a*43-5, x+a*43+5, 5, 6.4, *sorted((z+e*46, z+e*57)), 'steel'); screw(k, x+a*43, 5, z+e*52, 3.6, 'steel')
    c.part(H, 'Chip heatsinks', b, 0, 'Copper bases pull heat out of the switch chips and thin fins hand it to the moving air.'); c.part(H, 'Heatsink screws', k, 0, 'Spring screws press evenly on the chips.', recalc=True)
    return c
def squircle_at(x, z, a): return affinity.translate(squircle(a, 3.2, 40), x, z)
