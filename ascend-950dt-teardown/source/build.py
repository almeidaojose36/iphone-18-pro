"""python build.py <out> [KEYS] : builds everything. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at
import studio as st
from chip import chip; from drawer import drawer, OUTER; from cabinet import cabinet, drawer_z, DRAWER_Y
reset(); P = Project('Atlas 950 compute cabinet', 'ascend_950dt'); materials(); lights(st)
CB = P.add(cabinet(), (-.55, -1, .32), (-.8, -1, .5)); DR = P.add(drawer(chip_ := chip()), (-.55, -1, .55), (-.62, -1, .42)); CH = P.add(chip_, (-.5, -1, .85), (-.75, -1, .55))
P.place(CB, 'Cabinet', at(None, 0, 0, 0), split={g: (o['mm'], *o['win']) for g, o in CB.groups.items() if any(o['mm'])}, note='Frame, doors, cooling pipes and power bar.')
HID = ('Lid ribs', 'Lid latches', 'Lid screws', 'Rear screws')     # covered by the drawer above
inner = [o['label'] for o in DR.objs if o['label'] not in OUTER or o['label'] in HID]
under = [o['label'] for o in DR.objs if o['label'] in ('Module sockets', 'Socket contacts', 'Board screws') or (o['label'].startswith('Accelerator ') and not o['label'].endswith(('Front frame', 'Module circuit board', 'Power inductors', 'Large ceramic capacitors', 'supply pipe', 'return pipe')))]   # out of sight below the cold plates
for i in range(8):
    kw = dict(skip=inner if i else under); fw = (0, -880, 0)
    if i == 0: kw['split'] = {g: ((0, -880, 300 if g == 'Lid' else 0), .12, .8) for g in DR.groups}
    P.place(DR, f'Compute drawer {i+1}', at(None, 0, DRAWER_Y, drawer_z(i)), fw if i else (0, 0, 0), .12, .8, 'Eight accelerators and two CPUs in every drawer.', **kw)
P.view['ALL'] = ((-.55, -1, .32), (-.8, -1, .5)); P.save(sys.argv[1])
