"""Shared shapes and materials for the NVIDIA DGX B200 and the parts inside it. Grown from the Atlas 650E teardown.
Millimetres. X right, -Y towards the viewer, Z up."""
from lib import *
from detail import *
import detail, lib
FACEUP = ('GPU',)          # products that lie face up
COAL = dict(base=(27, 28, 31), pour=(32, 33, 37), tr=(44, 46, 50), via=(74, 67, 52), silk=(170, 174, 178))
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
def embed(c, g, src, labels, mx, prefix, note=None):
    """linked copies of another component's parts inside this one: edit the original and every copy follows. mx: placement in mm. labels None = all"""
    T = mx.copy(); T.translation = T.translation*U; own = c.groups[g].rotation_euler.to_matrix().to_4x4().inverted()
    for o in src.objs:
        if labels is not None and o['label'] not in labels: continue
        n = o.copy(); c.col.objects.link(n); n.name = f'{c.key} {prefix} {o["label"]}'; n.parent = c.groups[g]; n.matrix_basis = T @ own @ o.parent.rotation_euler.to_matrix().to_4x4() @ o.matrix_basis; n['label'] = f'{prefix}: {o["label"]}'; n['note'] = o['note'] if note is None else note; c.objs.append(n)

def materials():
    """satin metals with real grain, muted anodising and moulded skins, matched to the photos"""
    detail.CELLS[:] = [('PWM', 'CTRL', ''), ('SPS', '', ''), ('MCU', '', ''), ('BMC', '', ''), ('CLK', 'GEN', ''), ('FLASH', '', ''), ('PMIC', '', ''), ('NIC', '', ''), ('DRAM', '', ''), ('NAND', '', ''), ('R15', '', ''), ('R22', '', ''), ('HUB', '', ''), ('MOS', '', ''), ('I/O', '', ''), ('SW', '', '')]
    detail.CHOKE = ((44, 45, 47), (92, 93, 96)); palette()
    H = {k: grain(k, i+3) for i, k in enumerate(('brush', 'powder', 'cast', 'smudge'))}; wear = H['smudge']
    N = {k: normal_img('grain_'+k, H[k], s) for k, s in (('brush', .05), ('powder', .16), ('cast', .14), ('smudge', .05))}
    def redo(k, name, col, metal, rough, kind=None, scale=60, amp=.12, tint=0., nstr=1., **q):
        """kind: which grain; scale: millimetres per texture tile; amp: how much the roughness varies; tint: visible streaks in the colour"""
        if k in M: bpy.data.materials.remove(M[k])
        if not kind: return mat(k, name, col, metal, rough, **q)
        r = rough_img(k+'_surface', rough, metal, H[kind]*.8+wear*.22, amp); t = img(k+'_colour', np.clip((1+H[kind]*tint)[..., None]*np.array(col, float), 0, 255)) if tint else None
        return mat(k, name, col, metal, rough, tex=t, ntex=N[kind], nstr=nstr, rtex=r, uv=boxuv(scale), **q)
    # bright metal
    redo('steel', 'Stainless steel', (196, 193, 188), 1, .23, 'brush', 46, .16, nstr=.5); redo('nickel', 'Nickel plate', (202, 197, 188), 1, .17, 'cast', 60, .12, nstr=.12)
    redo('grey', 'Zinc-plated steel', (172, 173, 175), 1, .34, 'brush', 90, .16, nstr=.6); redo('solder', 'Solder', (186, 188, 192), 1, .3); redo('can', 'Capacitor can', (176, 177, 180), 1, .3)
    redo('alu', 'Machined aluminium', (206, 207, 210), 1, .33, 'brush', 34, .12, .018, .5); redo('gold', 'Gold contacts', (214, 168, 84), 1, .27); redo('pads', 'Gold pads', (206, 162, 86), 1, .32)
    redo('cumill2', 'Machined copper plate', (200, 145, 121), 1, .33, 'brush', 40, .16, .035, .6); redo('cu', 'Copper bar', (198, 142, 117), 1, .33, 'brush', 80, .16, .05, .8); redo('copper', 'Copper', (200, 122, 88), 1, .28); redo('hose', 'Braided steel hose', (150, 151, 154), .95, .38)
    # painted and anodised metal
    redo('gun', 'Brushed gunmetal', (78, 78, 79), .85, .38, 'brush', 110, .16, .045, .9); redo('gunlid', 'Brushed gunmetal lid', (78, 78, 79), .85, .38, 'brush', 110, .16, .045, .9); UVF['gunlid'] = lambda p, n: (p[2]/110, p[0]/110) if abs(n[1]) > .5 else (p[2]/110, p[1]/110); redo('gund', 'Gunmetal edge', (44, 45, 47), .7, .44); redo('gunscrew', 'Dark steel screw', (84, 85, 88), 1, .32); redo('lidscrew', 'Plated screw', (132, 133, 135), 1, .3)
    redo('blue', 'Blue anodised aluminium', (32, 78, 122), .85, .34, 'cast', 34, .12, nstr=.5); redo('red', 'Red anodised aluminium', (128, 30, 32), .8, .34, 'cast', 34, .12, nstr=.5)
    redo('cab', 'Cabinet powder coat', (54, 54, 56), 0, .47, 'powder', 62, .10, nstr=.8); redo('cab2', 'Cabinet inner steel', (40, 40, 42), 0, .52, 'powder', 62, .10, nstr=.8); redo('mesh', 'Door mesh', (40, 41, 44), 0, .48)
    redo('black_metal', 'Black anodised metal', (24, 25, 27), .6, .42)
    # silicon and package
    y, x = np.mgrid[0:512, 0:512]/512.; r = random.Random(8); f = np.ones((512, 512))
    for _ in range(150): a, b_ = r.randrange(500), r.randrange(500); w_, h_ = r.choice([(90, 40), (44, 60), (26, 26), (120, 18), (14, 70)]); f[b_:b_+h_, a:a+w_] *= r.uniform(.975, 1.025)
    ph = (x*.9+y*.5)*2*pi; bow = np.dstack([1+.045*np.sin(ph+o) for o in (0, 2.1, 4.2)]); redo('die2', 'Compute die', (52, 55, 64), .92, .09, tex=img('die_floorplan', np.clip(bow*f[..., None]*np.array((52, 55, 64.)), 0, 255)), uv=lambda p, n: (p[0]/45+.5, p[2]/32+.5))
    redo('die', 'Silicon die', (66, 69, 76), .92, .1); redo('hbm', 'Memory stack', (38, 40, 46), .6, .2); redo('fillet', 'Underfill', (58, 59, 62), .35, .2)
    redo('lami', 'Substrate core', (112, 72, 46), 0, .5); redo('fr4g', 'Board laminate', (108, 92, 52), 0, .5); redo('subst', 'Chip substrate', (16, 52, 42), 0, .4)
    # moulded parts
    redo('choke', 'Moulded inductor', (42, 43, 45), .15, .62, 'cast', 16, .1, nstr=1.); redo('chip', 'IC package', (25, 26, 28), 0, .5, 'cast', 22, .1, nstr=.45); redo('black', 'Black plastic', (17, 17, 19), 0, .5, 'cast', 24, .1, nstr=.4)
    redo('ceramic', 'Ceramic capacitor', (128, 98, 76), 0, .42); redo('cer2', 'Ceramic capacitor, light', (146, 118, 92), 0, .42); redo('cer3', 'Ceramic capacitor, dark', (98, 76, 62), 0, .42); redo('poly', 'Polymer capacitor', (28, 29, 32), 0, .45)
    redo('cyan', 'Cyan strip light', (70, 205, 255), 0, .3, emit=1.25); redo('pled', 'Port status light', (40, 170, 140), 0, .3, emit=.8); redo('sled', 'Status light', (120, 220, 255), 0, .3, emit=1.6)
    redo('brushes', 'Brush strip', (20, 20, 22), 0, .85); redo('jack', 'Blue port insert', (58, 84, 124), 0, .45); redo('cagef', 'Port cage steel', (138, 138, 139), 1, .38, 'brush', 40, .14, nstr=.5); redo('cage', 'Port interior', (46, 46, 48), .8, .5); redo('marks', 'Laser markings', (25, 26, 28), 0, .5, tex=IMG['chip_markings'])
    redo('cumill2', 'Machined copper plate', (190, 124, 94), 1, .3, 'brush', 90, .10, .012, .3); redo('cu', 'Copper bar', (196, 126, 94), 1, .3, 'cast', 60, .08, nstr=.15); redo('rim', 'Worn painted edge', (124, 126, 129), .6, .36); redo('grey', 'Brushed steel', (158, 160, 163), 1, .36, 'brush', 160, .08, nstr=.25)
    redo('dimm', 'Memory board', (22, 62, 40), 0, .42); redo('blk', 'Black painted steel', (34, 35, 37), .25, .42, 'powder', 26, .1, nstr=.15); redo('blk2', 'Black panel', (26, 27, 29), .2, .5, 'powder', 40, .1, nstr=.5)
    redo('plate', 'Nickel-plated cold plate', (190, 184, 174), 1, .33, 'cast', 60, .12, nstr=.3); redo('heatcu', 'Copper fins', (196, 124, 92), 1, .3); redo('wirecu', 'Copper cable', (186, 116, 86), .9, .33)
    redo('ringg', 'Grey locking ring', (150, 152, 156), 0, .45); redo('aledx', 'Amber fault light', (255, 120, 8), 0, .3, emit=1.1)
    redo('gled', 'Green light', (120, 230, 60), 0, .3, emit=1.5); redo('aled', 'Amber light', (240, 190, 60), 0, .3, emit=1.); redo('white3', 'White connector', (206, 204, 196), 0, .5)
    # DGX B200 colours, sampled from the photos
    redo('shell', 'Black powder-coated steel', (48, 49, 52), .4, .42, 'powder', 45, .10, nstr=.3); redo('shell2', 'Black door panel', (46, 47, 50), .4, .42, 'powder', 40, .08, nstr=.3); redo('ear', 'Black rack ear', (58, 59, 62), .4, .42, 'powder', 60, .10, nstr=.7)
    redo('redf', 'Red anodised frame', (132, 16, 30), .55, .34, 'cast', 34, .1, nstr=.4); redo('galv', 'Galvanised steel', (164, 167, 170), 1, .42, 'cast', 80, .08, .012, .25); redo('satin', 'Satin steel tube', (196, 194, 190), 1, .24); redo('orange', 'Orange release latch', (222, 78, 44), 0, .4)
    redo('fanblk', 'Fan plastic', (26, 27, 29), 0, .42); redo('hub', 'Fan hub cap', (84, 85, 87), .1, .5); redo('ivory', 'Memory latch', (214, 204, 166), 0, .45); redo('rled', 'Red light, off', (84, 22, 24), 0, .3); redo('strip', 'Silver status strip', (200, 202, 205), 1, .32, 'brush', 60, .1, nstr=.4)
    redo('goldpl', 'Gold-plated pad', (214, 170, 96), 1, .36, 'brush', 40, .12, .02, .5); redo('champ', 'Champagne anodised aluminium', (212, 194, 160), .95, .34, 'brush', 38, .10, .006, .45); redo('mod', 'Black module panel', (50, 51, 54), .4, .42, 'powder', 26, .08, nstr=.18); redo('psuface', 'Zinc-plated face', (182, 188, 194), .85, .42, 'cast', 40, .08, nstr=.08)
    redo('hexgold', 'Drive mesh', (188, 172, 140), 1, .34); redo('vga', 'Display port insert', (30, 88, 196), 0, .42); redo('serial', 'Serial port insert', (24, 84, 98), 0, .42); redo('b200', 'GPU die', (74, 72, 62), .92, .09, tex=img('b200_floorplan', np.clip(bow*f[..., None]*np.array((86, 82, 66.)), 0, 255)), uv=lambda p, n: (p[0]/34+.5, p[2]/27+.5)); redo('polycan', 'Polymer blocks', (170, 128, 74), .1, .5, 'cast', 20, .1, nstr=.5)
    redo('lime', 'Green release part', (150, 200, 30), 0, .4); redo('dlink', 'Blue cable jacket', (112, 176, 196), 0, .45); redo('redb', 'Red button', (190, 40, 38), 0, .4); redo('print', 'White print', (206, 208, 210), 0, .5); redo('inkd', 'Dark print', (34, 35, 38), 0, .5); redo('glassk', 'Dark display window', (10, 10, 12), 0, .12); redo('segoff', 'Display segment, off', (46, 24, 26), 0, .3)
    redo('towerfin', 'Nickel-plated fin edges', (186, 183, 176), 1, .3); redo('finface', 'Nickel-plated fin faces', (74, 72, 69), .9, .45); redo('towertop', 'Brushed nickel plate', (196, 192, 184), 1, .32, 'brush', 70, .14, .02, .5); redo('hpipe', 'Copper heat pipe', (204, 120, 84), 1, .22); redo('sticker', 'Label', (214, 214, 210), 0, .5)
