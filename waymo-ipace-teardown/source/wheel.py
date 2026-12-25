"""Wheel: fifteen-spoke black alloy, tyre with cut tread, hub. Axis = X, outside = +X."""
from common import *
def lx(b, prof, m, n=96):
    """revolve [(radius, x)] round the X axis"""
    e = B(); e.lathe(prof, m, n=n); b.join(e, Matrix.Rotation(-pi/2, 4, 'Z')); return b
def wheel():
    R, r, hw = RF, 252, 122; c = Comp('WHEEL', 'Wheel'); O = (0, 0, 0); F0 = hw-14
    c.group('Tyre', (-60, 0, 0), .2, .9); c.group('Rim', (260, 0, 0), .1, .8); c.group('Hub', (-330, 0, 0), .3, 1.); sp = lambda ob: ob.__setitem__('spin', 1) or ob.__setitem__('axis', 'x')
    b = B(); lx(b, [(r+12, hw-24), (r+13, hw-18), (r+9, hw-13), (r, hw-14), (r-7, hw-24), (r-12, hw-52), (r-18, hw-80), (r-22, -hw+60), (r-12, -hw+30), (r-2, -hw+24), (r+12, -hw+20), (r+13, -hw+25), (r+4, -hw+34), (r-6, -hw+62), (r-9, hw-84), (r+3, hw-44), (r+12, hw-24)], 'wheelb', 128); sp(c.part('Rim', 'Rim barrel', b, 0, 'Cast aluminium, painted black.', origin=O, recalc=True))
    b = B(); sec = [(56, F0-30), (90, F0-18), (150, F0-8), (r-24, F0-6), (r-9, F0-10), (r-12, F0-34), (150, F0-40), (56, F0-62)]
    for i in range(15):
        e = B(); V = [(x, s_*w_, rr) for s_ in (-1, 1) for (rr, x), w_ in zip(sec, (10, 8, 6.4, 6.4, 9, 10, 9, 13))]; n = len(sec); e.add(V, [list(range(n)), list(range(n, 2*n))[::-1]]+[[j, j+n, (j+1) % n+n, (j+1) % n] for j in range(n)], 'wheelb'); b.join(e, Matrix.Rotation(2*pi*i/15, 4, 'X'))
    lx(b, [(33, F0-22), (70, F0-22), (78, F0-28), (80, F0-66), (33, F0-66), (33, F0-22)], 'wheelb', 64); sp(c.part('Rim', 'Fifteen spokes', b, 1.8, 'Fifteen slim straight spokes, counted from the photo.', origin=O, recalc=True))
    b = B(); lx(b, [(32, F0-24), (32, F0-12), (29, F0-8), (.01, F0-7)], 'satin', 48); lx(b, [(23, F0-7.4), (23, F0-6), (.01, F0-5)], 'nickel', 40); lx(b, [(17, F0-5.6), (16, F0-4), (.01, F0-3.4)], 'labelr', 32); sp(c.part('Rim', 'Centre cap', b, 0, 'Metal cap. Its emblem is too small to read in the photos, so it is left plain.', origin=O, recalc=True))
    b = B(); [rod(b, (F0-24, 54*cos(a), 54*sin(a)), (F0-8, 54*cos(a), 54*sin(a)), 9, 'nickel', 6) for a in np.arange(5)*2*pi/5+pi/2]; rod(b, (F0-46, 0, r-22), (F0-22, 0, r-30), 3.4, 'rubber', 12); sp(c.part('Rim', 'Wheel nuts and valve', b, .6, 'Five nuts and a tyre valve.', origin=O))
    # tyre: smooth carcass, moulded sidewall rings, then a tread of separate rubber blocks
    b = B(); t = R-8; lx(b, [(r+13, hw-24), (r+16, hw-10), (r+24, hw-3), (R-38, hw), (R-24, hw-3), (R-14, hw-10), (t, hw-24), (t, -hw+24), (R-14, -hw+10), (R-24, -hw+3), (R-38, -hw), (r+24, -hw+3), (r+16, -hw+10), (r+13, -hw+24), (r+10, 0), (r+13, hw-24)], 'tyre', 160)
    for rr in (r+22, r+26, R-31): x = hw-1.6 if rr > r+24 else hw-4.4; lx(b, [(rr-1.2, x), (rr, x+2.6), (rr+1.2, x)], 'tyre', 160)
    sp(c.part('Tyre', 'Tyre body', b, 0, 'About 770 mm tall, scaled from the side photos.', origin=O, recalc=True, smooth=50))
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
