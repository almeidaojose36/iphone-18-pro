"""python check_sides.py model.blend : the car must have the same amount of outer surface on its left and right, part by part and as seen from each side"""
import bpy, sys, numpy as np
from mathutils import Vector; from mathutils.bvhtree import BVHTree
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); S = next(x for x in bpy.data.scenes if x.get('key') == 'ALL'); bpy.context.window.scene = S; S.frame_set(1); S.view_layers[0].update()
def comp(o):
    while o:
        if 'comp' in o.keys(): return o['comp']
        o = o.parent
V, F, bad = [], [], 0
for o in S.objects:
    if o.type != 'MESH' or comp(o) not in ('BODY', 'DOORL', 'DOORR'): continue
    M = o.matrix_world; n = len(V); V += [M @ v.co for v in o.data.vertices]; F += [[n+i for i in p.vertices] for p in o.data.polygons]
    a = np.array([p.area for p in o.data.polygons]); x = np.array([(M @ p.center).x for p in o.data.polygons]); l, r = a[x > 0].sum(), a[x < 0].sum()
    if comp(o) == 'BODY' and 'Emblem' not in o.name and min(l, r) > .02*max(l, r) and abs(l-r) > .05*max(l, r): print(f'UNEVEN {o.name}: left {l:.0f}, right {r:.0f} cm2'); bad += 1
T = BVHTree.FromPolygons(V, F); miss = 0; tot = 0
for y in range(-245, 246, 3):
    for z in range(24, 150, 3):
        h = [T.ray_cast(Vector((k*300, y, z)), Vector((-k, 0, 0))) for k in (1, -1)]; d = [300-q[3] if q[0] else -999 for q in h]; tot += 1
        if abs(d[0]-d[1]) > 3: miss += 1
print(f'SIDES {"ok" if not bad and miss < tot*.01 else "FAIL"}: {miss} of {tot} sight lines differ, {bad} uneven parts'); sys.exit(bool(bad or miss >= tot*.01))
