"""Wheel: gunmetal rim with five pairs of slim spokes, low tyre with cut tread. Axis X, outside = +X. Seen in the exploded and interior photos; the outside photos hide it behind covers."""
from mech import *
def wheel():
    c = Comp('WHEEL', 'Wheel'); R, r, hw = 380, 262, 117; O = (0, 0, 0); c.group('Tyre', (-170, 0, 0), .1, .9); c.group('Rim', (0, 0, 0), 0, 1); c.group('Centre cap', (190, 0, 0), .1, .9); sp = lambda ob: (ob.__setitem__('spin', 1), ob.__setitem__('axis', 'x'))
    b = B(); lx(b, [(r+12, hw-14), (r+13, hw-8), (r+9, hw-4), (r+2, hw-5), (r-6, hw-14), (r-10, hw-34), (r-24, hw-56), (r-30, hw-100), (r-26, -hw+60), (r-14, -hw+26), (r-3, -hw+10), (r+10, -hw+6), (r+13, -hw+10), (r+12, -hw+16), (r+2, -hw+22), (r-8, -hw+62), (r-18, hw-100), (r-12, hw-60), (r, hw-30), (r+12, hw-14)], 'wheelg', 144); lx(b, [(r+6, hw-3.4), (r+10, hw-3), (r+13.4, hw-7), (r+12, hw-7.6), (r+9, hw-4.6), (r+6, hw-3.4)], 'alum', 144); sp(c.part('Rim', 'Rim barrel', b, 0, 'Forged aluminium barrel with a bright machined lip.', origin=O, recalc=True, smooth=40))
    b = B(); sec = [(-1, -.5), (-.75, -1), (.75, -1), (1, -.5), (.62, 1), (-.62, 1)]
    for i in range(5):
        for s in (-1, 1):
            P = [(hw-34, s*17, 62), (hw-27, s*21, 110), (hw-25, s*30, 165), (hw-26, s*44, 215), (hw-32, s*54, r-16)]; V = []; n = 12; Q = spline(P, 6); k = len(Q)
            for j, q in enumerate(Q): t = j/(k-1); w = 9.5-2*sin(pi*t)+5*max(0, t-.8)*5+4*max(0, .12-t)*8; V += [(q[0]+(11 if v > 0 else -13-8*(1-t))*abs(v), q[1]+u*w, q[2]) for u, v in sec]
            m = len(sec); b.join(B().add(V, [[a*m+d, a*m+(d+1) % m, (a+1)*m+(d+1) % m, (a+1)*m+d] for a in range(k-1) for d in range(m)]+[list(range(m)), [(k-1)*m+d for d in range(m)]], 'wheelg'), Matrix.Rotation(2*pi*i/5, 4, 'X'))
    lx(b, [(30, hw-30), (40, hw-24), (66, hw-23), (78, hw-28), (80, hw-36), (80, hw-68), (30, hw-68), (30, hw-30)], 'wheelg', 72); sp(c.part('Rim', 'Spokes', b, 1.6, 'Ten slim spokes in five pairs, as in the exploded photo.', origin=O, recalc=True, smooth=30))
    b = B()
    for i in range(5): a = 2*pi*i/5+pi/5; y, z = 56*cos(a), 56*sin(a); b.cyl((hw-26, y, z), 12, 2.5, 'dark', 'x', 28); b.cyl((hw-24, y, z), 9, 11, 'nickel', 'x', 6); b.cyl((hw-13, y, z), 7, 2, 'nickel', 'x', 20)
    rod(b, (hw-30, 0, -r+24), (hw-4, 0, -r+32), 3.6, 'rubber', 12); sp(c.part('Rim', 'Wheel nuts and valve', b, .5, 'Five nuts and a tyre valve.', origin=O))
    b = B(); lx(b, [(.01, hw-14), (24, hw-15), (29, hw-18), (30, hw-24), (30, hw-34), (.01, hw-34)], 'gloss', 64); lx(b, [(27, hw-15.6), (29.6, hw-16.4), (30.4, hw-20), (28.6, hw-19)], 'nickel', 64); g = logo(40); b.prism(g, hw-14.4, hw-12.8, 'emblem', 'x'); sp(c.part('Centre cap', 'Centre cap', b, 0, 'Cap with the winged X.', origin=O, recalc=True))
    b = B(); t = R-8; lx(b, [(r+13, hw-14), (r+17, hw-4), (r+28, hw+2), (R-52, hw+4), (R-30, hw), (R-14, hw-9), (t, hw-22), (t, -hw+22), (R-14, -hw+9), (R-30, -hw), (R-52, -hw-4), (r+28, -hw-2), (r+17, -hw+4), (r+13, -hw+14), (r+10, 0), (r+13, hw-14)], 'tyre', 160)
    for rr, x in ((r+24, hw+1), (r+30, hw+2.8), (R-42, hw+2)): lx(b, [(rr-1.3, x-1), (rr, x+1.7), (rr+1.3, x-1)], 'tyre', 160)
    sp(c.part('Tyre', 'Tyre body', b, 0, 'Wide, low tyre, 760 mm tall. Size read off the side photos.', origin=O, recalc=True, smooth=50)); b = B()
    for q, (x0, x1, sk) in enumerate([(-hw+12, -hw+48, .25), (-hw+55, -20, -.3), (-13, 13, 0), (20, hw-55, .3), (hw-48, hw-12, -.25)]):
        n = 72 if q != 2 else 48; g = .1 if q != 2 else .04
        for i in range(n):
            V = []
            for rr in (t-3, R):
                for x, w_ in ((x0, 0), (x1, 1)):
                    edge = 6 if rr == R and q in (0, 4) and ((q == 0) == (w_ == 0)) else 0
                    for a in (i+g/2+sk*w_, i+1-g/2+sk*w_): A = 2*pi*a/n; V.append((x, (rr-edge)*cos(A), (rr-edge)*sin(A)))
            b.add(V, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], 'tyre')
    sp(c.part('Tyre', 'Tread blocks', b, 0, 'Grooves clear water, small cuts give grip.', origin=O, recalc=True, smooth=20)); return c
