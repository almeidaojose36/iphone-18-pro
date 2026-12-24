"""python build.py <out> : builds everything. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this) and ../../ascend-950dt-teardown/source next to it."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shared import *; from studio import Project, at
import studio as st
from tray import tray, INNER; from modules import fanmod, shelf; from rack import rack, OFF
reset(); P = Project('Atlas 950 optical switch cabinet', 'atlas_950_optical_switch'); materials(); extra(); lights(st)
CB = P.add(rack(), (.62, -1, .42), (.85, -1, .5)); TR = P.add(tray(), (.55, -1, .6), (.6, -1, .5)); FN = P.add(fanmod(), (-.75, -1, .3), (-.8, -1, .3)); PW = P.add(shelf(), (.55, -1, .6), (.6, -1, .55))
P.place(CB, 'Cabinet', at(None, 0, 0, 0), split={g: (o['mm'], *o['win']) for g, o in CB.groups.items() if any(o['mm'])}, note='Frame, doors, fibre trunks and power inlets.')
HID = ('Cover screws', 'Side screws'); n = 0
for rows, nm in ((UPPER, 'upper'), (LOWER, 'lower')):
    for i, z in enumerate(rows): n += 1; P.place(TR, f'Switch tray {n}', at(None, 0, TY0, z), OFF['stack'], *OFF['sw'], 'One of 36 identical optical switch trays.', skip=() if i == 0 else INNER+HID[:1])
for sx in (-1, 1):
    for p, nm in ((300, 'upper'), (700, 'lower')): P.place(FN, f'Fan module, {"left" if sx < 0 else "right"} {nm}', at(None, sx*329, 0, Z(p)), (0, 660, 0), .15, .9, 'Four fans in a tall, narrow module beside the trays.')
for i, p in enumerate((509.6, 529.4)): P.place(PW, f'Power shelf {i+1}', at(None, 0, 6, Z(p)), (0, 880, 0), .1, .85, 'Turns mains power into low-voltage power for the trays.', skip=[o['label'] for o in PW.objs if o['label'].startswith('Unit 4 ') and o['label'].split()[2] in ('board', 'capacitors', 'filter', 'transformers', 'heatsinks')]+['Collector bars', 'Unit sockets'])
P.view['ALL'] = ((.62, -1, .42), (.85, -1, .5)); P.save(sys.argv[1])
