"""Drive carrier with its solid-state drive, 96 x 24 mm face, traced from the front photo. Origin at the middle of the face."""
from common import *
def D(u): return (u-203)*482/654/2.456                     # enlarged front photo: carrier runs from 45 to 361
def E_(v): return (97-v)*622/820/2.456
FACE = ('Carrier face', 'Release lever', 'Activity lights')
def drive():
    c = Comp('DRIVE', 'NVMe drive'); c.group('Carrier face', (0, -45, 0), 0, .6); c.group('Carrier rails'); c.group('Drive case', (0, 0, 62), 0, .8); c.group('Drive board', (0, 0, 32), .1, .9, rot=FLAT); T = 'Drive case'
    b = B(); sec = [rect(D(a), E_(120), D(e), E_(74)) for a, e in ((119, 172), (179, 226), (234, 283))]; sec2 = rect(D(302), E_(130), D(330), E_(70)); win = rect(D(114), E_(125), D(288), E_(68)); bars = [rect(D(173.5), E_(125), D(177.5), E_(68)), rect(D(228), E_(125), D(232.5), E_(68))]
    f = rrect(D(45), -12, D(361), 12, 1.2); b.prism(f.difference(win).difference(rect(D(298), E_(134), D(334), E_(64))), 0, 3, 'shell2'); [hexmesh(b, q.buffer(-.6), 3.05, 2.2, 'shell', .4) for q in sec]; hexmesh(b, sec2.buffer(-.6), 3.05, 1.8, 'shell', .4); b.prism(win.buffer(.4).difference(unary_union([q.buffer(-.7) for q in sec])), 2, 2.8, 'shell2'); b.prism(sec2.buffer(1.4).difference(sec2.buffer(-.7)), 1.6, 2.4, 'shell2'); [b.prism(q, .8, 2, 'shell2') for q in bars]; b.box(D(45), D(361), 3, 9, 10.4, 12, 'shell'); b.box(D(45), D(361), 3, 9, -12, -10.4, 'shell'); c.part('Carrier face', 'Carrier face', b, .12, 'Air passes through the honeycomb to keep the drive cool.', seg=1)
    b = B(); b.prism(outline(rrect(D(102), E_(134), D(296), E_(60), 1), 1.6), -1.6, .2, 'shell2'); b.prism(rrect(D(48), E_(134), D(100), E_(60), 1), -.9, .2, 'shell'); c.part('Carrier face', 'Release lever', b, .3, 'Press, swing it open and the drive slides out.')
    b = B(); [b.box(D(350), D(355), -.4, .3, E_(v)-.8, E_(v)+.8, k) for v, k in ((78, 'gled'), (90, 'gled'), (118, 'aled'))]; c.part('Carrier face', 'Activity lights', b, 0, 'Show that the drive is healthy and working.')
    b = B(); x = 46.6
    for s in (-1, 1): b.box(*sorted((s*x, s*(x-1.2))), 9, 118, -10, 8, 'galv'); [b.cyl((s*x, y, -4), 1.9, s*.5, 'steel', 'x', 10) for y in (30, 96)]
    b.box(-x, x, 9, 118, -11, -10, 'galv'); c.part('Carrier rails', 'Carrier rails', b, 0, 'A light steel sled for the drive.')
    b = B(); b.box(-43, 43, 12, 112, 5.4, 7, 'alu'); [b.box(*sorted((s*43, s*41.8)), 12, 112, -7, 5.4, 'alu') for s in (-1, 1)]; [b.box(-38+i*4, -36.4+i*4, 14, 110, 7, 8.4, 'alu') for i in range(20)]; c.part(T, 'Drive case', b, .2, 'Finned aluminium lid draws heat from the memory chips.')
    b = B(); b.box(-26, 26, 34, 92, 8.4, 8.5, 'sticker'); [b.box(-22, -22+w, 40+i*8, 43+i*8, 8.5, 8.56, 'dark') for i, w in enumerate((30, 38, 24, 34))]; [b.box(12+i*1.3, 12.7+i*1.3, 74, 88, 8.5, 8.56, 'dark') for i in range(9)]; c.part(T, 'Drive label', b, 0)
    G = 'Drive board'; bx = (-41, 14, 41, 112); im = [art(*bx, GREEN, s, 12, [([(-20, 40), (-20, 70)], 14, .7), ([(20, 40), (20, 70)], 14, .7)], [], [], 70, 20) for s in (3, 4)]; board_mat('ssdpcb', 'Drive circuit board', *bx, *im, GREEN['base']); Y = 3.; b = B(); b.prism(rect(*bx), Y, Y+1.4, 'ssdpcb'); b.box(-16, 16, Y-2, Y+3.4, 112, 118, 'black'); [b.box(-14+i*1.4, -13.2+i*1.4, Y-2.1, Y-2, 113, 118, 'gold') for i in range(20)]; c.part(G, 'Drive circuit board', b, 0, 'Carries the memory and its controller. Layout is illustrative.')
    b, Q, P = B(), [], Parts(Y, rect(*bx).buffer(-1), [rect(a-10, z-8, a+10, z+8) for a in (-28, 28) for z in (28, 50, 72, 94)]+[rect(-11, 36, 11, 58), rect(-9, 68, 9, 82)])
    for a in (-28, 28):
        for z in (28, 50, 72, 94): b.box(a-9, a+9, Y-1.2, Y, z-7, z+7, 'chip'); Q.append((a-6, a+6, z-6, z+6, Y-1.23, -1, 9))
    chipset(b, Q, -9, 9, 38, 56, Y, 2); chipset(b, Q, -7, 7, 70, 80, Y, 8); P.cells(5, 40, (-38, 18, 38, 108)); [P.rows(x_, z, 5, 2, 1.8, 2.2, .45, .8) for x_ in (-6, 6) for z in (22, 30, 88, 98)]; b.join(P.k); c.part(G, 'Flash memory and controller', b, 0, 'Flash chips keep data without power. The controller spreads the work across them.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    return c
