"""Puts components together: one scene each, an optional assembled scene, studio light, cameras, explode animation, files.
    P = Project('My product'); P.add(comp, view=(-.7, -1, .5)); P.place(comp, 'Name', at(R, x, y, z), off=(0, 0, 80), t0=.1, t1=.6); P.save(out)"""
from lib import *
import lib
def frame(x, y, z):
    """rotation whose columns say where the part's own X, Y and Z axes point in the assembly"""
    return Matrix((x, y, z)).transposed().to_4x4()
def at(R, x, y, z): return Matrix.Translation((x, y, z)) @ (R or Matrix.Identity(4))
def hinge(P, a, axis, deg, prop, win=(2, 3)):
    """swing a placed part about its own origin: adds a `prop` slider (0-1) to EXPLODE_CONTROL and data for the page's open button.
    a = P.place(...)[0]. win: part of the explosion that also opens it, e.g. (.3, .85); the default never does"""
    if prop not in P.ctrl: P.ctrl[prop] = 0.; P.ctrl.id_properties_ui(prop).update(min=0., max=1., soft_min=0., soft_max=1., description='0 = closed, 1 = open')
    ax = Vector(axis).normalized(); a.rotation_mode = 'AXIS_ANGLE'; a.rotation_axis_angle = (0, *ax); d = a.driver_add('rotation_axis_angle', 0).driver; d.type = 'SCRIPTED'
    for n, p in (('e', 'explode'), ('o', prop)): v = d.variables.new(); v.name = n; v.targets[0].id = P.ctrl; v.targets[0].data_path = f'["{p}"]'
    d.expression = f'{radians(deg):.5f}*max(o,smoothstep({win[0]},{win[1]},e))'; a['hinge'] = [*ax, radians(deg)]; a['hwin'] = [float(q) for q in win]; a['open'] = prop
def keys(ctrl):
    for f, v in ((1, 0), (20, 0), (120, 1), (140, 1), (230, 0), (240, 0)): ctrl['explode'] = float(v); ctrl.keyframe_insert('["explode"]', frame=f)
    ctrl['explode'] = 0.
