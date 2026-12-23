"""Shared shapes and materials for the Ascend 950DT module, the Atlas 950 compute drawer and the compute cabinet.
Millimetres. X right, -Y towards the viewer, Z up."""
from lib import *
from detail import *
import detail
COAL = dict(base=(27, 28, 31), pour=(33, 34, 38), tr=(50, 52, 57), via=(98, 86, 62), silk=(170, 174, 178))
ILL = 'Illustrative.'
FLAT = (-pi/2, 0, 0)          # group rotation: a face drawn towards the viewer ends up facing upwards, local Z runs to the rear, local y = -height

def round_in(g, r): return g.buffer(-r, join_style=1).buffer(r*2, join_style=1).buffer(-r, join_style=1)
def mirror4(g): return unary_union([affinity.scale(g, a, b, origin=(0, 0)) for a in (-1, 1) for b in (-1, 1)])
def honey(b, x0, x1, z0, z1, p, y0, y1, m, r=.42):
    """sheet of real hexagonal holes, pitch p, one layer thick to stay light (y1 is unused). Its ragged edge tucks behind the frame around it"""
    V, F = [], []; dz = p*.866; nx, nz = int((x1-x0)/p)+1, int((z1-z0)/dz)+1; ox, oz = (x0+x1-(nx-.5)*p)/2, (z0+z1-(nz-1)*dz)/2; R = p/math.sqrt(3); A = [pi/6+k*pi/3 for k in range(6)]
    for j in range(nz):
        for i in range(nx):
            cx, cz = ox+(i+.5*(j % 2))*p, oz+j*dz; o = len(V)
            for y in (y0,): V += [(cx+R*cos(a), y, cz+R*sin(a)) for a in A]+[(cx+r*p*cos(a), y, cz+r*p*sin(a)) for a in A]
            for k in range(6): q = (k+1) % 6; F.append((o+k, o+q, o+q+6, o+k+6))
    return b.add(V, F, m)
def ringlathe(b, prof, m, c, d=1, n=40, axis='y'):
    """closed lathe profile [(r, h)], pushed out from c along d*axis"""
    e = B(); e.lathe(prof, m, n=n); R = {'y': Matrix.Identity(4) if d > 0 else Matrix.Rotation(pi, 4, 'X'), 'x': Matrix.Rotation(-d*pi/2, 4, 'Z'), 'z': Matrix.Rotation(d*pi/2, 4, 'X')}[axis]
    b.join(e, Matrix.Translation(c) @ R)
def prim(b, g, a, h, m, c, d=1, axis='y'):
    """2D shape centred on the axis, pushed out from c along d*axis between a and h"""
    e = B(); e.prism(g, a, h, m); R = {'y': Matrix.Identity(4) if d > 0 else Matrix.Rotation(pi, 4, 'X'), 'x': Matrix.Rotation(-d*pi/2, 4, 'Z'), 'z': Matrix.Rotation(d*pi/2, 4, 'X')}[axis]
    b.join(e, Matrix.Translation(c) @ R)
def coupling(b, c, col, d=1, axis='y', k=1.):
    """quick-disconnect coolant coupling: coloured flange, hex nut, stepped sleeve, open bore with a valve pin"""
    s = lambda P: [(r*k, h*k) for r, h in P]
    ringlathe(b, s([(12, 0), (20.5, 0), (21, .5), (21, 3), (20.5, 3.6), (12, 3.6), (12, 0)]), col, c, d, 56, axis)
    prim(b, circ(0, 0, 16.6*k, 6), 3.6*k, 12*k, 'steel', c, d, axis)
    ringlathe(b, s([(8, 11), (13.8, 11), (13.8, 13.5), (12.4, 14.5), (12.4, 18), (13.4, 19), (13.4, 24), (12, 25), (12, 27), (13, 28), (13, 34), (12.2, 35), (8.6, 35), (8, 34), (8, 11)]), 'nickel', c, d, 48, axis)
    ringlathe(b, s([(.01, 20), (8, 20), (8, 22), (4, 22), (3.4, 31), (2.4, 32), (.01, 32)]), 'steel', c, d, 24, axis)
    ringlathe(b, s([(6.6, 26), (7.9, 26), (7.9, 27.6), (6.6, 27.6), (6.6, 26)]), 'seal', c, d, 32, axis)
def bent(pts, r=12):
    """tube path with straight runs and round elbows, like pipe from a bending machine"""
    P = [Vector(p) for p in pts]; out = []
    for i, p in enumerate(P):
        if i in (0, len(P)-1): q = P[1] if i == 0 else P[-2]; d = (q-p)*.2; out.append((p, p-d, p+d) if i == 0 else (p, p+d, p-d)); continue
        a, c = P[i-1]-p, P[i+1]-p; k = min(r, a.length*.48, c.length*.48); a.normalize(); c.normalize(); s, e = p+a*k, p+c*k; out += [(s, s+a*k*.3, p+a*k*.45), (e, p+c*k*.45, e+c*k*.3)]
    return [tuple(tuple(v) for v in q) for q in out]
def flatscrew(b, x, y, z, r=2.2, m='gunscrew', d=-1):
    """countersunk screw seen in a dark panel: ring, head, cross recess"""
    ringlathe(b, [(r*.95, 0), (r*1.35, 0), (r*1.35, .25), (r*.95, .25), (r*.95, 0)], 'black_metal', (x, y, z), d, 14); screw(b, x, y, z, r, m, 'y', d)