_smd, _n = smd, [0]
def smd(b, x, z, w, h, y0, y1, m):
    """capacitors in three shades of ceramic with solder caps standing slightly proud, as on a real board"""
    if m != 'ceramic': return _smd(b, x, z, w, h, y0, y1, m)
    _n[0] += 1; m = ('ceramic', 'ceramic', 'cer2', 'ceramic', 'cer3')[_n[0]*7 % 5]; t = abs(y1-y0)*.07; lo = min(y0, y1); hi = max(y0, y1); a, e = (lo+t, hi) if y1 <= 0 else (lo, hi-t)
    if w >= h: b.box(x-w*.6, x+w*.6, a, e, z-h*.92, z+h*.92, m); [b.box(*sorted((x+s*w*.6, x+s*w)), y0, y1, z-h, z+h, 'solder') for s in (-1, 1)]
    else: b.box(x-w*.92, x+w*.92, a, e, z-h*.6, z+h*.6, m); [b.box(x-w, x+w, y0, y1, *sorted((z+s*h*.6, z+s*h)), 'solder') for s in (-1, 1)]
    return b

def cooler(c, g, y0, h, pre=''):
    """GPU air cooler as in the interior photo: a block of flat fins with stepped corners, heat pipes looping through the steps, copper base. Flat group, stands on y0"""
    hx, hz = 48, 68; b = B(); b.prism(rrect(-49, -72, 49, 72, 2), y0, y0-5, 'cumill2'); b.prism(cham(-38, -44, 38, 44, 4), y0-5, y0-11, 'cumill2'); c.part(g, pre+'Copper base', b, .5, 'Machined copper sits on the GPU and spreads its heat to every heat pipe.')
    f = rect(-hx, -hz+20, hx, hz-20).union(rect(-hx+19, -hz, hx-19, hz)).buffer(-.8).buffer(.8, quad_segs=2); y1 = y0-28; p = 2.7; n = int((h-32)/p)
    b = B(); b.prism(f, y1, y1-.55, 'towerfin'); q = b._mat('finface'); b.m = [q if len({round(b.v[i][1], 3) for i in fc}) == 1 else m for fc, m in zip(b.f, b.m)]; c.part(g, pre+'Cooling fins', b, 0, f'{n} thin plates. The fans push cold air straight between them.', arr=(n, (0, -p, 0)))
    top = y1-n*p; b = B(); b.prism(f, top, top-1.3, 'towertop'); b.prism(f, y1+1.6, y1+.6, 'towertop'); [b.box(x-1.4, x+1.4, top, y1, s*(hz+.05), s*(hz+.5), 'towertop') if s > 0 else b.box(x-1.4, x+1.4, top, y1, -hz-.5, -hz-.05, 'towertop') for x in (-24, 24) for s in (-1, 1)]; c.part(g, pre+'Fin end plates', b, .12, 'Stiff plates and straps that keep the fin stack square.')
    b = B()
    for s in (-1, 1):
        for x, d in ((-39, 0), (39, 0)):                    # two pipes swing out through each stepped corner, as in the photo
            for k, (o, t) in enumerate(((0, .52), (8.4, .78))): sx = 1 if x > 0 else -1; pipe(b, [(x*.55, y0-8, s*24), (x*.8, y0-9, s*52), (sx*(42-o*.9), y0-12, s*(66-o*.6)), (sx*(41-o*.9), y1-h*t+12, s*(62-o*.5)), (sx*(38-o*.9), y1-h*t, s*42)], 3.3, 'hpipe', 13, 12, 5)
        for x in (-22, -7.5, 7.5, 22): pipe(b, [(x*.8, y0-8, s*14), (x*.8, y0-12, s*34), (x, y1+5, s*52), (x, top-1, s*52)], 3.1, 'hpipe', 10, 10, 3); ringlathe(b, [(.01, 0), (3.1, 0), (3.1, 2.2), (2.3, 4), (1.2, 4.9), (.01, 5)], 'hpipe', (x, top-1.3, s*52), -1, 14)
    c.part(g, pre+'Heat pipes', b, 0, 'Sealed copper tubes. The liquid inside boils at the chip and condenses in the fins, which moves heat far faster than solid copper.', recalc=True)
    b = B()
    for x, z in [(a*43.5, e*66.5) for a in (-1, 1) for e in (-1, 1)]:
        ringlathe(b, [(.01, 0), (3.8, 0), (3.8, 1.2), (2, 1.6), (2, 12), (3.6, 12.4), (3.6, 15), (2.8, 15.8), (.01, 15.8)], 'nickel', (x, y0-5, z), -1, 16)
        for t in range(4): ringlathe(b, [(2.6, 0), (3.4, 0), (3.4, .8), (2.6, .8), (2.6, 0)], 'steel', (x, y0-6.8-t*2.4, z), -1, 14)
    c.part(g, pre+'Spring screws', b, 0, 'Springs press the cooler down evenly on the chip.', recalc=True)

