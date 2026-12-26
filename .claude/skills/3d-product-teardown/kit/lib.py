"""Shared modelling helpers. Every dimension is millimetres; scene unit is 1 BU = 1 cm.
Component space: X = right in the front view, -Y = towards the viewer, +Z = up, origin = component centre."""
import bpy, bmesh, math, os, random, tempfile, json
import numpy as np, shapely
from math import sin, cos, pi, radians
from mathutils import Vector, Matrix
from shapely.geometry import Polygon, Point, LineString, box as rect, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
from PIL import Image, ImageDraw, ImageFilter

U = .1
TMP = tempfile.mkdtemp()

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def setup_scene(S):
    S.unit_settings.system = 'METRIC'; S.unit_settings.scale_length = .01; S.unit_settings.length_unit = 'MILLIMETERS'

# ---------------------------------------------------------------- 2D helpers
def tr(pts, cx, cy, s, flip=1):
    """trace: reference-image pixels -> component millimetres"""
    return [((x-cx)*s*flip, (cy-y)*s) for x, y in pts]
def poly(pts): return Polygon(pts).buffer(0)
def circ(x, z, r, n=48): return Polygon([(x+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n)) for i in range(n)])
def rrect(x0, z0, x1, z1, r, n=6):
    r = min(r, abs(x1-x0)/2-.01, abs(z1-z0)/2-.01)
    p = []
    for cx, cz, a in ((x1-r, z1-r, 0), (x0+r, z1-r, 90), (x0+r, z0+r, 180), (x1-r, z0+r, 270)):
        p += [(cx+r*cos(radians(a+90*i/n)), cz+r*sin(radians(a+90*i/n))) for i in range(n+1)]
    return Polygon(p)
def cham(x0, z0, x1, z1, c): return Polygon([(x0+c, z0), (x1-c, z0), (x1, z0+c), (x1, z1-c), (x1-c, z1), (x0+c, z1), (x0, z1-c), (x0, z0+c)])
def line(pts, w, cap=2, join=2): return LineString(pts).buffer(w/2, cap_style=cap, join_style=join)
def outline(g, w): return g.difference(g.buffer(-w, join_style=2))
def squircle(a, n=2.5, seg=96):
    p = []
    for i in range(seg):
        t = 2*pi*i/seg; c, s = cos(t), sin(t)
        r = a / ((abs(c)**n + abs(s)**n)**(1/n)); p.append((r*c, r*s))
    return Polygon(p)
def polys(g):
    if g.is_empty: return []
    return [g] if g.geom_type == 'Polygon' else [q for q in getattr(g, 'geoms', []) if q.geom_type == 'Polygon']

# ---------------------------------------------------------------- textures
STOPS = [(0, (52, 238, 226)), (.25, (84, 196, 255)), (.5, (146, 132, 255)), (.75, (222, 88, 255)), (1, (255, 62, 180))]
def grad(t):
    t = np.clip(t, 0, 1); xs = [s[0] for s in STOPS]
    return np.dstack([np.interp(t, xs, [s[1][k] for s in STOPS]) for k in range(3)])
IMG = {}
def img(name, im, noncolor=False):
    if name in IMG: return IMG[name]
    if not isinstance(im, Image.Image): im = Image.fromarray(np.clip(im, 0, 255).astype('uint8'))
    p = os.path.join(TMP, name+('.jpg' if noncolor else '.png')); im.save(p, **({'quality': 88} if noncolor else {})); i = bpy.data.images.load(p); i.name = name
    if noncolor: i.colorspace_settings.name = 'Non-Color'
    i.pack(); IMG[name] = i; return i
def brushed(base, amp, seed=3):
    n = np.random.default_rng(seed).random((512, 512)); f = np.fft.rfft(n, axis=1)
    f *= np.exp(-(np.arange(f.shape[1])/6.)**2); n = np.fft.irfft(f, 512, axis=1); n = (n-n.mean())/n.std()
    return np.clip((1+n*amp)[..., None]*np.array(base), 0, 255)
def grain(kind='brush', seed=3, n=512):
    """tiling height field, about -2..2. brush: long scratches, powder: orange peel of a sprayed coat, cast: coarse moulded skin, smudge: soft patches"""
    r = np.random.default_rng(seed).normal(size=(n, n)); fx, fy = np.meshgrid(np.fft.fftfreq(n)*n, np.fft.fftfreq(n)*n)
    k = {'brush': np.exp(-(fx/2.6)**2)*np.exp(-(fy/190)**2), 'powder': np.exp(-((np.hypot(fx, fy)-58)/34)**2), 'cast': np.exp(-(np.hypot(fx, fy)/120)**2), 'smudge': np.exp(-(np.hypot(fx, fy)/5)**2)*(np.hypot(fx, fy) > .5)}[kind]
    h = np.fft.ifft2(np.fft.fft2(r)*k).real; return h/h.std()
