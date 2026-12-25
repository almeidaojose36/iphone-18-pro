"""Hot-swap 1U power supply, 65 x 39 mm face, traced from the close-up in NVIDIA's DGX B200 service manual (psu-replacement, psu.png). Origin at the middle of the face, body runs towards +Y. Electronics lie on a flat board."""
from common import *
S_ = .0409                                                  # mm per pixel of the close-up enlarged four times; the face is 64.8 mm wide
def U_(u): return (u-632)*S_
def V_(v): return (530-v)*S_
W_, H_, L = 32.4, 19.4, 296
def psu():
    c = Comp('PSU', 'Power supply'); F = 'Face'; c.group(F, (0, -90, 0), 0, .6); c.group('Case'); G = 'Electronics'; c.group(G, (0, 0, 66), .1, .85, rot=FLAT); T = 'Transformer and coils'; c.group(T, (0, 0, 122), .05, .8, rot=FLAT); c.group('Heatsinks', (0, 0, 100), .08, .82, rot=FLAT); c.group('Top cover', (0, 0, 185), 0, .7); c.group('Fan', (0, 78, 0), .1, .8)
    pl = rrect(-W_, -H_, W_, H_, .8); out = rect(U_(218), V_(745), U_(1055), V_(98)); inl = rrect(U_(293), V_(672), U_(980), V_(165), 1.2); hx0, hx1, hz, hr = U_(80)+2.8, U_(1180)-2.8, V_(893), 2.8
    keep = unary_union([out.buffer(.25), rect(-W_, .5, -24.6, H_), rect(U_(1268), V_(590), W_, V_(385)), circ(hx0, hz, 3.3, 24), circ(hx1, hz, 3.3, 24)]); ar = pl.buffer(-1.3).difference(keep); H = []
    for i in range(-13, 18):                                # honeycomb in vertical staggered columns, as in the close-up
        for j in range(-1, 12):
            x, z = U_(77+i*80), V_((140 if i % 2 == 0 else 188)+j*92); h = Polygon([(x+1.39*cos(a*pi/3), z+1.39*sin(a*pi/3)) for a in range(6)])
            if ar.contains(h): H.append(h)
    b = B(); sheet(b, pl.difference(unary_union(H+[inl])), 0, 1.4, 'psuface'); [b.box(*sorted((s*(W_-1.05), s*(W_-2))), 1.4, 9, -H_+.8, H_-.8, 'psuface') for s in (-1, 1)]; c.part(F, 'Face plate', b, 0, 'Zinc-plated face. Air leaves through the honeycomb.')
    b = B(); b.prism(out.difference(inl), -1.6, 0, 'black'); g = inl.buffer(-.8); b.prism(inl.difference(g), -1.6, 20, 'black'); b.prism(g, 18, 20, 'black')
    [b.box(U_(a), U_(e), 1, 18, V_(h), V_(f), 'nickel') for a, e, f, h in ((562, 712, 295, 345), (428, 548, 497, 545), (733, 848, 497, 545))]; c.part(F, 'Power inlet', b, 0, 'The mains cable locks in here. The top blade is the earth.')
    b = B(); pipe(b, [(hx0, 1, hz), (hx0, -38.6, hz), (hx1, -38.6, hz), (hx1, 1, hz)], hr, 'black', 9, 18, 6); c.part(F, 'Pull handle', b, 0, 'Grip for swapping the supply while the server runs.', recalc=True)
    b = B(); z0, z1 = V_(685), V_(305); b.prism(rrect(U_(1352), z0, U_(1468), z1, 1.3), -13, -5, 'lime'); b.box(29.8, 31.2, -5, 0, 0, 3, 'black'); b.box(U_(1282), 29.4, -.12, 0, V_(572), V_(400), 'cagef'); c.part(F, 'Green release latch', b, .3, 'Push it sideways to unlock the supply, then pull the handle.')
    b = B(); [ringlathe(b, [(.01, 0), (1.5, 0), (1.3, .4), (.01, .6)], 'gled', (-26.8, 0, z), -1, 18) for z in (14.8, 8.1)]; c.part(F, 'Status lights', b, 0, 'IN on top, OUT below. Both green: the supply is good.', recalc=True)
    b = B(); b.box(-W_, W_, 2, L, -H_, -H_+1, 'galv'); [b.box(*sorted((s*W_, s*(W_-1))), 2, L, -H_+1, H_-1, 'galv') for s in (-1, 1)]; c.part('Case', 'Case', b, .15, 'Steel case. It also shields the electronics around it from interference.')
    b = B(); sheet_axis(b, rect(-W_, 2, W_, L).difference(unary_union([rect(-6, 22, 24, 52), rect(-30, 80, -25, 85), rect(-30, 170, -25, 175)])), H_-1, H_, 'galv', 'z'); hexplate(b, rect(-6, 22, 24, 52), [rect(-6, 22, 24, 52)], 3.4, H_-1.8, H_-1.2, 'dark', axis='z'); c.part('Top cover', 'Top cover', b, 0, 'Never open a real one: the capacitors store a dangerous charge.')
    sq = lambda b: setattr(b, 'v', [(p[0], Y-(Y-p[1])*.77 if p[1] < Y else p[1], p[2]) for p in b.v])      # tall parts fit under the 1U cover
    Y = 15.2; bx = (-30, 24, 30, 262); im = [art(*bx, GREEN, s, 8, [([(-14, 60), (-14, 110), (6, 130)], 6, 2.4), ([(12, 170), (12, 215)], 7, 2.4)], [[(-29, 30), (29, 30), (29, 60), (-29, 60)], [(-29, 215), (29, 215), (29, 258), (-29, 258)]], [(-28, 28.5, 3, 'HIGH VOLTAGE')], 50, 50) for s in (31, 32)]; board_mat('psupcb', 'Power board', *bx, *im, GREEN['base']); b = B(); b.prism(rect(*bx), Y, Y+1.6, 'psupcb'); c.part(G, 'Power board', b, 0, 'Turns mains power into the low direct voltage the server runs on. Layout is illustrative.')
    b, Q, used = B(), [], []
    def big(x, z, r, h, m='can'): can(b, x, z, Y, r, h, m); used.append(rect(x-r-1, z-r-1, x+r+1, z+r+1))
    [big(x, z, 12.4, 42, 'cell') for x, z in ((-15.5, 122), (15.5, 122), (15.5, 148))]; [big(-24+i*9.6, z, 4.4, 20) for i in range(6) for z in (226, 236)]
    for x, z, w, h in ((-20, 38, 8, 6), (-20, 53, 8, 6)): b.prism(rrect(x-w, z-h, x+w, z+h, 1), Y-20, Y, 'film'); used.append(rect(x-w-1, z-h-1, x+w+1, z+h+1))
    [(b.cyl((x, Y, 36), 4.4, -3.6, 'ydisc', n=24), used.append(circ(x, 36, 5))) for x in (20, 9)]; b.prism(rrect(14, 98, 28, 107, 1), Y-15, Y, 'chip'); used.append(rect(12, 96, 30, 109)); sq(b); c.part(G, 'Capacitors and relay', b, .2, 'The three large ones store enough energy to ride through a short dip in the mains.')
    k = B(); [chipset(k, Q, x0, x1, z0, z1, Y, ce) for x0, x1, z0, z1, ce in ((-27, -15, 146, 158, 2), (-10, -2, 146, 154, 0), (18, 27, 196, 205, 6), (-26, -18, 98, 106, 4))]; used += [rect(q[0]-3, q[2]-3, q[1]+3, q[3]+3) for q in Q]+[rect(-10, 40, 29, 72), rect(-29, 62, -9, 96), rect(-26, 162, 26, 194), rect(-8, 74, 28, 96), rect(-28, 198, 14, 218)]
    P = Parts(Y, rect(*bx).buffer(-2), used); [P.ring(q) for q in Q]; P.cells(6, 240, (-28, 28, 28, 258)); P.rows(0, 160, 26, 1, 2, 1, .4, .7); P.rows(0, 245, 26, 2, 2, 2.4, .4, .7); k.join(P.k); c.part(G, 'Controllers and small parts', k, 0); marks(c, G, 'Chip markings', Q, 'Example markings.')
    k = B(); k.prism(rect(-26, 262, 26, 304), Y, Y+1.6, 'fr4'); [k.box(x, x+w, Y-.4, Y, 286, 303, 'gold') for x, w in [(-25+i*8, 6.6) for i in range(5)]+[(16.4+i*1.3, .8) for i in range(6)]]; [k.box(x, x+16, Y-3, Y, 248, 284, 'cu') for x in (-24, 2)]; c.part(G, 'Output connector', k, .15, 'Broad gold contacts plug straight into the power backplane.')
    mx = lambda x, z, h=0: Matrix.Translation((x, Y-h, z)) @ Matrix.Rotation(pi, 4, 'X'); b = B(); toroid(b, mx(10, 56), 7, 15.5, 15, 22, 1.1, 'coregreen', 34); toroid(b, mx(-19, 79), 4, 8.6, 14, 18, .7, 'ferrite'); toroid(b, mx(11, 208-22-101), 4, 9, 14, 20, .75, 'ferrite'); sq(b); c.part(T, 'Mains filter and power coils', b, 0, 'Copper wound on ring cores. They stop electrical noise from leaving the supply.')
    b = B(); x, z = 0, 178
    b.box(x-25, x-18, Y-38, Y-2, z-15, z+15, 'ferrite'); b.box(x+18, x+25, Y-38, Y-2, z-15, z+15, 'ferrite'); b.box(x-18, x+18, Y-38, Y-29, z-15, z+15, 'ferrite'); b.box(x-18, x+18, Y-11, Y-2, z-15, z+15, 'ferrite'); b.box(x-17, x+17, Y-29, Y-11, z-11, z+11, 'tape'); [b.prism(outline(rrect(x-17+o, z-15.5-o, x+17-o, z+15.5+o, 4), 1.), Y-27.5+j*2.1, Y-26+j*2.1, 'enamel') for j in range(7) for o in (0, 1.5)]; [b.box(x+s*20-2, x+s*20+2, Y-2, Y, z+i*6-1.5, z+i*6+1.5, 'solder') for i in (-2, -1, 1, 2) for s in (-1, 1)]; sq(b); c.part(T, 'Main transformer', b, .3, 'Steps the voltage down and keeps the mains safely separate from the output.')
    b = B()
    for z0, x0, x1 in ((202, -27, 12), (212, -27, 12)): b.box(x0, x1, Y-40, Y-1, z0-1, z0+1, 'alu'); [b.box(x0+1, x1-1, Y-40+i*3.4, Y-39+i*3.4, *((z0-5, z0-1) if z0 < 207 else (z0+1, z0+5)), 'alu') for i in range(9)]
    [(b.box(-25+i*12, -15+i*12, Y-20, Y-6, 203, 207, 'chip'), [b.box(-23.4+i*12+j*2.8, -22.6+i*12+j*2.8, Y-6, Y, 204.6, 205.2, 'solder') for j in range(3)]) for i in range(3)]; sq(b); c.part('Heatsinks', 'Switch heatsinks', b, .1, 'Finned aluminium cools the switching transistors.', seg=1)
    b = B(); f = rrect(-14.9, -14.9, 14.9, 14.9, 2).difference(circ(0, 0, 13.8, 48)); [b.prism(f, a, e, 'fanblk') for a, e in ((264, 266), (280, 282), (294, 296))]; ringlathe(b, [(13.8, 264), (14.5, 264), (14.5, 296), (13.8, 296), (13.8, 264)], 'fanblk', (0, 0, 0), 1, 44); c.part('Fan', 'Supply fan housing', b, .2, 'Holds two rotors in a row. The server reports a front and a rear fan speed for every supply.')
    b = B()
    for y in (266, 282): b.join(blades(7, 4, 13.2, 30, 44, 38, y, y+11, .7, 'fanblk', ns=6, nt=5)); ringlathe(b, [(.01, 0), (4.6, 0), (4.9, 1), (4.9, 11), (.01, 11)][::-1], 'hub', (0, y, 0), 1, 28)
    ob = c.part('Fan', 'Supply fan blades', b, 0, origin=(0, 272, 0), recalc=True, smooth=60); ob['spin'] = 1
    return c
