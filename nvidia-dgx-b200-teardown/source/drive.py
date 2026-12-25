"""U.2 drive in its carrier, 80 x 19 mm face, traced from the enlarged front photo. Origin at the middle of the face."""
from common import *
def D(u): return (u-571.5)*SX/2.979
def E_(v): return (177.5-v)*SZ/2.979
FACE = ('Carrier face', 'Release lever', 'Lever trim and lights', 'Drive mesh')
def drive():
    c = Comp('DRIVE', 'NVMe drive'); c.group('Carrier face', (0, -45, 0), 0, .6); c.group('Carrier rails'); c.group('Drive case', (0, 0, 58), 0, .8); c.group('Drive board', (0, 0, 30), .1, .9, rot=FLAT); T = 'Drive case'
    f = rrect(D(345), -9.4, D(798), 9.4, 1); secs = [rrect(D(a), E_(204), D(e), E_(149), .5) for a, e in ((478, 529), (538, 602), (610, 672))]; lev = rect(D(704), E_(222), D(779), E_(134))
    b = B(); b.prism(f.difference(unary_union(secs)).difference(lev), 0, 3, 'mod'); b.prism(rrect(D(361), E_(212), D(426), E_(144), .4), -.35, .1, 'shell'); [b.box(D(u)-.18, D(u)+.18, -.06, .1, -9.1, 9.1, 'black') for u in (436, 701)]; b.prism(outline(rrect(D(460), E_(208), D(674), E_(145), .6), .5), -.3, .1, 'shell'); [b.box(D(345)+.4, D(798)-.4, 3, 9, *q, 'shell') for q in ((8.2, 9.4), (-9.4, -8.2))]; c.part('Carrier face', 'Carrier face', b, .1, 'Air passes through the mesh to keep the drive cool.', seg=1)
    b = B(); [hexmesh(b, q.buffer(-.7), 2.75, 1.4, 'hexgold', .42) for q in secs]; c.part('Carrier face', 'Drive mesh', b, 0, 'Champagne-coloured honeycomb that matches the big front bezel.')
    b = B(); b.prism(lev.buffer(-.2).difference(rrect(D(724), E_(208), D(774), E_(146), .4)), -.5, 3, 'mod'); b.box(D(724), D(774), 1.6, 3, E_(208), E_(146), 'dark'); [b.box(D(741), D(757), .7, 1.6, E_(v+5), E_(v-3), 'black') for v in (156, 170, 184, 198)]; c.part('Carrier face', 'Release lever', b, .2, 'Press, swing it open and the drive slides out.')
    b = B(); b.box(D(709), D(719), -.8, -.4, E_(204), E_(150), 'strip'); [b.box(D(785), D(790), -.12, .1, E_(v+5), E_(v), k) for v, k in ((206, 'gled'), (192, 'sled'))]; c.part('Carrier face', 'Lever trim and lights', b, 0, 'Show that the drive is healthy and working.')
    b = B(); x = 38.8
    for s in (-1, 1): b.box(*sorted((s*x, s*(x-1.1))), 9, 112, -8.4, 6.5, 'galv'); [b.cyl((s*x, y, -3), 1.7, s*.5, 'steel', 'x', 10) for y in (28, 90)]
    b.box(-x, x, 9, 112, -9.2, -8.4, 'galv'); c.part('Carrier rails', 'Carrier rails', b, 0, 'A light steel sled for the drive.')
    b = B(); b.box(-35, 35, 12, 110, 4.6, 6, 'alu'); [b.box(*sorted((s*35, s*33.9)), 12, 110, -6.4, 4.6, 'alu') for s in (-1, 1)]; [b.box(-33+i*4, -31.4+i*4, 14, 108, 6, 7.2, 'alu') for i in range(17)]; c.part(T, 'Drive case', b, .2, 'The ribbed aluminium lid draws heat from the memory chips.')
    b = B(); b.box(-24, 24, 34, 90, 7.2, 7.3, 'sticker'); [b.box(-20, -20+w, 40+i*8, 43+i*8, 7.3, 7.36, 'dark') for i, w in enumerate((28, 34, 22, 31))]; [b.box(10+i*1.3, 10.7+i*1.3, 72, 86, 7.3, 7.36, 'dark') for i in range(9)]; c.part(T, 'Drive label', b, 0)
    G = 'Drive board'; bx = (-33, 14, 33, 108); im = [art(*bx, GREEN, s, 12, [([(-18, 40), (-18, 70)], 14, .7), ([(18, 40), (18, 70)], 14, .7)], [], [], 70, 20) for s in (3, 4)]; board_mat('ssdpcb', 'Drive circuit board', *bx, *im, GREEN['base']); Y = 2.6; b = B(); b.prism(rect(*bx), Y, Y+1.4, 'ssdpcb'); b.box(-16, 16, Y-2, Y+3.2, 108, 114, 'black'); [b.box(-14+i*1.4, -13.2+i*1.4, Y-2.1, Y-2, 109, 114, 'gold') for i in range(20)]; c.part(G, 'Drive circuit board', b, 0, 'Carries the memory and its controller. Layout is illustrative.')
    b, Q, P = B(), [], Parts(Y, rect(*bx).buffer(-1), [rect(a-9, z-8, a+9, z+8) for a in (-23, 23) for z in (28, 50, 72, 94)]+[rect(-10, 36, 10, 58), rect(-9, 68, 9, 82)])
    for a in (-23, 23):
        for z in (28, 50, 72, 94): b.box(a-8, a+8, Y-1.2, Y, z-7, z+7, 'chip'); Q.append((a-5.6, a+5.6, z-5.6, z+5.6, Y-1.23, -1, 9))
    chipset(b, Q, -8, 8, 39, 55, Y, 2); chipset(b, Q, -7, 7, 70, 80, Y, 8); P.cells(5, 40, (-31, 18, 31, 104)); [P.rows(x_, z, 5, 2, 1.8, 2.2, .45, .8) for x_ in (-5, 5) for z in (22, 30, 88, 98)]; b.join(P.k); c.part(G, 'Flash memory and controller', b, 0, 'Flash chips keep data without power. The controller spreads the work across them.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    return c
