"""Chassis, lid and side panels, traced from the top and side photos. Coordinates are those of the whole server."""
from common import *
ZL = lambda p: float(np.interp(p, (207, 361, 401, 610, 651, 815), (311, 152, 116, -104, -142, -311)))
ZR = lambda p: float(np.interp(p, (250, 364, 393, 651, 680, 772), (311, 152, 116, -104, -142, -311)))
YL, YRR = (lambda p: 450-(p-90)*1.0613), (lambda p: -450+(p-135)*1.192)
TX, TY = (lambda p: (p-512)*436/528), (lambda p: 450-(p-134)*1.2)
SPLIT, F0 = -104, -404                                     # height where the removable side panels start; the red frame ends at F0
def slot_(x0, y0, x1, y1, fy, fz):
    a, b_ = sorted((fy(x0), fy(x1))); c_, d = sorted((fz(y0), fz(y1))); return rrect(a, c_, b_, d, min(b_-a, d-c_)/2-.05, 6)
def rail(b, k, s, z):
    """three-part telescopic rail with ball cages"""
    x = lambda v: s*(BW+v); bb = lambda a, e, y0, y1, z0, z1, m: b.box(*sorted((x(a), x(e))), y0, y1, z0, z1, m)
    bb(0, 1.4, F0+6, 432, z-17, z+17, 'ear'); [bb(1.4, 6, F0+6, 432, *q, 'ear') for q in ((z-17, z-14.6), (z+14.6, z+17))]
    bb(3, 6.2, F0+30, 90, z-12.4, z+12.4, 'grey') ; [bb(6.2, 9, F0+30, 90, *q, 'grey') for q in ((z-12.4, z-10.6), (z+10.6, z+12.4))]; bb(6.4, 9.6, F0+42, 30, z-8, z+8, 'ear')
    [k.cyl((x(6.8), F0+48+i*11, z+t*11.4), 2.1, s*1.4, 'steel', 'x', 10) for i in range(40) for t in (-1, 1)]
    for y in (-350, -210, -40, 10): recess_screw(k, x(9.6), y, z, 2.6, s, 'x', 'steel')
    for y in (150, 300, 390): recess_screw(k, x(1.4), y, z, 3, s, 'x', 'steel')
    for y in (170, 330): k.prism(rrect(y-9, z-4, y+9, z+4, 3.9).difference(circ(y+4, z, 2.4, 16)), *((x(1.4), x(2.2)) if s > 0 else (x(2.2), x(1.4))), 'grey', 'x')
def handle(b, k, m, s, g):
    """recessed drop handle: tray, hinge plate and chrome-dark bail"""
    y0, z0, y1, z1 = g.bounds; X_ = lambda a, e: sorted((s*(BW+a), s*(BW+e))); b.prism(g.buffer(3.4).difference(g.buffer(-.6)), *X_(-.2, 1.4), 'black', 'x'); b.prism(g.buffer(-.5).difference(g.buffer(-1.8)), *X_(-2.6, .2), 'black', 'x'); b.prism(g.buffer(-.5), *X_(-3, -2.4), 'shell', 'x')
    zc = z1-12; b.prism(rect(y0+9, z1-9, y1-9, z1-3), *X_(-2.4, .6), 'shell2', 'x'); [recess_screw(m, s*(BW+.6), y0+(y1-y0)*t, z1-6, 1.7, s, 'x', 'steel') for t in (.16, .39, .61, .84)]; [recess_screw(m, s*(BW-2.4), y0+(y1-y0)*t, (z0+z1)/2-4, 1.7, s, 'x', 'steel') for t in (.25, .5, .75)]
    x = s*(BW+3); pipe(k, [(x, y0+14, zc-1), (x, y0+7, zc-1), (x, y0+7, z0+8), (x, y1-7, z0+8), (x, y1-7, zc-1), (x, y1-14, zc-1)], 4, 'satin', 9, 14, 5); [k.box(*X_(-2.4, 7.4), *q, zc-5, zc+3, 'black_metal') for q in ((y0+12, y0+24), (y1-24, y1-12))]
