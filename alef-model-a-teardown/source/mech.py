"""Shared mechanical shapes: springs, rubber boots, truss nodes, revolved parts on any axis."""
from common import *
import re
FRONTR = [(k*x, y) for x, y in ((325, -1808), (572, -1123)) for k in (1, -1)]; REARR = [(k*x, y) for x, y in ((572, 1203), (325, 1888)) for k in (1, -1)]          # propeller centres, top photo
RZ = 900.                                                                                      # height of the motor mounts
def _lathex(prof, m, n=96): e = B(); e.lathe(prof, m, n=n); return B().join(e, Matrix.Rotation(-pi/2, 4, 'Z'))
def lx(b, prof, m, n=96, c=(0, 0, 0)):
    """revolve [(radius, x)] round the X axis"""
    b.join(_lathex(prof, m, n), Matrix.Translation(c)); return b
def lz(b, prof, m, n=96, c=(0, 0, 0)):
    """revolve [(radius, z)] round the Z axis"""
    e = B(); e.lathe(prof, m, n=n); b.join(e, Matrix.Translation(c) @ Matrix.Rotation(pi/2, 4, 'X')); return b
def sect(r0, r1, z0, z1, c=2): return [(r0+c, z0), (r1-c, z0), (r1, z0+c), (r1, z1-c), (r1-c, z1), (r0+c, z1), (r0, z1-c), (r0, z0+c), (r0+c, z0)]
def spring(b, p, q, r, w, turns, m):
    """coil spring as a swept round wire"""
    p, q = Vector(p), Vector(q); d = q-p; L = d.length; rot = Vector((0, 0, 1)).rotation_difference(d).to_matrix(); P = []
    for i in range(int(turns*20)+1): t = i/20; k = min(1, max(0, (t-.7)/(turns-1.4))); P.append(p+rot @ Vector((r*cos(2*pi*t), r*sin(2*pi*t), w+(L-2*w)*k)))
    sec = [(w*cos(a), w*sin(a)) for a in np.arange(8)*pi/4]; return sweep(b, P, sec, m)
def boot(b, p, q, r0, r1, m='rubber', n=7):
    """ribbed rubber boot"""
    p, q = Vector(p), Vector(q); L = (q-p).length; prof = [(.01, 0), (r0*.8, 0)]
    for i in range(n): t = i/n; r = r0+(r1-r0)*t; prof += [(r, L*(t+.18/n)), (r, L*(t+.45/n)), (r*.8, L*(t+.72/n)), (r*.8, L*(t+.98/n))]
    e = B(); e.lathe(prof+[(.01, L)], m, n=28); b.join(e, Matrix.Translation(p) @ Vector((0, 1, 0)).rotation_difference(q-p).to_matrix().to_4x4()); return b
def along(b, p, q, prof, m, n=32):
    """revolve [(radius, distance)] round the line from p to q"""
    p, q = Vector(p), Vector(q); e = B(); e.lathe(prof, m, n=n); b.join(e, Matrix.Translation(p) @ Vector((0, 1, 0)).rotation_difference(q-p).to_matrix().to_4x4()); return b
def eye(b, p, r=16, w=30, axis='y', m='nickel', core='rubber'):
    """ball joint or bush: ring, rubber, bolt"""
    d = {'x': (1, 0, 0), 'y': (0, 1, 0), 'z': (0, 0, 1)}[axis]; o = tuple(p[i]-d[i]*w/2 for i in range(3)); b.cyl(o, r, w, m, axis, 24); o = tuple(p[i]-d[i]*(w/2+2) for i in range(3)); b.cyl(o, r*.72, w+4, core, axis, 20); o = tuple(p[i]-d[i]*(w/2+7) for i in range(3)); b.cyl(o, r*.42, w+14, 'steel', axis, 6); return b
def box_(b, x0, x1, y0, y1, z0, z1, m, r=4): return b.prism(rrect(x0, y0, x1, y1, r, 3), z0, z1, m, 'z')
def cable(c, g, name, pts, r, m, note='', el=40): return c.tube(g, name, bent(pts, el), r, m, note)