def lights(st):
    """photo studio: big overhead softbox, side key and a low fill, a soft grey backdrop and a floor that only shows the contact shadow"""
    base = st.studio
    def studio(S, size, name, views, refs=None):
        c0 = Vector(views['_c'])*U; k = size*U
        if name in FACEUP:                                  # the module lies face up: its "front" is seen from above
            f, bk, t = views['Front'], views['Back'], views['Top']; views.update(Front=((0, -.0001, 1), *t[1:]), Back=((0, .0001, -1), *t[1:]), Top=((0, 1, 0), *bk[1:]))
        base(S, size, name, views, refs); col = bpy.data.collections[name+' studio']
        for o in list(col.objects):
            if o.type == 'LIGHT': bpy.data.objects.remove(o)
        pts = [o.matrix_world @ Vector(q) for o in S.objects if 'part' in o for q in o.bound_box]; z0 = min(p.z for p in pts)
        for nm, d, dist, w, h, r, p in (('Overhead softbox', (-.42, .42, 1), 2.3, 2.1, 1.15, .4, 27), ('Key softbox', (-1, -.75, .75), 3.6, 1.6, 2.2, 0, 42), ('Front fill', (.35, -1, .25), 4.4, 3.4, 2.4, 0, 24), ('Edge strip', (1, .35, .35), 3., .35, 2.6, 0, 11), ('Back strip', (-.6, 1, .4), 3., .4, 2.6, 0, 9)):
            l = bpy.data.lights.new(name+' '+nm, 'AREA'); l.shape = 'RECTANGLE'; l.energy = p*k*k; l.size = k*w; l.size_y = k*h; o = bpy.data.objects.new(name+' '+nm, l); col.objects.link(o); v = Vector(d).normalized(); o.location = c0+v*k*dist; o.rotation_euler = ((-v).to_track_quat('-Z', 'Y') @ Matrix.Rotation(r, 3, 'Z').to_quaternion()).to_euler(); o.visible_camera = False
        for nm, d, w, h, p in (('Under softbox', (-.4, .4, -1), 2.1, 1.3, 22), ('Under key', (.9, -.8, -.9), 1.6, 2.2, 26)):   # only for views from below, when the floor is hidden
            l = bpy.data.lights.new(name+' '+nm, 'AREA'); l.shape = 'RECTANGLE'; l.energy = p*k*k; l.size = k*w; l.size_y = k*h; o = bpy.data.objects.new(name+' '+nm, l); col.objects.link(o); v = Vector(d).normalized(); o.location = c0+v*k*2.5; o.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; o['under'] = 1; o.hide_render = o.hide_viewport = True
        me = bpy.data.meshes.new(name+' floor'); q = k*30; me.from_pydata([(-q, -q, 0), (q, -q, 0), (q, q, 0), (-q, q, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new(name+' floor', me); o.location = (c0.x, c0.y, z0-.002*k); o['floor'] = 1; o.is_shadow_catcher = True; col.objects.link(o)
        for o in col.objects:
            if o.type != 'CAMERA': continue
            nm = o.get('view')
            if nm == ('Front' if name in FACEUP else 'Top'): o.rotation_euler = (0, 0, 0)
            if name in FACEUP and nm == 'Back': o.rotation_euler = (0, pi, 0)
            if o.data.type == 'ORTHO':                      # long lens instead of a flat projection, so reflections run across the surfaces
                d, sc, _, ct = views[nm]; o.data.type = 'PERSP'; o.data.lens = 135; n = Vector(d).normalized(); depth = max((q.x*n.x+q.y*n.y+q.z*n.z) for q in pts)-(Vector(ct)*U).dot(n); o.location = Vector(ct)*U+n*(sc*U*1.06*135/36+depth); o.data.clip_end = 6000
        nt = S.world.node_tree
        if 'backdrop' not in nt.nodes:                       # what the camera sees behind the product: soft light pool, darker corners
            bg = next(n for n in nt.nodes if n.type == 'BACKGROUND'); mx = bg.inputs[0].links[0].from_node; tc = nt.nodes.new('ShaderNodeTexCoord'); tc.name = 'backdrop'; mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-.5, -.47, 0); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'; rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'EASE'
            rp.color_ramp.elements[0].position = .25; rp.color_ramp.elements[0].color = (.115, .115, .117, 1); rp.color_ramp.elements[1].position = 1.; rp.color_ramp.elements[1].color = (.36, .355, .345, 1)
            L = nt.links; L.new(tc.outputs['Window'], mp.inputs[0]); L.new(mp.outputs[0], gr.inputs[0]); L.new(gr.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], mx.inputs[2])
            env = next(n for n in nt.nodes if n.type == 'TEX_ENVIRONMENT'); dim = nt.nodes.new('ShaderNodeMixRGB'); dim.blend_type = 'MULTIPLY'; dim.inputs[0].default_value = 1; dim.inputs[2].default_value = (.42, .42, .43, 1); L.new(env.outputs[0], dim.inputs[1]); L.new(dim.outputs[0], mx.inputs[1])
        S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .55
    st.studio = studio

# ---------------------------------------------------------------- shapes shared by the trays
def sheet(b, g, y0, y1, m):
    """plate with several large holes, triangulated so every hole stays clean"""
    old = lib.split_holes; lib.split_holes = lambda q: [list(shapely.geometry.polygon.orient(t).exterior.coords)[:-1] for t in shapely.constrained_delaunay_triangles(q).geoms]
    try: return b.prism(g, y0, y1, m)
    finally: lib.split_holes = old
def sqmesh(plate, box_, p, hole, keep, b, y0, y1, m, cuts=None):
    """panel with real square holes on a grid inside box_, leaving `keep` solid. y0 is the visible face"""
    x0, z0, x1, z1 = box_; nx, nz = int((x1-x0)/p), int((z1-z0)/p); ox, oz = (x0+x1-nx*p)/2, (z0+z1-nz*p)/2; kp = shapely.prepared.prep(keep); C = []
    for i in range(nx):
        for j in range(nz):
            q = rect(ox+i*p, oz+j*p, ox+(i+1)*p, oz+(j+1)*p)
            if not kp.intersects(q.buffer(-.01)): C.append(q)
    solid = plate.difference(unary_union(C).buffer(.001)); solid = solid.difference(cuts) if cuts is not None else solid; b.prism(solid, y0, y1, m); h = hole/2; V, F = [], []
    for q in C:
        a, c, d, e = q.bounds; u, w = (a+d)/2, (c+e)/2; o = len(V); O = [(a, c), (d, c), (d, e), (a, e)]; I = [(u-h, w-h), (u+h, w-h), (u+h, w+h), (u-h, w+h)]
        V += [(s, y0, t) for s, t in O]+[(s, y0, t) for s, t in I]+[(s, y1, t) for s, t in I]
        for k in range(4):
            n = (k+1) % 4; f1, f2 = (o+k, o+n, o+4+n, o+4+k), (o+4+k, o+4+n, o+8+n, o+8+k); F += [f1, f2] if y1 > y0 else [f1[::-1], f2[::-1]]
    return b.add(V, F, m)
def hexmesh(b, clip, p, y, m, r=.42, front=-1):
    """single sheet of hexagonal holes that covers the shape `clip`; a frame in front hides its ragged edge"""
    x0, z0, x1, z1 = clip.bounds; dz = p*.866; R = p/math.sqrt(3); A = [pi/6+k*pi/3 for k in range(6)]; V, F = [], []; cl = shapely.prepared.prep(clip.buffer(p*.45))
    for j in range(int((z1-z0)/dz)+2):
        for i in range(int((x1-x0)/p)+2):
            cx, cz = x0+(i+.5*(j % 2))*p, z0+j*dz
            if not cl.contains(Point(cx, cz)): continue
            o = len(V); V += [(cx+R*cos(a), y, cz+R*sin(a)) for a in A]+[(cx+r*p*cos(a), y, cz+r*p*sin(a)) for a in A]
            for k in range(6): q = (k+1) % 6; f = (o+k, o+q, o+q+6, o+k+6); F.append(f if front < 0 else f[::-1])
    return b.add(V, F, m)
def solidface(b, V, F, loop, y, m):
    """faceted cover: 3D points V, faces F, and the outline `loop` closed back to the plane y"""
    n = len(V); W = [(V[i][0], y, V[i][2]) for i in loop]; k = len(loop); return b.add(list(V)+W, list(F)+[(loop[i], n+i, n+(i+1) % k, loop[(i+1) % k]) for i in range(k)]+[tuple(range(n, n+k))], m)
def wire(b, pts, r, m, K=6, n=9):
    """light swept wire through pts (smooth curve), for looms with hundreds of strands"""
    P = np.array(pts, float); t = np.linspace(0, len(P)-1, n); Q = []
    for u in t:
        i = min(int(u), len(P)-2); f = u-i; p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]; Q.append(.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3))
    V = []; up = np.array((.13, .31, .94))
    for i, q in enumerate(Q):
        d = Q[min(i+1, n-1)]-Q[max(i-1, 0)]; d = d/(np.linalg.norm(d) or 1); a = np.cross(d, up); a /= np.linalg.norm(a) or 1; c = np.cross(d, a); V += [tuple(q+r*(cos(2*pi*k/K)*a+sin(2*pi*k/K)*c)) for k in range(K)]
    return b.add(V, [(i*K+k, i*K+(k+1) % K, (i+1)*K+(k+1) % K, (i+1)*K+k) for i in range(n-1) for k in range(K)], m)