def side(s):
    R = s > 0; c = Comp('SIDER' if R else 'SIDEL', ('Right' if R else 'Left')+' side panel'); P = 'Side panel'; c.group(P); c.group('Slide rail', (s*110, 0, 0), 0, .7); c.group('Lift handles', (s*70, 0, 0), .1, .8); c.group('Inner frame', (-s*90, 0, 0), .1, .8)
    fy, fz = (YRR, ZR) if R else (YL, ZL); X_ = lambda a, e: sorted((s*(BW+a), s*(BW+e))); b, r, k = B(), B(), B(); S = lambda *q: slot_(*q, fy, fz)
    HA = [rrect(*sorted((fy(a), fy(e)))[:1], fz(v1), *sorted((fy(a), fy(e)))[1:], fz(v0), 5) for a, e, v0, v1 in (((291, 385, 435, 495), (700, 794, 435, 495)) if R else ((214, 335, 471, 553), (705, 826, 471, 553)))]
    top, mid = rect(F0, 152, 449, 306), rect(F0, SPLIT, 449, 116); sheet_axis(b, top, *X_(-1.6, 0), 'shell', 'x'); sheet_axis(b, mid.difference(unary_union([q.buffer(1) for q in HA])), *X_(-1.6, 0), 'shell', 'x'); b.prism(rect(F0, 114, 449, 154), *X_(-3, -1.6), 'shell', 'x')
    lay = lambda g, t=1., m='shell': (r.prism(g, *X_(-.2, t), m, 'x'), r.prism(outline(g, .9), *X_(t, t+.35), 'rim', 'x'))
    if R:
        for q in ((222, 290, 359, 301), (222, 341, 359, 351), (222, 407, 359, 417), (222, 588, 359, 598), (222, 628, 359, 638), (375, 286, 389, 353), (417, 286, 431, 353), (617, 290, 626, 352), (844, 290, 853, 352), (417, 404, 431, 640)): lay(S(*q), 1.3)
        lay(rect(fy(172), fz(268), fy(888), fz(253)), 1.2); lay(rect(fy(168), fz(650), fy(187), fz(268)), 1.4); lay(outline(rect(fy(188), fz(362), fy(202), fz(283)), 1.2), .8)
        sc = [(p, 260) for p in (212, 327, 443, 558, 673, 788, 872)]+[(p, 277) for p in (485, 620, 755)]+[(180, 278), (180, 303), (180, 417), (180, 512), (180, 622), (405, 298), (405, 408), (405, 518), (405, 628), (232, 539), (380, 539)]+[(p, 638) for p in (485, 620, 755)]+[(882, 285), (882, 349), (882, 450), (882, 552)]
    else:
        for q in ((172, 422, 188, 588), (840, 422, 856, 588)): lay(S(*q), 1.3)
        [lay(rrect(fy(e), fz(v1), fy(a), fz(v0), 3).difference(rrect(fy(e)+1.4, fz(v1)+1.4, fy(a)-1.4, fz(v0)-1.4, 2)), .8) for a, e, v0, v1 in ((220, 329, 422, 460), (715, 797, 422, 460), (615, 645, 237, 356))]
        lay(rect(fy(876), fz(609), fy(599), fz(405)).difference(rect(fy(660), -400, fy(603), 400)).difference(unary_union([q.buffer(4) for q in HA])), .9); lay(rect(fy(658), fz(604), fy(604), fz(407)), 1.6); lay(rect(fy(876), fz(226), fy(92), fz(209)), 1.3); lay(rect(fy(895), fz(609), fy(877), fz(212)), 1.3)
        sc = [(p, 218) for p in (127, 307, 487, 666, 845)]+[(p, q) for p in (180, 344) for q in (247, 277, 308, 338)]+[(361, 257), (361, 330), (100, 239), (100, 338), (606, 250), (606, 325), (672, 249), (694, 249), (783, 249), (864, 249), (672, 323), (694, 323), (783, 323), (864, 323), (655, 338), (682, 348)]+[(886, q) for q in (238, 254, 269, 416, 430, 585, 599)]+[(p, 416) for p in (100, 119, 591, 612, 650, 672, 694, 783, 864)]+[(p, 594) for p in (100, 119, 591, 612, 650, 672, 694, 783, 864)]+[(p, 506) for p in (591, 612, 650, 672)]+[(361, q) for q in (434, 506, 579)]+[(612, 435), (650, 435), (612, 576), (650, 576)]
    c.part(P, 'Side panel sheet', b, 0, 'Black powder-coated steel.'); c.part(P, 'Pressed ribs', r, 0, 'Ribs pressed into the sheet make it stiff without making it heavy.'); [recess_screw(k, s*(BW+.4), fy(p), fz(q), 2.4, s, 'x') for p, q in sc]; c.part(P, 'Side screws', k, 0, recalc=True)
    b, k = B(), B(); rail(b, k, s, 134); c.part('Slide rail', 'Upper slide rail', b, .2, 'Lets the server glide out of the rack like a drawer.', seg=1); c.part('Slide rail', 'Rail balls and screws', k, 0, 'Steel balls carry the weight.', recalc=True)
    b, k, m = B(), B(), B(); [handle(b, k, m, s, q) for q in HA]; c.part('Lift handles', 'Handle trays', b, .3); c.part('Lift handles', 'Drop handles', k, 0, 'A loaded 14U server needs several people or a lift.', recalc=True); c.part('Lift handles', 'Handle screws', m, 0, recalc=True)
    b = B(); inner = lambda a, e: sorted((s*(BW-a), s*(BW-e)))
    b.box(*inner(1.7, 3.1), 330, 445, -100, 30, 'galv')
    for y0, y1 in ((-398, -376), (425, 447)): b.box(*inner(1.7, 3.1), y0, y1, SPLIT, 304, 'galv')
    b.box(*inner(1.7, 14), -398, 447, 302.6, 304, 'galv'); c.part('Inner frame', 'Inner frame', b, .15, 'Bright galvanised posts behind the black sheet carry the lid.')
    return c
