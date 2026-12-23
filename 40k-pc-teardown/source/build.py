"""Builds the whole project:  python build.py <reference_folder> <output_folder>
Writes 40k_pc.blend (assembled PC + one scene per component)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import lib, parts_small as ps, parts_big as pb, parts_psu as pp, premium
REF, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
reset(); base = bpy.context.scene; ps.materials(REF); pp.materials(); premium.materials()
C = {}
for f in (pb.build_case, ps.build_ram, pb.build_gpu, pb.build_mobo, ps.build_fan, ps.build_aio, pp.build_psu): c = f(); C[c.key] = c; print('built', c.key, len(c.objs), 'parts')
premium.run(C); print('detail added', {k: len(c.objs) for k, c in C.items()})
# hose clip sits half way along the hoses
def place_clip(ob, p, d): ob.location = Vector(p)*U; ob.rotation_mode = 'QUATERNION'; ob.rotation_quaternion = Vector((0, 1, 0)).rotation_difference(Vector(d).normalized())
place_clip(bpy.data.objects['AIO Hose clip'], (163, -108, -105), (-.35, .06, -.75)); bpy.data.objects['AIO Hose clip'].rotation_quaternion = Vector((0, 1, 0)).rotation_difference(Vector((-.42, .1, -.72)).normalized())

# ----------------------------------------------------------------- assembled PC
PC = bpy.data.scenes.new('00 Assembled PC'); setup_scene(PC); root = bpy.data.collections.new('Assembled PC'); PC.collection.children.link(root)
CTRL = control(root, 'EXPLODE_CONTROL', ['explode']+['explode_'+k for k in C])
PCR = empty('ROOT PC', root); PCR['solo'] = 'PC'; PCR['label'] = 'Assembled PC'
def frame(x, y, z): return Matrix((x, y, z)).transposed().to_4x4()
R_GPU = frame((0, -1, 0), (0, 0, 1), (-1, 0, 0)); R_MB = frame((0, -1, 0), (1, 0, 0), (0, 0, 1))
def instance(c, name, mx, off, t0, t1, note='', skip=()):
    """linked copy of a component: meshes are shared, so an edit in one place updates every copy"""
    col = bpy.data.collections.new(name); root.children.link(col); a = empty('ASM '+name, col, 3); a.parent = PCR; loc, rot, _ = mx.decompose(); a.rotation_mode = 'QUATERNION'; a.rotation_quaternion = rot
    a['asm'] = 1; a['label'] = name; a['mm'] = [float(v) for v in off]; a['win'] = [t0, t1]; a['note'] = note; a['comp'] = c.key; drive(a, off, t0, t1, CTRL, 'explode', loc); new = {c.root: a}
    for o in c.col.objects:
        if o in (c.root, c.ctrl) or o.name in skip: continue
        n = o.copy(); n.animation_data_clear(); n.name = f'{name} | '+(o['label'] if 'label' in o else o.name); col.objects.link(n); new[o] = n
    for o, n in new.items():
        if o is c.root: continue
        n.parent = new[o.parent]
        if 'grp' in o: drive(n, o['mm'], *o['win'], CTRL, 'explode_'+c.key)
    return a, new, col
def at(R, x, y, z): return Matrix.Translation((x, y, z)) @ R
F_X = 31.4                                                # front face of the motherboard PCB
MB = at(R_MB, F_X+.8, 84, 183.5)                          # board spans Y -38..206, Z 31..336
CASE = at(Matrix.Identity(4), 0, 0, 200)
# case: split into its own panels so each one explodes separately in the full PC
cm = {'Left glass': ((-560, 0, 0), .0, .30), 'Front glass': ((0, -430, 0), .04, .34), 'Top panel': ((0, 0, 420), .10, .42), 'Right panel': ((700, 0, 0), .14, .52), 'Rear panel': ((0, 230, 0), .5, .85), 'Base and feet': ((0, 0, -210), .55, .9)}
_, new, _ = instance(C['CASE'], 'Case', CASE, (0, 0, 0), 0, 1, 'White steel case with glass on two sides.')
for g, (off, t0, t1) in cm.items():
    e = new[C['CASE'].groups[g]]; e.animation_data_clear(); e['mm'] = [float(v) for v in off]; e['win'] = [t0, t1]; e['pcmove'] = 1; drive(e, off, t0, t1, CTRL, 'explode')
for o, n in new.items():                                  # the graphics card uses slots 2 and 3, so drop those covers in the assembled PC
    if 'slots' in o:
        me = o.data.copy(); me.name = 'CASE Slot covers with card fitted'; bm = bmesh.new(); bm.from_mesh(me); oz = o.location.z/U; top = 183.5-200+(528-620)*.3653
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if -29.5 < f.calc_center_median().z/U+oz-top < 9.3], context='FACES'); bm.to_mesh(me); bm.free(); n.data = me; n['src'] = me.name
instance(C['MOBO'], 'Motherboard', MB, (-150, 0, 0), .40, .72, 'White ATX board.')
sl = lambda x: (x-524)*244/668
for i, x in enumerate((690, 716, 742, 768)):              # DIMM: long axis vertical, light bar towards the glass
    p = MB @ Vector((sl(x), -4.6-22, (528-367)*.3653)); R = frame((0, 0, 1), (0, 1, 0), (-1, 0, 0)); instance(C['RAM'], f'RAM stick {i+1}', at(R, F_X-3.2-20.2, p.y, p.z), (-290, 0, 0), .28+.02*i, .56+.02*i, 'DDR5 memory stick.')
gz = (MB @ Vector((0, 0, (528-619)*.3653))).z
instance(C['GPU'], 'Graphics card', at(R_GPU, F_X-3.4-76.1, 206-160-2.5+.5, gz-22.6), (-330, 0, -25), .22, .52, 'Hangs in the top PCIe slot with its fans facing down.')
# ten infinity fans, as in the assembled photos: 3 side, 3 bottom, 3 roof, 1 rear.  Fan front (-Y local) faces the viewer side
b = B(); g_ = B()
for rot in (0, 90, 180, -90):
    mx = Matrix.Rotation(radians(rot), 4, 'Y'); e = B(); u = B()
    e.prism(unary_union([outline(cham(s*47.6-9, -11, s*47.6+9, 11, 1), 2.6) for s in (-1, 1)]), 59.6, 61, 'white2', 'z'); e.prism(unary_union([rect(s*47.6-7, -9, s*47.6+7, 9) for s in (-1, 1)]), 59.5, 60.05, 'pad', 'z')
    for y in (-3.1, 3.1): u.prism(rect(-37.5, y-.75, 37.5, y+.75), 59.2, 60.4, 'rgbfan', 'z')
    b.join(e, mx); g_.join(u, mx)
FC = C['FAN']; tmp = [FC.part('Side mirrors', 'Edge frame', b, .5, 'White moulded edge with pocketed corners, as in the assembled photos.'), FC.part('Side mirrors', 'Edge light lines', g_, 0, 'Two light pipes along each edge.')]
SKIP = ['FAN Side mirror glass', 'FAN Side infinity graphic', 'FAN Motor coils', 'FAN Motor driver board', 'FAN Shaft and bearing']   # the last three can never be seen while the fan is closed
for o in FC.objs:                                          # the power supply uses the same fan, sharing its meshes
    if o.name not in SKIP: n = o.copy(); n.animation_data_clear(); n.name = 'PSU Fan '+o['label']; C['PSU'].link(n, 'Fan', o['label'], o['note'], Vector(o.location)/U+Vector((0, -28.9, 0)))
side = frame((0, -1, 0), (1, 0, 0), (0, 0, 1)); floor = frame((0, -1, 0), (0, 0, -1), (1, 0, 0)); rear = Matrix.Identity(4); n = 1
for i in range(3): instance(C['FAN'], f'Side fan {i+1}', at(side, pb.FAN_X-12.7, -115, 83.5+120*i), (0, -270, 0), .30, .62, 'Side intake.', SKIP)
for i in range(3): instance(C['FAN'], f'Bottom fan {i+1}', at(floor, -52, -122+120.5*i, 31.9), (0, 0, -120), .5, .82, 'Bottom intake.', SKIP)
roof = frame((0, -1, 0), (0, 0, 1), (-1, 0, 0))
for i in range(3): instance(C['FAN'], f'Roof fan {i+1}', at(roof, -47, -111.5+120*i, 356.4), (0, 0, 292), .16, .50, 'Pushes air up through the radiator.', SKIP)
instance(C['FAN'], 'Rear fan', at(rear, -77, 195.6, 275), (0, 120, 0), .52, .84, 'Rear exhaust.', SKIP)
for o in tmp: FC.objs.remove(o); bpy.data.objects.remove(o)
AIOM = at(R_GPU, -47, 3.5, 382.4); a, new, col = instance(C['AIO'], 'Liquid cooler', AIOM, (0, 0, 310), .16, .48, 'Radiator in the roof, pump on the CPU.', [o.name for o in C['AIO'].col.objects if 'label' in o and o['label'].startswith('Fan ')])
q = MB @ Vector((sl(533.5), 0, (528-373)*.3653)); PM = at(R_MB, F_X-8.8, q.y, q.z)     # pump sits on the socket
loc = AIOM.inverted() @ PM
for o, n in new.items():
    if 'mount' in o: l, r, _ = loc.decompose(); n.location = l*U; n.rotation_mode = 'QUATERNION'; n.rotation_quaternion = r
inv = AIOM.inverted(); w = lambda *p: tuple(inv @ Vector(p))
rb = [AIOM @ Vector((186, -29, 28)), AIOM @ Vector((186, -29, -27))]; pe = [PM @ Vector((41, -35, 17)), PM @ Vector((41, -35, -17))]
for i in range(2):
    r, p = rb[i], pe[i]; m = (-88 if i == 0 else -46, -100+10*i, 262-6*i); pts = [(w(*r), w(r.x, r.y, r.z+18), w(r.x, r.y, r.z-52)), (w(*m), w(m[0], m[1]-48, m[2]+14), w(m[0], m[1]+48, m[2]-12)), (w(*p), w(p.x-(44 if i == 0 else 27), p.y-3, p.z), w(p.x+10, p.y, p.z))]
    cu = tube_data(f'AIO Hose {i+1} installed', pts, 6.1, 'sleeve'); n = next(v for k, v in new.items() if k.name == f'AIO Hose {i+1}'); n.data = cu; n['src'] = cu.name
n = next(v for k, v in new.items() if k.name == 'AIO Hose clip'); bpy.data.objects.remove(n)     # the assembled photos show no clip

# lettering on the pump face (assembled photos only)
t = bpy.data.curves.new('Pump lettering', 'FONT'); t.body = 'WATER COOLED'; t.size = .62; t.align_x = 'CENTER'; t.align_y = 'CENTER'; t.extrude = .004; t.materials.append(M['lettering']); t.offset = .008
n = bpy.data.objects.new('Liquid cooler | Pump lettering', t); col.objects.link(n); n.parent = next(v for k, v in new.items() if k.get('label') == 'Pump glass'); n.location = (0, -5.83, 0); n.rotation_euler = (radians(90), 0, 0); n['label'] = 'Pump lettering'; n['part'] = 1; n['note'] = 'As printed in the assembled product photos.'
PSU = (88.6, 208.4-70, 109.2); instance(C['PSU'], 'Power supply', at(Matrix.Identity(4), *PSU), (500, 0, 215), .34, .74, 'Standard ATX unit in the hidden chamber, behind the motherboard tray.')
# white braided power cable, seen in the assembled photos only
G = at(R_GPU, F_X-3.4-76.1, 206-160-2.5+.5, gz-22.6); col = bpy.data.collections.new('GPU power cable'); root.children.link(col); a = empty('ASM GPU power cable', col, 2); a.parent = PCR
for k_, v_ in (('asm', 1), ('label', 'GPU power cable'), ('mm', [-440., 0., -45.]), ('win', [.18, .5]), ('note', 'White braided cable from the assembled photos.'), ('comp', 'GPU')): a[k_] = v_
drive(a, (-440, 0, -45), .18, .5, CTRL, 'explode'); p0 = G @ Vector((31, 16.5, 58.6)); bz = G.translation.z-29
def cobj(name, data, note=''):
    o = bpy.data.objects.new('GPU power cable | '+name, data); col.objects.link(o); o.parent = a; o['label'] = name; o['part'] = 1; o['note'] = note; return o
for i in range(12):
    y = p0.y-16.5+i*3; top = 1.6 if i % 2 else -1.6; z0 = p0.z+top; x0 = p0.x-8; yy = p0.y+(y-p0.y)
    pts = [((x0, y, z0), (x0+8, y, z0), (x0-9, y, z0)), ((-129+top*.5, y, z0-26), (-129+top*.5, y, z0-10), (-129+top*.5, y, z0-46)), ((-84, yy-10, bz-14+top), (-112, yy-4, bz-13+top), (-50, yy-18, bz-15+top)), ((12, yy-52, bz-3+top), (-8, yy-40, bz-9+top), (30, yy-62, bz+2+top)), ((58, yy-56, bz+8+top), (46, yy-62, bz+6+top), (72, yy-48, bz+11+top)), ((PSU[0]-24+(i//2)*4.2, PSU[1]-73, PSU[2]+(2 if i % 2 else -3)), (PSU[0]-24+(i//2)*4.2, PSU[1]-108, PSU[2]+(2 if i % 2 else -3)), (PSU[0]-24+(i//2)*4.2, PSU[1]-66, PSU[2]+(2 if i % 2 else -3)))]
    cobj(f'Strand {i+1}', tube_data(f'PC cable strand {i+1}', pts, 1.45, 'sleeve', 12), 'One sleeved wire. It runs through the tray to the power supply.')
def block(name, x0, x1, y0, y1, z0, z1, m, note=''):
    b = B(); b.box(x0, x1, y0, y1, z0, z1, m); me = bpy.data.meshes.new('PC '+name); v = np.array(b.v)*U; o0 = (v.min(0)+v.max(0))/2; me.from_pydata([tuple(q) for q in v-o0], [], b.f); me.materials.append(M[m]); o = cobj(name, me, note); o.location = o0; mo = o.modifiers.new('Bevel', 'BEVEL'); mo.width = .08; mo.segments = 2; mo.harden_normals = True
    me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=.6)
block('Plug', p0.x-9, p0.x+2, p0.y-18.5, p0.y+18.5, p0.z-5, p0.z+5, 'white2', 'Plugs into the glass-side edge of the card.'); block('Cable comb', -132, -126, p0.y-18.5, p0.y+18.5, p0.z-30, p0.z-26, 'white2', 'Keeps the strands in line.')

# ----------------------------------------------------------------- UVs for hoses, studio, cameras, reference planes, animation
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
def views(w, h, d, tq=(-.62, -1, .55), ex=None, exc=(0, 0, 0)):
    m = 1.12; r = 4/3; s = lambda a, b: max(a, b*r)*m; diag = (w*w+h*h+d*d)**.5
    V = {'Three-quarter': (tq, diag*1.32, 0, (0, 0, 0)), 'Front': ((0, -1, 0), s(w, h), 1, (0, 0, 0)), 'Back': ((0, 1, 0), s(w, h), 1, (0, 0, 0)), 'Left': ((-1, 0, 0), s(d, h), 1, (0, 0, 0)), 'Right': ((1, 0, 0), s(d, h), 1, (0, 0, 0)), 'Top': ((0, -.0001, 1), s(w, d), 1, (0, 0, 0))}
    V['Exploded'] = (ex or tq, diag*(2.1), 0, exc); return V
dims = {'CASE': (285, 400, 420), 'RAM': (133, 44, 8), 'GPU': (330, 155, 58), 'MOBO': (255, 315, 48), 'FAN': (120, 120, 25), 'AIO': (400, 300, 90), 'PSU': (86, 150, 140)}
fold = {'CASE': '01_panoramic_white_case', 'RAM': '02_rgb_ddr5_ram', 'GPU': '03_white_triple_fan_gpu', 'MOBO': '04_white_atx_motherboard', 'FAN': '05_infinity_rgb_fan_120mm', 'AIO': '06_white_360mm_aio_cooler'}
for i, (k, c) in enumerate(C.items()):
    w_, h_, d_ = dims[k]; V = views(w_, h_, d_, ex={'GPU': (-.75, -1, .5), 'MOBO': (.85, -1, .4), 'FAN': (-1.2, -1, .45), 'RAM': (-.7, -1, .5), 'AIO': (-.8, -1, .35), 'PSU': (1, 1.1, .45)}.get(k), **({'tq': (1, 1.1, .45)} if k == 'PSU' else {})); 
    if k == 'AIO': V = {a: (b[0], b[1], b[2], (0, 0, -70)) for a, b in V.items()}
    if k == 'AIO': V['Exploded'] = (V['Exploded'][0], 740, 0, (0, -20, -70))
    if k == 'RAM': V['Exploded'] = (V['Exploded'][0], 330, 0, (0, 0, 14))
    if k == 'FAN': V['Exploded'] = (V['Exploded'][0], 400, 0, (0, -34, 0))
    if k == 'MOBO': V['Exploded'] = (V['Exploded'][0], 620, 0, (0, -30, 0))
    if k == 'PSU': V['Exploded'] = (V['Exploded'][0], 545, 0, (10, 34, -6))
    if k == 'GPU': V['Exploded'] = (V['Exploded'][0], 760, 0, (0, 8, 40))
    studio(c.scene, max(w_, h_, d_), c.title, V); c.scene.name = f'0{i+1} {c.title}'
    c.ctrl.location = Vector((-w_/2-20, 0, h_/2))*U
    if k not in fold: continue
    rc = bpy.data.collections.new(c.title+' reference images'); c.scene.collection.children.link(rc)
    for fn in sorted(os.listdir(os.path.join(REF, fold[k])))[:5]:
        im = Image.open(os.path.join(REF, fold[k], fn)).convert('RGBA'); a = im.getchannel('A').point(lambda v: 255*(v > 128)); bx = a.getbbox(); pt = os.path.join(TMP, f'{k}_{fn[:-4]}.webp'); im.resize((640, 640), Image.LANCZOS).save(pt, quality=82)
        I = bpy.data.images.load(pt); I.name = f'REF {k} {fn[3:-4]}'; I.pack(); e = bpy.data.objects.new(I.name, None); e.empty_display_type = 'IMAGE'; e.data = I
        ang = {'01': 0, '02': 90, '03': 180, '04': -90}.get(fn[:2]); real = {'01': w_, '03': w_, '02': d_, '04': d_, '05': w_}[fn[:2]]; e.empty_display_size = real*U*1024/(bx[2]-bx[0]); e.rotation_euler = (radians(90), 0, radians(ang)) if ang is not None else (0, 0, 0); e.location = Vector({'01': (0, 1, 0), '02': (-1, 0, 0), '03': (0, -1, 0), '04': (1, 0, 0), '05': (0, 0, -1)}[fn[:2]])*max(w_, d_)*U*1.2; rc.objects.link(e)
    rc.hide_viewport = rc.hide_render = True
def keys(ctrl, prop='explode'):
    for f, v in ((1, 0), (20, 0), (120, 1), (140, 1), (230, 0), (240, 0)): ctrl[prop] = float(v); ctrl.keyframe_insert(f'["{prop}"]', frame=f)
    ctrl[prop] = 0.
for c in C.values(): keys(c.ctrl)
keys(CTRL); CTRL.location = Vector((-190, -210, 420))*U
V = views(285, 400, 420, (-1, -1.05, .42)); V = {k: (a, b, o, (0, 0, 200)) for k, (a, b, o, q) in V.items()}; V['Exploded'] = ((-1, -1.05, .42), 1980, 0, (-10, -60, 300)); V['_c'] = (0, 0, 200); V['Front'] = ((0, -1, .045), 760, 0, (0, 0, 196)); V['Three-quarter'] = (V['Three-quarter'][0], 900, 0, (0, 0, 196)); studio(PC, 420, 'PC', V)
# box UVs so the braided sleeve texture tiles along the curves
for cu in bpy.data.curves:
    if cu.materials and cu.materials[0].name.startswith('Braided'):
        cu.materials[0].node_tree.nodes['Image Texture'].image = IMG['braid']
import room; room.build(PC, root)
bpy.context.window.scene = PC; bpy.data.scenes.remove(base)
bpy.ops.file.pack_all(); p = os.path.join(OUT, '40k_pc.blend'); bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=p, compress=True); print('saved', p, os.path.getsize(p)/1e6, 'MB', len(PC.objects), 'objects')

# ----------------------------------------------------------------- one standalone file per component
os.makedirs(os.path.join(OUT, 'components'), exist_ok=True)
names = {'CASE': '01_case', 'RAM': '02_ram', 'GPU': '03_gpu', 'MOBO': '04_motherboard', 'FAN': '05_infinity_fan', 'AIO': '06_aio_cooler', 'PSU': '07_power_supply'}
for i, k in enumerate(names):
    bpy.ops.wm.open_mainfile(filepath=p); keep = next(s for s in bpy.data.scenes if s.name.startswith(f'0{i+1}')); bpy.context.window.scene = keep
    for s in list(bpy.data.scenes):
        if s != keep: bpy.data.scenes.remove(s)
    bpy.ops.outliner.orphans_purge(do_local_ids=True, do_linked_ids=True, do_recursive=True)
    for im in list(bpy.data.images):
        if not im.users: bpy.data.images.remove(im)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'components', names[k]+'.blend'), compress=True)