DROP = 19.                                                  # the supplies are 1U high, so the motherboard tray and the lower edge of the exhaust mesh sit this much lower than in the rear photo
def W(x, d, h): return (x, -h, d)                          # tray position (across, towards the rear, up) -> flat group coordinates
class Parts:
    """places small parts in tidy rows, keeping clear of everything already on the board"""
    def __init__(s, Y, area, used): s.Y, s.k, s.area, s.used = Y, B(), area, [g.buffer(.4) for g in used]; s.tree = shapely.STRtree(s.used); s.extra = []
    def free(s, x, z, w, h): q = rect(x-w-.3, z-h-.3, x+w+.3, z+h+.3); return s.area.contains(q) and not len(s.tree.query(q, 'intersects')) and not any(q.intersects(g) for g in s.extra)
    def rows(s, x, z, nx, nz, px, pz, w, h, m='ceramic', t=1.):
        for i in range(nx):
            for j in range(nz):
                a, e = x+(i-(nx-1)/2)*px, z+(j-(nz-1)/2)*pz
                if s.free(a, e, w, h): smd(s.k, a, e, w, h, s.Y-t, s.Y, m)
    def ring(s, q):
        x, z, w, h = (q[0]+q[1])/2, (q[2]+q[3])/2, (q[1]-q[0])/2+3.4, (q[3]-q[2])/2+3.4
        for o in (-1, 1): s.rows(x, z+o*h, max(3, int(w/1.1)), 1, 2.1, 1, .45, .8); s.rows(x+o*w, z, 1, max(3, int(h/1.1)), 1, 2.1, .8, .45)
    def cells(s, seed, n, box_):
        """little repeated circuits: one chip with its row of capacitors and resistors"""
        R = random.Random(seed)
        for _ in range(n):
            x, z = round(R.uniform(box_[0], box_[2])/3)*3, round(R.uniform(box_[1], box_[3])/3)*3; w = R.choice((1.6, 2.2, 3))
            if s.free(x, z, w+2.4, w+1.6): s.k.box(x-w, x+w, s.Y-1, s.Y, z-w, z+w, 'chip'); leads(s.k, x-w, x+w, z-w, z+w, s.Y, .9, .5, 'x'); s.rows(x, z+w+1.4, int(w*1.6), 1, 1.4, 1, .4, .7); s.rows(x, z-w-1.4, int(w*1.6), 1, 1.4, 1, .4, .7, R.choice(('ceramic', 'chip')), .6); s.extra.append(rect(x-w-1, z-w-1, x+w+1, z+w+1))
