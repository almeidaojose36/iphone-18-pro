"""Small mechanical builders: gears, brakes, rubber boots."""
from common import *
ILL_ = ' Illustrative.'
def gear(r, n, h, m, x, y, z, bore=16, web=True, helix=0.):
    """spur gear on the X axis with real teeth"""
    k = pi*r*2/n*.5; P = []
    for i in range(n):
        for t, rr in ((-.27, r-k*.62), (-.13, r+k*.5), (.13, r+k*.5), (.27, r-k*.62)): a = 2*pi*(i+t)/n; P.append((rr*cos(a), rr*sin(a)))
    g = Polygon(P).difference(circ(0, 0, bore, 24)); b = B()
    if web and r > 60: g = g.difference(unary_union([circ(r*.55*cos(a), r*.55*sin(a), r*.17, 20) for a in np.arange(6)*pi/3]))
    b.prism(affinity.translate(g, y, z), x, x+h, m, 'x'); return b
def spring(b, p, q, r, w, turns, m):
    """coil spring as a swept round wire"""
    p, q = Vector(p), Vector(q); d = q-p; L = d.length; rot = Vector((0, 0, 1)).rotation_difference(d).to_matrix(); P = []
    for i in range(int(turns*20)+1): t = i/20; k = min(1, max(0, (t-.7)/(turns-1.4))); P.append(p+rot @ Vector((r*cos(2*pi*t), r*sin(2*pi*t), w+(L-2*w)*k)))
    sec = [(w*cos(a), w*sin(a)) for a in np.arange(8)*pi/4]; return sweep(b, P, sec, m)
def brake(b, k, y, z, x, r=164, d=1):
    """vented disc, hat and caliper; outside = +X"""
    lx = lambda prof, m, n=96: b.join(_lathex(prof, m, n), Matrix.Translation((x, y, z)))
    lx([(98, 0), (r, 0), (r, 8), (98, 8), (98, 0)], 'disc'); lx([(98, 16), (r, 16), (r, 24), (98, 24), (98, 16)], 'disc'); lx([(66, 34), (92, 34), (99, 26), (99, 0), (92, 0), (92, 28), (66, 28), (66, 34)], 'body2')
    for i in range(36): e = B(); e.box(8, 16, -2.4, 2.4, 101, r-3, 'disc'); b.join(e, Matrix.Translation((x, y, z)) @ Matrix.Rotation(2*pi*i/36, 4, 'X'))
    cal = Polygon([(r*.62*cos(a), r*.62*sin(a)) for a in np.linspace(-.5, .5, 12)]+[((r+16)*cos(a), (r+16)*sin(a)) for a in np.linspace(.46, -.46, 12)]); e = B(); e.prism(cal, -34, -4, 'arm', 'x'); e.prism(cal, 28, 40, 'arm', 'x'); e.prism(cal.intersection(rect(r+3, -200, r+40, 200)), -34, 40, 'arm', 'x'); e.cyl((-48, r*.82, 0), 27, 16, 'grey', 'x', 32); [e.cyl((-42, r*.8, s*62), 8, 10, 'steel', 'x', 6) for s in (-1, 1)]; k.join(e, Matrix.Translation((x, y, z)) @ Matrix.Rotation(radians(152 if d > 0 else 28), 4, 'X'))
def _lathex(prof, m, n): e = B(); e.lathe(prof, m, n=n); f = B(); return f.join(e, Matrix.Rotation(-pi/2, 4, 'Z'))
def boot(b, p, q, r0, r1, m='rubber', n=7):
    """ribbed rubber boot"""
    p, q = Vector(p), Vector(q); L = (q-p).length; prof = [(.01, 0), (r0*.8, 0)]
    for i in range(n): t = i/n; r = r0+(r1-r0)*t; prof += [(r, L*(t+.18/n)), (r, L*(t+.45/n)), (r*.8, L*(t+.72/n)), (r*.8, L*(t+.98/n))]
    e = B(); e.lathe(prof+[(.01, L)], m, n=36); b.join(e, Matrix.Translation(p) @ Vector((0, 1, 0)).rotation_difference(q-p).to_matrix().to_4x4()); return b