def normal_img(name, h, s):
    """normal map of a tiling height field; s is the steepness"""
    dx, dy = (np.roll(h, -1, 1)-np.roll(h, 1, 1))*s, (np.roll(h, -1, 0)-np.roll(h, 1, 0))*s; q = np.sqrt(dx*dx+dy*dy+1)
    return img(name, np.dstack([-dx/q, dy/q, 1/q])*127.5+127.5, True)
def rough_img(name, rough, metal, h, amp):
    """roughness (green) and metalness (blue) in one map, the layout glTF uses"""
    return img(name, np.dstack([np.full_like(h, 255), np.clip(rough*(1+h*amp), .03, 1)*255, np.full_like(h, metal*255)]), True)
def infinity(name, shape, W, H, inv=False, layers=9, lw=9, shrink=.03, ring=None):
    """Infinity-mirror look: nested glowing outlines that fade into black. shape(k) -> polygon points 0..1 at depth k"""
    x = np.linspace(0, 1, W)[None].repeat(H, 0); y = np.linspace(0, 1, H)[:, None].repeat(W, 1)
    col = grad((1-y if inv else y) if H > W*1.5 else x); out = np.zeros((H, W, 3)) + np.array([9, 9, 13])
    for k in range(layers-1, -1, -1):
        m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); p = [(a*W, b*H) for a, b in shape(k*shrink)]
        d.line(p+[p[0], p[1]], fill=255, width=max(2, int(lw*(1-k/layers*.6))), joint='curve')
        g = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)), float)/255*.62**k
        h = np.asarray(m.filter(ImageFilter.GaussianBlur(lw*1.3)), float)/255*.5*.62**k
        out = out*(1-g[..., None])+col*g[..., None]; out += col*h[..., None]*.6
    gl = ((x*W-y*H*-.35) < W*.62)[..., None]*np.array([13, 13, 15]); return img(name, out+gl)

# ---------------------------------------------------------------- materials.  UVF[name] maps a point+normal (mm) to UV
M, UVF = {}, {}
def lin(c): return [((v/255)/12.92 if v/255 <= .04045 else ((v/255+.055)/1.055)**2.4) for v in c]
def mat(key, name, col, metal=0., rough=.5, coat=0., emit=0., tex=None, etex=None, alpha=1., cut=False, uv=None, ntex=None, nstr=1., rtex=None):
    m = bpy.data.materials.new(name); nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if b is None:
        b = nt.nodes.new('ShaderNodeBsdfPrincipled'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0], o.inputs[0])
    I = b.inputs; I['Base Color'].default_value = (*lin(col), 1); I['Metallic'].default_value = metal; I['Roughness'].default_value = rough
    if coat: I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .06
    if emit: I['Emission Color'].default_value = (*lin(col), 1); I['Emission Strength'].default_value = emit
    I['Alpha'].default_value = alpha; m.diffuse_color = (*lin(col), alpha); m.metallic = metal; m.roughness = rough
    if alpha < 1 or cut: m.surface_render_method = 'BLENDED' if alpha < 1 else 'DITHERED'
    def T(i, y):
        n = nt.nodes.new('ShaderNodeTexImage'); n.image = i; n.location = (-500, y); return n
    if tex:
        n = T(tex, 300); nt.links.new(n.outputs[0], I['Base Color'])
        if cut: nt.links.new(n.outputs[1], I['Alpha'])
    if ntex:
        n_ = T(ntex, -350); q = nt.nodes.new('ShaderNodeNormalMap'); q.location = (-200, -350); q.inputs['Strength'].default_value = nstr; nt.links.new(n_.outputs[0], q.inputs['Color']); nt.links.new(q.outputs[0], I['Normal'])
    if rtex:
        n_ = T(rtex, -650); q = nt.nodes.new('ShaderNodeSeparateColor'); q.location = (-200, -650); nt.links.new(n_.outputs[0], q.inputs[0]); nt.links.new(q.outputs[1], I['Roughness']); nt.links.new(q.outputs[2], I['Metallic'])
    if key == 'sleeve':                                   # tile the braid along the hose
        co, mp = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (40, 4, 1); nt.links.new(co.outputs['UV'], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs[0])
    if etex: nt.links.new((n if tex is etex else T(etex, -50)).outputs[0], I['Emission Color'])
    M[key] = m; UVF[key] = uv; return m
def boxuv(s):
    def f(p, n):
        a = [abs(v) for v in n]
        if a[1] >= a[0] and a[1] >= a[2]: return p[0]/s, p[2]/s
        return (p[1]/s, p[2]/s) if a[0] >= a[2] else (p[0]/s, p[1]/s)
    return f
def planar(x0, x1, z0, z1, flip=False):
    return lambda p, n: (((p[0]-x0)/(x1-x0)) if not flip else (x1-p[0])/(x1-x0), (p[2]-z0)/(z1-z0))