def chipset(b, Q, x0, x1, z0, z1, Y, cell, h=1.6, p=1.2):
    b.prism(rrect(x0, z0, x1, z1, .5, 2), Y-h, Y, 'chip'); leads(b, x0, x1, z0, z1, Y, p, .9); m = min(x1-x0, z1-z0)*.42; cx, cz = (x0+x1)/2, (z0+z1)/2; Q.append((cx-m, cx+m, cz-m, cz+m, Y-h-.03, -1, cell))
def post(k, x, y, z, r=3.4, h=12, axis=-1):
    ringlathe(k, [(.01, 0), (r, 0), (r, h*.25), (r*.82, h*.3), (r*.82, h*.55), (r, h*.6), (r, h-.6), (r-.6, h), (r*.5, h), (r*.5, h-1.6), (.01, h-1.6)], 'nickel', (x, y, z), axis, 16)

# ---------------------------------------------------------------- DGX B200: photo pixels to millimetres
BW, YF, YR, HT = 215, -430, 426, 222                      # half body width, face of the rack ears, rear plane, half height (10U = 444 mm). Pull handles at the rear reach y = 467, 897 mm from the ears
SX, SZ = 482.2/920, 444/780                               # front and rear photos: 920 px across the rack ears = 482.2 mm, 780 px high = 444 mm
def FX(p): return (p-512)*SX
def FZ(p): return (530-p)*SZ
def FR(x0, y0, x1, y1, r=0): return rrect(FX(x0), FZ(y1), FX(x1), FZ(y0), r) if r else rect(FX(x0), FZ(y1), FX(x1), FZ(y0))
COLS = [207+153*i for i in range(5)]; ROWS = [240, 380, 577, 717]      # fan centres in the front photo
def lattice(yc, pitch, box_, strut, round_=1.6):
    """openings of the hexagon lattice in front and rear photo pixels: columns 76.5 px apart, every other one half a cell lower. box_ clips it"""
    H = []
    for i in range(-1, 10):
        x = 207+76.5*i; o = 0 if i % 2 == 0 else -pitch/2
        for j in range(-3, 5):
            y = yc+o+j*pitch; h = Polygon([(FX(x+a), FZ(y+e*pitch/2)) for a, e in ((-47, 0), (-29.5, -1), (29.5, -1), (47, 0), (29.5, 1), (-29.5, 1))]).buffer(-strut/2, join_style=2).intersection(box_)
            if h.area > 12: H.append(h.buffer(-round_).buffer(round_, quad_segs=3))
    return unary_union(H)
