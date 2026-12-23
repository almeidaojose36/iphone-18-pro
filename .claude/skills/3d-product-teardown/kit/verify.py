"""python verify.py outdir : opens every .blend, checks that its groups move when exploded and that images are packed"""
import bpy, glob, sys
bad = 0
for p in sorted(glob.glob(sys.argv[1]+'/components/*.blend')+glob.glob(sys.argv[1]+'/*.blend')):
    bpy.ops.wm.open_mainfile(filepath=p)
    for S in bpy.data.scenes:
        bpy.context.window.scene = S; g = [o for o in S.objects if 'grp' in o or 'asm' in o]; S.frame_set(1); a = {o: o.location.copy() for o in g}; S.frame_set(130); n = sum((o.location-a[o]).length > .01 for o in g); m = sum(not i.packed_file and i.source == 'FILE' for i in bpy.data.images); bad += not n or m > 0; S.frame_set(1)
        print('CHECK', p.split('/')[-1], '|', S.name, '| groups moving', n, '| unpacked images', m)
print('VERIFY', 'FAILED' if bad else 'ok'); sys.exit(bool(bad))