def split_holes(q):
    """cut a shape with holes into simple faces (anticlockwise point lists), so faces stay clean n-gons"""
    orient = shapely.geometry.polygon.orient
    if not q.interiors: return [list(orient(q).exterior.coords)[:-1]]
    if len(q.interiors) > 60: return [list(orient(t).exterior.coords)[:-1] for t in shapely.constrained_delaunay_triangles(q).geoms]
    x0, z0, x1, z1 = q.bounds; vert = (z1-z0) < (x1-x0); cuts = []; last = None
    for v in sorted((h.centroid.x if vert else h.centroid.y) for h in map(Polygon, q.interiors)):
        if last is None or v-last > .02: cuts.append(LineString([(v, z0-9), (v, z1+9)] if vert else [(x0-9, v), (x1+9, v)])); last = v
    net = shapely.set_precision(unary_union([shapely.set_precision(q.boundary, .001)]+cuts), .001)
    out = [orient(f) for f in shapely.ops.polygonize(net) if q.contains(f.representative_point())]
    if any(f.interiors for f in out) or abs(sum(f.area for f in out)-q.area) > .02*q.area+.5: return [list(orient(t).exterior.coords)[:-1] for t in shapely.constrained_delaunay_triangles(q).geoms]
    return [list(f.exterior.coords)[:-1] for f in out]

# ---------------------------------------------------------------- mesh builder
class B:
    def __init__(s): s.v, s.f, s.m, s.k = [], [], [], []
    def _mat(s, k):
        if k not in s.k: s.k.append(k)
        return s.k.index(k)
    def add(s, v, f, m):
        o = len(s.v); s.v += [tuple(p) for p in v]; i = s._mat(m)
        for q in f: s.f.append(tuple(o+j for j in q)); s.m.append(i)
        return s
    def prism(s, g, a, b, m, axis='y', cap=None):
        """extrude a 2D shape from a to b. axis y: shape is XZ, axis x: shape is YZ, axis z: shape is XY"""
        P = {'y': lambda u, v, w: (u, w, v), 'x': lambda u, v, w: (w, u, v), 'z': lambda u, v, w: (u, v, w)}[axis]
        for q in polys(g if not isinstance(g, list) else poly(g)):
            q = shapely.geometry.polygon.orient(shapely.set_precision(q, .001)) if q.interiors else shapely.geometry.polygon.orient(q)
            if q.is_empty or q.geom_type != 'Polygon': continue
            pieces = split_holes(q); idx, pts = {}, []
            caps = []
            for r in pieces:
                t = []
                for x, y in r:
                    k = (round(x, 4), round(y, 4))
                    if k not in idx: idx[k] = len(pts); pts.append((x, y))
                    if not t or t[-1] != idx[k]: t.append(idx[k])
                if t[0] == t[-1]: t.pop()
                if len(t) > 2: caps.append(t)
            n = len(pts); sg = 1 if axis != 'y' else -1; sg *= 1 if b > a else -1; F = []; E = {(t[i-1], t[i]) for t in caps for i in range(len(t))}
            for t in caps: F.append([i+n for i in (t if sg > 0 else t[::-1])]); F.append(t[::-1] if sg > 0 else list(t))
            for c, d in E:                                 # walls go only on edges that no neighbouring face shares
                if (d, c) not in E: w = [c, d, d+n, c+n]; F.append(w if sg > 0 else w[::-1])
            s.add([P(*c, a) for c in pts]+[P(*c, b) for c in pts], F, m)
        return s
    def box(s, x0, x1, y0, y1, z0, z1, m): return s.prism(rect(x0, z0, x1, z1), y0, y1, m)
    def cyl(s, c, r, h, m, axis='y', n=32, r2=None):
        """cylinder/cone starting at c, running +h along axis"""
        r2 = r if r2 is None else r2; x = {'x': (0, 1, 2), 'y': (1, 2, 0), 'z': (2, 0, 1)}[axis]; v = []
        for hh, rr in ((0, r), (h, r2)):
            for i in range(n):
                p = [0, 0, 0]; p[x[0]] = c[x[0]]+hh; p[x[1]] = c[x[1]]+rr*cos(2*pi*i/n); p[x[2]] = c[x[2]]+rr*sin(2*pi*i/n); v.append(p)
        F = [[i, (i+1) % n, (i+1) % n+n, i+n] for i in range(n)]+[list(range(n))[::-1], list(range(n, 2*n))]
        if h < 0: F = [q[::-1] for q in F]
        return s.add(v, F, m)
    def lathe(s, prof, m, c=(0, 0, 0), n=64):
        """revolve (radius, y) pairs around the Y axis through c"""
        k = len(prof); v = [(c[0]+r*cos(2*pi*i/n), c[1]+y, c[2]+r*sin(2*pi*i/n)) for i in range(n) for r, y in prof]
        return s.add(v, [[i*k+j, i*k+j+1, ((i+1) % n)*k+j+1, ((i+1) % n)*k+j] for i in range(n) for j in range(k-1)], m)
    def perf(s, x0, z0, nx, nz, p, r, a, b, m, axis='y', seg=8, skip=None):
        """perforated sheet built from square tiles, each with a real round hole"""
        P = {'y': lambda u, v, w: (u, w, v), 'x': lambda u, v, w: (w, u, v), 'z': lambda u, v, w: (u, v, w)}[axis]; q = seg//4
        V, F = [], []
        for j in range(nz):
            for i in range(nx):
                cx, cz = x0+(i+.5)*p, z0+(j+.5)*p; o = len(V)
                if skip and skip(cx, cz): continue
                ring = [(cx+r*cos(2*pi*(k+.0)/seg+pi/4), cz+r*sin(2*pi*(k+.0)/seg+pi/4)) for k in range(seg)]
                cor = [(cx+p/2, cz+p/2), (cx-p/2, cz+p/2), (cx-p/2, cz-p/2), (cx+p/2, cz-p/2)]; n = seg+4
                for w in (a, b): V += [P(*c, w) for c in ring+cor]
                fl = (axis == 'y') ^ (b < a)
                for k in range(seg):
                    k2 = (k+1) % seg; h = k//q; t = [[seg+h, k2, k]] if k % q < q/2 else [[seg+(h+1) % 4, k2, k]]
                    if k % q == q//2: t.append([seg+h, seg+(h+1) % 4, k])
                    for u in t: F.append([o+e+n for e in (u if not fl else u[::-1])]); F.append([o+e for e in (u[::-1] if not fl else u)])
                    w = [o+k, o+k+n, o+k2+n, o+k2]; F.append(w if not fl else w[::-1])
        return s.add(V, F, m)
    def xform(s, mx): s.v = [tuple(mx @ Vector(p)) for p in s.v]; return s
    def join(s, o, mx=None):
        for k in range(len(o.k)):
            pass
        base = len(s.v); s.v += [tuple(mx @ Vector(p)) if mx else p for p in o.v]
        for q, m in zip(o.f, o.m): s.f.append(tuple(base+i for i in q)); s.m.append(s._mat(o.k[m]))
        return s