TURN = Matrix.Rotation(pi, 4, 'Z')
def hexes(area, p, r=.43):
    """hexagonal holes that fit whole inside the area, centred in it"""
    x0, z0, x1, z1 = area.bounds; dz = p*.866; nx, nz = int((x1-x0)/p)+1, int((z1-z0)/dz)+1; ox, oz = (x0+x1-(nx-.5)*p)/2, (z0+z1-(nz-1)*dz)/2; ar = shapely.prepared.prep(area); H = []
    for j in range(-1, nz+1):
        for i in range(-1, nx+1):
            cx, cz = ox+(i+.5*(j % 2))*p, oz+j*dz; h = Polygon([(cx+r*p*cos(pi/6+k*pi/3)*1.1547, cz+r*p*sin(pi/6+k*pi/3)*1.1547) for k in range(6)])
            if ar.contains(h): H.append(h)
    return unary_union(H)
def hexplate(b, plate, areas, p, y0, y1, m, r=.43, axis='y'):
    """solid plate with real hexagonal holes"""
    sheet_axis(b, plate.difference(unary_union([hexes(a, p, r) for a in (areas if isinstance(areas, list) else [areas])])), y0, y1, m, axis)
def sheet_axis(b, g, y0, y1, m, axis='y'):
    old = lib.split_holes; lib.split_holes = lambda q: [list(shapely.geometry.polygon.orient(t).exterior.coords)[:-1] for t in shapely.constrained_delaunay_triangles(q).geoms]
    try: b.prism(g, y0, y1, m, axis)
    finally: lib.split_holes = old
