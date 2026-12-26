"""Chassis, top cover and side walls, traced from the top and side photos. Coordinates are those of the whole server."""
from common import *
# right photo: front at the left, body 92..940 x 283..740 px. left photo: front at the right, body 90..930 x 236..793 px. top photo: rear at the top, body 257..768 x 119..909 px
YRR, ZR = (lambda p: YF+(p-92)*856/848), (lambda p: (511.5-p)*444/457)
YL, ZL = (lambda p: YR-(p-90)*856/840), (lambda p: (514.5-p)*444/557)
TX, TY = (lambda p: (p-512.5)*430/511), (lambda p: YR-(p-119)*856/790)
DECKZ, DECKY = 30., 41.; F0 = -396                         # height of the GPU baseboard, middle of the deck front to back (the board ends 135 mm before the rear face, measured in NVIDIA's GPU tray figure); the front assembly ends at F0
def side(s):
    R = s > 0; c = Comp('SIDER' if R else 'SIDEL', ('Right' if R else 'Left')+' side wall'); P = 'Side wall'; c.group(P); c.group('Slide rail', (s*110, 0, 0), 0, .7); c.group('Inner frame', (-s*80, 0, 0), .1, .8); fy, fz = (YRR, ZR) if R else (YL, ZL)
    X_ = lambda a, e: sorted((s*(BW+a), s*(BW+e))); b, r, k = B(), B(), B()
    S = lambda x0, y0, x1, y1, q=None: rrect(min(fy(x0), fy(x1)), min(fz(y0), fz(y1)), max(fy(x0), fy(x1)), max(fz(y0), fz(y1)), q or abs(fz(y0)-fz(y1))/2-.1)
    mesh = [S(676, 422, 822, 468, 1), S(676, 554, 822, 600, 1)] if R else [S(113, 325, 142, 446, 1), S(191, 436, 343, 466, 1), S(113, 577, 142, 748, 1), S(191, 733, 343, 761, 1)]
    pl = rect(F0, -221, 425, 210.6)
    for i, q in enumerate(mesh):                            # square vents, punched as real holes
        x0, z0, x1, z1 = q.bounds; pl = pl.difference(q); e = B(); g = B(); sqmesh(q, q.bounds, 5.6, 4.3, rect(-999, -999, -998, -998), g, 0, 1.6, 'shell')
        g.v = [(s*(BW-v[1]), v[0], v[2]) for v in g.v]; g.f = [f[::-1] if s < 0 else f for f in g.f]; b.join(g)
    sheet_axis(b, pl, *X_(-1.6, 0), 'shell', 'x'); b.prism(rect(-428, -221, F0, 221), *X_(-1.4, -.2), 'shell', 'x'); c.part(P, 'Side wall sheet', b, 0, 'Black powder-coated steel, one sheet from top to bottom.', recalc=False)
    lay = lambda g, t=1.: (r.prism(g, *X_(-.2, t), 'shell', 'x'), r.prism(outline(g, .7), *X_(t, t+.3), 'rim', 'x'))
    if R:
        [lay(S(*q, 3)) for q in ((163, 326, 872, 360), (165, 664, 872, 697), (676, 377, 822, 404), (676, 619, 822, 645))]
        [r.prism(rect(fy(a), fz(v)-.4, fy(e), fz(v)+.4), *X_(-.1, .3), 'rim', 'x') for a, e, v in ((139, 936, 309), (139, 936, 714))]; r.prism(rect(fy(136.5)-.4, -220, fy(136.5)+.4, 220), *X_(-.1, .3), 'rim', 'x')
        sc = [(p, 297) for p in (159, 404, 651, 896)]+[(p, 727) for p in (159, 404, 651, 896)]+[(p, 343) for p in (201, 220, 423, 442, 615, 634, 822)]+[(p, 680) for p in (201, 220, 423, 442, 615, 634, 822)]+[(144, 322), (144, 459), (144, 564), (144, 702), (128, 297), (128, 326), (128, 414), (128, 604), (128, 694), (128, 727)]+[(653, q) for q in (322, 380, 459, 564, 643, 702)]+[(883, q) for q in (322, 380, 459, 564, 643, 702)]+[(923, q) for q in (320, 372, 402, 448, 577, 625, 650, 703)]
    else:
        [lay(S(*q)) for q in ((190, 340, 829, 355), (190, 669, 829, 684), (512, 739, 829, 758))]
        r.prism(rect(fy(888), fz(252.5)-.4, fy(92), fz(252.5)+.4), *X_(-.1, .3), 'rim', 'x'); r.prism(rect(fy(889)-.4, -220, fy(889)+.4, 220), *X_(-.1, .3), 'rim', 'x')
        sc = [(p, 245) for p in (316, 503, 669, 832)]+[(p, 776) for p in (421, 669, 834)]+[(p, q) for p in (171, 368) for q in (277, 421, 578, 734)]+[(p, q) for p in (400, 470, 501, 582, 671, 759, 840) for q in (463, 561)]+[(470, q) for q in (298, 380, 641, 723)]+[(873, 271), (873, 436), (873, 748), (820, 436), (820, 588), (903, 254), (903, 424), (903, 512), (903, 579), (903, 776)]+[(101, q) for q in (264, 319, 392, 499, 525, 631, 704, 776)]
        for px in (470, 400, 501, 582, 671, 759, 840):      # large bosses around the main fasteners
            for q in ((463, 561) if px != 470 else (463, 561, 298, 380, 641, 723)): ringlathe(r, [(4.6, 0), (6.4, 0), (6.4, .5), (4.6, .5), (4.6, 0)], 'rim', (s*BW, fy(px), fz(q)), s, 24, 'x')
    c.part(P, 'Pressed ribs', r, 0, 'Ribs pressed into the sheet make it stiff without making it heavy.'); [recess_screw(k, s*(BW+.2), fy(p), fz(q), 2.1, s, 'x') for p, q in sc]; c.part(P, 'Side screws', k, 0, recalc=True)
    # ---- telescopic slide rail in the middle of the wall
    b, k = B(), B(); z = 0.; x = lambda v: s*(BW+v); bb = lambda a, e, y0, y1, z0, z1, m: b.box(*sorted((x(a), x(e))), y0, y1, z0, z1, m); y0, y1 = (YRR(105), YRR(890)) if R else (YL(875), YL(119))
    bb(0, 1.4, y0, y1, z-26, z+26, 'shell2'); [bb(1.4, 7, y0, y1, *q, 'shell2') for q in ((z-26, z-23), (z+23, z+26))]; bb(2, 5.4, y0+6, y1-40, z-20, z+20, 'gund'); [bb(5.4, 8.6, y0+6, y1-40, *q, 'gund') for q in ((z-20, z-17.6), (z+17.6, z+20))]
    a, e = (y0+90, y0+235) if R else (y1-370, y1-60); bb(5.4, 8, a, e, z-13, z+13, 'grey'); [bb(8, 9, a+4, e-4, *q, 'shell2') for q in ((z-12, z-3), (z+3, z+12))]
    [k.cyl((x(6), y0+20+i*13, z+t*15.6), 1.7, s*1.2, 'steel', 'x', 8) for i in range(int((y1-y0-80)/13)) for t in (-1, 1)]; [recess_screw(k, x(5.4), y0+t*(y1-y0), z+o, 2.3, s, 'x', 'steel') for t in (.05, .36, .46, .66, .7) for o in ((0,) if t in (.05, .46) else (-10, 10))]; [recess_screw(k, x(1.4), y1-14-i*9, z+o, 1.7, s, 'x', 'steel') for i in range(3) for o in (-14, 0, 14)]
    c.part('Slide rail', 'Slide rail', b, .2, 'Lets the server glide out of the rack like a drawer. It carries about 140 kg.', seg=1); c.part('Slide rail', 'Rail balls and screws', k, 0, 'Steel balls carry the weight.', recalc=True)
    if R: b = B(); b.box(*sorted((x(0), x(7))), YRR(903), YRR(953), ZR(562), ZR(459), 'shell2'); b.box(*sorted((x(7), x(12))), YRR(920), YRR(953), ZR(560), ZR(461), 'shell2'); recess_screw(b, x(12), YRR(935), ZR(511), 2.4, s, 'x', 'steel'); c.part('Slide rail', 'Rear rail bracket', b, .5, 'Hooks the rail to the rear post of the rack.')
    b = B(); q = lambda a, e: sorted((s*(BW-a), s*(BW-e))); [b.box(*q(1.7, 2.9), a, e, -219, 217, 'galv') for a, e in ((F0+2, F0+22), (330, 352))]; b.box(*q(1.7, 12), F0+2, 350, 215.6, 217, 'galv'); b.box(*q(1.7, 2.9), F0+22, 330, 196, 217, 'galv'); c.part('Inner frame', 'Inner frame', b, .12, 'Bright galvanised strips behind the black sheet carry the covers.'); return c
