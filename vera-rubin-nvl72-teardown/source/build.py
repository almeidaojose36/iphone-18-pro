"""python build.py <out> [KEYS] : builds everything. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at
import studio as st
from rubin import gpu; import tray as tr; import rubin as gpumod
ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None
reset(); P = Project('Vera Rubin NVL72', 'vera_rubin_nvl72'); materials(); lights(st)
GP = P.add(gpu(), (-.5, -1, .85), (-.75, -1, .55)); TR = P.add(tr.tray(GP), (-.62, -1, .75), (-.62, -1, .6))
if ONLY and ONLY[0] == 'TRAY': P.save(sys.argv[1]); sys.exit()
from switch import switch, bezel; import switch as sw; import rack as rk
SW = P.add(switch(), (-.62, -1, .75), (-.62, -1, .6)); RK = P.add(rk.rack(), (.55, -1, .32), (1.05, -1, .4)); SR, SL, BZ = P.add(rk.side(True), (.8, -1, .3)), P.add(rk.side(False), (-.8, -1, .3)), P.add(bezel(), (-.5, -1, .4))
# ================= the whole rack
P.place(RK, 'Rack', at(None, 0, 0, 0), split={g: (o['mm'], *o['win']) for g, o in RK.groups.items() if any(o['mm']) and g != 'Power shelves'}, note='Frame, power, coolant pipes and copper spine.')
for c, nm, sx in ((SR, 'Right side covers', 1), (SL, 'Left side covers', -1)):
    a = P.place(c, nm, at(None, 0, 0, 0), note='Two lift-off covers.')[0]; P.ctrl['covers'] = 0.; P.ctrl.id_properties_ui('covers').update(min=0., max=1., description='1 = side covers off')
    a['open'] = 'covers'; a['hwin'] = [0., .25]; a['slide'] = [sx*420., 0., 0.]
    a.driver_remove('location')
    for path, i, ex in [('location', 0, f'{sx*42}*smoothstep(0,1,max(o,smoothstep(0,.25,e)))')]+[('scale', i, '.0001 if max(o,smoothstep(0,.25,e)) > .98 else 1') for i in range(3)]:
        d = a.driver_add(path, i).driver; d.type = 'SCRIPTED'
        for n, p in (('e', 'explode'), ('o', 'covers')): v = d.variables.new(); v.name = n; v.targets[0].id = P.ctrl; v.targets[0].data_path = f'["{p}"]'
        d.expression = ex
PULL = {0: 640, 5: 640, 13: 640, 20: 640, 25: 640}; TL = [o['label'] for o in TR.objs]; SL_ = [o['label'] for o in SW.objs]; lid = [o['label'] for o in TR.objs if o.parent['label'] == 'Lid']
closed = lambda c, keep: [o['label'] for o in c.objs if o['label'] not in keep and o.parent['label'] != 'Rear connections']
hid = [l for l in TL if l in tr.FRONT or l in lid or l in tr.UNDER or l in ('Drive contacts and lights', 'Memory markings', 'Chip markings', 'Small parts and screws', 'Gold contacts', 'Drive bay', 'Header pins', 'Rear brackets', 'Copper link blocks') or (l.startswith('GPU ') and ': ' in l and l.split(': ')[1] in gpumod.HIDDEN+('Controllers and small parts', 'Board connectors', 'Chip markings', 'Power stages', 'Gold frame', 'Power inductors'))]
n = {'c': 0, 's': 0}
for i in range(27):
    s_ = 9 <= i < 18; c = SW if s_ else TR; k = 's' if s_ else 'c'; n[k] += 1; off = (0, -PULL.get(i, 0), 0); m = at(None, 0, rk.TY0, rk.row(i)); w = (.15, .85)
    if i in PULL: sk = [l for l in SL_ if l in lid or l in ('Small parts', 'Gold contacts', 'Chip markings', 'Rear brackets')] if s_ else hid
    else: sk = closed(c, (sw.FRONT if s_ else ())+('Chassis walls', 'Side slides'))+['Gold contacts', 'NVLink connectors', 'Copper power clips', 'Rear brackets']
    P.place(c, f'{"Switch" if s_ else "Compute"} tray {n[k]}', m, off, *w, 'Links the GPUs of all trays together.' if s_ else 'Four Rubin GPUs and two Vera CPUs.', skip=sk)
    if not s_: P.place(BZ, f'Compute bezel {n[k]}', m, off, *w, 'Champagne front panel.')
P.view['ALL'] = ((.62, -1, .3), (1.05, -1, .38)); P.save(sys.argv[1])
