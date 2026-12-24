"""Everything shared with the compute cabinet project: shapes, materials, studio and the mesh doors, plus what only this cabinet needs."""
import sys, os
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'ascend-950dt-teardown', 'source'))
from common import *
import common, cabinet as cm
cm.D = 535                                                 # this cabinet is less deep than the compute cabinet (top photo)
S, X, Z, W, D, Z0, Z1 = cm.S, cm.X, cm.Z, cm.W, cm.D, cm.Z0, cm.Z1
PITCH = 18.77*S                                            # one row, 46.8 mm
UPPER, LOWER = [Z(153)-i*PITCH for i in range(19)], [Z(548)-i*PITCH for i in range(17)]
TY0 = -100                                                 # tray centre: faces at y = -400 and y = +200
BL = [(-167, -87), (-82, -2.5), (2.5, 82), (87, 167)]      # the four port (front) and fan (rear) blocks of a tray
CON = [(182, 8), (196, 8), (182, -5), (196, -5)]           # fibre connectors at each end of a tray: x, z
def extra():
    mat('fibre', 'Teal optical fibre', (82, 190, 202), 0, .4); mat('fibre2', 'Teal optical fibre, darker', (58, 164, 178), 0, .4); mat('boot', 'Fibre connector boot', (58, 158, 170), 0, .45); mat('orange', 'Orange release latch', (214, 92, 40), 0, .4)
    mat('ledg', 'Green status light', (90, 230, 120), 0, .3, emit=1.); mat('ledy', 'Amber status light', (255, 190, 60), 0, .3, emit=1.)
def strands(c, g, name, paths, r, m, note='', res=5):
    """many fibres in one editable curve object, one spline each"""
    cu = bpy.data.curves.new(f'{c.key} {name}', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r*U; cu.materials.append(M[m]); cu.materials.append(M[m+'2']); cu.bevel_resolution = 1; cu.resolution_u = res; cu.use_fill_caps = True
    for n_, p in enumerate(paths):
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(p)-1); sp.use_smooth = True; sp.material_index = int(n_*7 % 5 in (1, 3))
        for bp, q in zip(sp.bezier_points, p): bp.co = Vector(q)*U; bp.handle_left_type = bp.handle_right_type = 'AUTO'
    return c.link(bpy.data.objects.new(f'{c.key} {name}', cu), g, name, note)
def rotor(b, x, y, z, r, d, n=7, ns=4, nt=3, hub=.36, m='rubber'):
    e = blades(n, r*hub*.9, r*.95, 26, 44, 34, -d/2, d/2, .8, m, ns, nt); ringlathe(e, [(.01, -d/2-.6), (r*hub*.8, -d/2-.6), (r*hub, -d/2+1), (r*hub, d/2), (.01, d/2)], m, (0, 0, 0), 1, 24); b.join(e, Matrix.Translation((x, y, z)))
def guard(b, x, y, z, r, rings, m='steel', w=.8, arms=4):
    """wire finger guard: round rings on crossing arms"""
    for i in range(rings): q = r*(i+1)/rings; ringlathe(b, [(q+w*cos(a*pi/3), w*sin(a*pi/3)) for a in range(7)], m, (x, y, z), 1, 36)
    for i in range(arms): b.join(B().box(0, r*1.16, .4, 1.6, -w, w, m), Matrix.Translation((x, y, z)) @ Matrix.Rotation(pi/4+i*2*pi/arms, 4, 'Y'))
def ends(k, f, y, d):
    """fibre ends of a tray: bright cage, four connectors with boots, the lip that carries the fibres. y is the face, d -1 front, +1 rear"""
    q = lambda a, e: sorted((y+d*a, y+d*e))
    for s in (-1, 1):
        x = lambda a, e: sorted((s*a, s*e)); k.box(*x(170, 235.5), *q(-6, -5), -20, 20, 'dark')
        g = rrect(*[v for p in zip(x(173.5, 204.5), (-13, 16)) for v in p], 1.2); g = g.difference(unary_union([rect(s*cx-5.4, cz-5, s*cx+5.4, cz+5) for cx, cz in CON])); k.prism(g, *q(-5, 1.4), 'cagef')
        k.box(*x(173, 262 if d < 0 else 234), *q(-4, 30), -18.6, -17.4, 'grey'); k.box(*x(173, 262 if d < 0 else 234), *q(29, 30.2), -18.6, -13.6, 'grey')
        for cx, cz in CON: f.box(s*cx-4.7, s*cx+4.7, *q(-2, 13), cz-4.2, cz+4.2, 'boot'); f.box(s*cx-1.6, s*cx+1.6, *q(4, 15), cz+4.2, cz+5.4, 'black'); f.cyl((s*cx, y+d*13, cz), 3.6, d*13, 'boot', 'y', 12, 2.1)
        k.prism(rrect(*[v for p in zip(x(210, 230), (-10, 12)) for v in p], 1), *q(-5, -2), 'gund'); [k.cyl((s*(214+i*6), y-d*2, 6), 1.1, d*.5, 'ledg' if i < 2 else 'ledy', 'y', 10) for i in range(3)]; k.box(*x(213, 227), *q(-2, -1.8), -6, 1, 'cagef'); [k.box(s*(215+i*3)-.6, s*(215+i*3)+.6, *q(-1.8, -1.6), -5, 0, 'black') for i in range(5)]
def port_face(b, q, l, y, z=0):
    """four blocks of 2 x 8 optical ports with a label strip between the rows"""
    for x0, x1 in BL:
        p = (x1-x0)/8; op = [rect(x0+i*p+.8, z+a, x0+(i+1)*p-.8, z+e) for i in range(8) for a, e in ((6, 17), (-17, -6))]; b.prism(rect(x0, z-20, x1, z+20).difference(unary_union(op)), y-1, y+1, 'gund'); b.box(x0+.4, x1-.4, y+13, y+14, z-19.5, z+19.5, 'black'); b.box(x0+.4, x1-.4, y-1.5, y-1, z-4.2, z+4.2, 'cagef')
        [b.box(*w, y+1, y+13, *h, 'cage') for w, h in [((x0, x0+.6), (z-19.5, z+19.5)), ((x1-.6, x1), (z-19.5, z+19.5))]+[((x0+i*p-.6, x0+i*p+.6), (z-18, z+18)) for i in range(1, 8)]+[((x0, x1), (z+o-.4, z+o+.4)) for o in (-18, -5.4, 5.4, 18)]]
        for i in range(8):
            cx = x0+(i+.5)*p
            for s in (1, -1): q.box(cx-2.8, cx+2.8, y+3, y+13, z+s*11.5-3, z+s*11.5+3, 'black_metal'); q.box(cx-1.8, cx+1.8, y+2.6, y+3, z+s*11.5-.7, z+s*11.5+.7, 'cagef'); q.box(cx-1.6, cx-.4, y-1.7, y-1.5, z+s*2.2-1, z+s*2.2+1, 'black'); q.box(cx+.6, cx+2.4, y-1.7, y-1.5, z+s*2.2-.4, z+s*2.2+.4, 'black'); l.box(cx-1.1, cx+1.1, y-1.3, y-1, z+s*18.5-.6, z+s*18.5+.6, 'pled')
