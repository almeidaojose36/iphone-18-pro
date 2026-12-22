"""Ninkear L20 teardown model - builds ninkear_l20.blend from scratch.

Run:  python build_l20.py <reference_folder> <output.blend>      (pip install bpy numpy pillow)
All dimensions below are millimetres. Scene unit is 1 BU = 1 cm.
Axes: X = left/right seen from the front, -Y = front, +Z = up, Z=0 = desk.
"""
import bpy, bmesh, math, random, sys, os, tempfile
import numpy as np
from math import sin, cos, pi, radians
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFilter

REF, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
U = 0.1
W, D = 130.0, 127.0                    # footprint, scaled from the standard USB/HDMI/RJ45 openings
WALL, R = 1.4, 10.0
Z_BASE0, Z_BASE1, Z_LID0, Z_TOP = 1.1, 2.9, 40.0, 43.2
PCB0, PCB1 = 15.2, 16.8
FY, BY = -D/2, D/2                     # outer front / back planes
random.seed(20)
TMP = tempfile.mkdtemp()

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.unit_settings.system = 'METRIC'; S.unit_settings.scale_length = 0.01
S.unit_settings.length_unit = 'MILLIMETERS'

def coll(name, parent=None):
    c = bpy.data.collections.new(name); (parent or S.collection).children.link(c); return c
ROOT = coll('Ninkear L20'); CUTS = coll('Cutters (boolean)'); STUDIO = coll('Studio'); REFS = coll('Reference images')

# ------------------------------------------------------------------ textures
def img(name, pil, noncolor=False):
    p = os.path.join(TMP, name + '.png'); pil.save(p)
    i = bpy.data.images.load(p); i.name = name
    if noncolor: i.colorspace_settings.name = 'Non-Color'
    i.pack(); return i

def tex_brushed():
    rng = np.random.default_rng(3); n = rng.random((512, 1024))
    f = np.fft.rfft(n, axis=1); f *= np.exp(-(np.arange(f.shape[1]) / 9.0) ** 2); n = np.fft.irfft(f, 1024, axis=1)
    n = (n - n.mean()) / n.std()
    c = np.clip(1 + n * .055, 0, 2)[..., None] * np.array([97, 100, 108])
    col = Image.fromarray(np.clip(c, 0, 255).astype('uint8'))
    r = np.clip(100 + n * 14, 0, 255).astype('uint8')
    rm = Image.fromarray(np.dstack([np.zeros_like(r), r, np.full_like(r, 150)]))
    return img('brushed_color', col), img('brushed_rough_metal', rm, True)

def tex_pcb():
    N = 2048; im = Image.new('RGB', (N, N), (17, 19, 21)); d = ImageDraw.Draw(im)
    for _ in range(420):
        x, y = random.randrange(N), random.randrange(N); k = random.randint(2, 9); L = random.randint(60, 380)
        a = random.choice([(1, 0), (0, 1)]); b = random.choice([(1, 1), (1, -1), (-1, 1)]); L2 = random.randint(20, 120)
        for i in range(k):
            ox, oy = a[1] * i * 9, a[0] * i * 9
            p = (x + ox, y + oy); q = (p[0] + a[0] * L, p[1] + a[1] * L); s = (q[0] + b[0] * L2, q[1] + b[1] * L2)
            d.line([p, q, s], fill=(34, 38, 41), width=3)
            for v in (p, s): d.ellipse([v[0]-5, v[1]-5, v[0]+5, v[1]+5], fill=(92, 78, 48)); 
    for _ in range(1500):
        x, y = random.randrange(N), random.randrange(N); d.ellipse([x-3, y-3, x+3, y+3], fill=(80, 70, 46))
    for _ in range(170):
        x, y = random.randrange(N), random.randrange(N); w, h = random.choice([(26, 14), (14, 26), (60, 44)])
        d.rectangle([x, y, x+w, y+h], outline=(150, 153, 155), width=2)
        d.text((x, y-13), random.choice('RCUQL') + str(random.randint(1, 420)), fill=(165, 168, 170))
    return img('pcb_traces', im)

def tex_die():
    y, x = np.mgrid[0:256, 0:384] / 256.0; t = x * 1.3 + y
    c = np.dstack([110 + 70*np.sin(t*3+.4), 105 + 55*np.sin(t*3+2.2), 175 + 50*np.sin(t*2.2+1.2)])
    im = Image.fromarray(np.clip(c, 0, 255).astype('uint8')); d = ImageDraw.Draw(im, 'RGBA')
    for _ in range(46):
        a, b = random.randrange(370), random.randrange(245)
        d.rectangle([a, b, a+random.randint(16, 80), b+random.randint(10, 54)], fill=(*random.choice([(255,255,255),(20,20,80),(210,120,190)]), 26), outline=(255,255,255,40))
    return img('die_pattern', im)

def tex_mesh():
    N = 256; im = Image.new('L', (N*4, N*4), 255); d = ImageDraw.Draw(im); p = N*4/8; r = p*.35
    for j in range(-1, 10):
        for i in range(-1, 10):
            cx, cy = (i + (j % 2)*.5) * p, j * p
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=0)
    a = im.resize((N, N), Image.LANCZOS)
    return img('vent_mesh', Image.merge('RGBA', [Image.new('L', (N, N), v) for v in (52, 51, 48)] + [a]))

