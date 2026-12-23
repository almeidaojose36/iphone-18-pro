"""Render stills:  python render.py model.blend outdir width samples "PC:Three-quarter,GPU:Front,GPU:Exploded" """
import bpy, sys, os
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); out, w, s = os.path.abspath(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
KEY = {'PC': '00', 'CASE': '01', 'RAM': '02', 'GPU': '03', 'MOBO': '04', 'FAN': '05', 'AIO': '06', 'PSU': '07'}
for j in sys.argv[5].split(','):
    k, v = j.split(':'); S = next(x for x in bpy.data.scenes if x.name.startswith(KEY[k])); bpy.context.window.scene = S
    S.camera = next(o for o in S.objects if o.get('view') == v); S.frame_set(130 if v == 'Exploded' else 1); S.cycles.samples = s; S.cycles.device = 'CPU'
    S.render.resolution_x = w; S.render.resolution_y = int(w*.75); S.render.filepath = f"{out}/{k.lower()}_{v.lower().replace('-', '_')}.png"
    bpy.ops.render.render(write_still=True, scene=S.name)
