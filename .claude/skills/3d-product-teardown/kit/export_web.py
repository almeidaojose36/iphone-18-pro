"""Flatten the .blend into one GLB (one glTF scene per Blender scene, meshes shared between copies).  python export_web.py model.blend out.glb"""
import bpy, sys, os
src, out = map(os.path.abspath, sys.argv[1:3]); bpy.ops.wm.open_mainfile(filepath=src); cache = {}; tris = {}; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import unfade; unfade()
for S in bpy.data.scenes:
    bpy.context.window.scene = S; S.frame_set(1); vl = S.view_layers[0]; vl.update(); dg = vl.depsgraph; T = 0
    drop = [o for o in S.objects if 'part' not in o and not any(k in o for k in ('solo', 'grp', 'asm', 'mount', 'fx', 'wire'))]
    todo = [o for o in S.objects if o not in drop]; loc = {o: o.evaluated_get(dg).location.copy() for o in todo}
    for o in todo:
        if o.type == 'EMPTY': continue
        sig = (o.data.name, tuple((m.type, getattr(m, 'count', 0), round(getattr(m, 'width', 0), 5)) for m in o.modifiers))
        if sig not in cache:
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.name = o.data.name+' web'
            if o.type != 'MESH': me.set_sharp_from_angle(angle=.9)
            me.calc_loop_triangles(); cache[sig] = (me, len(me.loop_triangles))
        o['_m'] = cache[sig][0].name; T += cache[sig][1]
    for o in drop: bpy.data.objects.remove(o)
    for o in todo:
        o.animation_data_clear(); o.location = loc[o]
        if 'ghost' in o or 'kin' in o: o.scale = (1, 1, 1)
        if 'fx' in o or 'wire' in o: o.hide_render = o.hide_viewport = False
        if o.type == 'EMPTY': continue
        me = bpy.data.meshes[o['_m']]; del o['_m']
        if o.type == 'MESH': o.modifiers.clear(); o.data = me
        else:
            n = bpy.data.objects.new('tmp', me); [c.objects.link(n) for c in o.users_collection]; n.parent = o.parent; n.location = loc[o]; n.rotation_mode = o.rotation_mode; n.rotation_euler = o.rotation_euler; n.rotation_quaternion = o.rotation_quaternion
            for k in ('label', 'note', 'part', 'wire'):
                if k in o: n[k] = o[k]
            nm = o.name; bpy.data.objects.remove(o); n.name = nm
    tris[S.name] = T
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_extras=True, export_animations=False, export_apply=False, export_cameras=False, export_lights=False, export_yup=True, use_active_scene=False, export_image_format='AUTO')
print('triangles per scene', tris, 'unique', sum(t for _, t in cache.values()), 'GLB MB', os.path.getsize(out)/1e6)