# ------------------------------------------------------------------ materials
def mat(name, col, metal=0., rough=.5, coat=0., emit=None, tex=None, rm=None, alpha=None):
    m = bpy.data.materials.new(name); nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if b is None:
        b = nt.nodes.new('ShaderNodeBsdfPrincipled'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0], o.inputs[0])
    lin = [((c/255) / 12.92 if c/255 <= .04045 else ((c/255+.055)/1.055)**2.4) for c in col]
    b.inputs['Base Color'].default_value = (*lin, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .05
    if emit: b.inputs['Emission Color'].default_value = (*lin, 1); b.inputs['Emission Strength'].default_value = emit
    m.diffuse_color = (*lin, 1); m.metallic = metal; m.roughness = rough
    def t(i, y):
        n = nt.nodes.new('ShaderNodeTexImage'); n.image = i; n.location = (-700, y); return n
    if tex:
        n = t(tex, 300); nt.links.new(n.outputs['Color'], b.inputs['Base Color'])
        if alpha:
            g = nt.nodes.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .5; g.location = (-350, 0)
            nt.links.new(n.outputs['Alpha'], g.inputs[0]); nt.links.new(g.outputs[0], b.inputs['Alpha'])
    if rm:
        n = t(rm, -100); s = nt.nodes.new('ShaderNodeSeparateColor'); s.location = (-350, -200)
        nt.links.new(n.outputs['Color'], s.inputs[0]); nt.links.new(s.outputs[1], b.inputs['Roughness']); nt.links.new(s.outputs[2], b.inputs['Metallic'])
    return m

bc, brm = tex_brushed()
M = dict(
    alu=mat('Brushed aluminium', (97, 100, 108), .6, .4, tex=bc, rm=brm),
    trim=mat('Lid frame anodised', (70, 74, 82), .7, .3),
    dark=mat('Base dark metal', (66, 69, 76), .55, .45),
    inner=mat('Moulded black plastic', (24, 25, 28), 0, .55),
    glass=mat('Lid gloss panel', (13, 15, 18), 0, .07, coat=1.),
    line=mat('Lid inlay line', (150, 154, 160), .6, .35),
    rubber=mat('Rubber', (13, 13, 14), 0, .85),
    steel=mat('Connector steel', (196, 198, 201), 1, .27),
    gold=mat('Gold contacts', (226, 178, 88), 1, .28),
    copper=mat('Copper', (222, 140, 100), 1, .27),
    fin=mat('Copper fins', (190, 108, 74), 1, .38),
    blue=mat('USB blue', (24, 98, 214), 0, .4),
    black=mat('Connector black', (16, 16, 18), 0, .5),
    red=mat('Power ring red', (226, 32, 40), 0, .35, emit=.35),
    white=mat('Header white', (222, 220, 210), 0, .5),
    icon=mat('Port legend', (22, 23, 26), 0, .6),
    pcb=mat('Mainboard PCB', (17, 19, 21), .1, .42, tex=tex_pcb()),
    edge=mat('SSD PCB', (20, 22, 24), 0, .45),
    green=mat('Wi-Fi PCB', (22, 92, 58), 0, .45),
    chip=mat('IC package', (31, 32, 35), 0, .42),
    sub=mat('CPU substrate', (26, 104, 88), 0, .4),
    die=mat('CPU die', (120, 110, 190), .55, .16, tex=tex_die()),
    shield=mat('RF shield', (176, 178, 182), 1, .4),
    ind=mat('Inductor', (92, 94, 98), .5, .5),
    cap=mat('Ceramic capacitor', (166, 134, 98), 0, .5),
    led=mat('LAN LED', (196, 198, 178), 0, .3),
    mesh=mat('Vent mesh', (52, 51, 48), 0, .6, tex=tex_mesh(), alpha=True))

# ------------------------------------------------------------------ assemblies and the explode rig
CTRL = bpy.data.objects.new('EXPLODE_CONTROL', None); ROOT.objects.link(CTRL)
CTRL.empty_display_type = 'SPHERE'; CTRL.empty_display_size = .8; CTRL.location = (-10, 0, 2)
CTRL['explode'] = 0.0
CTRL.id_properties_ui('explode').update(min=0., max=1., soft_min=0., soft_max=1., description='0 = assembled, 1 = fully exploded')

ASM = {}
def assembly(key, name, off, t0, t1):
    """off = travel in mm at explode 1; t0..t1 = part of the slider in which it moves."""
    c = coll(name, ROOT); e = bpy.data.objects.new('ASM ' + name, None); c.objects.link(e)
    e.empty_display_size = 1.5; e['explode_mm'] = [float(v) for v in off]; e['window'] = [t0, t1]
    for i, v in enumerate(off):
        if v:
            dr = e.driver_add('location', i).driver; dr.type = 'SCRIPTED'
            var = dr.variables.new(); var.name = 'e'; var.targets[0].id = CTRL; var.targets[0].data_path = '["explode"]'
            dr.expression = f'{v*U:.4f}*smoothstep({t0},{t1},e)'
    ASM[key] = (c, e)
assembly('screw', 'Base screws', (0, 0, -88), 0, .28)
assembly('base', 'Base plate', (0, 0, -66), .1, .42)
assembly('ssd', 'M.2 SSD', (-16, -40, -28), .34, .6)
assembly('wifi', 'Wi-Fi card', (34, -12, -28), .38, .64)
assembly('lid', 'Top lid', (0, 0, 146), .32, .72)
assembly('shell', 'Main shell', (0, 0, 100), .48, .86)
assembly('cool', 'Cooling module', (0, 0, 34), .7, 1.)
assembly('board', 'Mainboard', (0, 0, 0), 0, 1)

# ------------------------------------------------------------------ geometry helpers
def rrect(w, h, r, n=8, cx=0, cy=0):
    p = []
    for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for i in range(n + 1):
            t = radians(a + 90*i/n); p.append((cx + sx*(w/2-r) + r*cos(t), cy + sy*(h/2-r) + r*sin(t)))
    return p
def circ(r, n=32, cx=0, cy=0): return [(cx + r*cos(2*pi*i/n), cy + r*sin(2*pi*i/n)) for i in range(n)]
def rect(w, h, cx=0, cy=0): return [(cx+w/2, cy+h/2), (cx-w/2, cy+h/2), (cx-w/2, cy-h/2), (cx+w/2, cy-h/2)]

class B:
    """Small mesh builder. ext() extrudes a 2D outline along an axis, ring() an outline with a hole."""
    def __init__(s): s.bm = bmesh.new(); s.mi = 0
    def m(s, i): s.mi = i; return s
    def _v(s, p, a, ax):
        u, v = p; return s.bm.verts.new({'z': (u, v, a), 'y': (u, a, v), 'x': (a, u, v)}[ax])
    def _f(s, vs):
        f = s.bm.faces.new(vs); f.material_index = s.mi; return f
    def loft(s, loops, ax='z', caps=True):
        L = [[s._v(p, a, ax) for p in pts] for pts, a in loops]; n = len(L[0])
        for A, C in zip(L, L[1:]):
            for i in range(n): s._f([A[i], A[(i+1) % n], C[(i+1) % n], C[i]])
        if caps: s._f(L[0][::-1]); s._f(L[-1])
        return s
    def ext(s, pts, a0, a1, ax='z'): return s.loft([(pts, a0), (pts, a1)], ax)
    def ring(s, o, i, a0, a1, ax='z'):
        L = [[s._v(p, a, ax) for p in pts] for pts, a in ((o, a0), (o, a1), (i, a1), (i, a0))]; n = len(o)
        for k in range(4):
            A, C = L[k], L[(k+1) % 4]
            for j in range(n): s._f([A[j], A[(j+1) % n], C[(j+1) % n], C[j]])
        return s
    def box(s, x0, x1, y0, y1, z0, z1): return s.ext([(x1, y1), (x0, y1), (x0, y0), (x1, y0)], z0, z1)
    def cyl(s, x, y, r, z0, z1, n=32): return s.ext(circ(r, n, x, y), z0, z1)
    def stroke(s, p, q, w, a0, a1, ax='y'):
        d = Vector((q[0]-p[0], q[1]-p[1])); L = d.length
        if L < 1e-6: return s
        d /= L; nx, ny = -d.y*w/2, d.x*w/2
        return s.ext([(p[0]+nx, p[1]+ny), (p[0]-nx, p[1]-ny), (q[0]-nx, q[1]-ny), (q[0]+nx, q[1]+ny)], a0, a1, ax)
    def make(s, name, asm, mats, loc=None, rotz=0, bevel=0, seg=2, fit=False, uv=1/40, smooth=35, note='', collection=None):
        bm = s.bm
        # recalc_face_normals is unreliable on nested shells, so orient every loose piece on its own
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        xs = [v.co.copy() for v in bm.verts]
        lo = Vector(map(min, zip(*xs))); hi = Vector(map(max, zip(*xs)))
        c = Vector((0, 0, 0)) if loc is not None else (lo + hi) / 2
        lay = bm.loops.layers.uv.new('UVMap')
        for f in bm.faces:
            n = f.normal; k = max(range(3), key=lambda i: abs(n[i])); f.smooth = True
            for l in f.loops:
                p = l.vert.co
                if fit: l[lay].uv = ((p.x-lo.x)/(hi.x-lo.x), (p.y-lo.y)/(hi.y-lo.y))
                else: l[lay].uv = [(p.y*uv, p.z*uv*2), (p.x*uv, p.z*uv*2), (p.x*uv, p.y*uv*2)][k]
        for v in bm.verts: v.co = (v.co - c) * U
        me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
        me.set_sharp_from_angle(angle=radians(smooth))
        for k in ([mats] if isinstance(mats, str) else mats): me.materials.append(M[k])
        o = bpy.data.objects.new(name, me); return place(o, asm, Vector(loc) if loc is not None else c, rotz, bevel, seg, note, collection)

def place(o, asm, loc, rotz=0, bevel=0, seg=2, note='', collection=None):
    c, e = ASM[asm]; (collection or c).objects.link(o); o.parent = e
    o.location = Vector(loc) * U; o.rotation_euler.z = rotz; o['assembly'] = e.name[4:]
    if note: o['note'] = note
    if bevel:
        b = o.modifiers.new('Edge bevel', 'BEVEL'); b.width = bevel*U; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = radians(40); b.harden_normals = True
    return o

def cut(target, builder, name, asm):
    c = builder.make('CUT ' + name, asm, 'inner', collection=CUTS)
    for f in c.data.polygons: f.use_smooth = False
    c.display_type = 'WIRE'; c.hide_render = True
    m = target.modifiers.new('Cut: ' + name, 'BOOLEAN'); m.object = c; m.solver = 'EXACT'; m.operation = 'DIFFERENCE'
    return c

def text(name, body, x, z, size, back=False, asm='shell'):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.size = size*U; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    cu.extrude = .02*U; cu.materials.append(M['icon']); o = bpy.data.objects.new(name, cu)
    place(o, asm, (-x if back else x, (BY+.02) if back else (FY-.02), z)); o.rotation_euler = (pi/2, 0, pi if back else 0); return o

# ------------------------------------------------------------------ connectors (face at local y=0 looking to -Y)
def tube(b, o, i, depth, m_shell=0, m_in=1):
    b.m(m_shell).ring(o, i, 0, depth, 'y'); b.m(m_in).ext(i, depth-.8, depth-.2, 'y').ring([(u*.992, v*.985) for u, v in i], [(u*.975, v*.95) for u, v in i], .5, depth-.8, 'y')
def put(b, name, x, z, back, mats, note=''):
    return b.make(name, 'board', mats, loc=(-x if back else x, (BY-WALL-.15) if back else (FY+WALL+.15), z), rotz=pi if back else 0, note=note)
def usb_a(name, x, z, back=False, tongue='blue', note=''):
    b = B(); tube(b, rrect(13.1, 6.1, .5, 3), rrect(12.3, 5.3, .3, 3), 14)
    b.m(2).box(-5.6, 5.6, .7, 13, .25, 2.25)
    b.m(3); [b.box(k-.55, k+.55, .9, 9, -.12, .24) for k in (-3.6, -1.2, 1.2, 3.6)]
    b.m(1); [b.box(k-1, k+1, 5, 9, 3.0, 3.09) for k in (-3.2, 3.2)]; [b.box(k-.8, k+.8, 2.5, 8, -2.7, -2.3) for k in (-3.2, 3.2)]
    return put(b, name, x, z, back, ['steel', 'black', tongue, 'gold'], note)
def usb_c(name, x, z, back=False, note=''):
    b = B(); tube(b, rrect(9, 3.3, 1.64, 8), rrect(8.4, 2.7, 1.34, 8), 7.5)
    b.m(1).box(-3.3, 3.3, .6, 7, -.35, .35); b.m(2); [b.box(-3+k*.55, -2.7+k*.55, .8, 5, .35, .42) for k in range(12)]
    return put(b, name, x, z, back, ['steel', 'black', 'gold'], note)
def hdmi(name, x, z, note=''):
    def lp(d): return [(7.25-d, 2.8-d), (-7.25+d, 2.8-d), (-7.25+d, -.7+d*.4), (-5.5+d*.6, -2.8+d), (5.5-d*.6, -2.8+d), (7.25-d, -.7+d*.4)]
    b = B(); tube(b, lp(0), lp(.45), 12); b.m(1).box(-5.4, 5.4, .8, 11, -.1, 1.0)
    b.m(2); [b.box(-4.8+k*.52, -4.55+k*.52, 1, 8, -.18, -.1) for k in range(19)]
    return put(b, name, x, z, True, ['steel', 'black', 'gold'], note)
def dport(name, x, z, note=''):
    def lp(d): return [(8.1-d, 2.8-d), (-8.1+d, 2.8-d), (-8.1+d, -1.2+d*.4), (-6.5+d*.4, -2.8+d), (8.1-d, -2.8+d)]
    b = B(); tube(b, lp(0), lp(.45), 13); b.m(1).box(-6.3, 6.3, .8, 12, -.4, .9)
    b.m(2); [b.box(-5.6+k*.6, -5.3+k*.6, 1, 8, .9, 1.0) for k in range(19)]
    return put(b, name, x, z, True, ['steel', 'black', 'gold'], note)
def rj45(name, x, z, note=''):
    b = B(); w, h, dp = 7.95, 6.1, 20
    b.box(-w, -w+1.9, 0, dp, -h, h).box(w-1.9, w, 0, dp, -h, h).box(-w+1.9, w-1.9, 0, dp, -h, -h+.9).box(-w+1.9, w-1.9, 0, dp, h-.7, h)
    b.box(-w+1.9, -3.7, 0, dp, h-2.9, h-.7).box(3.7, w-1.9, 0, dp, h-2.9, h-.7)
    b.m(1).box(-w+1.8, w-1.8, 11, 11.6, -h+.6, h-.6)
    b.box(-w+1.9, -w+2.2, .5, 11, -h+.9, h-2.9).box(w-2.2, w-1.9, .5, 11, -h+.9, h-2.9).box(-w+1.9, w-1.9, .5, 11, -h+.9, -h+1.2)
    b.m(2); [b.box(-3.7+k*1.02, -3.3+k*1.02, 2, 11, -h+1.5+.2, -h+2.1+1.4) for k in range(8)]
    b.m(3).box(-7.0, -4.4, -.08, .5, h-2.4, h-.8).box(4.4, 7.0, -.08, .5, h-2.4, h-.8)
    return put(b, name, x, z, True, ['steel', 'black', 'gold', 'led'], note)

# ================================================================== TOP LID
b = B(); o = lambda d: rrect(W-2*d, D-2*d, R-d*.75, 10)
b.loft([(o(.1), Z_LID0+.05), (o(.1), Z_LID0+1.5), (o(2.0), Z_TOP-.25), (o(2.8), Z_TOP-.25), (o(2.8), Z_TOP-1.1)])
li = lambda d: rrect(W-2*WALL-2*d, D-2*WALL-2*d, R-WALL-d, 10)
b.ring(li(.15), li(.9), Z_LID0-1.1, Z_LID0+.2)
b.make('Lid frame', 'lid', 'trim', bevel=.15, note='Anodised-look frame with a chamfered edge around the gloss panel.')
b = B().ext(o(2.95), Z_TOP-1.05, Z_TOP-.12); b.make('Lid gloss panel', 'lid', 'glass', bevel=.12, note='Gloss top panel. Material (glass or acrylic) cannot be confirmed from the images.')
b = B(); gx, gy = W/2-3.1, D/2-3.1; zt = (Z_TOP-.13, Z_TOP-.07)
b.stroke((0, -gy), (0, gy), .8, *zt, 'z').stroke((-gx, 0.2), (0, gy), .8, *zt, 'z').stroke((0, -gy), (gx, -.2), .8, *zt, 'z')
b.make('Lid inlay lines', 'lid', 'line', note='Two diagonals and a centre line, traced from the top view.')
b = B()
for sx in (-1, 1):
    for y in (-34, 34):                                           # hooks on the sides
        b.box(sx*62.9-.6, sx*62.9+.6, y-3, y+3, Z_LID0-5.5, Z_LID0+.1); b.box(*sorted((sx*62.3, sx*61.2)), y-3, y+3, Z_LID0-5.5, Z_LID0-4.4)
for sy in (-1, 1):
    for x in (-32, 32):
        b.box(x-3, x+3, sy*61.2-.6, sy*61.2+.6, Z_LID0-5.5, Z_LID0+.1); b.box(x-3, x+3, *sorted((sy*60.8, sy*59.7)), Z_LID0-5.5, Z_LID0-4.4)
b.make('Lid snap clips', 'lid', 'inner', bevel=.15, note='Eight snap hooks that hold the lid in the shell.')
b = B(); [b.cyl(sx*x, sy*y, 1.6, Z_LID0-2.6, Z_LID0+.1, 20) for sx in (-1, 1) for sy in (-1, 1) for x, y in ((51, 57), (59.6, 46))]
b.make('Lid locating pegs', 'lid', 'inner')

# ================================================================== MAIN SHELL
b = B().ring(rrect(W, D, R, 12), rrect(W-2*WALL, D-2*WALL, R-WALL, 12), Z_BASE1+.05, Z_LID0)
shell = b.make('Shell body', 'shell', 'alu', note='One-piece wall. Port, vent and button openings are live Boolean modifiers.')
JX, UX1, UX2, CX, PX, FZ = -34.6, -18.2, .8, 19.1, 40.9, 20.3
b = B().ext(circ(4.9, 48, JX, FZ), FY-1, FY+.55, 'y').ext(rrect(14, 8.5, 4.24, 12, CX, FZ), FY-1, FY+.55, 'y')
b.ext(rrect(14, 8.5, 4.24, 12, 40, FZ), BY-.55, BY+1, 'y'); cut(shell, b, 'port recesses', 'shell')
def slots(b, n, c0, c1, w, z0, z1, axis, a0, a1):
    for i in range(n): b.ext(rrect(w, z1-z0, w/2-.01, 6, c0+(c1-c0)*i/(n-1), (z0+z1)/2), a0, a1, axis)
b = B().ext(circ(.75, 16, -45, FZ), FY-1, FY+2.5, 'y').ext(circ(3.1, 40, JX, FZ), FY-1, FY+2.5, 'y')
for x in (UX1, UX2): b.ext(rrect(13.1, 6.1, .5, 3, x, FZ), FY-1, FY+2.5, 'y')
b.ext(rrect(9.2, 3.5, 1.74, 8, CX, FZ), FY-1, FY+2.5, 'y').ext(circ(5.7, 48, PX, FZ), FY-1, FY+2.5, 'y'); cut(shell, b, 'front openings', 'shell')
b = B(); y0, y1 = BY-2.5, BY+1                                    # x is measured in the back view, so mirror it
b.ext(rrect(9.2, 3.5, 1.74, 8, 40, 20.3), y0, y1, 'y')
for x, z in ((-19.2, 20.1), (1.5, 20.1), (40.7, 20.1), (40.7, 11.9)): b.ext(rrect(13.2, 6.2, .5, 3, -x, z), y0, y1, 'y')
b.ext(rrect(16.0, 12.3, .3, 3, -21.5, 16.2), y0, y1, 'y')
hp = lambda s, x: [(x+s*u, 9.3+v) for u, v in ((7.35, 2.9), (-7.35, 2.9), (-7.35, -.75), (-5.55, -2.9), (5.55, -2.9), (7.35, -.75))]
b.ext(hp(1, 19), y0, y1, 'y').ext(hp(1, -1.5), y0, y1, 'y')
b.ext([(40-u, 9.3+v) for u, v in ((8.2, 2.9), (-8.2, 2.9), (-8.2, -1.25), (-6.55, -2.9), (8.2, -2.9))], y0, y1, 'y')
slots(b, 17, -45.3, 45.3, 4.1, 27.8, 37.6, 'y', y0, y1); cut(shell, b, 'rear openings', 'shell')
b = B(); slots(b, 25, -43.5, 43.5, 2.0, 7.8, 19.4, 'x', W/2-2.5, W/2+1); cut(shell, b, 'right vents', 'shell')
b = B(); slots(b, 23, -43.8, 43.8, 2.2, 7.2, 18.2, 'x', -W/2-1, -W/2+2.5); cut(shell, b, 'left vents', 'shell')
bv = shell.modifiers.new('Edge bevel', 'BEVEL'); bv.width = .14*U; bv.segments = 1; bv.limit_method = 'ANGLE'; bv.angle_limit = radians(50); bv.harden_normals = True

b = B(); [b.ring(circ(3.3, 24, sx*58.3, sy*56.3), circ(1.1, 24, sx*58.3, sy*56.3), 4.0, 38.5) for sx in (-1, 1) for sy in (-1, 1)]
b.make('Shell screw posts', 'shell', 'inner', note='Corner posts that take the four base screws.')
b = B(); xi = W/2-WALL-.12; yi = D/2-WALL-.12
for sx in (-1, 1): b._f([b.bm.verts.new((sx*xi, y, z)) for y, z in ((-46, 6), (46, 6), (46, 21), (-46, 21))])
b._f([b.bm.verts.new((x, yi, z)) for x, z in ((-48.5, 26.8), (48.5, 26.8), (48.5, 38.6), (-48.5, 38.6))])
b.make('Vent mesh', 'shell', 'mesh', uv=1/9, note='Dust mesh behind the side and rear slots.').data
bpy.data.objects['Vent mesh'].data.uv_layers[0].data.foreach_set('uv', [c for l in bpy.data.objects['Vent mesh'].data.loops for p in [bpy.data.objects['Vent mesh'].data.vertices[l.vertex_index].co] for c in (((p.y if l.index < 8 else p.x)*10/9), p.z*10/9)])
b = B(); [b.box(*sorted((sx*62.9, sx*62.6)), -46, 46, 6.5, 20.8) for sx in (-1, 1)]; b.box(-48.6, 48.6, 58.8, 59.1, 26.6, 38.4)
b.make('Vent backing panels', 'shell', 'rubber', note='Matte black panels behind the vents, added to match the dark slots in the reference images. A visual aid, not a confirmed part of the real unit.')
b = B()
for x in (-32, 32):
    for sy in (-1, 1): b.box(x-4.5, x+4.5, *sorted((sy*62.05, sy*61.4)), 32.4, 34.2)
for y in (-34, 34):
    for sx in (-1, 1): b.box(*sorted((sx*63.55, sx*63.0)), y-4.5, y+4.5, 32.4, 34.2)
b.make('Shell clip catches', 'shell', 'inner', bevel=.12)
b = B().ring(circ(4.75, 48), circ(3.15, 48), .25, .6, 'y'); b.make('Audio jack trim ring', 'shell', 'inner', loc=(JX, FY, FZ), bevel=.1)
b = B().ring(circ(5.6, 64), circ(4.75, 64), -.25, 1.2, 'y'); b.make('Power button ring', 'shell', 'red', loc=(PX, FY, FZ), bevel=.12, note='Red ring around the power button.')
b = B().loft([(circ(4.6, 64), 1.3), (circ(4.6, 64), -.2), (circ(4.2, 64), -.35), (circ(3.0, 64), -.02), (circ(1.2, 64), .08)], 'y'); b.make('Power button', 'shell', 'alu', loc=(PX, FY, FZ), note='Dished button cap. It presses the red switch on the mainboard.')
def arc(b, r, a0, a1, w, y, n=20, cx=0, cz=0):
    P = [(cx+r*sin(radians(a0+(a1-a0)*i/n)), cz+r*cos(radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    for p, q in zip(P, P[1:]): b.stroke(p, q, w, y-.02, y+.02)
b = B(); arc(b, 1.75, 35, 325, .3, -.18); b.stroke((0, .3), (0, 2.1), .3, -.2, -.14); b.make('Power icon', 'shell', 'icon', loc=(PX, FY-.02, FZ))

def usb_icon(b, x, z, s=1):
    a = (-.03, .01); w = .24*s; k = lambda u, v: (x+u*s, z+v*s)
    b.stroke(k(0, -1.7), k(0, 1.8), w, *a).stroke(k(0, -1.0), k(.8, -.3), w, *a).stroke(k(.8, -.3), k(.8, .5), w, *a).stroke(k(0, -.5), k(-.8, .2), w, *a).stroke(k(-.8, .2), k(-.8, .8), w, *a)
    b.ext(circ(.45*s, 16, x, z-1.8*s), *a, 'y').ext([k(-.45, 1.6), k(.45, 1.6), k(0, 2.4)], *a, 'y').ext(rect(.6*s, .6*s, *k(.8, .7)), *a, 'y').ext(circ(.33*s, 12, *k(-.8, .95)), *a, 'y')
b = B(); [usb_icon(b, x, FZ) for x in (-9.7, 9.3)]; usb_icon(b, 28.0, FZ+1.2, .8)
arc(b, 1.2, -90, 90, .25, 0, cx=-27.6, cz=FZ+.1); b.ext(rrect(.6, 1.2, .2, 3, -28.8, FZ-.4), -.03, .01, 'y').ext(rrect(.6, 1.2, .2, 3, -26.4, FZ-.4), -.03, .01, 'y'); b.stroke((-26.4, FZ-1), (-27.4, FZ-1.7), .22, -.03, .01)
b.make('Front port legends', 'shell', 'icon', loc=(0, FY, 0))
t = text('Front SS legend', 'SS', 28, FZ-1.9, 1.7); t.rotation_euler = (pi/2, -pi/2, 0)
b = B(); [usb_icon(b, x, 20.1) for x in (-10.8, 9.9)]; usb_icon(b, 32.2, 17.2, .8)
b.ext(rrect(1.7, 1.5, .4, 4, -30.9, 20.4), -.03, .01, 'y').stroke((-31.3, 21), (-31.3, 22), .24, -.03, .01).stroke((-30.5, 21), (-30.5, 22), .24, -.03, .01).stroke((-30.9, 19.7), (-30.9, 18.4), .24, -.03, .01)
for x, z in ((19.1, 8.2), (17.9, 6.6), (20.3, 6.6)): b.ring(rect(1.5, 1.1, x, z), rect(1.0, .6, x, z), -.03, .01, 'y')
b.stroke((19.1, 7.6), (19.1, 7.35), .2, -.03, .01).stroke((17.9, 7.35), (20.3, 7.35), .2, -.03, .01)
b.make('Rear port legends', 'shell', 'icon', loc=(0, BY, 0), rotz=pi)
text('Rear HDMI legend 1', 'HDMI', -19, 4.6, 2.3, True); text('Rear HDMI legend 2', 'HDMI', 1.7, 4.6, 2.3, True)
text('Rear DP legend', 'DP', -40, 4.6, 2.3, True); text('Rear LAN legend', '2.5G', 23.6, 7.3, 2.2, True)
t = text('Rear SS legend', 'SS', 32.2, 14.2, 1.7, True); t.rotation_euler = (pi/2, -pi/2, pi)

# ================================================================== COOLING MODULE
P1, F0, F1 = 22.9, 24.0, 35.0                                     # base plate top, fin bottom, fin top
b = B().box(-13, 13, -9, 13, 19.08, 21.5); b.make('CPU cold plate', 'cool', 'copper', bevel=.2, note='Copper block that sits on the processor die.')
b = B().ext([(54, 40), (-37, 40), (-43, 30), (-43, -30), (-34, -39), (54, -39)], 21.5, P1); b.make('Cooler base plate', 'cool', 'copper', bevel=.25)
def fins(name, box, axis, n, pitch, note):
    o = B().box(*box).make(name, 'cool', 'fin', note=note)
    a = o.modifiers.new('Fin array', 'ARRAY'); a.count = n; a.use_relative_offset = False; a.use_constant_offset = True
    a.constant_offset_displace = [pitch*U if i == axis else 0 for i in range(3)]; return o
fins('Fin stack right', (25.5, 54, -38, -37.7, P1, F1), 1, 61, 1.4, 'Copper fins. Change the count or pitch in the Array modifier.')
fins('Fin stack rear', (-36, -35.7, 23, 54, F0, F1), 0, 44, 1.4, 'Second fin bank facing the rear slots.')
b = B().ext([(54.3, 54.3), (-36.3, 54.3), (-36.3, 22.6), (25.2, 22.6), (25.2, -38.3), (54.3, -38.3)], F1, F1+.6); b.make('Fin top plate', 'cool', 'copper', bevel=.12)
for i in range(3):
    y, x, r = 29+7.6*i, 32+7.6*i, 9+7.6*i
    P = [(-46+2*i, y-4, 24.6), (-44+2*i, y-1, 28), (-39+i, y, 35.4), (-33, y, 37.0)] + [(x-r+r*sin(radians(a)), y-r+r*cos(radians(a)), 37.0) for a in range(0, 91, 15)] + [(x, -34-i, 37.0)]
    cu = bpy.data.curves.new(f'Heat pipe {i+1}', 'CURVE'); cu.dimensions = '3D'; sp = cu.splines.new('NURBS'); sp.points.add(len(P)-1)
    for p, q in zip(sp.points, P): p.co = (q[0]*U, q[1]*U, (q[2]-37)*U/.5, 1)
    sp.use_endpoint_u = True; sp.order_u = 3; sp.resolution_u = 5; cu.bevel_depth = 2.7*U; cu.bevel_resolution = 5; cu.use_fill_caps = True; cu.materials.append(M['copper'])
    o = bpy.data.objects.new(f'Heat pipe {i+1}', cu); place(o, 'cool', (0, 0, 37.0), note='Editable curve: move its points to re-route the pipe.'); o.scale.z = .5
FX, FYc = -14, -8
def volute(d, n=96):
    p = []
    for i in range(n):
        t = 2*pi*i/n; c, s_ = cos(t), sin(t); rr = 29-d
        if c > 1e-6: rr = min((38-d)/c, (29-d)/max(abs(s_), 1e-6))
        p.append((FX+rr*c, FYc+rr*s_))
    return p
b = B().ring(volute(0), volute(1.2), P1, 34.0).ring(volute(0), circ(21.5, 96, FX, FYc), 34.0, 35.2)
b.ring(circ(23.2, 96, FX, FYc), circ(21.5, 96, FX, FYc), 35.2, 35.7).ext(volute(1.2), P1, P1+.5)
b.make('Blower housing', 'cool', 'inner', bevel=.15, note='Blower fan housing with a top intake.')
b = B()
for a in (150, 215, 262): 
    x, y = FX+30.5*cos(radians(a)), FYc+30.5*sin(radians(a)); b.ring(circ(3.2, 24, x, y), circ(1.3, 24, x, y), P1, 28)
b.make('Fan mounting lugs', 'cool', 'inner', bevel=.15)
b = B(); b.loft([(circ(10.5, 48), -4.8), (circ(10.5, 48), 4.4), (circ(9.6, 48), 5.1), (circ(4.2, 48), 5.1), (circ(3.9, 48), 4.8)])
for k in range(43):
    a0 = 2*pi*k/43; pr = []
    for i in range(7):
        t = i/6; r = 10.3+t*10.2; pr.append((r, a0+.42*t*t+.05*t))
    for (r0, t0), (r1, t1) in zip(pr, pr[1:]):
        h = .22; p = [(r0, t0-h/r0), (r1, t1-h/r1), (r1, t1+h/r1), (r0, t0+h/r0)]; b.ext([(r*cos(t), r*sin(t)) for r, t in p], -4.6, 3.6)
b.ring(circ(20.6, 86), circ(19.9, 86), -4.7, -3.9)
imp = b.make('Fan impeller', 'cool', 'inner', loc=(FX, FYc, 29.2), note='Separate object with its origin on the axle, so it can spin.')
S.frame_start, S.frame_end = 1, 240
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
for f, a in ((1, 0), (241, -2*pi*8)): imp.rotation_euler.z = a; imp.keyframe_insert('rotation_euler', index=2, frame=f)
imp.rotation_euler.z = 0
b = B()
for x, y in ((49, -34), (30, -34)): b.cyl(x, y, 2.0, F1+.6, F1+1.7, 24)
b.make('Cooler screws', 'cool', 'steel', bevel=.2)

# ================================================================== MAINBOARD
def notch(sx, sy, n=10):                                          # concave corner clear of the shell posts
    cx, cy = sx*62, sy*61; a0 = {(1, 1): 270, (-1, 1): 0, (-1, -1): 90, (1, -1): 180}[(sx, sy)]
    return [(cx+9.6*cos(radians(a0-90*i/n)), cy+9.6*sin(radians(a0-90*i/n))) for i in range(n+1)]
b = B().ext(notch(1, 1)+notch(-1, 1)+notch(-1, -1)+notch(1, -1), PCB0, PCB1)
pcb = b.make('Mainboard PCB', 'board', ['pcb'], fit=True, note='Bare board. Trace pattern and part placement are illustrative.')
c = B().box(-30.0, -13.0, 41.2, 64, 12, 20); cut(pcb, c, 'LAN jack cut-out', 'board')
MNT = [(44, 38), (-44, 38), (-44, -40), (44, -40)]
b = B(); [b.ring(circ(2.7, 28, x, y), circ(1.4, 28, x, y), PCB0-.03, PCB1+.04) for x, y in MNT + [(20, -21), (-24, 20), (22, 19), (-24, -16)]]
b.make('Board mounting rings', 'board', 'copper')
b = B().box(-19, 19, -14, 18, PCB1, PCB1+1.1); b.make('CPU substrate', 'board', 'sub', note='Processor package. Exact chip model is not shown in the references.')
b = B().ring(rrect(37, 31, 1, 4, 0, 2), rrect(31, 25, 1, 4, 0, 2), PCB1+1.1, PCB1+1.7); b.make('CPU stiffener frame', 'board', 'steel')
b = B().box(-9.5, 9.5, -4.5, 8.5, PCB1+1.1, PCB1+2.2); b.make('CPU die', 'board', 'die', fit=True, note='Bare silicon die, in contact with the cold plate.')
occ = [(-20, 20, -15, 19), (-58, 58, -62, -45), (-60, 60, 40, 62)] + [(x-4, x+4, y-4, y+4) for x, y in MNT + [(20, -21), (-24, 20), (22, 19), (-24, -16)]]
b = B()
for x, y, w, h in ((-9, -26, 15, 11), (9, -27, 15, 11), (-28, -28, 13, 11), (-28, 2, 11, 14)): b.box(x-w/2, x+w/2, y-h/2, y+h/2, PCB1+.05, PCB1+1.15); occ.append((x-w/2-1, x+w/2+1, y-h/2-1, y+h/2+1))
b.make('Memory packages', 'board', 'chip', bevel=.1, note='Flat packages beside the CPU in the exploded view. Shown here as memory; not confirmed.')
b = B().box(-57.5, -50.5, -31, 31, PCB1, PCB1+4.8).m(1).box(-55.1, -52.9, -29, 29, PCB1+4.75, PCB1+4.85)
b.m(2); [b.box(-50.5, -49.7, -28.6+k*.8, -28.2+k*.8, PCB1, PCB1+.4) for k in range(72)]
b.make('Long slot connector', 'board', ['inner', 'black', 'gold'], bevel=0, note='Long black connector on the left edge. Its type is not confirmed by the references.'); occ.append((-59, -49, -32, 32))
b = B().box(50.5, 57.5, 8, 34, PCB1, PCB1+4.2).m(1); [b.box(49.7, 50.5, 9+k*.8, 9.4+k*.8, PCB1, PCB1+.4) for k in range(31)]
b.make('Short slot connector', 'board', ['inner', 'gold'], note='Second board connector, right edge.'); occ.append((49, 59, 7, 35))
b = B()
for x, y in ((28, 10), (28, 2), (28, -6), (28, -14), (37, 10), (37, 2)): b.box(x-3.2, x+3.2, y-3.2, y+3.2, PCB1+.1, PCB1+3.1); occ.append((x-4, x+4, y-4, y+4))
b.make('Power inductors', 'board', 'ind', bevel=.5, note='Voltage-regulator coils that feed the processor.')
def spot(w, h, tries=400):
    for _ in range(tries):
        x, y = random.uniform(-59, 59), random.uniform(-44, 40)
        a = (x-w/2-.25, x+w/2+.25, y-h/2-.25, y+h/2+.25)
        if all(a[1] < q[0] or a[0] > q[1] or a[3] < q[2] or a[2] > q[3] for q in occ): occ.append(a); return x, y
b = B()
for w, h in [(9, 9), (8, 8), (7, 7), (7, 5), (6, 6), (6, 5)] + [(5, 4)]*6 + [(3.4, 3)]*16:
    s = spot(w, h)
    if s:
        x, y = s; b.m(0).box(x-w/2+.35, x+w/2-.35, y-h/2, y+h/2, PCB1+.05, PCB1+1.0); b.m(1); n = int(h/.8)
        for k in range(n): v = y-h/2+.4+k*(h-.8)/max(n-1, 1); b.box(x-w/2, x+w/2, v-.15, v+.15, PCB1, PCB1+.25)
b.make('Controller ICs', 'board', ['chip', 'steel'])
b = B()
for k in range(330):
    w, h = random.choice([(1.6, .8), (.8, 1.6), (1.0, .5), (.5, 1.0), (2.0, 1.25)]); s = spot(w, h)
    if s:
        x, y = s; z = PCB1+.5+.3*(w*h > 1); b.m(random.choice([0, 0, 2])).box(x-w/2+.2*(w > h), x+w/2-.2*(w > h), y-h/2+.2*(h > w), y+h/2-.2*(h > w), PCB1, z)
        b.m(1)
        if w > h: b.box(x-w/2, x-w/2+.22, y-h/2, y+h/2, PCB1, z+.02).box(x+w/2-.22, x+w/2, y-h/2, y+h/2, PCB1, z+.02)
        else: b.box(x-w/2, x+w/2, y-h/2, y-h/2+.22, PCB1, z+.02).box(x-w/2, x+w/2, y+h/2-.22, y+h/2, PCB1, z+.02)
b.make('Small passives', 'board', ['cap', 'steel', 'chip'], note='Capacitors and resistors, scattered for realism.')
b = B(); [b.m(0).box(x-1.27, x+1.27, 33.5-1.27, 33.5+1.27, PCB1, PCB1+2.2).m(1).box(x-.3, x+.3, 33.2, 33.8, PCB1, PCB1+4.4) for x in (-40+0, -37.4, -34.8, -32.2)]
b.make('Pin header', 'board', ['inner', 'gold'])
usb_a('Front USB-A 1', UX1, FZ, note='USB-A, blue tongue.'); usb_a('Front USB-A 2', UX2, FZ, note='USB-A, blue tongue.'); usb_c('Front USB-C', CX, FZ, note='USB-C with an SS mark on the shell.')
b = B().m(0).ring(circ(2.95, 32), circ(1.8, 32), 0, 2, 'y').ext(rect(7, 6), 11, 12.5, 'y').ring(rrect(7, 6, .3, 7), circ(1.8, 32), 2, 11, 'y')
b.m(1).ring(circ(2.2, 32), circ(1.75, 32), -.05, .6, 'y')
put(b, 'Audio jack', JX, FZ, False, ['black', 'gold'], '3.5 mm headset jack.')
b = B().m(0).box(-3.6, 3.6, 4.4, 9, -3.4, 3.4).m(1).ext(circ(1.9, 28), 1.0, 4.5, 'y').m(2).box(-3.7, 3.7, 4.2, 4.5, -3.45, 3.45)
put(b, 'Power switch', PX, FZ, False, ['white', 'red', 'steel'], 'Tactile switch behind the front power button.')
usb_c('Rear USB-C', -40, 20.3, True, 'USB-C with a plug icon on the shell, suggesting power input.')
usb_a('Rear USB-A 1', -19.2, 20.1, True, note='USB-A, blue tongue.'); usb_a('Rear USB-A 2', 1.5, 20.1, True, 'black', 'USB-A, black tongue.')
usb_a('Rear USB-A upper', 40.7, 20.1, True, note='USB-A, blue tongue, SS mark.'); usb_a('Rear USB-A lower', 40.7, 11.9, True, note='USB-A, blue tongue, SS mark. Mounted under the board.')
rj45('Rear LAN', 21.5, 16.2, 'RJ45 network port, marked 2.5G.'); dport('Rear DisplayPort', -40, 9.3, 'DisplayPort output.')
hdmi('Rear HDMI 1', -19, 9.3, 'HDMI output.'); hdmi('Rear HDMI 2', 1.5, 9.3, 'HDMI output.')
b = B()                                                           # solder tails tie the ports to the board
for x in (UX1, UX2): b.box(x-6.5, x-5.7, -58, -50, PCB1-.1, FZ-2.9).box(x+5.7, x+6.5, -58, -50, PCB1-.1, FZ-2.9)
b.box(CX-4, CX+4, -61, -55, PCB1, FZ-1.6)
for x in (19.2, -1.5, -40.7): b.box(x-6.5, x-5.7, 50, 58, PCB1-.1, 17.3).box(x+5.7, x+6.5, 50, 58, PCB1-.1, 17.3)
b.box(36, 44, 55, 61, PCB1, 18.7)
for x in (40, 19, -1.5): b.box(x-6.4, x-5.6, 50, 58, 12, PCB0+.1).box(x+5.6, x+6.4, 50, 58, 12, PCB0+.1)
b.make('Port solder brackets', 'board', 'steel')
b = B().box(28, 34, -21.5, 1.5, 8.8, PCB0).m(1); [b.box(34, 34.7, -20+k*.8, -19.6+k*.8, PCB0-.4, PCB0) for k in range(26)]
b.make('SSD socket', 'board', ['inner', 'gold'], note='M.2 socket on the underside for the SSD.')
b = B().box(13, 19, 11.5, 34.5, 8.8, PCB0).m(1); [b.box(12.3, 13, 13+k*.8, 13.4+k*.8, PCB0-.4, PCB0) for k in range(26)]
b.make('Wi-Fi socket', 'board', ['inner', 'gold'], note='M.2 socket on the underside for the wireless card.')
b = B().box(44, 53, -30, -24, 9.5, PCB0).m(1); [b.box(45.3+k*2, 45.8+k*2, -28, -27.5, 9.2, 10) for k in range(4)]
b.make('Fan header', 'board', ['white', 'gold'], note='White header on the underside, visible in the exploded view.')

# ================================================================== SSD AND WI-FI
SZ = 10.2
b = B().box(-52, 28.4, -21, 1, SZ, SZ+.8); o = b.make('SSD board', 'ssd', 'edge', note='M.2 stick, modelled at 2280 size (22 x 80 mm).')
c = B().cyl(-52, -10, 1.8, SZ-2, SZ+3, 24); cut(o, c, 'SSD screw notch', 'ssd')
def fingers(b, x0, x1, y0, n, gap):
    for z in (SZ-.03, SZ+.78): [b.box(x0, x1, y0+k*.5*1.6, y0+k*.5*1.6+.55, z, z+.05) for k in range(n) if k not in gap]
b = B(); fingers(b, 24.8, 28.45, -20.3, 26, (5, 6)); b.make('SSD contacts', 'ssd', 'gold')
b = B().box(-48, -33.5, -18.5, -1.5, SZ+.8, SZ+2.2).box(-32, -17.5, -18.5, -1.5, SZ+.8, SZ+2.2); b.make('SSD flash packages', 'ssd', 'chip', bevel=.15, note='Two flash-memory packages.')
b = B().box(-13.5, -2.5, -16, -5, SZ+.8, SZ+1.9); b.make('SSD cache', 'ssd', 'chip', bevel=.15, note='Third dark package on the stick, shown as cache memory.')
b = B().box(6.5, 18.5, -16, -4, SZ+.8, SZ+2.0); b.make('SSD controller', 'ssd', 'shield', bevel=.2, note='Silver-topped controller package.')
b = B()
for _ in range(60):
    x, y = random.choice([random.uniform(-1.5, 5), random.uniform(20, 23.5), random.uniform(-16.6, -14.6)]), random.uniform(-20, -.2); b.m(random.choice([0, 1])).box(x-.5, x+.5, y-.27, y+.27, SZ+.8, SZ+1.25)
b.make('SSD passives', 'ssd', ['cap', 'steel'])
b = B().box(18.4, 48, 12, 34, SZ, SZ+.8); o = b.make('Wi-Fi board', 'wifi', 'green', note='M.2 wireless card, modelled at 2230 size (22 x 30 mm).')
c = B().cyl(48, 23, 1.8, SZ-2, SZ+3, 24); cut(o, c, 'Wi-Fi screw notch', 'wifi')
b = B(); fingers(b, 18.35, 22, 12.7, 26, (7, 8, 19, 20)); b.make('Wi-Fi contacts', 'wifi', 'gold')
b = B().box(24, 43, 13.5, 32.5, SZ+.8, SZ+2.5); b.make('Wi-Fi shield can', 'wifi', 'shield', bevel=.35, seg=3, note='Metal can that blocks radio interference.')
b = B(); [b.ring(circ(1.1, 20, 45.6, y), circ(.6, 20, 45.6, y), SZ+.8, SZ+1.7).cyl(45.6, y, .25, SZ+.8, SZ+1.5, 12) for y in (15, 18.5)]; b.make('Antenna connectors', 'wifi', 'gold', note='Snap-on antenna sockets.')

# ================================================================== BASE PLATE AND SCREWS
SC = [(sx*58.3, sy*56.3) for sx in (-1, 1) for sy in (-1, 1)]
b = B().ext(rrect(W-.2, D-.2, R, 12), Z_BASE0, Z_BASE1); base = b.make('Base plate', 'base', 'dark', note='Bottom cover with two rows of slanted slots.')
b = B()
for y in (-36, 36):
    for i in range(24):
        x = -40+80*i/23; k = 2.6; b.ext([(x+k+.75, y+6), (x+k-.75, y+6), (x-k-.75, y-6), (x-k+.75, y-6)], 0, 5)
[b.cyl(x, y, 1.5, 0, 5, 24) for x, y in SC]; cut(base, b, 'base vents and screw holes', 'base')
b = B(); [b.cyl(x, y, 2.6, 0, 2.1, 28) for x, y in SC]; cut(base, b, 'screw head recesses', 'base')
bv = base.modifiers.new('Edge bevel', 'BEVEL'); bv.width = .15*U; bv.segments = 1; bv.limit_method = 'ANGLE'; bv.angle_limit = radians(50); bv.harden_normals = True
b = B()
for s in (-1, 1): b.box(-40, 6, *sorted((s*61.8, s*60.6)), 2.9, 5.4).box(20, 40, *sorted((s*61.8, s*60.6)), 2.9, 6.0).box(*sorted((s*63.3, s*62.1)), -36, 14, 2.9, 5.4).box(*sorted((s*63.3, s*62.1)), 26, 38, 2.9, 6.0)
b.ring(rrect(W-2*WALL-.3, D-2*WALL-.3, R-WALL-.15, 12), rrect(W-2*WALL-1.6, D-2*WALL-1.6, R-WALL-.8, 12), 2.85, 3.9)
b.make('Base locating rails', 'base', 'dark', bevel=.12)
b = B(); [b.ring(circ(2.6, 28, x, y), circ(1.1, 28, x, y), 2.85, PCB0-.05) for x, y in MNT]; b.make('Board standoffs', 'base', 'dark', bevel=.12, note='Supports added so the board has something to sit on. Not visible in the references.')
FT = [(sx*52.8, sy*50.8) for sx in (-1, 1) for sy in (-1, 1)]
b = B(); [b.loft([(circ(5.0, 40, x, y), 0), (circ(5.5, 40, x, y), .35), (circ(5.5, 40, x, y), Z_BASE0+.05)]) for x, y in FT]; b.make('Rubber feet', 'base', 'rubber')
b = B(); [b.cyl(x, y, 4.3, 2.85, 5.2, 40) for x, y in FT]; b.make('Foot plugs', 'base', 'rubber', bevel=.25, note='Inner side of the feet, as drawn in the exploded view.')
for i, (x, y) in enumerate(SC):
    b = B().loft([(circ(2.2, 28), 1.15), (circ(2.3, 28), 1.3), (circ(2.3, 28), 2.05), (circ(1.2, 28), 2.1), (circ(1.05, 28), 2.1)] + [(circ(1.05 if k % 2 else .85, 28), 2.3+k*.22) for k in range(30)] + [(circ(.7, 28), 9.0)])
    o = b.make(f'Base screw {i+1}', 'screw', 'inner', loc=(x, y, 0), smooth=60, note='One of four base screws. The references show three; the fourth is hidden behind the plate.')
    c = B()
    c.ext([(1.2, .28), (.28, .28), (.28, 1.2), (-.28, 1.2), (-.28, .28), (-1.2, .28), (-1.2, -.28), (-.28, -.28), (-.28, -1.2), (.28, -1.2), (.28, -.28), (1.2, -.28)], .5, 1.75)
    k = cut(o, c, f'screw {i+1} drive', 'screw'); k.location.x = x*U; k.location.y = y*U

# ================================================================== STUDIO: cameras, lights, references, animation
def look(o, tgt): o.rotation_euler = (Vector(tgt)-o.location).to_track_quat('-Z', 'Y').to_euler()
def cam(name, loc, tgt, ortho=None, lens=70):
    c = bpy.data.cameras.new(name); o = bpy.data.objects.new(name, c); STUDIO.objects.link(o); o.location = loc
    look(o, tgt); c.clip_end = 1000; c.lens = lens
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    return o
m = 2.15; OS = 1024*.1526*U
cam('CAM Front', (0, -50, m), (0, 0, m), OS); cam('CAM Back', (0, 50, m), (0, 0, m), OS); cam('CAM Right', (50, 0, m), (0, 0, m), OS); cam('CAM Left', (-50, 0, m), (0, 0, m), OS)
c = cam('CAM Top', (0, 0, 60), (0, 0, 0), 17.3); c.rotation_euler = (0, 0, 0)
cam('CAM Three-quarter', (17, -30, 19), (0, 0, 1.6), lens=68); cam('CAM Exploded', (34, -54, 34), (0, 0, 5.2), lens=62)
S.camera = bpy.data.objects['CAM Three-quarter']
def area(name, loc, size, e, tgt=(0, 0, 3)):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = e; o = bpy.data.objects.new(name, l); STUDIO.objects.link(o); o.location = loc; look(o, tgt)
area('Key', (-18, -24, 30), (22, 14), 7600); area('Fill', (32, -14, 14), (16, 22), 4400); area('Rim', (4, 34, 24), (30, 8), 5600)
S.world = bpy.data.worlds.new('Studio'); wt = S.world.node_tree
if wt is None: S.world.use_nodes = True; wt = S.world.node_tree
bg = next((n for n in wt.nodes if n.type == 'BACKGROUND'), None)
if bg is None:
    bg = wt.nodes.new('ShaderNodeBackground'); wo = wt.nodes.new('ShaderNodeOutputWorld'); wt.links.new(bg.outputs[0], wo.inputs[0])
bg.inputs[0].default_value = (.62, .65, .7, 1); bg.inputs[1].default_value = .8
for f, loc, rot in (('01_ninkear_l20_front_ortho', (0, -9, 2.15), (pi/2, 0, 0)), ('03_ninkear_l20_back_ortho', (0, 9, 2.15), (pi/2, 0, pi)), ('02_ninkear_l20_right_ortho', (9, 0, 2.15), (pi/2, 0, pi/2)),
                    ('04_ninkear_l20_left_ortho', (-9, 0, 2.15), (pi/2, 0, -pi/2)), ('05_ninkear_l20_top_ortho', (0, 0, -2), (0, 0, 0))):
    p = os.path.join(TMP, f+'.jpg'); Image.open(os.path.join(REF, f+'.png')).convert('RGB').save(p, quality=85); i = bpy.data.images.load(p); i.pack()
    e = bpy.data.objects.new('REF '+f[3:], None); e.empty_display_type = 'IMAGE'; e.data = i; e.empty_display_size = 17.3 if 'top' in f else OS; e.location = loc; e.rotation_euler = rot; REFS.objects.link(e)
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'BEZIER'
for f, v in ((1, 0.), (20, 0.), (120, 1.), (160, 1.), (230, 0.)): CTRL['explode'] = v; CTRL.keyframe_insert('["explode"]', frame=f)
for n, f in (('Assembled', 1), ('Exploded', 130), ('Reassembled', 230)): S.timeline_markers.new(n, frame=f)
S.frame_set(1)
def lc(c, l=bpy.context.view_layer.layer_collection):
    if l.collection == c: return l
    for x in l.children:
        r = lc(c, x)
        if r: return r
lc(CUTS).hide_viewport = True; lc(REFS).hide_viewport = True
S.render.engine = 'CYCLES'; S.cycles.samples = 96; S.cycles.use_denoising = True; S.render.resolution_x = 1920; S.render.resolution_y = 1440; S.render.film_transparent = False
S.view_settings.view_transform = 'AgX'
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
print('saved', OUT, len([o for o in bpy.data.objects if o.type in ('MESH', 'CURVE', 'FONT')]), 'parts')