def smd(b, x, z, w, h, y0, y1, m):
    """surface-mount part: coloured body between two soldered metal ends"""
    if m in ('slot', 'grey'): return b.box(x-w, x+w, y0, y1, z-h, z+h, m)
    if w >= h: b.box(x-w*.58, x+w*.58, y0, y1, z-h*.94, z+h*.94, m); [b.box(*sorted((x+s*w*.58, x+s*w)), y0, y1, z-h, z+h, 'solder') for s in (-1, 1)]
    else: b.box(x-w*.94, x+w*.94, y0, y1, z-h*.58, z+h*.58, m); [b.box(x-w, x+w, y0, y1, *sorted((z+s*h*.58, z+s*h)), 'solder') for s in (-1, 1)]
    return b
def fix(me, recalc=False):
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()

# ---------------------------------------------------------------- components, groups, parts
class Comp:
    """One product component in its own scene: root empty > group empties (explode) > part objects."""
    def __init__(s, key, title):
        s.key, s.title = key, title; s.scene = bpy.data.scenes.new(title); setup_scene(s.scene)
        s.col = bpy.data.collections.new(title); s.scene.collection.children.link(s.col); s.groups, s.objs = {}, []
        s.ctrl = control(s.col, 'EXPLODE_CONTROL '+title, ['explode']); s.root = empty('ROOT '+title, s.col); s.root['solo'] = key; s.root['label'] = title
    def group(s, name, off=(0, 0, 0), t0=0., t1=1., parent=None, ghost=False, rot=None):
        e = empty(f'{s.key} | {name}', s.col, 1.2); e.parent = parent or s.root; e['mm'] = [float(v) for v in off]; e['win'] = [t0, t1]; e['label'] = name; e['grp'] = 1
        if ghost: e['ghost'] = 1                            # only shown once the explosion starts, for parts the assembled photos leave out
        if rot: e.rotation_euler = rot
        drive(e, off, t0, t1, s.ctrl, 'explode'); s.groups[name] = e; return e
    def part(s, g, name, b, bevel=0, note='', origin=None, seg=2, ang=30, smooth=38, arr=None, recalc=False):
        me = bpy.data.meshes.new(f'{s.key} {name}'); v = np.array(b.v, float)
        o = np.array(origin, float) if origin is not None else (v.min(0)+v.max(0))/2
        me.from_pydata([tuple(p) for p in (v-o)*U], [], b.f)
        for k in b.k: me.materials.append(M[k])
        me.polygons.foreach_set('material_index', b.m)
        if recalc: fix(me)
        me.update(); uv = me.uv_layers.new(name='UV').data
        for p in me.polygons:
            f = UVF.get(b.k[p.material_index])
            if f:
                for l in p.loop_indices: uv[l].uv = f(v[me.loops[l].vertex_index], p.normal)
        me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=radians(smooth))
        ob = bpy.data.objects.new(f'{s.key} {name}', me); s.link(ob, g, name, note, o)
        if arr:
            n, d = arr; m = ob.modifiers.new('Array', 'ARRAY'); m.count = n; m.use_relative_offset = False; m.use_constant_offset = True; m.constant_offset_displace = [q*U for q in d]
        if bevel:
            m = ob.modifiers.new('Bevel', 'BEVEL'); m.width = bevel*U; m.segments = seg; m.limit_method = 'ANGLE'; m.angle_limit = radians(ang); m.harden_normals = True; m.use_clamp_overlap = True
        return ob
    def link(s, ob, g, name, note, o=(0, 0, 0)):
        s.col.objects.link(ob); ob.parent = s.groups[g] if isinstance(g, str) else g; ob.location = [q*U for q in o]
        ob['label'] = name; ob['note'] = note; ob['part'] = 1; s.objs.append(ob); return ob
    def tube(s, g, name, pts, r, m, note='', handles=None, res=14):
        cu = tube_data(f'{s.key} {name}', pts, r, m, res); return s.link(bpy.data.objects.new(f'{s.key} {name}', cu), g, name, note)

