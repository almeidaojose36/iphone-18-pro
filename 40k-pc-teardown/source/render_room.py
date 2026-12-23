"""python render_room.py model.blend outdir size samples photo|<elevation> ..."""
import bpy, sys, os
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); S = next(s for s in bpy.data.scenes if s.name.startswith('07')); bpy.context.window.scene = S; S.cycles.device = 'CPU'
for a in sys.argv[5:]:
    w = int(sys.argv[3]); S.cycles.samples = int(sys.argv[4]); pc = next(o for o in S.objects if o.get('pc')); pc.hide_render = a != 'photo'
    S.camera = next(o for o in S.objects if (a == 'photo' and o.name.startswith('CAM Photo')) or str(o.get('elev', '')) == a); S.render.resolution_x = w; S.render.resolution_y = w if a == 'photo' else int(w*.6)
    S.render.filepath = os.path.join(os.path.abspath(sys.argv[2]), f'room_{a}.png'); bpy.ops.render.render(write_still=True, scene=S.name)
