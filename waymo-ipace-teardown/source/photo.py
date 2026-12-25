"""Studio for the stills: overhead softbox, key, fill and edge strips, a floor that only shows the contact shadow, long lenses."""
from common import *
def lights(st):
    base = st.studio
    def studio(S, size, name, views, refs=None):
        views['Left'], views['Right'] = views['Right'], views['Left']          # named from the driver's seat
        c0 = Vector(views['_c'])*U; k = size*U; keep = dict(views); base(S, size, name, views, refs); views = keep; col = bpy.data.collections[name+' studio']
        for o in list(col.objects):
            if o.type == 'LIGHT': bpy.data.objects.remove(o)
        P = []
        for f in (1, 130): S.frame_set(f); bpy.context.view_layer.update(); P.append([o.matrix_world @ Vector(q) for o in S.objects if 'part' in o for q in o.bound_box])
        S.frame_set(1); z0 = min(p.z for p in P[0]); zx = min(z0, min(p.z for p in P[1])); wide = name in ('DOORF', 'DOORB', 'DOORFR', 'DOORBR', 'WHEEL')
        def area(nm, d, dist, w, h, r, p, under=False):
            l = bpy.data.lights.new(name+' '+nm, 'AREA'); l.shape = 'RECTANGLE'; l.energy = p*k*k; l.size = k*w; l.size_y = k*h; o = bpy.data.objects.new(name+' '+nm, l); col.objects.link(o); v = Vector(d).normalized(); o.location = c0+v*k*dist; o.rotation_euler = ((-v).to_track_quat('-Z', 'Y') @ Matrix.Rotation(r, 3, 'Z').to_quaternion()).to_euler(); o.visible_camera = False
            if under: o['under'] = 1; o.hide_render = o.hide_viewport = True
        for q in (('Overhead softbox', (.05, .1, 1), 1.9, 1.5, 2.1, 0, 44), ('Key softbox', (1, -.75, .7), 2.9, 1.7, 1.7, 0, 46), ('Front fill', (-.5, -1, .3), 3.2, 2.6, 1.8, 0, 26), ('Edge strip', (-1, .2, .4), 2.7, .4, 2.6, 0, 20), ('Back softbox', (.3, 1, .45), 3., 2.4, 1.2, 0, 34)): area(*q)
        area('Under softbox', (.3, -.4, -1), 2.1, 2.2, 2.2, 0, 95, True)
        for nm, z in (('floor', z0), ('floor, exploded', zx)):
            me = bpy.data.meshes.new(f'{name} {nm}'); q = k*30; me.from_pydata([(-q, -q, 0), (q, -q, 0), (q, q, 0), (-q, q, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new(f'{name} {nm}', me); o.location = (c0.x, c0.y, z-.001*k); o['floor'] = 1; o.is_shadow_catcher = True; col.objects.link(o)
            if nm != 'floor': o['when'] = 'exploded'; o.hide_viewport = True
            else: o['when'] = 'closed'
        for o in col.objects:
            if o.type != 'CAMERA': continue
            nm = o.get('view'); o.data.clip_end = 20000
            if nm == 'Top': o.rotation_euler = (0, 0, 0)
            if o.data.type == 'ORTHO':                      # a long lens instead of a flat projection, so reflections run across the paint
                d, sc, _, ct = views[nm]; o.data.type = 'PERSP'; o.data.lens = 120; n = Vector(d).normalized(); depth = max(q.dot(n) for q in P[0])-(Vector(ct)*U).dot(n); o.location = Vector(ct)*U+n*(sc*U*1.04*120/36+depth)
        nt = S.world.node_tree
        if 'backdrop' not in nt.nodes:                       # behind the product: soft light pool, darker corners
            bg = next(n for n in nt.nodes if n.type == 'BACKGROUND'); mx = bg.inputs[0].links[0].from_node; tc = nt.nodes.new('ShaderNodeTexCoord'); tc.name = 'backdrop'; mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-.5, -.47, 0); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'; rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.interpolation = 'EASE'
            rp.color_ramp.elements[0].position = .2; rp.color_ramp.elements[0].color = (.27, .27, .277, 1); rp.color_ramp.elements[1].position = 1.; rp.color_ramp.elements[1].color = (.72, .713, .7, 1); L = nt.links; L.new(tc.outputs['Window'], mp.inputs[0]); L.new(mp.outputs[0], gr.inputs[0]); L.new(gr.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], mx.inputs[2])
            env = next(n for n in nt.nodes if n.type == 'TEX_ENVIRONMENT'); dim = nt.nodes.new('ShaderNodeMixRGB'); dim.blend_type = 'MULTIPLY'; dim.inputs[0].default_value = 1; dim.inputs[2].default_value = (.55, .55, .56, 1); L.new(env.outputs[0], dim.inputs[1]); L.new(dim.outputs[0], mx.inputs[1])
        S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = -.45
    st.studio = studio