def tube_data(name, pts, r, m, res=14):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r*U; cu.bevel_resolution = 4; cu.resolution_u = res; cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); sp.use_smooth = True
    for i, (bp, p) in enumerate(zip(sp.bezier_points, pts)):
        co, hl, hr = p if len(p) == 3 and not isinstance(p[0], (int, float)) else (p, None, None)
        bp.co = Vector(co)*U
        if hl is None: bp.handle_left_type = bp.handle_right_type = 'AUTO'
        else: bp.handle_left_type = bp.handle_right_type = 'FREE'; bp.handle_left = Vector(hl)*U; bp.handle_right = Vector(hr)*U
    cu.materials.append(M[m]); return cu
def empty(name, col, size=1.5):
    e = bpy.data.objects.new(name, None); e.empty_display_size = size; col.objects.link(e); return e
def control(col, name, props):
    c = empty(name, col, 1.5); c.empty_display_type = 'SPHERE'
    for p in props: c[p] = 0.; c.id_properties_ui(p).update(min=0., max=1., soft_min=0., soft_max=1., description='0 = assembled, 1 = fully exploded')
    return c
def drive(e, off, t0, t1, ctrl, prop, base=(0, 0, 0)):
    """location = base + off * smoothstep(t0, t1, control)"""
    e.location = [q*U for q in base]
    if e.get('ghost'):
        for i in range(3): d = e.driver_add('scale', i).driver; d.type = 'SCRIPTED'; w = d.variables.new(); w.name = 'e'; w.targets[0].id = ctrl; w.targets[0].data_path = f'["{prop}"]'; d.expression = '1 if e > .01 else .0001'
    for i, v in enumerate(off):
        if not v: continue
        d = e.driver_add('location', i).driver; d.type = 'SCRIPTED'; w = d.variables.new(); w.name = 'e'; w.targets[0].id = ctrl; w.targets[0].data_path = f'["{prop}"]'
        d.expression = f'{base[i]*U:.4f}+{v*U:.4f}*smoothstep({t0:.3f},{t1:.3f},e)'

# ---------------------------------------------------------------- mechanisms: one shaft angle moves every linked part
def kin(ob, t, **k):
    """link a part to the running angle. f = angle in radians, the x axis is the shaft, lengths in mm.
    rot(r): turns r*f about x | piston(a, T, R): slides in z, crank throw T at angle a, rod length R | rod(a, T, R): origin on the crank pin
    lift(u, p, d, c): moves max(0, d*cos(f/2+p)-c) along u | spring(p, d, c, L): shortened by that lift along its own z
    gas(f0, a, T, R, H, L): filling of a cylinder between piston and head, L tall in the mesh, origin at its top, coloured by stroke; it burns at shaft angle f0
    flow(path, r, per): runs r*f along the closed (y, z) path; per = distance after which it looks the same again"""
    if isinstance(ob, dict): return ob
    if t == 'flow':
        o = np.array(ob.location)/U; k['path'] = [[round(float(y-o[1]), 3), round(float(z-o[2]), 3)] for y, z in k['path']]
        Q = np.array(k['path']+k['path'][:1]); d = np.diff(Q, axis=0); l = np.hypot(*d.T); d = d/l[:, None]; C = np.r_[0, np.cumsum(l)]; me = ob.data; v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3)/U
        w = v[:, None, 1:]-Q[None, :-1]; s = np.clip((w*d).sum(2), 0, l); g = w-s[..., None]*d; i = (g**2).sum(2).argmin(1); j = np.arange(len(v)); S = C[i]+s[j, i]; n = g[j, i]; a, b = (n*d[i]).sum(1), n[:, 1]*d[i, 0]-n[:, 0]*d[i, 1]
        N = k['n'] = max(2, math.ceil(k['per']/5)); ob.shape_key_add(name='Basis', from_mix=False)
        for q in range(1, N+1):
            x = (S+k['per']*q/N) % C[-1]; i = np.clip(np.searchsorted(C, x, 'right')-1, 0, len(l)-1); p = Q[i]+d[i]*(x-C[i])[:, None]; z = np.c_[v[:, 0], p[:, 0]+a*d[i, 0]-b*d[i, 1], p[:, 1]+a*d[i, 1]+b*d[i, 0]]; ob.shape_key_add(name=f'Step {q}', from_mix=False).data.foreach_set('co', (z*U).ravel())
    ob['kin'] = json.dumps({'t': t, **k}); return ob
