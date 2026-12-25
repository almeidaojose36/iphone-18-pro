"""Network module (203 x 40 mm face) and service panel (221 x 40 mm), traced from the enlarged rear photo. Origins at the middle of the face, bodies run towards +Y."""
from common import *
A = lambda u: (u-667)*SX/3.333
V = lambda v: (147.5-v)*SZ/3.333
def N(u): return (u-613.5)*SX/2.887
def M_(v): return (340.5-v)*SZ/2.887
HID = ('Chip markings', 'Power coils', 'Network chips and small parts', 'Network heatsinks', 'Network board')
def net():
    c = Comp('NET', 'Network module'); F, G, H = 'Face plate', 'Network board', 'Heatsinks'; c.group(F, (0, -80, 0), 0, .6); c.group('Port cages', (0, -34, 0), .1, .7); c.group('Tray'); c.group(G, (0, 0, 40), .15, .9, rot=FLAT); c.group(H, (0, 0, 74), .1, .85, rot=FLAT); c.group('Cover', (0, 0, 110), 0, .8)
    X0 = [177, 739]; cg = [rect(A(x+i*104.5+1.5), V(v1), A(x+(i+1)*104.5-1.5), V(v0)) for x in X0 for i in range(4) for v0, v1 in ((66, 125), (167, 230))]; win = [rect(A(x), V(236), A(x+418), V(58)) for x in X0]
    b = B(); hexplate(b, rrect(-101, -19.6, 101, 19.6, .7).difference(unary_union(win)), [rect(A(90), V(232), A(131), V(63)), rect(A(1204), V(232), A(1248), V(63))], 3.5, 0, 1.4, 'mod', .42); [b.box(-100, 100, 1.4, 8, *q, 'mod') for q in ((18.6, 19.6), (-19.6, -18.6))]; c.part(F, 'Module face', b, 0, 'Slides out of the rear of the server with its ports and electronics.')
    b, k = B(), B()
    for x in X0:
        b.prism(rect(A(x-42), V(230), A(x), V(64)).union(rect(A(x+420), V(230), A(x+461), V(64))).difference(unary_union([circ(A(u), V(86+i*24.6), 1.5, 14) for u in (x-27, x+443) for i in range(6)])), -.7, 0, 'psuface'); sheet(b, rect(A(x), V(166), A(x+418), V(126)).difference(unary_union([rect(A(x+27+i*104.5+j*12), V(v+8), A(x+35+i*104.5+j*12), V(v)) for i in range(4) for j in range(4) for v in (137, 148)])), -.4, .6, 'psuface')
        [k.cyl((A(x+i*104.5+o), -.4, V(146)), .8, -.15, 'dark', n=12) for i in range(4) for o in (12, 91)]; b.box(A(x), A(x+418), -1.6, 0, V(64), V(52), 'psuface'); b.box(A(x), A(x+418), -1.6, 0, V(242), V(231), 'psuface')
    for q in cg:
        x0, z0, x1, z1 = q.bounds; b.prism(q.buffer(.3, join_style=2).difference(q.buffer(-.3, join_style=2)), -.5, 60, 'cagef'); k.prism(q.buffer(-.3), 58, 59, 'black'); zc = (z0+z1)/2-.8; k.box(x0+2, x1-2, 14, 58, zc-.8, zc+.8, 'black'); [k.box(x0+2.6+i*1.5, x0+3.4+i*1.5, 13.9, 28, zc+.8, zc+.95, 'gold') for i in range(8)]
    c.part('Port cages', 'Port cages', b, 0, 'Each cage takes an optical transceiver that turns electrical signals into light.'); c.part('Port cages', 'Port contacts', k, 0)
    b = B(); [b.box(A(660), A(674), -.12, .05, V(92+i*24.5), V(79+i*24.5), 'gled' if i in (0, 1, 4) else 'aled' if i == 5 else 'gund') for i in range(7)]; c.part(F, 'Link lights', b, 0, 'Show which links are up and busy.'); b = B(); [recess_screw(b, A(u), 0, V(v), 1.8) for u, v in ((58, 153), (1278, 97))]; c.part(F, 'Module screws', b, 0, recalc=True)
    b = B(); b.box(-100, 100, 1.4, 190, -19.6, -18.7, 'galv'); [b.box(*sorted((s*100, s*99)), 1.4, 190, -18.7, 17.6, 'galv') for s in (-1, 1)]; c.part('Tray', 'Module tray', b, .15, 'Steel tray.')
    b = B(); hexplate(b, rect(-100, 1.4, 100, 190), [rect(-88, 90, -8, 180), rect(8, 90, 88, 180)], 7, 17.7, 18.5, 'galv', axis='z'); c.part('Cover', 'Module cover', b, 0, 'Perforated so air can pass.')
    Y = 13.; bx = (-97, 8, 97, 188); im = [art(*bx, GREEN, s, 8, [([(x, 62), (x, 88), (x*.8, 104)], 14, 1.1) for x in (-72, -54, -36, -18, 18, 36, 54, 72)]+[([(x, 150), (x, 182)], 30, 1.2) for x in (-50, 50)], [[(-30, 100), (30, 100), (30, 150), (-30, 150)]], [(-94, 186, 3, 'NETWORK MODULE')], 120, 70) for s in (11, 12)]; board_mat('netpcb', 'Network board', *bx, *im, GREEN['base']); b = B(); b.prism(rect(*bx), Y, Y+1.6, 'netpcb'); c.part(G, 'Network board', b, 0, 'Joins the ports to the network chips. Layout is illustrative.')
    b, Q, L_ = B(), [], B(); hs = [(-52, 122, 24), (52, 122, 24)]; used = [rect(x-h-3, z-h-3, x+h+3, z+h+3) for x, z, h in hs]+[rect(-97, 8, 97, 68)]+[rect(x-34, 176, x+34, 190) for x in (-50, 50)]
    for x, z, h in hs: b.prism(rrect(x-h*.8, z-h*.8, x+h*.8, z+h*.8, 1), Y-1.6, Y, 'subst'); b.prism(rrect(x-h*.55, z-h*.55, x+h*.55, z+h*.55, 1), Y-3.4, Y-1.6, 'nickel')
    for x0, x1, z0, z1, ce in ((-10, 4, 104, 118, 7), (-8, 2, 130, 140, 4), (84, 93, 100, 109, 6), (-93, -84, 128, 137, 2), (-10, 0, 78, 88, 8)): chipset(b, Q, x0, x1, z0, z1, Y, ce); used.append(rect(x0-2, z0-2, x1+2, z1+2))
    [(chokes(L_, Q, x, z, 4.2, Y, 5), used.append(rect(x-6, z-6, x+6, z+6))) for x, z in [(-86+i*12, 162) for i in range(4)]+[(26+i*12, 162) for i in range(4)]]; P = Parts(Y, rect(*bx).buffer(-2), used); [P.ring(q) for q in Q if q[6] not in (10, 11)]; [P.rows(x, z+s*(h+7), 14, 2, 2.6, 3, .5, .95) for x, z, h in hs for s in (-1, 1)]; P.cells(4, 240, (-94, 70, 94, 174)); b.join(P.k)
    for x in (-50, 50): b.box(x-32, x+32, Y-9, Y+3, 178, 190, 'black'); [b.box(x-30+i*2.8, x-28.8+i*2.8, Y-8.4+j*3, Y-7.6+j*3, 190, 190.4, 'gold') for i in range(22) for j in range(4)]
    c.part(G, 'Power coils', L_, .2); c.part(G, 'Network chips and small parts', b, 0, 'Two network processors under heatsinks, plus their helpers. Illustrative.'); marks(c, G, 'Chip markings', Q, 'Example markings.'); b = B()
    for x, z, h in hs: b.box(x-h, x+h, Y-6.4, Y-3.6, z-h, z+h, 'black_metal'); n = int(h*2/2.6); [b.box(x-h+i*2.6, x-h+.9+i*2.6, Y-26, Y-6.4, z-h, z+h, 'black_metal') for i in range(n+1) if i*2.6+.9 <= 2*h]; [post(b, x+a*(h-4), Y-6.4, z+a*(h-4), 2.4, 9) for a in (-1, 1)]
    c.part(H, 'Network heatsinks', b, 0, 'Black fins cool the network chips.'); return c

