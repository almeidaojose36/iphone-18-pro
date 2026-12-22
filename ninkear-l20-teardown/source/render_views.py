"""Render stills from the .blend:  python render_views.py model.blend outdir width samples "Front,Exploded,..." """
import bpy, sys, os
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); S = bpy.context.scene
out, w, s, views = os.path.abspath(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(',')
S.cycles.samples = s; S.cycles.device = 'CPU'
for v in views:
    e = v.startswith('Exploded'); o = v in ('Front', 'Back', 'Left', 'Right', 'Top')
    S.render.resolution_x = w; S.render.resolution_y = int(w*(1.25 if e else 1 if o else .75))
    S.camera = bpy.data.objects['CAM '+v]; S.frame_set(130 if e else 1)
    S.render.filepath = f"{out}/{v.lower().replace('-', '_')}.png"; bpy.ops.render.render(write_still=True)