def embed(c, g, src, labels, mm, prefix):
    """linked copies of another component's parts inside this one: edit the original and every copy follows"""
    for o in src.objs:
        if o['label'] not in labels: continue
        n = o.copy(); c.col.objects.link(n); n.name = f'{c.key} {prefix} {o["label"]}'; n.parent = c.groups[g]; n.location = o.location+Vector(mm)*U; n['label'] = f'{prefix}: {o["label"]}'; n['note'] = o['note']; c.objs.append(n)

def materials():
    detail.CELLS[:] = [('PWM', 'CTRL', ''), ('SPS', '', ''), ('MCU', '', ''), ('BMC', '', ''), ('CLK', 'GEN', ''), ('FLASH', '', ''), ('PMIC', '', ''), ('LINK', '', ''), ('DRAM', '', ''), ('CPU', '', ''), ('R15', '', ''), ('R22', '', ''), ('HUB', '', ''), ('MOS', '', ''), ('I/O', '', ''), ('LVL', '', '')]
    detail.CHOKE = ((52, 53, 57), (150, 152, 158)); palette()
    def redo(k, *a, **q): bpy.data.materials.remove(M[k]); mat(k, *a, **q)
    for k, n, v, r in (('steel', 'Polished steel', 236, .11), ('nickel', 'Nickel plate', 238, .08), ('solder', 'Bright solder', 226, .22), ('grey', 'Satin silver', 224, .2)): redo(k, n, (v, v, v+2), 1, r)
    redo('die', 'Silicon die', (78, 81, 90), .9, .08); redo('ceramic', 'Ceramic capacitor', (160, 120, 98), 0, .45); redo('choke', 'Moulded inductor', (52, 53, 57), .2, .5); redo('copper', 'Copper', (232, 146, 110), 1, .2)
    mat('alu', 'Machined aluminium', (232, 233, 236), 1, .24, tex=img('alu_brushed', brushed((230, 231, 234), .035, 11)), uv=boxuv(70))
    mat('gun', 'Brushed gunmetal', (80, 81, 85), .55, .42, tex=img('gun_brushed', brushed((80, 81, 85), .06, 12)), uv=boxuv(120))
    mat('gund', 'Gunmetal edge', (50, 51, 54), .55, .42); mat('gunscrew', 'Dark steel screw', (128, 129, 132), 1, .26)
    mat('cu', 'Brushed copper', (230, 146, 110), 1, .24, tex=img('cu_brushed', brushed((230, 146, 110), .04, 14)), uv=boxuv(80))
    mat('blue', 'Blue anodised aluminium', (18, 98, 190), .75, .26); mat('red', 'Red anodised aluminium', (206, 22, 32), .7, .28)
    mat('cab', 'Cabinet powder coat', (80, 81, 85), .2, .46); mat('cab2', 'Cabinet inner steel', (50, 51, 55), .25, .5); mat('mesh', 'Door mesh', (56, 57, 61), .3, .45)
    mat('hbm', 'Memory stack', (52, 54, 60), .7, .2); mat('die2', 'Compute die', (64, 67, 77), .9, .07); mat('fillet', 'Underfill', (104, 106, 110), .8, .2)
    mat('lami', 'Substrate core', (132, 82, 50), 0, .5); mat('fr4g', 'Board laminate', (142, 116, 62), .1, .5)
    mat('cyan', 'Cyan strip light', (70, 205, 255), 0, .3, emit=2.2); mat('pled', 'Port status light', (60, 226, 190), 0, .3, emit=1.5); mat('sled', 'Status light', (120, 230, 255), 0, .3, emit=2.)
    mat('hose', 'Braided steel hose', (176, 178, 182), .9, .34); mat('brushes', 'Brush strip', (20, 20, 22), 0, .85); mat('jack', 'Blue port insert', (60, 104, 168), .1, .4)
    mat('cage', 'Port interior', (44, 45, 49), .8, .5); mat('pads', 'Gold pads', (222, 178, 96), 1, .28)

def lights(st):
    """kit studio plus broad soft lights and close strips, so dark metal and bare silicon catch a sheen straight on"""
    base = st.studio
    def studio(S, size, name, views, refs=None):
        c0 = Vector(views['_c'])*U; base(S, size, name, views, refs); k = size*U; col = bpy.data.collections[name+' studio']
        for nm, d, dist, w, h, r, p in (('Front', (-.25, -1, .32), 4.2, 2.8, 2.8, 0, 30), ('Rear', (.25, 1, .32), 4.2, 2.8, 2.8, 0, 30), ('Above', (-.2, -.25, 1), 4.2, 2.6, 2.6, 0, 4), ('Strip front', (-.32, -1, .3), 2.6, .5, 2.4, -.5, 9), ('Strip rear', (.32, 1, .3), 2.6, .5, 2.4, .5, 9), ('Strip above', (.3, -.35, 1), 2.6, .5, 2.4, .5, 3)):
            l = bpy.data.lights.new(name+' '+nm, 'AREA'); l.shape = 'RECTANGLE'; l.energy = p*k*k; l.size = k*w; l.size_y = k*h; o = bpy.data.objects.new(name+' '+nm, l); col.objects.link(o); v = Vector(d).normalized(); o.location = c0+v*k*dist; o.rotation_euler = ((-v).to_track_quat('-Z', 'Y') @ Matrix.Rotation(r, 3, 'Z').to_quaternion()).to_euler(); o.visible_camera = False
        if size > 300:                                      # big flat lids mirror the lights behind them into the camera: keep those as edge light only
            for o in col.objects:
                if o.type == 'LIGHT' and o.name.split(' ')[-1] in ('Rim', 'Rear', 'rear'): o.visible_glossy = False
                if o.type == 'LIGHT' and o.name.endswith(' Rim'): o.data.energy *= .45
        for o in col.objects:
            if o.get('view') == 'Top': o.rotation_euler = (0, 0, 0)
    st.studio = studio
