"""Flatten the .blend to a GLB and embed it in the preview page.  python export_web.py model.blend model.glb template.html out.html"""
import bpy, sys, os, base64, math
src, glb, tpl, out = map(os.path.abspath, sys.argv[1:5])
bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; S.frame_set(1)
ctrl = bpy.data.objects['EXPLODE_CONTROL']; ctrl.animation_data_clear(); ctrl['explode'] = 0.
root = bpy.data.collections['Ninkear L20']; keep = set(root.all_objects)
for o in keep:
    o['label'] = o.name
    if o.name == 'Fan impeller': o.animation_data_clear()
    if o.type == 'EMPTY' and o != ctrl: o.animation_data_clear(); o.location = (0, 0, 0)
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
new = {o: bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg) for o in keep if o.type in ('MESH', 'CURVE', 'FONT')}
tris = 0
for o, me in new.items():
    if o.type == 'MESH':
        o.modifiers.clear(); o.data = me
        if o.name in ('Shell body', 'Base plate'):       # rebuild clean normals on the Boolean-cut parts
            if 'custom_normal' in me.attributes: me.attributes.remove(me.attributes['custom_normal'])
            me.set_sharp_from_angle(angle=math.radians(35))
            w = o.modifiers.new('wn', 'WEIGHTED_NORMAL'); w.keep_sharp = True; w.weight = 100
            bpy.context.view_layer.update(); d2 = bpy.context.evaluated_depsgraph_get()
            me = bpy.data.meshes.new_from_object(o.evaluated_get(d2), depsgraph=d2); o.modifiers.clear(); o.data = me
    else:
        me.set_sharp_from_angle(angle=math.radians(50)); n = bpy.data.objects.new('tmp', me); root.objects.link(n); n.parent = o.parent
        n.matrix_local = o.matrix_local.copy(); 
        for k in ('label', 'assembly', 'note'):
            if k in o: n[k] = o[k]
        nm = o.name; bpy.data.objects.remove(o); n.name = nm
    me.calc_loop_triangles(); tris += len(me.loop_triangles)
for o in list(S.objects):
    if o.name not in root.all_objects or o.name == 'EXPLODE_CONTROL': bpy.data.objects.remove(o)
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', export_extras=True, export_animations=False, export_apply=False, export_cameras=False, export_lights=False, export_yup=True)
h = open(tpl).read().replace('__GLB__', base64.b64encode(open(glb, 'rb').read()).decode()); open(out, 'w').write(h)
print('triangles', tris, 'glb MB', os.path.getsize(glb)/1e6, 'html MB', len(h)/1e6)
