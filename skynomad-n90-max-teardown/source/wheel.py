"""Wheel: black alloy with eight silver-edged paddles, as in the cutaway photo. Tyre with cut tread, hub. Axis = X, outside = +X."""
from skin import *
def lx(b, prof, m, n=96): e = B(); e.lathe(prof, m, n=n); b.join(e, Matrix.Rotation(-pi/2, 4, 'Z')); return b
def wheel():
    R, r, hw = RF, 268, 130; c = Comp('WHEEL', 'Wheel'); O_ = (0, 0, 0); F0 = hw-16
    c.group('Tyre', (-60, 0, 0), .2, .9); c.group('Rim', (260, 0, 0), .1, .8); c.group('Hub', (-330, 0, 0), .3, 1.); sp = lambda ob: ob.__setitem__('spin', 1) or ob.__setitem__('axis', 'x')
    b = B(); lx(b, [(r+12, hw-24), (r+13, hw-18), (r+9, hw-13), (r, hw-14), (r-7, hw-24), (r-12, hw-52), (r-18, hw-80), (r-22, -hw+60), (r-12, -hw+30), (r-2, -hw+24), (r+12, -hw+20), (r+13, -hw+25), (r+4, -hw+34), (r-6, -hw+62), (r-9, hw-84), (r+3, hw-44), (r+12, hw-24)], 'wheelb', 128); sp(c.part('Rim', 'Rim barrel', b, 0, 'Cast aluminium, painted black.', origin=O_, recalc=True))
    rot = lambda g, a: affinity.rotate(g, a, origin=(0, 0)); Rm = r-7; up = Polygon([(-58, Rm+20), (58, Rm+20), (58, 122), (0, 72), (-58, 122)]).intersection(circ(0, 0, Rm, 120)); up = rnd(up, 7); di = rnd(Polygon([(-56, Rm+20), (56, Rm+20), (56, 60), (-56, 60)]).intersection(circ(0, 0, Rm-2, 120)), 7); ups = [rot(up, a) for a in (0, 90, 180, 270)]; dis = [rot(di, a) for a in (45, 135, 225, 315)]; hub = circ(0, 0, 112, 60)
    star = unary_union(ups+dis+[hub]); hol = unary_union([circ(54*cos(a), 54*sin(a), 11, 24) for a in np.arange(5)*2*pi/5+pi/2]+[circ(0, 0, 33, 40)]); b = B(); b.prism(star.difference(hol), F0-40, F0-20, 'wheelb', 'x'); [b.prism(rnd(q.buffer(-22), 5), F0-20, F0-16, 'gloss', 'x') for q in ups+dis if q.buffer(-22).area > 100]; sp(c.part('Rim', 'Eight black paddles', b, 2.2, 'Wide flat paddles smooth the air past the wheel.', origin=O_))
    b = B(); ed = unary_union([outline(q, 11) for q in ups]).union(unary_union([outline(q, 11) for q in dis]).difference(unary_union(ups)).difference(circ(0, 0, 96, 60))); ed = ed.difference(hub.buffer(-26)); b.prism(rnd(ed, .8), F0-20, F0-9, 'alum', 'x'); sp(c.part('Rim', 'Silver edges', b, 1.2, 'Machined bright edges, traced from the cutaway photo.', origin=O_))
    b = B(); b.cyl((F0-34, 0, 0), 32, 20, 'wheelb', 'x', 48); pl, m_ = mi(40); b.prism(pl, F0-14.5, F0-12.8, 'platew', 'x'); b.prism(m_, F0-13, F0-12, 'letter', 'x'); sp(c.part('Rim', 'Centre cap', b, .6, 'Black cap with the maker\'s badge.', origin=O_)); b = B(); [rod(b, (F0-32, 54*cos(a), 54*sin(a)), (F0-14, 54*cos(a), 54*sin(a)), 9, 'nickel', 6) for a in np.arange(5)*2*pi/5+pi/2]; rod(b, (F0-46, 0, -(r-22)), (F0-22, 0, -(r-30)), 3.4, 'rubber', 12); sp(c.part('Rim', 'Wheel nuts and valve', b, .6, 'Five nuts and a tyre valve.', origin=O_))
    b = B(); t = R-8; lx(b, [(r+13, hw-24), (r+16, hw-10), (r+24, hw-3), (R-38, hw), (R-24, hw-3), (R-14, hw-10), (t, hw-24), (t, -hw+24), (R-14, -hw+10), (R-24, -hw+3), (R-38, -hw), (r+24, -hw+3), (r+16, -hw+10), (r+13, -hw+24), (r+10, 0), (r+13, hw-24)], 'tyre', 144)
    for rr in (r+22, r+26, R-31): x = hw-1.6 if rr > r+24 else hw-4.4; lx(b, [(rr-1.2, x), (rr, x+2.6), (rr+1.2, x)], 'tyre', 144)
    sp(c.part('Tyre', 'Tyre body', b, 0, 'About 760 mm tall, scaled from the side photos.', origin=O_, recalc=True, smooth=50)); b = B(); lanes = [(-hw+15, -hw+52, .25), (-hw+59, -22, -.3), (-15, 15, 0), (22, hw-59, .3), (hw-52, hw-15, -.25)]
    for q, (x0, x1, sk) in enumerate(lanes):
        n = 70 if q != 2 else 46; g = .1 if q != 2 else .04
        for i in range(n):
            V = []
            for rr in (t-3, R):
                for x, w_ in ((x0, 0), (x1, 1)):
                    edge = 6 if rr == R and q in (0, 4) and ((q == 0) == (w_ == 0)) else 0
                    for a in (i+g/2+sk*w_, i+1-g/2+sk*w_): A = 2*pi*a/n; V.append((x, (rr-edge)*cos(A), (rr-edge)*sin(A)))
            b.add(V, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], 'tyre')
    sp(c.part('Tyre', 'Tread blocks', b, 0, 'Grooves clear water, small cuts give grip.', origin=O_, recalc=True, smooth=20)); b = B(); lx(b, [(18, hw-84), (74, hw-84), (74, hw-94), (50, hw-98), (48, hw-150), (18, hw-150), (18, hw-84)], 'alum', 64); lx(b, [(52, hw-104), (68, hw-104), (68, hw-146), (52, hw-146), (52, hw-104)], 'steel', 64); [rod(b, (hw-90, 54*cos(a), 54*sin(a)), (hw-50, 54*cos(a), 54*sin(a)), 6, 'steel', 14) for a in np.arange(5)*2*pi/5+pi/2]; c.part('Hub', 'Hub and bearing', b, .6, 'Carries the wheel on a sealed bearing.'+ILL_, origin=O_, recalc=True); return c