def lid():
    c = Comp('LID', 'Top covers'); N = {'Rear cover': (0, 90, 60), 'GPU cover': (0, 0, 110), 'Front cover': (0, -90, 60)}; [c.group(g, o, .05, .7) for g, o in N.items()]; c.group('Cover screws', (0, 0, 190), 0, .55); z = 220.4; t = z+1.6
    R = lambda x0, y0, x1, y1, r=3: rrect(TX(x0), TY(y1), TX(x1), TY(y0), r); up = lambda b, g, h=.9: (b.prism(g, t-.1, t+h, 'shell', 'z'), b.prism(outline(g, .7), t+h, t+h+.3, 'rim', 'z')); down = lambda b, g: b.prism(outline(g, .8), t-.05, t+.35, 'rim', 'z')
    for g, y0, y1 in (('Rear cover', 119, 401), ('GPU cover', 403, 709.5), ('Front cover', 711, 907)):
        b = B(); parts = [(257, 620.6), (622.4, 768)] if g == 'Rear cover' else [(257, 768)]
        for a, e in parts: b.prism(rect(TX(a), TY(y1), TX(e), TY(y0)), z, t, 'shell', 'z')
        [b.box(*sorted((s*BW, s*(BW-1.3))), TY(y1)+1, TY(y0)-1, 211, z, 'shell') for s in (-1, 1)]; c.part(g, g, b, .3, {'GPU cover': 'Slides off without tools after releasing two latches. The front row of GPUs and the switch chips are below it.', 'Rear cover': 'Covers the rear row of GPUs and the empty space behind the deck.', 'Front cover': 'Fixed plate above the front fans.'}[g])
    b = B(); [up(b, R(*q, 6)) for q in ((275, 140, 358, 156), (400, 140, 483, 156), (525, 140, 608, 156))]; up(b, R(283, 239, 314, 328, 4)); up(b, R(659, 144, 747, 380, 5)); c.part('Rear cover', 'Rear cover ribs', b, 0)
    b = B(); [up(b, R(*q, 7)) for q in ((278, 431, 297, 509), (728, 431, 747, 509), (278, 669, 748, 687))]; down(b, R(372, 404, 652, 431, 4)); c.part('GPU cover', 'GPU cover ribs', b, 0, 'Pressed ribs keep the wide sheet flat.')
    b = B(); f = R(285, 730, 741, 885, 6); tab = lambda y0, y1: poly([(TX(478), TY(y0)), (TX(488), TY(y1)), (TX(536), TY(y1)), (TX(546), TY(y0))]); f = round_in(f.difference(tab(728, 743)).difference(tab(887, 871)), 1.5); down(b, f); b.prism(f.buffer(-.8), t-.05, t+.25, 'shell', 'z'); [(b.prism(outline(R(*q, 3), 1.4), t+.2, t+1.3, 'black', 'z'), b.prism(R(*q, 3).buffer(-1.3), t+.2, t+.5, 'shell2', 'z'), b.prism(R(q[0]+3, q[3]-8, q[2]-3, q[3]-3, 1), t+.5, t+1.6, 'shell2', 'z')) for q in ((308, 829, 335, 872), (690, 829, 717, 872))]; c.part('Front cover', 'Front cover ribs', b, 0)
    for g, L in (('Rear cover', [(273, 347, 335, 377, 1)]), ('GPU cover', [(273, 551, 335, 580, 1), (691, 551, 752, 580, -1)])):
        b, k = B(), B()
        for x0, y0, x1, y1, d in L:
            q = R(x0, y0, x1, y1, 3); b.prism(outline(q, 1.7), t, t+2.2, 'black', 'z'); b.prism(q.buffer(-1.6), t, t+.3, 'dark', 'z'); xc = TX((x0+x1)/2)-d*5; ym = TY((y0+y1)/2); k.prism(rrect(xc-15, ym-8, xc+15, ym+8, 1.6), t+.3, t+2.4, 'shell2', 'z'); [k.box(xc-6+i*2.6, xc-4.8+i*2.6, ym-5, ym+5, t+2.4, t+3.2, 'gunscrew') for i in range(5)]
            if g == 'GPU cover': q = R(x0+18, 525, x1-17, 544, 2.4); b.prism(outline(q, 1.6), t, t+2, 'black', 'z'); b.prism(q.buffer(-1.5), t, t+1, 'shell2', 'z')
        c.part(g, g+' latch frames', b, .25); c.part(g, g+' sliding latches', k, .25, 'Slide to release the cover.')
    b = B(); sc = [(p, 148) for p in (378, 503)]+[(p, q) for p in (378, 503) for q in (210, 271, 319, 381)]+[(635, q) for q in (152, 238, 323, 385)]+[(667, 127), (734, 127), (264, 362), (344, 362)]+[(p, 702) for p in (381, 512, 643)]+[(264, 566), (344, 566), (681, 566), (760, 566), (285, 536), (326, 536), (698, 536), (741, 536)]+[(p, 720) for p in (270, 366, 463, 561, 659, 755)]+[(p, 743) for p in (366, 463, 561, 659)]+[(p, 807) for p in (270, 366, 463, 561, 659, 755)]+[(p, q) for p in (270, 755) for q in (743, 873)]+[(p, 873) for p in (366, 463, 561, 659)]+[(p, 897) for p in (270, 366, 463, 561, 659, 755)]
    [recess_screw(b, TX(p), TY(q), t+.2, 2 if p not in (264, 344, 681, 760, 285, 326, 698, 741) else 1.4, 1, 'z') for p, q in sc]; c.part('Cover screws', 'Cover screws', b, 0, recalc=True); return c