def run_drivers(S, ctrl):
    """Blender side of kin(): drivers on the control's engine_angle, keyed so that pressing play runs the machine"""
    L = [o for o in S.objects if 'kin' in o]
    if not L: return
    ctrl['engine_angle'] = 0.; ctrl.id_properties_ui('engine_angle').update(description='Shaft angle in degrees. Play the timeline to run the machine'); E_ = bpy.context.preferences.edit; old = E_.keyframe_new_interpolation_type; E_.keyframe_new_interpolation_type = 'LINEAR'
    for f, v in ((1, 0.), (241, 1440.)): ctrl['engine_angle'] = v; ctrl.keyframe_insert('["engine_angle"]', frame=f)
    E_.keyframe_new_interpolation_type = old; ctrl['engine_angle'] = 0.
    def dr(host, path, i, ex):
        d = (host.driver_add(path, i) if i is not None else host.driver_add(path)).driver; d.type = 'SCRIPTED'; w = d.variables.new(); w.name = 'g'; w.targets[0].id = ctrl; w.targets[0].data_path = '["engine_angle"]'; d.expression = ex
    f = '(g*.01745329)'
    for o in L:
        k = json.loads(o['kin']); t = k['t']; z = o.location.copy()
        if t in ('piston', 'rod'): A, T, R = f"({k['a']:.5f}-{f})", k['T']*U, k['R']*U; h = lambda c, s: f'{T:.4f}*{c}+sqrt({R*R:.4f}-pow({T:.4f}*{s},2))'
        if t in ('lift', 'spring'): m = f"max(0,{k['d']}*cos({f}/2+{k['p']:.5f})-{k['c']})"
        if t == 'rot': dr(o, 'rotation_euler', 0, f"{f}*{k['r']:.6f}")
        elif t == 'piston': dr(o, 'location', 2, f"{z.z-T*cos(k['a'])-math.sqrt(R*R-(T*sin(k['a']))**2):.5f}+"+h(f'cos({A})', f'sin({A})'))
        elif t == 'rod': dr(o, 'location', 1, f"{z.y-T*sin(k['a']):.5f}+{T:.4f}*sin({A})"); dr(o, 'location', 2, f"{z.z-T*cos(k['a']):.5f}+{T:.4f}*cos({A})"); dr(o, 'rotation_euler', 0, f'asin({T/R:.5f}*sin({A}))')
        elif t == 'lift': [dr(o, 'location', i, f"{z[i]:.5f}+{k['u'][i]*U:.6f}*{m}") for i in (1, 2)]
        elif t == 'spring': dr(o, 'scale', 2, f"1-{m}/{k['L']}")
        elif t == 'gas':
            u = f"(fmod(g+{720-math.degrees(k['f0']):.2f},720)/180)"; A = f"({k['a']:.5f}-{f})"; dr(o, 'scale', 2, f"({k['H']}-{k['T']}*cos({A})-sqrt({k['R']**2}-pow({k['T']}*sin({A}),2)))/{k['L']}")
            for i, ex in enumerate((f'4-3*{u} if {u}<1 else (.4 if {u}<2 else .12+.1*max(0,{u}-3))', f'1.5-1.4*{u} if {u}<1 else (.36 if {u}<2 else .42)', f'.2-.17*{u} if {u}<1 else (.34 if {u}<2 else 1.)', f'.95-.6*{u} if {u}<1 else (.2 if {u}<2 else .24+.2*max(0,{u}-3))')): dr(o, 'color', i, ex)
            d = [q for q in o.animation_data.drivers if q.data_path == 'color' and q.array_index == 3][0].driver; w = d.variables.new(); w.name = 'e'; w.targets[0].id = ctrl; w.targets[0].data_path = '["explode"]'; d.expression = f'({d.expression})*(1 if e<.01 else 0)'
        elif t == 'flow' and not o.data.shape_keys.animation_data:
            for q in range(1, k['n']+1): dr(o.data.shape_keys, f'key_blocks["Step {q}"].value', None, f"max(0,1-abs(fmod({f}*{k['r']/k['per']:.6f},1)*{k['n']}-{q}))")

# ---------------------------------------------------------------- moving effects: gas, fading parts, streams of energy
def gas_mat():
    m = bpy.data.materials.new('Gas in the cylinder'); nt = m.node_tree
    if nt is None: m.use_nodes = True; nt = m.node_tree
    nt.nodes.clear(); N = nt.nodes.new; i, e, t, x, o = N('ShaderNodeObjectInfo'), N('ShaderNodeEmission'), N('ShaderNodeBsdfTransparent'), N('ShaderNodeMixShader'), N('ShaderNodeOutputMaterial'); e.inputs[1].default_value = 1.2; L = nt.links.new
    L(i.outputs['Color'], e.inputs[0]); L(i.outputs['Alpha'], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); m.surface_render_method = 'BLENDED'; m.diffuse_color = (1, .5, .1, .5); M['gas'] = m
