"""Wheel: gold disc cover, alloy rim, tyre with cut tread, hub. Axis = X, outside = +X. Rear wheels are taller than front ones in every side photo."""
from common import *
def lx(b, prof, m, n=96):
    """revolve [(radius, x)] round the X axis"""
    e = B(); e.lathe(prof, m, n=n); b.join(e, Matrix.Rotation(-pi/2, 4, 'Z')); return b
def wheel(rear=True):
    R, rc, ri, hw = (RR, 320, 254, 122) if rear else (RF, 290, 224, 117); c = Comp('WHEEL' if rear else 'WHEELF', 'Rear wheel' if rear else 'Front wheel'); O = (0, 0, 0)
    c.group('Wheel cover', (430, 0, 0), 0, .7); c.group('Tyre', (-60, 0, 0), .2, .9); c.group('Rim', (150, 0, 0), .1, .8); c.group('Hub', (-420, 0, 0), .3, 1.); sp = lambda ob: ob.__setitem__('spin', 1) or ob.__setitem__('axis', 'x')
    f = hw-3; b = B(); lx(b, [(rc-1, f-20), (rc, f-14), (rc-.5, f-6), (rc-3, f-1), (rc-8, f+1.5), (ri+9, f+8), (ri+3, f+7.5)], 'goldsatin', 160); sp(c.part('Wheel cover', 'Cover outer ring', b, 0, 'Flat outer ring that keeps air moving straight past the wheel.', origin=O, recalc=True))
    b = B(); lx(b, [(ri+3, f+7.5), (ri, f+5), (ri-2, f+1), (ri-6, f-1), (ri*.72, f+2), (ri*.4, f+5.5), (56, f+8.5), (44, f+9), (38, f+7), (30, f+1), (18, f-4), (6, f-6), (.01, f-6)], 'gold2', 160); sp(c.part('Wheel cover', 'Cover dish', b, 0, 'Shallow cone with a round finger dimple in the middle.', origin=O, recalc=True))
    b = B(); lx(b, [(rc-1, f-20), (rc-7, f-20), (rc-12, f-6), (ri, f-6), (60, f-4), (.01, f-10)], 'trimdk', 96)
    for i in range(10): e = B(); e.box(-26, -20+22, -10, 10, rc-40, rc-22, 'trimdk'); b.join(e, Matrix.Translation((f-10, 0, 0)) @ Matrix.Rotation(2*pi*i/10, 4, 'X'))
    sp(c.part('Wheel cover', 'Cover backing and clips', b, 0, 'Clips onto the rim.', origin=O, recalc=True))
    r = rc-14; b = B(); lx(b, [(r+12, hw-26), (r+13, hw-20), (r+8, hw-16), (r-2, hw-20), (r-6, hw-38), (r-20, hw-70), (r-24, -hw+60), (r-12, -hw+30), (r-2, -hw+24), (r+12, -hw+20), (r+13, -hw+25), (r+4, -hw+34), (r-6, -hw+62), (r-9, hw-74), (r+3, hw-44), (r+12, hw-26)], 'alum', 128); sp(c.part('Rim', 'Rim barrel', b, 0, 'Forged aluminium barrel.', origin=O, recalc=True))
    b = B(); spoke = Polygon([(-34, 58), (34, 58), (20, 130), (17, r-30), (30, r-7), (-30, r-7), (-17, r-30), (-20, 130)]).buffer(-6).buffer(6)
    for i in range(10): e = B(); e.prism(spoke, hw-52, hw-76, 'body2'); b.join(e, Matrix.Rotation(2*pi*i/10, 4, 'X') @ Matrix.Rotation(pi/2, 4, 'Z') @ Matrix.Scale(-1, 4, (0, 1, 0)))
    b.f = [q[::-1] for q in b.f]; lx(b, [(33, hw-48), (76, hw-48), (80, hw-54), (80, hw-82), (33, hw-82), (33, hw-48)], 'body2', 64); sp(c.part('Rim', 'Spokes', b, 2.2, 'Ten plain spokes, hidden behind the cover.', origin=O, recalc=True))
    b = B(); [rod(b, (hw-48, 54*cos(a), 54*sin(a)), (hw-34, 54*cos(a), 54*sin(a)), 10.5, 'nickel', 6) for a in np.arange(5)*2*pi/5]; b.cyl((hw-60, 0, 0), 31, 14, 'trimdk', 'x', 40); rod(b, (hw-50, 0, r-26), (hw-24, 0, r-32), 3.4, 'rubber', 12); sp(c.part('Rim', 'Wheel nuts and valve', b, .6, 'Five nuts and a tyre valve.', origin=O))
    # tyre: smooth carcass, moulded sidewall rings, then a tread of separate rubber blocks
    b = B(); t = R-8; lx(b, [(r+13, hw-24), (r+16, hw-10), (r+24, hw-3), (R-38, hw), (R-24, hw-3), (R-14, hw-10), (t, hw-24), (t, -hw+24), (R-14, -hw+10), (R-24, -hw+3), (R-38, -hw), (r+24, -hw+3), (r+16, -hw+10), (r+13, -hw+24), (r+10, 0), (r+13, hw-24)], 'tyre', 160)
    for rr in (r+22, r+26, R-31): x = hw-1.6 if rr > r+24 else hw-4.4; lx(b, [(rr-1.2, x), (rr, x+2.6), (rr+1.2, x)], 'tyre', 160)
    sp(c.part('Tyre', 'Tyre body', b, 0, 'Low-drag tyre. Rear 766 mm and front 700 mm tall, scaled from the side photos.', origin=O, recalc=True, smooth=50))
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
def wheelf(): return wheel(False)
