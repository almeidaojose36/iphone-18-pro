"""python shots.py model.blend out width samples name[,name] : the three photo angles"""
import bpy,sys; from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); S=next(x for x in bpy.data.scenes if x.get('key')=='ALL'); bpy.context.window.scene=S
c=next(o for o in bpy.data.objects if 'doors' in o.keys()); W=int(sys.argv[3])
V={'all_doors_open':((.62,-1,.42),(0,-5,100),900,['doors','hatch'],0),'trunk':((-.42,1,.42),(0,165,95),620,['hatch'],0),'trunk_rear':((0,1,.17),(0,165,98),640,['hatch','doors'],0),'engine_bay':((.5,-1,.72),(0,-85,86),560,['hood'],0),'underside':((.75,-.62,-.95),(0,2,55),720,[],-22),'charge_port':((.95,.95,.55),(40,90,70),520,['port','cutaway'],0),'hood_open':((.6,-1,.5),(0,8,72),960,['hood'],0)}
for n in sys.argv[5].split(','):
    d,t,dist,op,roll=V[n]
    for k in ('doors','hatch','hood','port','cutaway'): c[k]=1. if k in op else 0.
    c.update_tag(); S.frame_set(1); S.view_layers[0].update(); cd=bpy.data.cameras.new(n); cd.lens=60; cd.clip_end=20000; o=bpy.data.objects.new(n,cd); S.collection.objects.link(o); v=Vector(d).normalized(); o.location=Vector(t)+v*dist
    from mathutils import Matrix; from math import radians
    o.rotation_euler=((-v).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(radians(roll),3,'Z')).to_euler(); S.camera=o; low=v.z<0
    for q in S.objects:
        if q.get('floor'): q.hide_render=low or q.get('when','closed')!='closed'
        elif q.get('under'): q.hide_render=not low
    S.cycles.device='CPU'; S.cycles.samples=int(sys.argv[4]); S.render.resolution_x=W; S.render.resolution_y=int(W*.75); S.render.filepath=f'{sys.argv[2]}/{n}.png'; bpy.ops.render.render(write_still=True,scene=S.name)