def fadeable():
    """every material follows the alpha of its object's colour, so a driver can turn single objects to glass. export_web.py takes this out again"""
    for m in bpy.data.materials:
        nt = m.node_tree; b = nt and next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not b or nt.nodes.get('FADE'): continue
        a = b.inputs['Alpha']; i = nt.nodes.new('ShaderNodeObjectInfo'); k = nt.nodes.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.name = 'FADE'; k.inputs[0].default_value = a.default_value
        if a.is_linked: nt.links.new(a.links[0].from_socket, k.inputs[0])
        nt.links.new(i.outputs['Alpha'], k.inputs[1]); nt.links.new(k.outputs[0], a)
def unfade():
    for m in bpy.data.materials:
        nt = m.node_tree; k = nt and nt.nodes.get('FADE')
        if not k: continue
        a = k.outputs[0].links[0].to_socket; src = k.inputs[0].links[0].from_socket if k.inputs[0].is_linked else None; a.default_value = k.inputs[0].default_value; nt.nodes.remove(k)
        if src: nt.links.new(src, a)
def driven(host, path, i, ctrl, ex, **v):
    """driver with several control properties: driven(o, 'color', 3, ctrl, '1-x', x='xray')"""
    d = (host.driver_add(path, i) if i is not None else host.driver_add(path)).driver; d.type = 'SCRIPTED'
    for n, p in v.items(): w = d.variables.new(); w.name = n; w.targets[0].id = ctrl; w.targets[0].data_path = f'["{p}"]'
    d.expression = ex
def steered(o, axis=None, left=30., right=30., slide=None):
    """marks an object that follows the steering: turns about `axis` through its own origin (degrees to the left and right), or slides by `slide` mm at full left lock. steering(P) connects them"""
    o['steer'] = [0., *map(float, slide), 0., 0.] if slide else [1., *Vector(axis).normalized(), math.radians(left), math.radians(right)]
    if not slide: o.rotation_mode = 'QUATERNION'
def steering(P):
    """`steer` on every EXPLODE_CONTROL that has steered parts: -1 = full right, 0 = straight, 1 = full left. The page shows a slider for it (product.json steerLabel)"""
    for S in bpy.data.scenes:
        L = [o for o in S.objects if 'steer' in o and not o.name.startswith('EXPLODE_CONTROL')]; ct = next((o for o in S.objects if o.name.startswith('EXPLODE_CONTROL') and 'explode' in o), None)
        if not L or ct is None: continue
        ct['steer'] = 0.; ct.id_properties_ui('steer').update(min=-1., max=1., soft_min=-1., soft_max=1., description='-1 = full right, 0 = straight ahead, 1 = full left')
        for o in L:
            q = list(o['steer'])
            if q[0] < .5:
                for i in range(3):
                    if q[1+i]: driven(o, 'delta_location', i, ct, f'{q[1+i]*U:.4f}*s', s='steer')
                continue
            h = f'(s*(({q[4]:.5f}) if s > 0 else ({q[5]:.5f}))*.5)'; driven(o, 'delta_rotation_quaternion', 0, ct, f'cos{h}', s='steer')
            for i in range(3):
                if abs(q[1+i]) > 1e-6: driven(o, 'delta_rotation_quaternion', i+1, ct, f'{q[1+i]:.6f}*sin{h}', s='steer')
def tuck(P, o, prop):
    """part that disappears once the `prop` slider is fully on, for example trim that folds away under a closed lid"""
    o['tuck'] = prop
    for q in ('hide_render', 'hide_viewport'): driven(o, q, None, P.ctrl, 'k > .985', k=prop)
