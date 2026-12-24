"""Shared shapes and materials for the Ascend 950DT module, the Atlas 950 compute drawer and the compute cabinet.
Millimetres. X right, -Y towards the viewer, Z up."""
from lib import *
from detail import *
import detail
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
    """satin metals with real grain, muted anodising and moulded skins, matched to the photos"""
    detail.CELLS[:] = [('PWM', 'CTRL', ''), ('SPS', '', ''), ('MCU', '', ''), ('BMC', '', ''), ('CLK', 'GEN', ''), ('FLASH', '', ''), ('PMIC', '', ''), ('LINK', '', ''), ('DRAM', '', ''), ('CPU', '', ''), ('R15', '', ''), ('R22', '', ''), ('HUB', '', ''), ('MOS', '', ''), ('I/O', '', ''), ('LVL', '', '')]
    detail.CHOKE = ((44, 45, 47), (92, 93, 96)); palette()
    H = {k: grain(k, i+3) for i, k in enumerate(('brush', 'powder', 'cast', 'smudge'))}; wear = H['smudge']
    N = {k: normal_img('grain_'+k, H[k], s) for k, s in (('brush', .05), ('powder', .16), ('cast', .14))}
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
    redo('cab', 'Cabinet powder coat', (50, 51, 54), 0, .47, 'powder', 62, .10, nstr=.8); redo('cab2', 'Cabinet inner steel', (38, 39, 42), 0, .52, 'powder', 62, .10, nstr=.8); redo('mesh', 'Door mesh', (40, 41, 44), 0, .48)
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
_smd, _n = smd, [0]
def smd(b, x, z, w, h, y0, y1, m):
    """capacitors in three shades of ceramic with solder caps standing slightly proud, as on a real board"""
    if m != 'ceramic': return _smd(b, x, z, w, h, y0, y1, m)
    _n[0] += 1; m = ('ceramic', 'ceramic', 'cer2', 'ceramic', 'cer3')[_n[0]*7 % 5]; t = abs(y1-y0)*.07; lo = min(y0, y1); hi = max(y0, y1); a, e = (lo+t, hi) if y1 <= 0 else (lo, hi-t)
    if w >= h: b.box(x-w*.6, x+w*.6, a, e, z-h*.92, z+h*.92, m); [b.box(*sorted((x+s*w*.6, x+s*w)), y0, y1, z-h, z+h, 'solder') for s in (-1, 1)]
    else: b.box(x-w*.92, x+w*.92, a, e, z-h*.6, z+h*.6, m); [b.box(x-w, x+w, y0, y1, *sorted((z+s*h*.6, z+s*h)), 'solder') for s in (-1, 1)]
    return b

def lights(st):
    """photo studio: big overhead softbox, side key and a low fill, a soft grey backdrop and a floor that only shows the contact shadow"""
    base = st.studio
    def studio(S, size, name, views, refs=None):
        c0 = Vector(views['_c'])*U; k = size*U
        if name == 'CHIP':                                  # the module lies face up: its "front" is seen from above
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
            if nm == ('Front' if name == 'CHIP' else 'Top'): o.rotation_euler = (0, 0, 0)
            if name == 'CHIP' and nm == 'Back': o.rotation_euler = (0, pi, 0)
            if o.data.type == 'ORTHO':                      # long lens instead of a flat projection, so reflections run across the surfaces
                d, sc, _, ct = views[nm]; o.data.type = 'PERSP'; o.data.lens = 135; n = Vector(d).normalized(); depth = max((q.x*n.x+q.y*n.y+q.z*n.z) for q in pts)-(Vector(ct)*U).dot(n); o.location = Vector(ct)*U+n*(sc*U*1.06*135/36+depth); o.data.clip_end = 6000
        nt = S.world.node_tree
        if 'backdrop' not in nt.nodes:                       # what the camera sees behind the product: soft light pool, darker corners
            bg = next(n for n in nt.nodes if n.type == 'BACKGROUND'); mx = bg.inputs[0].links[0].from_node; tc = nt.nodes.new('ShaderNodeTexCoord'); tc.name = 'backdrop'; mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-.5, -.47, 0); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'; rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'EASE'
            rp.color_ramp.elements[0].position = .25; rp.color_ramp.elements[0].color = (.115, .115, .117, 1); rp.color_ramp.elements[1].position = 1.; rp.color_ramp.elements[1].color = (.36, .355, .345, 1)
            L = nt.links; L.new(tc.outputs['Window'], mp.inputs[0]); L.new(mp.outputs[0], gr.inputs[0]); L.new(gr.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], mx.inputs[2])
            env = next(n for n in nt.nodes if n.type == 'TEX_ENVIRONMENT'); dim = nt.nodes.new('ShaderNodeMixRGB'); dim.blend_type = 'MULTIPLY'; dim.inputs[0].default_value = 1; dim.inputs[2].default_value = (.42, .42, .43, 1); L.new(env.outputs[0], dim.inputs[1]); L.new(dim.outputs[0], mx.inputs[1])
        S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .3
    st.studio = studio
