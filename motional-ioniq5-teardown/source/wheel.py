"""Wheel: five-blade black alloy with silver edges, tyre with cut tread, hub. Axis = X, outside = +X."""
from common import *
def lx(b, prof, m, n=96):
    """revolve [(radius, x)] round the X axis"""
    e = B(); e.lathe(prof, m, n=n); b.join(e, Matrix.Rotation(-pi/2, 4, 'Z')); return b
def wheel():
    R, r, hw = RF, 258, 117; c = Comp('WHEEL', 'Wheel'); O = (0, 0, 0); F0 = hw-14
    c.group('Tyre', (-60, 0, 0), .2, .9); c.group('Rim', (260, 0, 0), .1, .8); c.group('Hub', (-330, 0, 0), .3, 1.); sp = lambda ob: ob.__setitem__('spin', 1) or ob.__setitem__('axis', 'x')
    b = B(); lx(b, [(r+12, hw-24), (r+13, hw-18), (r+9, hw-13), (r, hw-14), (r-7, hw-24), (r-12, hw-52), (r-18, hw-80), (r-22, -hw+60), (r-12, -hw+30), (r-2, -hw+24), (r+12, -hw+20), (r+13, -hw+25), (r+4, -hw+34), (r-6, -hw+62), (r-9, hw-84), (r+3, hw-44), (r+12, hw-24)], 'wheelb', 128); sp(c.part('Rim', 'Rim barrel', b, 0, 'Cast aluminium, painted black.', origin=O, recalc=True))
    LN = [(15, 58), (3, 160), (-78, 250), (-186, 184), (-168, 112)]; k5 = np.arange(5)*72.; rot = lambda g, a: affinity.rotate(g, a, origin=(0, 0)); pol = lambda a, q: (q*cos(radians(a)), q*sin(radians(a)))
    disc = circ(0, 0, r-3, 120).difference(circ(0, 0, 33, 40)).difference(unary_union([rot(rnd(Polygon([pol(153, 246), pol(173, 248), pol(166, 206), pol(159, 158)]), 7), a) for a in k5])); hub = circ(0, 0, 78, 60).difference(unary_union([circ(*pol(90+a, 54), 11, 24) for a in k5]))
    b = B(); b.prism(disc, F0-44, F0-26, 'wheelb', 'x'); b.prism(hub.difference(circ(0, 0, 33, 40)), F0-40, F0-16, 'wheelb', 'x'); bl = unary_union([rot(Polygon(LN+[(-70, 36), (-30, 50)]).buffer(-3).buffer(3), a) for a in k5]).intersection(circ(0, 0, r-6, 120)).difference(circ(0, 0, 70, 60)); b.prism(bl, F0-28, F0-12, 'wheelb', 'x'); sp(c.part('Rim', 'Five black blades', b, 2.5, 'Wide flat blades that keep the air flowing smoothly past the wheel.', origin=O, recalc=False))
    b = B(); ln = unary_union([rot(unary_union([LineString(LN[i:i+2]).buffer(w_/2, cap_style=2, join_style=2) for i, w_ in enumerate((13, 19, 20, 15))]+[Point(LN[i]).buffer(w_/2, 8) for i, w_ in ((1, 15), (2, 19), (3, 17))]), a) for a in k5]).intersection(circ(0, 0, r-5, 120)); b.prism(ln, F0-14, F0-5, 'alum', 'x'); sp(c.part('Rim', 'Silver edges', b, 1.2, 'Machined bright edges, traced from the side photo.', origin=O, recalc=False))
    b = B(); b.cyl((F0-30, 0, 0), 32, 20, 'wheelb', 'x', 48); [b.prism(g, F0-10.5, F0-8.5, 'nickel', 'x') for g in polys(__import__('body').emblem(48))]; sp(c.part('Rim', 'Centre cap', b, .8, 'Black cap with the oval badge.', origin=O))
    b = B(); [rod(b, (F0-24, 54*cos(a), 54*sin(a)), (F0-8, 54*cos(a), 54*sin(a)), 9, 'nickel', 6) for a in np.arange(5)*2*pi/5+pi/2]; rod(b, (F0-46, 0, r-22), (F0-22, 0, r-30), 3.4, 'rubber', 12); sp(c.part('Rim', 'Wheel nuts and valve', b, .6, 'Five nuts and a tyre valve.', origin=O))
    # tyre: smooth carcass, moulded sidewall rings, then a tread of separate rubber blocks
    b = B(); t = R-8; lx(b, [(r+13, hw-24), (r+16, hw-10), (r+24, hw-3), (R-38, hw), (R-24, hw-3), (R-14, hw-10), (t, hw-24), (t, -hw+24), (R-14, -hw+10), (R-24, -hw+3), (R-38, -hw), (r+24, -hw+3), (r+16, -hw+10), (r+13, -hw+24), (r+10, 0), (r+13, hw-24)], 'tyre', 160)
    for rr in (r+22, r+26, R-31): x = hw-1.6 if rr > r+24 else hw-4.4; lx(b, [(rr-1.2, x), (rr, x+2.6), (rr+1.2, x)], 'tyre', 160)
    sp(c.part('Tyre', 'Tyre body', b, 0, 'About 745 mm tall, scaled from the side photos.', origin=O, recalc=True, smooth=50))
    b = B(); lanes = [(-hw+15, -hw+50, .25), (-hw+57, -20, -.3), (-13, 13, 0), (20, hw-57, .3), (hw-50, hw-15, -.25)]
    for q, (x0, x1, sk) in enumerate(lanes):
        n = 72 if q != 2 else 48; g = .1 if q != 2 else .04
        for i in range(n):
            V = []
            for rr in (t-3, R):
                for x, w_ in ((x0, 0), (x1, 1)):
                    edge = 6 if rr == R and q in (0, 4) and ((q == 0) == (w_ == 0)) else 0
                    for a in (i+g/2+sk*w_, i+1-g/2+sk*w_): A = 2*pi*a/n; V.append((x, (rr-edge)*cos(A), (rr-edge)*sin(A)))
            b.add(V, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], 'tyre')
    sp(c.part('Tyre', 'Tread blocks', b, 0, 'Grooves clear water, small cuts give grip.', origin=O, recalc=True, smooth=20))
    b = B(); lx(b, [(18, hw-84), (74, hw-84), (74, hw-94), (50, hw-98), (48, hw-150), (18, hw-150), (18, hw-84)], 'alum', 64); lx(b, [(52, hw-104), (68, hw-104), (68, hw-146), (52, hw-146), (52, hw-104)], 'steel', 64); [rod(b, (hw-90, 54*cos(a), 54*sin(a)), (hw-50, 54*cos(a), 54*sin(a)), 6, 'steel', 14) for a in np.arange(5)*2*pi/5]; c.part('Hub', 'Hub and bearing', b, .6, 'Carries the wheel on a sealed bearing. '+ILL, origin=O, recalc=True)
    return c