def base():
    c = Comp('BASE', 'Chassis'); T, S_, D, G = 'Chassis tray', 'Deck rails', 'Power supply bay', 'Power backplane'; c.group(T); c.group(S_, (0, 0, 210), 0, .7); c.group('Processor tray', (0, -60, 105), .05, .75); c.group(D, (0, 190, 0), .1, .8); c.group(G, (0, 0, 250), .1, .8)
    b = B(); sheet_axis(b, rect(-BW+1.8, F0, BW-1.8, 425), -222, -220.6, 'shell', 'z'); sheet_axis(b, rect(-BW+2, F0, BW-2, 424), -220.6, -219.8, 'galv', 'z'); [b.box(*sorted((s*(BW-3), s*(BW-3.9))), F0, 350, -219.8, -157, 'galv') for s in (-1, 1)]; c.part(T, 'Chassis tray', b, 0, 'Black outside, bright galvanised steel inside. Everything else bolts into it.')
    b = B(); sheet_axis(b, rect(-209.9, -315.5, 209.9, 299), -173.3, -172.5, 'galv', 'z'); [b.box(*sorted((s*209.9, s*208.9)), -315.5, 415.5, -172.5, -91.1, 'galv') for s in (-1, 1)]; [b.cyl((x, z_+22, -172.5), 3.2, 1.1, 'brass', 'z', 6) for x in (-204, 0, 204) for z_ in (-202, -104, 62, 202)]; [b.cyl((x, z_-253, -172.5), 3.2, 1.1, 'brass', 'z', 6) for x in (-198, 0, 198) for z_ in (-54, 40)]; c.part('Processor tray', 'Processor tray', b, 0, 'Carries the processor board and the network board. It slides out as one drawer.')
    b = B()
    for s in (-1, 1): b.box(*sorted((s*211.6, s*210.4)), -300, 404, -19, 27, 'galv'); b.box(*sorted((s*211.6, s*192)), -300, 404, 3.6, 5, 'galv'); [screw(b, s*210.4, y, -11, 2.4, 'steel', 'x', -s) for y in range(-280, 400, 80)]
    c.part(S_, 'GPU deck rails', b, 0, 'Two steel ledges hold the GPU deck.')
    b = B(); [b.box(-FX(p)-.5, -FX(p)+.5, 128, 420, -219.8, -159.5-DROP, 'galv') for p in (247.5, 380.2, 512, 644, 776)]; sheet_axis(b, rect(-211, 128, 211, 420), -159.5-DROP, -158.3-DROP, 'galv', 'z'); [b.box(*sorted((s*211, s*210)), 200, 420, -158.3-DROP, -68-DROP, 'galv') for s in (-1, 1)]; c.part(D, 'Supply and network bay', b, 0, 'Steel guides for six power supplies, with room for the motherboard tray on top.')
    y = 118; bx = (-208, -218, 208, -182); im = [art(*bx, GREEN, s, 5, [([(-200, -192), (200, -192)], 5, 2.)], [[(-204, -216), (204, -216), (204, -204), (-204, -204)]], [], 90, 40) for s in (51, 52)]; board_mat('pbp', 'Power backplane board', *bx, *im, GREEN['base']); b = B(); b.prism(rect(*bx), y, y+2.4, 'pbp'); c.part(G, 'Power backplane board', b, 0, 'Combines the output of six supplies. Five are enough, so one can fail without stopping the server.')
    b, k = B(), B()
    for p in (181, 314, 446.5, 578, 710, 842): x = -FX(p); b.prism(rrect(x-27, FZ(862)-28, x+27, FZ(862)-17, 1), y+2.4, y+11, 'black'); [b.box(x-25+i*8, x-18.4+i*8, y+11, y+11.3, FZ(862)-25, FZ(862)-20, 'gold') for i in range(6)]; [can(k, x-22+i*11, -187, y, 4.2, 14, 'can', 'chip') for i in range(5) if not 152 < abs(x-22+i*11) < 210]
    c.part(G, 'Supply sockets', b, .2, 'Each supply plugs in here by itself.'); c.part(G, 'Reserve capacitors', k, 0, 'Hold the voltage steady when the load jumps.')
    b = B()
    for s in (-1, 1):
        for i, z_ in enumerate((-197, -208.5)):
            yy = y-7-i*4.5; b.box(*sorted((s*14, s*201)), yy, yy+3, z_-4.6, z_+4.6, 'cu'); xa, xb = sorted((s*191, s*201)); yv = -323.8-i*5; zt = -150+i*16
            b.box(xa, xb, yv, yy, z_-1.5, z_+1.5, 'cu'); b.box(xa, xb, yv, yv+3.1, z_-1.5, zt, 'cu'); b.prism(circ(s*196, zt-5, 3.4, 6), yv-3, yv, 'steel')      # forward under the tray, then up to the midplane
            if i: b.cyl((s*196, yv+3.1, zt-5), 3, -320.65-yv-3.1, 'cu', 'y', 14)
            [b.prism(circ(s*q, z_, 3.8, 6), yy-3, yy, 'steel') for q in (40, 100)]; [b.cyl((s*q, yy+3, z_), 3, y-yy-3, 'brass', 'y', 12) for q in (40, 100)]
    c.part(G, 'Copper bus bars', b, .4, 'Solid copper runs under the motherboard tray to the midplane, which feeds both trays. Routing is illustrative.'); return c
def traylid():
    c = Comp('TLID', 'Motherboard tray lid'); G, D = 'Main lid', 'I/O door'; c.group(G); c.group(D, (0, 90, 20), .1, .8); z0, z1 = -90.95, -90.05
    for g, nm, y0, y1, n in ((G, 'Main lid', -298, 213, 'Closes the drawer and guides the air over the processors.'), (D, 'I/O door', 213.6, 415.4, 'The rear part of the lid opens on its own, for the network cards and boot drives.')):
        b = B(); sheet_axis(b, rect(-208.7, y0, 208.7, y1).difference(unary_union([Polygon([(x+3.2*cos(a*pi/12), y+3.2*sin(a*pi/12)) for a in range(24)]) for x in (-150, 150) for y in (y0+30, y1-30)])), z0, z1, 'galv', 'z'); [b.box(*sorted((s*208.7, s*207.8)), y0, y1, z0-8, z0, 'galv') for s in (-1, 1)]; c.part(g, nm, b, 0, n)
    return c
