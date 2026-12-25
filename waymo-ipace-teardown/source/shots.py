"""python shots.py model.blend out width samples name[,name] : motor bay, boot, cabin, passenger screen, roof sensors, underside"""
import bpy, sys; from mathutils import Vector, Matrix; from math import radians
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); S = next(x for x in bpy.data.scenes if x.get('key') == 'ALL'); bpy.context.window.scene = S; c = next(o for o in bpy.data.objects if 'hatch' in o.keys()); W = int(sys.argv[3])
# name: direction, target (cm), distance, lens, open parts, roll, interior light
V = {'motor_bay': ((.45, -1, .78), (0, -112, 104), 760, 60, ['hood'], 0, 0), 'boot_computers': ((-.42, 1, .36), (0, 175, 92), 720, 60, ['hatch'], 0, 0), 'roof_sensors': ((.7, -1, .38), (0, 20, 176), 470, 60, [], 0, 0), 'underside': ((.75, -.62, -.95), (0, 0, 60), 960, 60, [], -22, 0),
     'dashboard': ((-.42, 1, .5), (16, -78, 82), 118, 24, ['doors'], 0, 1), 'passenger_screen': ((0, 1, .28), (0, 6, 92), 98, 21, ['doors'], 0, 1), 'doors_open': ((1, -.62, .3), (0, 0, 78), 1080, 60, ['doors'], 0, 1)}
for i, (x, y, z, e) in enumerate(((0, -20, 132, 1.3e5), (0, 70, 132, 1.3e5))): l = bpy.data.lights.new(f'cabin {i}', 'AREA'); l.energy = e; l.size = 60; o = bpy.data.objects.new(f'cabin {i}', l); o.location = (x, y, z); o['cab'] = 1; o.visible_camera = False; S.collection.objects.link(o)
for n in sys.argv[5].split(','):
    d, t, dist, lens, op, roll, cab = V[n]
    for k in ('doors', 'hood', 'hatch'): c[k] = 1. if k in op else 0.
    c.update_tag(); S.frame_set(1); S.view_layers[0].update(); cd = bpy.data.cameras.new(n); cd.lens = lens; cd.clip_end = 20000; o = bpy.data.objects.new(n, cd); S.collection.objects.link(o); v = Vector(d).normalized(); o.location = Vector(t)+v*dist; o.rotation_euler = ((-v).to_track_quat('-Z', 'Y').to_matrix() @ Matrix.Rotation(radians(roll), 3, 'Z')).to_euler(); S.camera = o; low = v.z < 0
    for q in S.objects:
        if q.get('floor'): q.hide_render = low or q.get('when', 'closed') != 'closed'
        elif q.get('under'): q.hide_render = not low
        elif q.get('cab'): q.hide_render = not cab
    S.cycles.device = 'CPU'; S.cycles.samples = int(sys.argv[4]); S.render.resolution_x = W; S.render.resolution_y = int(W*.75); S.render.filepath = f'{sys.argv[2]}/{n}.png'; bpy.ops.render.render(write_still=True, scene=S.name)