def pipe(b, pts, r, m, bend=10, K=12, arc=5):
    """round pipe through pts with circular elbows, ends capped"""
    P = [Vector(p) for p in pts]; Q = [P[0]]
    for a, p, c in zip(P, P[1:], P[2:]):
        u, w = (a-p), (c-p); k = min(bend, u.length*.49, w.length*.49); s, e = p+u.normalized()*k, p+w.normalized()*k
        for i in range(arc+1): t = i/arc; Q.append(s*(1-t)**2+p*2*t*(1-t)+e*t*t)
    Q.append(P[-1]); V = []; d0 = (Q[1]-Q[0]).normalized(); n = d0.orthogonal().normalized()
    for i, q in enumerate(Q):
        d = (Q[min(i+1, len(Q)-1)]-Q[max(i-1, 0)]).normalized(); n = (n-d*n.dot(d)).normalized(); o = d.cross(n); V += [tuple(q+n*(r*cos(2*pi*k/K))+o*(r*sin(2*pi*k/K))) for k in range(K)]
    N = len(Q); return b.add(V, [(i*K+k, i*K+(k+1) % K, (i+1)*K+(k+1) % K, (i+1)*K+k) for i in range(N-1) for k in range(K)]+[tuple(range(K))[::-1], tuple(range((N-1)*K, N*K))], m)
