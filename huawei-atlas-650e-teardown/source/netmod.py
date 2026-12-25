"""Network and management module, 396 x 40 mm face, traced from the rear photo. Origin at the middle of the face, body runs towards +Y."""
from common import *
def G_(u): return (u-692)*482/654/2.456                    # enlarged rear photo: module runs from u = 35 to 1350, v = 418 to 548
def V_(v): return (483-v)*622/820/2.456
FACE = ('Module face', 'Port cages', 'Port contacts', 'Link lights', 'Service ports', 'Thumbscrews', 'Ejector levers')
def netmod():
    c = Comp('NET', 'Network module'); F = 'Face plate'; c.group(F, (0, -70, 0), 0, .6); c.group('Port cages', (0, -35, 0), .1, .7); c.group('Tray'); G = 'Network board'; c.group(G, (0, 0, 46), .15, .9, rot=FLAT); c.group('Cover', (0, 0, 120), 0, .8); H = 'Heatsinks'; c.group(H, (0, 0, 84), .1, .85, rot=FLAT)
    cx = [(143, 206), (207, 268), (269, 330), (346, 406), (408, 469), (471, 531), (532, 594), (607, 668), (704, 766), (767, 829)]; rows = ((445, 477), (498, 529)); R_ = lambda a, v0, e, v1, r=0: rrect(G_(a), V_(v1), G_(e), V_(v0), r) if r else rect(G_(a), V_(v1), G_(e), V_(v0))
    cg = [R_(a+1.4, v0, e-1.4, v1) for a, e in cx for v0, v1 in rows]; r45 = [(R_(1010, 484, 1056, 524, .4), 1), (R_(1113, 484, 1160, 524, .4), 0)]; usb = R_(1186, 504, 1233, 524, .6)
    hx = [Polygon([(G_(a), V_(e)) for a, e in ((76, 431), (137, 431), (137, 532), (116, 532), (116, 500), (76, 480))]), R_(674, 431, 700, 531), R_(836, 431, 870, 531), Polygon([(G_(a), V_(e)) for a, e in ((922, 431), (1310, 431), (1310, 470), (1180, 470), (1180, 478), (992, 478), (992, 496), (922, 496))])]
    pl = unary_union([R_(35, 418, 889, 548, .8), R_(895, 418, 1350, 548, .8)]).difference(unary_union(cg+[q for q, _ in r45]+[usb])); b = B(); hexplate(b, pl, hx, 3.15, 0, 1.5, 'grey', .42); [b.box(G_(a), G_(e), 1.5, 9, z, z+1, 'grey') for a, e in ((37, 887), (897, 1348)) for z in (V_(547), V_(421))]; c.part(F, 'Module face', b, 0, 'Bright steel face with twenty optical ports on the left and the service ports on the right.')
    b, k = B(), B()
    for a, e in cx:
        x0, x1 = G_(a+1.4), G_(e-1.4)
        for v0, v1 in rows:
            z0, z1 = V_(v1), V_(v0); q = rect(x0, z0, x1, z1); b.prism(q.buffer(.35, join_style=2).difference(q.buffer(-.35, join_style=2)), -.5, 62, 'cagef'); b.prism(q.buffer(-.3), 60, 61, 'black'); zc = (z0+z1)/2-.6; k.box(x0+1.4, x1-1.4, 16, 60, zc-.7, zc+.7, 'black'); [k.box(x0+1.8+i*1.7, x0+2.7+i*1.7, 15.9, 30, zc+.7, zc+.82, 'gold') for i in range(9)]; k.box(x0+5, x1-5, -.9, -.5, *((z0-.4, z0+1) if v0 > 480 else (z1-1, z1+.4)), 'cagef')
    c.part('Port cages', 'Port cages', b, 0, 'Each cage takes an optical transceiver that turns electrical signals into light.'); c.part('Port cages', 'Port contacts', k, 0)
    b = B(); [b.cyl((G_(a+t*(e-a)), 0, V_(434)), .75, -.35, kk, n=12) for a, e in cx for t, kk in ((.2, 'gled'), (.45, 'aled'), (.72, 'gled'))]; [b.box(G_(a+6+i*10), G_(a+13+i*10), -.12, 0, V_(490), V_(483.5), 'aled' if i in (1, 4) else 'dark') for a, e in cx for i in range(5)]; b.cyl((G_(96), 0, V_(516)), 1.1, -.5, 'gled', n=16); [b.cyl((G_(1087), 0, V_(v)), .9, -.4, kk, n=14) for v, kk in ((484, 'gled'), (496, 'aled'), (509, 'gled'), (521, 'gled'))]; c.part(F, 'Link lights', b, 0, 'Show which links are up and busy.')
    b = B()
    for q, old in r45:
        x0, z0, x1, z1 = q.bounds; b.prism(q.buffer(1.5, join_style=2).difference(q), -.8, .6, 'cagef'); b.prism(q.buffer(.4, join_style=2).difference(q.buffer(-.6, join_style=2)), 0, 21, 'cagef'); b.prism(q, 20, 21, 'black'); b.box(x0+.6, x1-.6, 1, 20, z1-2.4, z1-.6, 'black'); [b.box(x0+3+i*1.35, x0+3.5+i*1.35, 2, 14, z1-3.4, z1-2.9, 'gold') for i in range(8)]; [b.box(*sorted((x, x+s*4)), 1, 20, z0+.6, z0+3.2, 'black') for x, s in ((x0+.6, 1), (x1-.6, -1))]; [b.box(x-1, x+1, .2, 1.2, z1-2, z1-.8, kk) for x, kk in ((x0+2, 'gled'), (x1-2, 'aled'))]
    x0, z0, x1, z1 = usb.bounds; b.prism(usb.buffer(.6).difference(usb), -.5, 14, 'cagef'); b.box(x0+1, x1-1, 1.5, 13, z0+.6, z0+2.4, 'usb'); [b.box(x0+2.2+i*2.6, x0+3.6+i*2.6, 2, 10, z0+2.4, z0+2.5, 'gold') for i in range(4)]; b.prism(usb, 13, 14, 'black')
    ringlathe(b, [(.01, 0), (5, 0), (5, 1.4), (4, 1.8), (4, 6), (2.6, 6), (2.6, 2.2), (1, 2.2), (1, 5), (.01, 5)], 'hpipe', (G_(1271), 0, V_(509)), -1, 32); b.prism(rrect(G_(961), V_(520), G_(983), V_(513), .5), -.15, 0, 'dark'); [b.cyl((G_(u), 0, V_(v)), r, -.2, 'dark', n=18) for u, v, r in ((940, 516, 1.5), (914, 508, 1), (1302, 494, .7))]; c.part(F, 'Service ports', b, 0, 'Two network sockets and USB for setting the server up, and a coaxial socket.', recalc=False)
    b = B()
    for u in (47, 883, 1335): ringlathe(b, [(.01, 0), (5.4, 0), (5.4, 1), (4.6, 1.6), (4.6, 5.4), (5.2, 6), (5.2, 8.6), (4.6, 9.2), (.01, 9.2)], 'nickel', (G_(u), 0, V_(462)), -1, 32); screw(b, G_(u), -9.2, V_(462), 2.4, 'steel'); b.cyl((G_(u), 0, V_(462)), 1.6, 12, 'steel', n=14)
    c.part(F, 'Thumbscrews', b, 0, 'Loosen by hand to pull the module.', recalc=True)
    b, k = B(), B()
    for a, e, h0, h1 in ((62, 300, 242, 326), (1060, 1330, 1054, 1116)): b.box(G_(a), G_(e), -4.2, -2.4, V_(549), V_(541), 'nickel'); k.prism(rrect(G_(h0), V_(551), G_(h1), V_(539), .8), -6, -1.6, 'black')
    c.part(F, 'Ejector levers', b, .2, 'Lever the module out of its connector.'); c.part(F, 'Lever grips', k, .4)
    # ---- tray, cover, board
    b = B(); b.box(-193, 193, 2, 200, -19.6, -18.6, 'galv'); [b.box(*sorted((s*193, s*192)), 2, 200, -18.6, 18, 'galv') for s in (-1, 1)]; b.box(-3, -2, 9, 200, -18.6, -10, 'galv') ; c.part('Tray', 'Module tray', b, .2, 'Slides into the rear of the server.')
    b = B(); hexplate(b, rect(-193, 2, 193, 200), [rect(-180, 90, -20, 190), rect(20, 90, 180, 190)], 7, 18, 19, 'galv', axis='z'); c.part('Cover', 'Module cover', b, 0, 'Perforated cover.')
    Y = 13.; bx = (-190, 10, 190, 198); im = [art(*bx, GREEN, s, 6, [([(x, 66), (x, 92), (-60+(x+60)*.3, 112)], 12, 1.1) for x in (-165, -130, -95, -60, -25, 10)]+[([(-60, 150), (-60, 190)], 40, 1.3), ([(110, 150), (110, 190)], 24, 1.3)], [[(60, 20), (180, 20), (180, 60), (60, 60)]], [(-186, 196, 3, 'NETWORK MODULE')], 200, 90) for s in (11, 12)]; board_mat('netpcb', 'Network board', *bx, *im, GREEN['base']); b = B(); b.prism(rect(*bx), Y, Y+1.6, 'netpcb'); c.part(G, 'Network board', b, 0, 'Joins the ports to the network chips. Layout is illustrative.')
    b, Q = B(), []; hs = [(-60, 126, 30), (92, 126, 22)]; used = [rect(x-h-3, z-h-3, x+h+3, z+h+3) for x, z, h in hs]+[rect(-190, 10, 44, 76), rect(44, 10, 190, 38)]+[rect(x-46, 186, x+46, 200) for x in (-100, 90)]
    for x, z, h in hs: b.prism(rrect(x-h*.8, z-h*.8, x+h*.8, z+h*.8, 1), Y-1.6, Y, 'subst'); b.prism(rrect(x-h*.55, z-h*.55, x+h*.55, z+h*.55, 1), Y-3.4, Y-1.6, 'nickel')
    for x0, x1, z0, z1, ce in ((140, 156, 110, 126, 3), (140, 152, 138, 150, 5), (-140, -128, 104, 116, 2), (-170, -158, 140, 152, 4), (20, 32, 92, 104, 6), (164, 178, 70, 84, 8), (146, 160, 70, 84, 8), (-160, -146, 88, 102, 7)): chipset(b, Q, x0, x1, z0, z1, Y, ce); used.append(rect(x0-2, z0-2, x1+2, z1+2))
    L_ = B(); [(chokes(L_, Q, x, z, 4.4, Y, 5), used.append(rect(x-6, z-6, x+6, z+6))) for x, z in [(-120+i*12, 178) for i in range(4)]+[(-10+i*12, 170) for i in range(3)]+[(60+i*12, 60) for i in range(5)]]; P = Parts(Y, rect(*bx).buffer(-2), used); [P.ring(q) for q in Q if q[6] not in (10, 11)]; [P.rows(x, z+s*(h+7), 14, 2, 2.6, 3, .5, .95) for x, z, h in hs for s in (-1, 1)]; [P.rows(x+s*(h+8), z, 3, 12, 3, 2.6, .95, .5) for x, z, h in hs for s in (-1, 1)]; P.cells(4, 260, (-186, 78, 186, 184)); b.join(P.k)
    for x in (-100, 90): b.box(x-44, x+44, Y-9, Y+3, 188, 200, 'black'); [b.box(x-42+i*2.8, x-40.8+i*2.8, Y-8.4+j*3, Y-7.6+j*3, 200, 200.4, 'gold') for i in range(30) for j in range(4)]
    c.part(G, 'Power coils', L_, .2); c.part(G, 'Network chips and small parts', b, 0, 'Two network processors under heatsinks, plus their helpers. Illustrative.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    b = B()
    for x, z, h in hs:
        b.box(x-h, x+h, Y-6.4, Y-3.6, z-h, z+h, 'black_metal'); n = int(h*2/2.6); [b.box(x-h+i*2.6, x-h+.9+i*2.6, Y-26, Y-6.4, z-h, z+h, 'black_metal') for i in range(n+1) if i*2.6+.9 <= 2*h]; [post(b, x+a*(h-4), Y-6.4, z+a*(h-4), 2.4, 9) for a in (-1, 1)]
    c.part(H, 'Network heatsinks', b, 0, 'Black fins cool the network chips.'); return c
