"""Scene 07: the PC standing in the lifestyle photo. The photo (cleaned by plate.py) hangs behind a real 3D stand.
The PC stands at the origin (Z = 0). The camera looks along +Y from 234 cm away; its position was solved from the photo."""

from lib import *

CAM_D, CAM_Z = 234.0, 55.0
def build(PC, pc_root):
    S = bpy.data.scenes.new('07 Gaming desk setup'); setup_scene(S); col = bpy.data.collections.new('Gaming room'); S.collection.children.link(col)
    A = lambda n: np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web', 'backdrops', n+'.webp')).convert('RGB'), float)
    p, st = img('rm_photo', A('plate')), img('rm_stand', A('stand'))
    mat('rm_photo', 'Room photo', (0, 0, 0), 0, 1, emit=1., tex=p, etex=p); mat('rm_stand', 'Stand top', (84, 80, 112), 0, .2, emit=.34, tex=st, etex=st); mat('rm_side', 'Stand side', (52, 52, 66), 0, .4)
    def ob(name, b, bevel=0., seg=3, loc=(0, 0, 0), rot=(0, 0, 0), smooth=38, uvs=None):
        me = bpy.data.meshes.new('ROOM '+name); v = np.array(b.v, float); me.from_pydata([tuple(p) for p in v], [], b.f)
        for k in b.k: me.materials.append(M[k])
        me.polygons.foreach_set('material_index', b.m); me.update(); uv = me.uv_layers.new(name='UV').data
        for p in me.polygons:
            f = (uvs or {}).get(b.k[p.material_index]) or UVF.get(b.k[p.material_index])
            if f:
                for l in p.loop_indices: q = v[me.loops[l].vertex_index]; uv[l].uv = f(q, p.normal)
        me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=radians(smooth)); o = bpy.data.objects.new('ROOM '+name, me); col.objects.link(o); o.location = loc; o.rotation_euler = [radians(a) for a in rot]; o['room'] = 1
        if bevel: q = o.modifiers.new('Bevel', 'BEVEL'); q.width = bevel; q.segments = seg; q.limit_method = 'ANGLE'; q.angle_limit = radians(30); q.harden_normals = True
        return o
    D = 150.; k = (CAM_D+D)/3206; X, Z = (800-617)*k, CAM_Z-(800-730)*k; w, h = 1440*k, 800*k
    b = B(); b.v += [(X-w, D, Z-h), (X+w, D, Z-h), (X+w, D, Z+h), (X-w, D, Z+h)]; b.f.append((0, 1, 2, 3)); b.k.append('rm_photo'); b.m.append(0); ob('Photo backdrop', b, uvs={'rm_photo': lambda q, n: ((q[0]-X+w)/(2*w), (q[2]-Z+h)/(2*h))})
    b = B(); b.box(-34, 37, -31, 25.5, -.4, 0, 'rm_stand'); ob('Stand top', b, 0, uvs={'rm_stand': lambda q, n: ((q[0]+34)/71, (q[1]+31)/56.5)}); b = B(); b.box(-34, 37, -31, 25.5, -4.2, -.4, 'rm_side'); b.box(-29, 32, -26, 21, -38, -4.2, 'rm_side'); ob('Stand body', b, 0)
    def area(n, loc, tgt, sz, e, c, sy=None):
        l = bpy.data.lights.new('ROOM '+n, 'AREA'); l.energy = e; l.color = lin(c); l.size = sz; o = bpy.data.objects.new('ROOM '+n, l); col.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_glossy = n != 'Key'
        if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    area('Key', (-70, -190, 170), (0, 0, 15), 110, 800000, (255, 246, 250)); area('Pink fill', (-210, 20, 120), (-20, 110, 60), 70, 300000, (255, 90, 225)); area('Blue fill', (230, 40, 130), (60, 110, 60), 70, 290000, (70, 130, 255)); area('Chair rim', (150, 60, 90), (75, 5, 20), 40, 90000, (255, 80, 200))
    w = bpy.data.worlds.new('Gaming room'); 
    if w.node_tree is None: w.use_nodes = True
    bg = next((n for n in w.node_tree.nodes if n.type == 'BACKGROUND'), None)
    if bg is None: bg = w.node_tree.nodes.new('ShaderNodeBackground'); q = w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0], q.inputs[0])
    bg.inputs[0].default_value = (.09, .085, .14, 1); bg.inputs[1].default_value = .8; S.world = w
    # the PC itself, as a linked instance turned to the angle in the photo
    i = bpy.data.objects.new('PC (instance of 00 Assembled PC)', None); i.instance_type = 'COLLECTION'; i.instance_collection = pc_root; col.objects.link(i); i.rotation_euler = (0, 0, radians(55)); i['pc'] = 1
    # camera solved from the photo
    def cam(n, elev, lens, shift=(0, 0), D=None):
        c = bpy.data.cameras.new(n); o = bpy.data.objects.new(n, c); col.objects.link(o); D = D or (CAM_D**2+35**2)**.5; a = radians(elev); o.location = (0, -D*cos(a), 20+D*sin(a)); o.rotation_euler = (radians(90-elev), 0, 0); c.lens = lens; c.clip_end = 2000; c.shift_x, c.shift_y = shift; return o
    P = cam('CAM Photo match', 8.5, 36*3206/1600, (.114, .267)); 
    S.camera = P; S.render.engine = 'CYCLES'; S.cycles.samples = 96; S.cycles.use_denoising = True; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.render.resolution_x = S.render.resolution_y = 1600; S.render.fps = 30; S.frame_end = 240
