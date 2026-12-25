"""python shots.py model.blend outdir width samples name[,name]     views are listed in V below"""
import bpy, sys, os; from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); out, W, N = os.path.abspath(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
S = next(x for x in bpy.data.scenes if x.get('key') == 'ALL'); bpy.context.window.scene = S; c = next(o for o in S.objects if 'doors' in o.keys() and 'explode' in o.keys())
# name: direction to the camera, target (cm), distance (cm), lens (mm), frame (1 closed, 130 exploded), sliders at 1
V = {'three_quarter': ((.72, -1, .42), (0, 0, 72), 1020, 60, 1, ()), 'front': ((0, -1, .05), (0, 0, 80), 900, 80, 1, ()), 'side': ((1, 0, .02), (0, 0, 74), 1230, 80, 1, ()), 'back': ((0, 1, .1), (0, 0, 80), 900, 80, 1, ()), 'top': ((0, -.001, 1), (0, 0, 80), 1300, 60, 1, ()),
     'side_right': ((-1, 0, .02), (0, 0, 74), 1230, 80, 1, ()),
     'exploded': ((.95, -1, .3), (0, 0, 308), 1830, 60, 130, ()), 'doors_open': ((1, -1, .42), (0, 0, 100), 960, 60, 1, ('doors',)), 'cockpit': ((1, .38, .26), (20, 0, 104), 330, 42, 1, ('doors',)), 'driver_view': ((0, 1, .3), (12, -36, 107), 74, 20, 1, ('doors',)),
     'underside': ((.75, -.62, -.8), (0, 0, 60), 1060, 60, 1, ()), 'in_flight': ((-1, -.35, .2), (0, 0, 155), 1080, 60, 1, ('cruise',))}
l = bpy.data.lights.new('cabin fill', 'AREA'); l.energy = 9e4; l.size = 70; cab = bpy.data.objects.new('cabin fill', l); cab.location = (0, 25, 145); cab.visible_camera = False; S.collection.objects.link(cab)
S.cycles.device = 'CPU'; S.cycles.samples = N; S.render.resolution_x = W; S.render.resolution_y = int(W*.75)
for n in sys.argv[5].split(','):
    d, t, D, L, fr, on = V[n]; v = Vector(d).normalized()
    for k in ('doors', 'cruise'): c[k] = 1. if k in on else 0.
    c.update_tag(); S.frame_set(fr); S.view_layers[0].update()
    cd = bpy.data.cameras.new(n); cd.lens = L; cd.clip_end = 20000; cd.clip_start = 1; o = bpy.data.objects.new(n, cd); S.collection.objects.link(o); o.location = Vector(t)+v*D; o.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler(); S.camera = o; low = v.z < 0
    for q in S.objects:
        if q.get('floor'): q.hide_render = low or q.get('when', 'closed') != ('closed' if fr < 60 else 'exploded')
        elif q.get('under'): q.hide_render = not low
    cab.hide_render = 'doors' not in on; S.render.filepath = f'{out}/{n}.png'; bpy.ops.render.render(write_still=True, scene=S.name)
