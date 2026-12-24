"""Stills:  python render.py model.blend outdir width samples "ALL:Three-quarter,GPU:Exploded" """
import bpy, sys, os
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(sys.argv[1])); out, w, s = os.path.abspath(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); os.makedirs(out, exist_ok=True)
for j in sys.argv[5].split(','):
    k, v = j.split(':'); S = next(x for x in bpy.data.scenes if x.get('key') == k); bpy.context.window.scene = S
    S.camera = next(o for o in S.objects if o.get('view') == v); S.frame_set(130 if v == 'Exploded' else 1); S.cycles.samples = s; S.view_layers[0].update(); below = any(S.camera.matrix_world.translation.z < o.location.z for o in S.objects if o.get('floor')); [setattr(o, 'hide_render', (below or o.get('when', 'closed') != ('exploded' if v == 'Exploded' else 'closed')) if o.get('floor') else not below) for o in S.objects if o.get('floor') or o.get('under')]; S.cycles.device = 'CPU'
    S.render.resolution_x = w; S.render.resolution_y = int(w*.75); S.render.filepath = f"{out}/{k.lower()}_{v.lower().replace('-', '_')}.png"
    bpy.ops.render.render(write_still=True, scene=S.name)