def recess_screw(b, x, y, z, r=2.4, d=-1, axis='y', m='gunscrew'):
    """panel screw as in the photos: dark ring, dished head, recess"""
    ringlathe(b, [(r*.95, 0), (r*1.5, 0), (r*1.5, .35), (r*.95, .35), (r*.95, 0)], 'black_metal', (x, y, z), d, 12, axis); screw(b, x, y, z, r, m, axis, d)
def tower(c, g, hx, hz, y0, h, rows, pitch=2.9, pre='', bolts=None, note=''):
    """air-cooled copper tower standing on the plane y0 of a flat group. fins +-hx by +-hz, h high, rows = heat pipes per row"""
    b = B(); b.prism(rrect(-hx*.96, -hz*.94, hx*.96, hz*.94, 3), y0, y0-5, 'cumill2'); b.prism(cham(-hx*.8, -hz*.66, hx*.8, hz*.66, 5), y0-5, y0-14, 'cumill2'); c.part(g, pre+'Copper base', b, .5, 'Copper spreads the heat of the chip to every heat pipe.')
    nt = [rect(s*hx-9, -hz*.4, s*hx+9, hz*.4) for s in (-1, 1)]+[rect(-hx*.16, s*hz-3, hx*.16, s*hz+3) for s in (-1, 1)]; f = cham(-hx, -hz, hx, hz, 2.5).difference(unary_union(nt)); y1 = y0-30; n = int((h-34)/pitch)
    b = B(); b.prism(f, y1, y1-.55, 'towerfin'); q = b._mat('finface'); b.m = [q if len({round(b.v[i][1], 3) for i in fc}) == 1 else m for fc, m in zip(b.f, b.m)]; c.part(g, pre+'Cooling fins', b, 0, f'{n} thin plates give the air a very large surface to carry heat away from.', arr=(n, (0, -pitch, 0)))
    top = y1-n*pitch; b = B(); b.prism(f, top, top-1.4, 'towertop'); b.prism(f, y1+1.6, y1+.6, 'towertop'); c.part(g, pre+'Tower end plates', b, .15, 'Stiff plates that keep the fin stack square.')
    b = B(); X_ = [hx*.72*(2*i/(rows-1)-1) for i in range(rows)]
    for s in (-1, 1):
        for x in X_: pipe(b, [(x*.75, y0-9, s*hz*.2), (x*.75, y0-13, s*hz*.3), (x, y1+4, s*hz*.62), (x, top-1, s*hz*.62)], 3.1, 'hpipe', 9, 10, 3); ringlathe(b, [(.01, 0), (3.1, 0), (3.1, 2.6), (2.3, 4.4), (1.2, 5.3), (.01, 5.4)], 'hpipe', (x, top-1.4, s*hz*.62), -1, 14)
        for z in (-hz*.26, 0, hz*.26): pipe(b, [(s*hx*.5, y0-9, z*.7), (s*(hx*.86), y0-11, z*.8), (s*(hx-4), y1+2, z), (s*(hx-4), top-6-0*z, z), (s*hx*.62, top-6, z)], 3.1, 'hpipe', 12, 10, 4)
    c.part(g, pre+'Heat pipes', b, 0, 'Sealed copper tubes. Liquid inside boils at the chip and condenses in the fins, which moves heat far faster than solid copper.', recalc=True)
    b = B()
    for x, z in bolts or [(a*hx*.88, e*hz*.84) for a in (-1, 1) for e in (-1, 1)]:
        ringlathe(b, [(.01, 0), (4.4, 0), (4.4, 1.2), (2.2, 1.6), (2.2, 15), (4, 15.4), (4, 18), (3.2, 18.8), (.01, 18.8)], 'nickel', (x, y0-5, z), -1, 16)
        for t in range(5): ringlathe(b, [(2.9, 0), (3.7, 0), (3.7, .8), (2.9, .8), (2.9, 0)], 'steel', (x, y0-6.8-t*2.4, z), -1, 14)
    c.part(g, pre+'Spring screws', b, 0, 'Springs press the cooler down evenly on the chip.', recalc=True)