def stream(P, mode, no, pts, col, r=20., speed=1., per=260., R=70.):
    """pulses that run along pts (mm) in the assembled product, shown when `flow` on EXPLODE_CONTROL equals no. The page shows them for product.json flows[mode]"""
    V = [Vector(p) for p in pts]; L = [V[0]]                       # rounded corners
    for a, b, c in zip(V, V[1:], V[2:]):
        q = min(R, (a-b).length*.48, (c-b).length*.48); s, t = b+(a-b).normalized()*q, b+(c-b).normalized()*q; L += [s.lerp(b, k/6).lerp(b.lerp(t, k/6), k/6) for k in range(7)]
    L.append(V[-1]); L = [p for i, p in enumerate(L) if i == 0 or (p-L[i-1]).length > .5]; C = [0.]
    for a, b in zip(L, L[1:]): C.append(C[-1]+(b-a).length)
    D = [L[0]]; S = [0.]; n = max(2, int(C[-1]/22)); j = 0         # even steps
    for i in range(1, n+1):
        s = C[-1]*i/n
        while j < len(C)-2 and C[j+1] < s: j += 1
        D.append(L[j].lerp(L[j+1], (s-C[j])/(C[j+1]-C[j]))); S.append(s)
    vs, uv, F, K = [], [], [], 10; up = Vector((0, 0, 1))
    for i, p in enumerate(D):
        t = (D[min(i+1, n)]-D[max(i-1, 0)]).normalized(); x = t.cross(up); x = x.normalized() if x.length > .2 else t.cross(Vector((1, 0, 0))).normalized(); y = x.cross(t); up = y
        for k in range(K+1): a = 2*pi*k/K; vs.append(tuple((p+(x*cos(a)+y*sin(a))*r)*U)); uv.append((S[i]/C[-1], k/K))
    for i in range(n):
        for k in range(K): a = i*(K+1)+k; F.append((a, a+1, a+K+2, a+K+1))
    me = bpy.data.meshes.new(f'Flow {mode}'); me.from_pydata(vs, [], F); u = me.uv_layers.new(name='UV').data
    for l in me.loops: u[l.index].uv = uv[l.vertex_index]
    me.polygons.foreach_set('use_smooth', [True]*len(F)); k = f'Energy pulses {mode} {tuple(col)} {C[-1]/per:.2f} {speed}'; m = bpy.data.materials.get(k)
    if not m:
        m = bpy.data.materials.new(k); nt = m.node_tree
        if nt is None: m.use_nodes = True; nt = m.node_tree
        nt.nodes.clear(); N = nt.nodes.new; Lk = nt.links.new; uvn, sp, mu, ck, su, fr, pw, e, tr, mx, o = N('ShaderNodeTexCoord'), N('ShaderNodeSeparateXYZ'), N('ShaderNodeMath'), N('ShaderNodeValue'), N('ShaderNodeMath'), N('ShaderNodeMath'), N('ShaderNodeMath'), N('ShaderNodeEmission'), N('ShaderNodeBsdfTransparent'), N('ShaderNodeMixShader'), N('ShaderNodeOutputMaterial')
        mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = C[-1]/per; su.operation = 'SUBTRACT'; fr.operation = 'FRACT'; pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2; e.inputs[0].default_value = (*lin(col), 1); e.inputs[1].default_value = 14
        Lk(uvn.outputs['UV'], sp.inputs[0]); Lk(sp.outputs[0], mu.inputs[0]); Lk(mu.outputs[0], su.inputs[0]); Lk(ck.outputs[0], su.inputs[1]); Lk(su.outputs[0], fr.inputs[0]); Lk(fr.outputs[0], pw.inputs[0]); Lk(pw.outputs[0], mx.inputs[0]); Lk(tr.outputs[0], mx.inputs[1]); Lk(e.outputs[0], mx.inputs[2]); Lk(mx.outputs[0], o.inputs[0]); m.surface_render_method = 'BLENDED'; m.diffuse_color = (*lin(col), 1); driven(ck.outputs[0], 'default_value', None, P.ctrl, f't*{speed}', t='flow_time')
    me.materials.append(m); ob = bpy.data.objects.new(f'FLOW {no} {mode}', me); P.root.objects.link(ob); ob.parent = P.top; ob['fx'] = json.dumps({'m': mode, 'c': list(col), 'n': C[-1]/per, 's': speed}); ob.visible_shadow = False
    for q in ('hide_render', 'hide_viewport'): driven(ob, q, None, P.ctrl, f'f != {no} or e > .01', f='flow', e='explode')
    return ob

def blades(n, r0, r1, sweep, ch0, ch1, y0, y1, th, m, ns=9, nt=7, bulge=.12):
    """swept impeller blades around Y. sweep/chords in degrees, + = anticlockwise seen from the front"""
    b = B()
    for q in range(n):
        V = []
        for side in (0, 1):
            for i in range(ns+1):
                s = i/ns; r = r0+(r1-r0)*s; ch = radians(ch0+(ch1-ch0)*s**.8)*(1-.42*max(0, (s-.8)/.2)**2.6)
                for j in range(nt+1):
                    t = j/nt-.5; a = radians(90+360*q/n)+radians(sweep)*s**1.25+t*ch
                    y = (y0+y1)/2+(y1-y0)*t*(1-.25*s)+bulge*(y1-y0)*(1-4*t*t)*-1*.5; y += (side-.5)*th*(1-(2*t)**4*.7)
                    V.append((r*cos(a), y, r*sin(a)))
        w = nt+1; o = (ns+1)*w; F = []
        for i in range(ns):
            for j in range(nt):
                a = i*w+j; F += [[a, a+1, a+w+1, a+w], [a+o+w, a+o+w+1, a+o+1, a+o]]
        rim = [j for j in range(w)]+[i*w+nt for i in range(1, ns+1)]+[ns*w+j for j in range(nt-1, -1, -1)]+[i*w for i in range(ns-1, 0, -1)]
        for i in range(len(rim)): a, c = rim[i-1], rim[i]; F.append([c, a, a+o, c+o])
        b.add(V, F, m)
    return b
def screw(b, x, y, z, r=2.4, m='steel', axis='y', d=-1):
    """pan head with a dark cross recess, standing proud along d*axis"""
    b.cyl((x, y, z), r, d*r*.55, m, axis, 20, r*.82)
    e = r*.62; w = r*.17; t = r*.56*d
    g = unary_union([rect(-e, -w, e, w), rect(-w, -e, w, e)])
    if axis == 'y': b.prism(affinity.translate(g, x, z), y+t, y+t*1.05, 'black')
    elif axis == 'x': b.prism(affinity.translate(g, y, z), x+t, x+t*1.05, 'black', 'x')
    else: b.prism(affinity.translate(g, x, y), z+t, z+t*1.05, 'black', 'z')