def io():
    c = Comp('IO', 'Service panel'); F, G = 'Panel face', 'Service board'; c.group(F, (0, -46, 0), 0, .7); c.group(G); usb = [rrect(N(u-42), M_(v+16), N(u+42), M_(v-16), .5) for u in (138, 287) for v in (345, 398)]; r45 = [rect(N(u-50), M_(421), N(u+50), M_(346)) for u in (549, 682)]; uc = rrect(N(379), M_(419), N(434), M_(399), 1.9)
    dsub = lambda u, v, w, h: poly([(N(u-w), M_(v-h)), (N(u+w), M_(v-h)), (N(u+w*.88), M_(v+h)), (N(u-w*.88), M_(v+h))]).buffer(-1).buffer(1.6); vg, se = dsub(443, 291, 44, 24), dsub(853, 387, 51, 28); bt = [(855, 299, 19), (936, 299, 24), (1017, 299, 20)]
    b = B(); sheet(b, rrect(-110.4, -19.8, 110.4, 19.8, .7).difference(unary_union(usb+r45+[uc, vg.buffer(-.3), se.buffer(-.3)]+[circ(N(u), M_(v), r*SX/2.887, 28) for u, v, r in bt])), 0, 1.4, 'mod'); [b.box(-110, 110, 1.4, 8, *q, 'mod') for q in ((18.8, 19.8), (-19.8, -18.8))]; c.part(F, 'Service panel', b, 0, 'Everything needed to set the server up by hand.')
    b = B(); [b.cyl((N(u), -.5, M_(v)), r*.181-.35, 3.4, 'shell2', n=32) for u, v, r in bt]; [b.prism(circ(N(u), M_(v), r*.12, 24).difference(circ(N(u), M_(v), r*.1, 24)), -.62, -.5, 'sled') for u, v, r in bt[:1]]; c.part(F, 'Power, reset and ID buttons', b, 0, 'The left one has a light ring. Their functions are inferred.', recalc=True)
    b = B(); [b.box(N(u-6), N(u+6), -.12, .05, M_(v+6), M_(v-6), 'gled' if (u, v) in ((973, 373), (1043, 373), (973, 403)) else 'gund') for u in (973, 1008, 1043, 1078) for v in (373, 403)]; c.part(F, 'Status lights', b, 0); b = B(); [recess_screw(b, N(u), 0, M_(v), 1.8) for u, v in ((45, 333), (45, 402), (1169, 326))]; c.part(F, 'Panel screws', b, 0, recalc=True)
    b = B()
    for q in usb: x0, z0, x1, z1 = q.bounds; b.prism(q.buffer(.7).difference(q), -.6, 14, 'cagef'); b.box(x0+.8, x1-.8, 1, 13, z1-2.4, z1-.8, 'usb' if z0 > -5 else 'black'); [b.box(x0+2+i*3, x0+3.4+i*3, 1.6, 10, z1-2.5, z1-2.4, 'gold') for i in range(4)]; b.prism(q, 13, 14, 'black')
    x0, z0, x1, z1 = uc.bounds; b.prism(uc.buffer(.5).difference(uc), -.6, 9, 'cagef'); b.box(x0+1.2, x1-1.2, 1, 8, (z0+z1)/2-.35, (z0+z1)/2+.35, 'black'); b.prism(uc, 8, 9, 'black'); c.part(G, 'USB ports', b, 0, 'Four USB-A ports and one USB-C port.')
    b = B()
    for q in r45: x0, z0, x1, z1 = q.bounds; b.prism(q.buffer(.9, join_style=2).difference(q), -.6, 20, 'cagef'); b.prism(q, 19, 20, 'black'); b.box(x0, x1, .4, 19, z1-2.8, z1, 'black'); [b.box(*sorted((x, x+s*4.4)), .4, 19, z0, z1, 'black') if 0 else b.box(*sorted((x, x+s*3.6)), .4, 19, z1-6, z1-2.8, 'black') for x, s in ((x0, 1), (x1, -1))]; [b.box(x0+4.6+i*1.15, x0+5.1+i*1.15, 2, 14, z0+1.6, z0+2, 'gold') for i in range(8)]; [b.box(x-1.5, x+1.5, .1, .6, z1-2, z1-.7, kk) for x, kk in ((x0+2.6, 'gled'), (x1-2.6, 'gled'))]
    c.part(G, 'Network sockets', b, 0, 'Wired network for remote management.')
    b = B()
    for g, k, rows, u, v, hw in ((vg, 'vga', 3, 443, 291, 69), (se, 'serial', 2, 853, 387, 72)):
        b.prism(g.buffer(.8).difference(g), -5, 8, 'cagef'); b.prism(g, 1 if k == 'serial' else -4, 7, k); b.prism(rrect(N(u-hw-12), M_(v+14), N(u+hw+12), M_(v-14), 2.6).difference(g), -.8, 0, 'cagef')
        for s in (-1, 1): ringlathe(b, [(1.2, 0), (2.4, 0), (2.4, 4.4), (1.2, 4.4), (1.2, 0)], 'nickel', (N(u+s*hw), -.8, M_(v)), -1, 6); ringlathe(b, [(.01, 0), (1.2, 0), (1.2, 1), (.01, 1)], 'dark', (N(u+s*hw), -.8, M_(v)), -1, 12)
        for j in range(rows):
            n = 5 if rows == 3 or j == 0 else 4; [b.cyl((N(u)+(i-(n-1)/2)*(2.3 if rows == 3 else 2.7)+(.6 if rows == 3 and j == 1 else 0), -4 if rows == 3 else -3, M_(v)+(1-j)*2.2 if rows == 3 else M_(v)+1.4-j*2.8), .5, -.1 if rows == 3 else 5, 'dark' if rows == 3 else 'gold', n=10) for i in range(n)]
    c.part(G, 'Display and serial ports', b, 0, 'Blue is for a monitor. The other is a serial console, still the port that works when nothing else does.', recalc=False)
    Y = 14.; bx = (-106, 6, 106, 130); im = [art(*bx, GREEN, s, 8, [([(x, 30), (x, 60), (x*.4, 84)], 8, 1.1) for x in (-86, -58, -12, 13, 44)], [], [(-104, 128, 3, 'SERVICE BOARD')], 90, 60) for s in (61, 62)]; board_mat('iopcb', 'Service board', *bx, *im, GREEN['base'])
    c.group('Service board flat', (0, 0, 0), rot=FLAT); K = 'Service board flat'; b = B(); b.prism(rect(*bx), Y, Y+1.6, 'iopcb'); c.part(K, 'Service board', b, 0, 'Holds the management controller, a small computer that watches over the big one. Illustrative.')
    b, Q, L_ = B(), [], B(); used = [rect(-106, 6, 106, 32)]
    for x0, x1, z0, z1, ce in ((-14, 8, 62, 84, 3), (22, 34, 62, 72, 8), (22, 34, 78, 88, 5), (-44, -32, 66, 78, 7), (-74, -64, 70, 80, 12), (60, 70, 50, 60, 4)): chipset(b, Q, x0, x1, z0, z1, Y, ce); used.append(rect(x0-2, z0-2, x1+2, z1+2))
    [(chokes(L_, Q, 62+i*13, 84, 4.6, Y, 6), used.append(rect(56+i*13, 77, 68+i*13, 91))) for i in range(3)]; ringlathe(b, [(.01, 5.4), (9.2, 5.4), (10, 4.8), (10, 2), (.01, 2)][::-1], 'steel', (-84, Y, 100), -1, 36); ringlathe(b, [(10.4, 0), (12, 0), (12, 4), (10.4, 4), (10.4, 0)], 'black', (-84, Y, 100), -1, 36); used.append(rect(-97, 87, -71, 113)); b.box(-40, 40, Y-9, Y+3, 122, 134, 'black'); [b.box(-38+i*2.8, -36.8+i*2.8, Y-8.4+j*3, Y-7.6+j*3, 134, 134.4, 'gold') for i in range(28) for j in range(4)]; used.append(rect(-42, 119, 42, 134))
    P = Parts(Y, rect(*bx).buffer(-2), used); [P.ring(q) for q in Q if q[6] not in (10, 11)]; P.cells(4, 300, (-103, 34, 103, 118)); b.join(P.k); c.part(K, 'Power coils', L_, .2); c.part(K, 'Service chips and small parts', b, 0); marks(c, K, 'Chip markings', Q, 'Example markings.')
    b = B(); b.box(-110, 110, 1.4, 134, -19.8, -18.9, 'galv'); [b.box(*sorted((s*110, s*109)), 1.4, 134, -18.9, 10, 'galv') for s in (-1, 1)]; c.part(G, 'Service tray', b, .15); return c