def lid():
    c = Comp('LID', 'Top cover'); N = 'Cover'; c.group(N, (0, 0, 90), 0, .6); c.group('Front cover', (0, -120, 60), .1, .8); c.group('Lid screws', (0, 0, 150), 0, .5); z = 309.4; ribs = lambda P, w, close=False: line([(TX(a), TY(e)) for a, e in P], w*.826, 1, 1).buffer(.01)
    b = B(); yS = TY(655.5); b.prism(rect(-BW, yS+.4, BW, 450), z, z+1.6, 'shell', 'z'); [b.box(*sorted((s*BW, s*(BW-1.4))), yS+1, 449, 299, z, 'shell') for s in (-1, 1)]; b.box(-BW, BW, 448.4, 450, 306.2, z, 'shell'); c.part(N, 'Top cover', b, .25, 'Lifts off without tools after sliding four latches.')
    R_ = [([(303, 257), (721, 257)], 21), ([(284, 169), (318, 169)], 18), ([(373, 169), (409, 169)], 18), ([(454, 169), (583, 169)], 18), ([(626, 169), (720, 169)], 18), ([(679, 169), (679, 257)], 21), ([(406, 288), (406, 480)], 20), ([(358, 348), (406, 348)], 18), ([(512, 288), (512, 480)], 20), ([(618, 288), (618, 480)], 20), ([(618, 348), (666, 348)], 18), ([(300, 400), (300, 480)], 20), ([(723, 400), (723, 480)], 20), ([(302, 511), (722, 511)], 20)]+[([(p, 541), (p, 622)], 20) for p in (406, 512, 618)]
    F_ = [([(322, 774), (704, 774)], 26)]; g = unary_union([ribs(*q) for q in R_]); f = unary_union([ribs(*q) for q in F_]); lr = lambda q, h=1.5: (b.prism(q, z+1.5, z+1.6+h, 'shell', 'z'), b.prism(outline(q, 1.), z+1.6+h, z+1.95+h, 'rim', 'z'))
    b = B(); lr(round_in(g, 3)); 
    for s in (-1, 1): q = Polygon([(s*TX(1024-p) if s > 0 else TX(p), TY(e)) for p, e in ((248, 243), (274, 243), (274, 312), (342, 312), (342, 383), (274, 383), (274, 426), (248, 426))]); q = q if q.is_valid else q.buffer(0); lr(q.difference(unary_union([rrect(*sorted((s*TX(1024-266), s*TX(1024-325)))[:1], TY(362), *sorted((s*TX(1024-266), s*TX(1024-325)))[1:], TY(336), 3)])).intersection(rect(-BW, -500, BW, 500)), .7)
    c.part(N, 'Pressed ribs', b, 0, 'Pressed ribs keep the wide sheet flat.')
    b, k = B(), B()
    for s in (-1, 1):
        for e in (349, 608): x0, x1 = sorted((s*TX(1024-267), s*TX(1024-324))); y0, y1 = TY(e+13), TY(e-13); b.prism(rrect(x0, y0, x1, y1, 3).difference(rrect(x0+1.6, y0+1.6, x1-1.6, y1-1.6, 2)), z+1.6, z+3, 'black', 'z'); b.prism(rrect(x0+1.6, y0+1.6, x1-1.6, y1-1.6, 2), z+1.6, z+1.8, 'dark', 'z'); xc = (x0+x1)/2+s*(-2); k.prism(rrect(xc-16, y0+4, xc+16, y1-4, 2), z+1.8, z+3.6, 'shell2', 'z'); [k.box(xc-4+i*3.2, xc-2.4+i*3.2, y0+7, y1-7, z+3.6, z+4.6, 'gunscrew') for i in range(5)]
    c.part(N, 'Latch frames', b, .3); c.part(N, 'Sliding latches', k, .3, 'Slide all four to free the cover.')
    b = B(); FC = 'Front cover'; b.prism(rect(-BW, F0+.4, BW, yS-.4), z, z+1.6, 'shell', 'z'); [b.box(*sorted((s*BW, s*(BW-1.4))), F0+1, yS-1, 299, z, 'shell') for s in (-1, 1)]; c.part(FC, 'Front cover', b, .25, 'Fixed plate above the drives and front fans.')
    # the front plate is shorter here than in the photo because the red frame takes the first 46 mm
    ft = lambda p: float(np.interp(p, (655, 870), (yS, F0))); b = B(); fr = lambda a, y0, e, y1, r=4: rrect(TX(a), ft(y1), TX(e), ft(y0), r); lr(outline(fr(276, 686, 748, 844, 8), 1.6), .9); lr(fr(311, 761, 713, 787, 9)); comb = lambda y0, y1, d: unary_union([fr(293, y0, 731, y1, 2)]+[fr(p-10, min(y0, d), p+10, max(y1, d), 4) for p in (303, 406, 512, 616, 721)]); lr(outline(unary_union([comb(738, 743, 711), comb(803, 808, 828)]+[fr(p-10, 712, p+10, 828, 3) for p in (303, 721)]), 1.6), .9); c.part(FC, 'Front cover ribs', b, 0)
    b = B(); sc = [(p, 143) for p in (338, 424, 512, 599, 686)]+[(p, q) for p in (346, 431, 604) for q in (187, 236)]+[(p, q) for p in (260, 331, 693, 764) for q in (330, 367, 589, 627)]+[(p, 646) for p in (317, 438, 585, 706)]; [recess_screw(b, TX(p), TY(q), z+1.6, 2.4, 1, 'z') for p, q in sc]; c.part('Lid screws', 'Cover screws', b, 0, recalc=True)
    b = B(); sc = [(p, 665) for p in (317, 438, 585, 706)]+[(p, q) for p in (258, 766) for q in (673, 752, 832)]+[(p, 858) for p in (268, 343, 427, 512, 597, 682, 757)]+[(p, 698) for p in (346, 679)]+[(p, 747) for p in (346, 512, 679)]; [recess_screw(b, TX(p), ft(q), z+1.6, 2.4, 1, 'z') for p, q in sc]; c.part(FC, 'Front cover screws', b, 0, recalc=True)
    return c