def studio(S, size, name, views, refs=None):
    col = bpy.data.collections.new(name+' studio'); S.collection.children.link(col)
    w = bpy.data.worlds.get('Studio') or bpy.data.worlds.new('Studio'); w.use_nodes = True if w.node_tree is None else w.use_nodes
    bg = next((n for n in w.node_tree.nodes if n.type == 'BACKGROUND'), None)
    if bg is None: bg = w.node_tree.nodes.new('ShaderNodeBackground'); o = w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0], o.inputs[0])
    
    if 'studio_env' not in bpy.data.images:
        H, W = 256, 512; y, x = np.mgrid[0:H, 0:W]; el = (y/H-.5)*180; az = x/W*360-180; E = np.ones((H, W, 4), np.float32); E[..., :3] = (.15+.15*(el[..., None]+90)/180)*np.array([.97, .985, 1.])
        soft = lambda a, c, w: 1/(1+np.exp((np.abs(a-c)-w)/2.2))
        for a0, aw, e0, ew, v in ((-60, 26, 38, 24, 3.2), (62, 10, 20, 46, 2.6), (150, 22, 34, 26, 2.4), (-150, 8, 18, 50, 2.6), (0, 170, 84, 10, 2.6)): E[..., :3] += (soft(az, a0, aw)*soft(el, e0, ew))[..., None]*v
        im = bpy.data.images.new('studio_env', W, H, float_buffer=True); im.pixels.foreach_set(E.ravel()); im.pack(); n = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); n.image = im; w.node_tree.links.new(n.outputs[0], bg.inputs[0]); lp = w.node_tree.nodes.new('ShaderNodeLightPath'); mx = w.node_tree.nodes.new('ShaderNodeMixRGB'); mx.inputs[2].default_value = (.40, .415, .44, 1); w.node_tree.links.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); w.node_tree.links.new(n.outputs[0], mx.inputs[1]); w.node_tree.links.new(mx.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = 1.; S.world = w; k = size*U
    ctr = views.pop('_c', (0, 0, 0))
    for nm, d, p, sz in (('Key', (-.9, -1.0, 1.5), 66, .5), ('Fill', (1.4, -.8, .3), 7, 1.6), ('Rim', (.5, 1.4, 1.1), 60, .8), ('Under', (-.4, -.6, -1.4), 9, 1.4)):
        l = bpy.data.lights.new(name+' '+nm, 'AREA'); l.energy = p*k*k*1.75; l.size = sz*k*2.2; o = bpy.data.objects.new(name+' '+nm, l); col.objects.link(o); v = Vector(d).normalized(); o.location = v*k*4+Vector(ctr)*U; o.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler()
    first = None
    for nm, (d, sc, ortho, c0) in views.items():
        cam = bpy.data.cameras.new(f'{name} {nm}'); o = bpy.data.objects.new(f'CAM {nm} ({name})', cam); col.objects.link(o); v = Vector(d).normalized(); cam.clip_end = 2000; cam.clip_start = .5
        if ortho: cam.type = 'ORTHO'; cam.ortho_scale = sc*U; dist = 60+k
        else: cam.lens = 60; dist = sc*U*60/36; cam.clip_start = 1
        o.location = v*dist+Vector(c0)*U; q = (-v).to_track_quat('-Z', 'Y'); o.rotation_euler = q.to_euler(); o['view'] = nm
        if first is None: first = o
    S.camera = first; S.render.engine = 'CYCLES'; S.cycles.samples = 96; S.cycles.use_denoising = True; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.view_settings.exposure = -.2; S.render.resolution_x = 1600; S.render.resolution_y = 1200; S.render.fps = 30; S.frame_end = 240

def corners(S, f):
    """bounding-box corners (mm) of every visible part at frame f"""
    bpy.context.window.scene = S; S.frame_set(f); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    return [(o.evaluated_get(dg).matrix_world @ Vector(c))/U for o in S.objects if 'part' in o for c in o.evaluated_get(dg).bound_box]
def cameras(S, tq, ex):
    """views that always fit the model, assembled and exploded: direction, distance or width, orthographic, centre"""
    def fit(P, d, m=1.08):
        c = Vector([(min(p[i] for p in P)+max(p[i] for p in P))/2 for i in range(3)])
        q = (-Vector(d).normalized()).to_track_quat('-Z', 'Y'); r, u, n = q @ Vector((1, 0, 0)), q @ Vector((0, 1, 0)), Vector(d).normalized()
        for _ in range(3):                                  # centre on what the camera sees, then take the closest distance that fits
            k = 36/60; dist = max(max(abs((p-c).dot(r))/(k/2), abs((p-c).dot(u))/(k*.375))+(p-c).dot(n) for p in P)*m
            xs = [(p-c).dot(r)/(dist-(p-c).dot(n)) for p in P]; ys = [(p-c).dot(u)/(dist-(p-c).dot(n)) for p in P]; c = c+r*(min(xs)+max(xs))/2*dist+u*(min(ys)+max(ys))/2*dist
        return dist*k, tuple(c)
    A, E = corners(S, 1), corners(S, 130); S.frame_set(1); lo = [min(p[i] for p in A) for i in range(3)]; hi = [max(p[i] for p in A) for i in range(3)]; w, d, h = [hi[i]-lo[i] for i in range(3)]; mid = tuple((a+b)/2 for a, b in zip(lo, hi)); s = lambda a, b: max(a, b*4/3)*1.12
    a, ca = fit(A, tq); b, cb = fit(E, ex)
    return max(w, d, h), {'_c': mid, 'Three-quarter': (tq, a, 0, ca), 'Front': ((0, -1, 0), s(w, h), 1, mid), 'Back': ((0, 1, 0), s(w, h), 1, mid), 'Left': ((-1, 0, 0), s(d, h), 1, mid), 'Right': ((1, 0, 0), s(d, h), 1, mid), 'Top': ((0, -.0001, 1), s(w, d), 1, mid), 'Exploded': (ex, b, 0, cb)}

class Project:
    def __init__(s, title, slug='model'):
        s.title, s.slug, s.C, s.view, s.base = title, slug, {}, {}, bpy.context.scene; s.PC = None
    def add(s, c, view=(-.62, -1, .55), exploded=None): s.C[c.key] = c; s.view[c.key] = (view, exploded or view); return c
    def _assembly(s):
        s.PC = bpy.data.scenes.new('00 '+s.title); setup_scene(s.PC); s.root = bpy.data.collections.new(s.title); s.PC.collection.children.link(s.root)
        s.ctrl = control(s.root, 'EXPLODE_CONTROL', ['explode']+['explode_'+k for k in s.C]); s.top = empty('ROOT ALL', s.root); s.top['solo'] = 'ALL'; s.top['label'] = s.title; s.view['ALL'] = ((-1, -1.05, .5),)*2
    def place(s, c, name, mx, off=(0, 0, 0), t0=0., t1=1., note='', skip=(), split=None, only=None):
        """linked copy of a component in the assembled product: meshes are shared, so one edit updates every copy.
        split = {group: (offset, t0, t1)} lets the panels of an enclosure move on their own instead of as one block.
        only = group names: places just those groups, so one component can fill several entries of the parts list"""
        if s.PC is None: s._assembly()
        col = bpy.data.collections.new(name); s.root.children.link(col); a = empty('ASM '+name, col, 3); a.parent = s.top; loc, rot, _ = mx.decompose(); a.rotation_mode = 'QUATERNION'; a.rotation_quaternion = rot
        a['asm'] = 1; a['label'] = name; a['mm'] = [float(v) for v in off]; a['win'] = [t0, t1]; a['note'] = note; a['comp'] = c.key; drive(a, off, t0, t1, s.ctrl, 'explode', loc); new = {c.root: a}
        if split is not None: a['split'] = 1
        for o in c.col.objects:
            if o in (c.root, c.ctrl) or o.get('label') in skip: continue
            if only is not None:
                q = o
                while q.parent not in (None, c.root): q = q.parent
                if q.get('label') not in only: continue
            n = o.copy(); n.animation_data_clear(); n.name = f'{name} | '+(o['label'] if 'label' in o else o.name); col.objects.link(n); new[o] = n
        for o, n in new.items():
            if o is c.root: continue
            n.parent = new[o.parent]
            if 'grp' not in o: continue
            if split and o['label'] in split: f, a0, a1 = split[o['label']]; n['mm'] = [float(v) for v in f]; n['win'] = [a0, a1]; n['pcmove'] = 1; drive(n, f, a0, a1, s.ctrl, 'explode')
            else: drive(n, o['mm'], *o['win'], s.ctrl, 'explode_'+c.key)
        return a, new, col
    def save(s, out):
        """writes <slug>.blend and components/NN_<key>.blend"""
        out = os.path.abspath(out); os.makedirs(os.path.join(out, 'components'), exist_ok=True); L = [(k, c.scene, c.ctrl) for k, c in s.C.items()]
        if s.PC: L.append(('ALL', s.PC, s.ctrl))
        for i, (k, S, ctrl) in enumerate(L):
            keys(ctrl); run_drivers(S, ctrl); size, V = cameras(S, *s.view[k]); ctrl.location = Vector((V['_c'][0]-size*.7, V['_c'][1], V['_c'][2]+size*.5))*U; studio(S, size, k, V); S['key'] = k
            if k == 'ALL' and hasattr(s, 'timeline'): s.timeline(S, ctrl)              # a project may key its own scenes after the take-apart animation
            if k != 'ALL': S.name = f'{i+1:02d} {s.C[k].title}'
        bpy.context.window.scene = s.PC or L[0][1]; bpy.data.scenes.remove(s.base); bpy.ops.file.pack_all(); p = os.path.join(out, s.slug+'.blend'); bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=p, compress=True); print('saved', p, round(os.path.getsize(p)/1e6, 1), 'MB')
        if len(s.C) < 2: return
        for i, k in enumerate(list(s.C)):
            bpy.ops.wm.open_mainfile(filepath=p); keep = next(S for S in bpy.data.scenes if S.get('key') == k); bpy.context.window.scene = keep
            for S in list(bpy.data.scenes):
                if S != keep: bpy.data.scenes.remove(S)
            bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True); bpy.context.preferences.filepaths.save_version = 0
            bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'components', f'{i+1:02d}_{k.lower()}.blend'), compress=True)