def base():
    c = Comp('BASE', 'Chassis'); T = 'Chassis tray'; c.group(T); c.group('Power backplane', (0, 0, 210), .1, .8); c.group('Module shelf', (0, 60, 300), 0, .7); c.group('Lower slide rails', (0, 0, -90), 0, .7); D = 'Power supply bay'; c.group(D, (0, 170, 0), .1, .8)
    b, r, k = B(), B(), B(); sheet_axis(b, rect(-BW, F0, BW, 450), -311, -309.4, 'shell', 'z'); sheet_axis(b, rect(-BW+1.7, F0, BW-1.7, 449), -309.4, -308.6, 'galv', 'z')
    for s in (-1, 1): b.box(*sorted((s*BW, s*(BW-1.6))), F0, 449, -309.4, SPLIT, 'shell'); b.box(*sorted((s*(BW-1.6), s*(BW-2.6))), F0, 449, -308.6, SPLIT+3, 'galv'); b.box(*sorted((s*(BW-1.6), s*(BW-13))), F0, 449, SPLIT+3, SPLIT+4.4, 'galv')
    c.part(T, 'Chassis tray', b, 0, 'Black outside, bright galvanised steel inside. Everything else bolts into it.')
    for s, fy, fz, q_ in ((1, YRR, ZR, ((222, 694, 359, 704), (222, 734, 359, 745), (375, 690, 389, 748))), (-1, YL, ZL, ((174, 685, 186, 737), (258, 685, 270, 737), (715, 705, 848, 717)))):
        X_ = lambda a, e: sorted((s*(BW+a), s*(BW+e))); [(r.prism(slot_(*q, fy, fz), *X_(-.2, 1.3), 'shell', 'x'), r.prism(outline(slot_(*q, fy, fz), .9), *X_(1.3, 1.65), 'rim', 'x')) for q in q_]
        if s < 0: r.prism(outline(rrect(fy(645), fz(798), fy(615), fz(657), 3), 1.4), *X_(-.2, .8), 'shell', 'x'); r.prism(rect(fy(895), -309, fy(877), fz(653)), *X_(-.2, 1.3), 'shell', 'x')
        else: r.prism(rect(fy(174), -309, fy(187), fz(684)), *X_(-.2, 1.4), 'shell', 'x')
        [recess_screw(k, s*(BW+.4), fy(p), fz(q), 2.4, s, 'x') for p, q in ([(180, 745), (180, 760), (424, 702), (424, 744), (405, 738), (540, 736), (653, 736), (766, 736), (846, 736), (882, 695), (882, 760)] if s > 0 else [(100, 665), (119, 714), (158, 714), (119, 798), (361, 681), (361, 754), (606, 681), (606, 778), (672, 684), (694, 684), (783, 684), (864, 684), (672, 758), (694, 758), (783, 758), (864, 758), (672, 779), (694, 779), (783, 779), (864, 779), (655, 803), (752, 804), (846, 804), (886, 668), (886, 756), (886, 785)])]
    c.part(T, 'Pressed ribs', r, .5); c.part(T, 'Chassis screws', k, 0, recalc=True); b = B(); [b.cyl((x, z-80, -308.6), 3.2, 27.8, 'brass', 'z', 6) for x in (-206, 0, 206) for z in (-214, -112, 58, 214)]; c.part(T, 'Board standoffs', b, 0, 'Brass posts lift the processor board off the floor.')
    b, k = B(), B(); [rail(b, k, s, -123) for s in (-1, 1)]; c.part('Lower slide rails', 'Lower slide rails', b, .2, 'The second pair of rails. Four rails share the weight.', seg=1); c.part('Lower slide rails', 'Lower rail balls and screws', k, 0, recalc=True)
    b = B(); PX = [FX(p) for p in (333.5, 424, 514.5, 603.5, 693.5)]; [b.box(x-.5, x+.5, 156, 444, -308.6, -157, 'galv') for x in PX]; c.part(D, 'Power supply dividers', b, .1, 'Steel guides keep the six supplies apart.')
    b = B(); hexplate(b, rect(-214, 156, 214, 446), [rect(-190, 170, -10, 236), rect(10, 170, 190, 236)], 9, -156.4, -155.2, 'galv', axis='z'); b.box(-214, 214, 156, 157.2, -155.2, -145, 'galv'); hexplate(b, rect(-214, 230, 214, 446), [rect(-190, 300, 190, 420)], 9, -45, -43.8, 'galv', axis='z'); [b.box(*sorted((s*214, s*212.8)), 230, 446, -155.2, -45, 'galv') for s in (-1, 1)]; b.box(-200, 200, 236, 446, -98.4, -97.4, 'galv'); c.part('Module shelf', 'Network module shelf', b, 0, 'Holds the two network modules above the power supplies.')
    G = 'Power backplane'; y = 146; bx = (-212, -306, 212, -160); im = [art(*bx, GREEN, s, 5, [([(-200, -232), (200, -232)], 12, 3)], [[(-205, -300), (205, -300), (205, -262), (-205, -262)], [(-205, -205), (205, -205), (205, -165), (-205, -165)]], [], 90, 40) for s in (51, 52)]; board_mat('pbp', 'Power backplane board', *bx, *im, GREEN['base']); b = B(); b.prism(rect(*bx), y, y+2.4, 'pbp'); c.part(G, 'Power backplane board', b, 0, 'Combines the output of six supplies. If one fails the others carry on.')
    b, k = B(), B(); PC = [(-FX(p)) for p in (288, 378.5, 469, 559, 648.5, 737.5)]
    for x in PC: b.prism(rrect(x-27, -212, x-17, -160.5, 1), y+2.4, y+13, 'black'); [b.box(x-25.4+i*3.4, x-23.6+i*3.4, y+13, y+13.3, -209, -164, 'gold') for i in range(3)]; [can(k, x-14+i*9.6, z_, y, 4.4, 17, 'can', 'chip') for i in range(4) for z_ in (-290, -279)]; k.box(x-12, x+16, y-5, y, -190, -180, 'chip')
    c.part(G, 'Supply sockets', b, .2, 'Each supply plugs in here by itself.'); c.part(G, 'Reserve capacitors', k, 0, 'Hold the voltage steady when the load jumps.')
    b = B()
    for s in (-1, 1):                                       # copper bars climb to the accelerator deck
        for i, (m, dz) in enumerate((('cu', 0), ('cu', 14))): b.box(*sorted((s*20, s*206)), y-10-i*8, y-7-i*8, -250+dz*2.2, -226+dz*2.2, m); x = s*(150+i*36); b.box(x-13, x+13, y-10-i*8, y-7-i*8, -250+dz*2.2, 6, m); b.box(x-13, x+13, y-10-i*8, y+44, 6, 9, m); [b.prism(circ(x, z_, 5, 6), y-14-i*8, y-10-i*8, 'steel') for z_ in (-238+dz*2.2, -40)]
        [b.prism(circ(s*q, -238+dz*2.2, 5, 6), y-14-i*8, y-10-i*8, 'steel') for q in (40, 90) for i, dz in ((0, 0), (1, 14))]; [b.cyl((s*q, y-7, -238), 4, 7, 'brass', 'y', 12) for q in (40, 90, 150)]
    c.part(G, 'Copper bus bars', b, .4, 'Solid copper carries the full current of the accelerators up to their deck. Routing is illustrative.')
    return c
