"""python build.py <out> [KEYS] : builds everything. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this). KEYS (e.g. FAN,PSU) builds only those components, for quick tests."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at
import studio as st, shell as sh
from chip import chip; from fan import fan; from drive import drive; from front import front; from rear import rear; from netmod import netmod; from psu import psu; from npu import npu; from cpu import cpu
ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None; want = lambda k: ONLY is None or k in ONLY
reset(); P = Project('Huawei Atlas 650E', 'huawei_atlas_650e'); materials(); lights(st)
V = (.62, -1, .42); X = (.62, -1, .4)
if ONLY:
    mk = dict(FAN=fan, DRIVE=drive, NET=netmod, PSU=psu, CPU=cpu, CHIP=chip, BASE=sh.base, LID=sh.lid, SIDEL=lambda: sh.side(-1), SIDER=lambda: sh.side(1), DECK=lambda: npu(chip()), FRONT=lambda: front(fan(), drive()), REAR=lambda: rear(fan()))
    for k in ONLY: P.add(mk[k](), (-.62, -1, .5) if k in ('PSU', 'SIDEL') else V)
    P.save(sys.argv[1]); sys.exit()
FN = P.add(fan(), (.62, -1, .4), (.95, -1, .4)); DV = P.add(drive(), (.62, -1, .6)); CH = P.add(chip(), (.6, -1, .6), (.6, -1, .4))
FR_ = P.add(front(FN, DV), V, (.9, -1, .4)); DK = P.add(npu(CH), V, X); CP = P.add(cpu(), V, X); NT = P.add(netmod(), (.5, -1, .6), (.5, -1, .55)); PS = P.add(psu(), (-.75, -1, .4), (-.95, -1, .45)); RR = P.add(rear(FN), V, (.9, -1, .4))
BS, SR, SL, LD = P.add(sh.base(), (.62, -1, .75)), P.add(sh.side(1), (.8, -1, .35)), P.add(sh.side(-1), (-.8, -1, .35)), P.add(sh.lid(), (.5, -1, .9))
# ================= the whole server
def moves(c): return {g: (o['mm'], *o['win']) for g, o in c.groups.items() if any(o['mm'])}
def joined(c, off, win, extra={}):
    """layers of a component that move together by `off`, some of them further by `extra`: {group: offset}"""
    return {g: (tuple(p+q for p, q in zip(off, extra.get(g, (0, 0, 0)))), *win) for g in c.groups}
def off_button(a, off, win, vec, prop, text):
    """the part follows the explosion, and its own button slides it away and hides it"""
    if prop not in P.ctrl: P.ctrl[prop] = 0.; P.ctrl.id_properties_ui(prop).update(min=0., max=1., description=text)
    a['open'] = prop; a['hwin'] = [2., 3.]; a['slide'] = [float(v) for v in vec]; base = [v for v in a.location]; a.driver_remove('location')
    for path, i, ex in [('location', i, f'{base[i]:.4f}+{off[i]*U:.4f}*smoothstep({win[0]},{win[1]},e)+{vec[i]*U:.4f}*smoothstep(0,1,o)') for i in range(3)]+[('scale', i, '.0001 if o > .98 else 1') for i in range(3)]:
        d = a.driver_add(path, i).driver; d.type = 'SCRIPTED'
        for n, p in (('e', 'explode'), ('o', prop)): v = d.variables.new(); v.name = n; v.targets[0].id = P.ctrl; v.targets[0].data_path = f'["{p}"]'
        d.expression = ex
P.place(BS, 'Chassis', at(None, 0, 0, 0), note='Tray, rails, power backplane and bus bars.', split=joined(BS, (0, 0, 0), (0, 1)))
hidden_fan = lambda c: [o['label'] for o in c.objs if o['label'].split(': ')[-1] in ('Front motor coils', 'Rear motor coils', 'Front motor board', 'Rear motor board', 'Drive circuit board', 'Flash memory and controller', 'Chip markings', 'Drive label', 'Wire guard', 'Blind-mate connector')]
P.place(FR_, 'Front panel', at(None, 0, 0, 0), (0, 0, 0), .1, .7, 'Fans, drives and air doors.', skip=hidden_fan(FR_), split=joined(FR_, (0, -430, 0), (.1, .8), {'Upper air door': (0, -190, 0), 'Lower air door': (0, -190, 0)}))
P.place(RR, 'Rear frame and fans', at(TURN, 0, 0, 0), (0, 400, 0), .1, .8, 'Twelve fans pull the warm air out.', skip=hidden_fan(RR))
for i, p in enumerate((288, 378.5, 469, 559, 648.5, 737.5)):
    P.place(PS, f'Power supply {i+1}', at(TURN, -FX(p), YR-1, FZ(818)), (0, 190, 0), .15, .8, 'Any one can be swapped while the server runs.', skip=('Controllers and small parts', 'Chip markings', 'Power board', 'Label', 'Mains filter and power coils', 'Main transformer', 'Switch heatsinks', 'Capacitors and relay'))
for i, p in enumerate((608.5, 664.5)):
    P.place(NT, f'Network module {i+1}', at(TURN, 0, YR-1, FZ(p)), (0, 300, 0), .2, .85, 'Twenty optical ports and the service ports.', skip=('Chip markings', 'Power coils', 'Network chips and small parts', 'Network heatsinks'))
P.place(CP, 'Processor board', at(None, 0, -80, -278), (0, 0, 0), .15, .85, 'Two processors, memory and expansion cards.', split=joined(CP, (0, 0, 330), (.15, .85), {'Processor coolers': (0, 0, 60)}), skip=('Socket contacts',))
under = [o['label'] for o in DK.objs if o['label'].split(': ')[-1] in ('Substrate capacitors', 'Power stages and small parts', 'Mounting bushes', 'Edge contacts')]
dk = P.place(DK, 'Accelerator deck', at(None, 0, -30, 46), (0, 0, 0), .1, .8, 'Eight Ascend 950DT modules under copper towers.', split=joined(DK, (0, 0, 370), (.05, .8), {'Air coolers': (0, 0, 200), 'Accelerator modules': (0, 0, 70)}), skip=['Socket contacts']+under)[1]
for g in DK.groups.values(): off_button(dk[g], tuple(dk[g]['mm']), tuple(dk[g]['win']), (0, 0, 420), 'deck', '1 = accelerator deck lifted out')
for c, nm, off, win, vec, prop, t in ((LD, 'Top cover', (0, 0, 640), (0, .7), (0, 0, 420), 'lid', '1 = top cover off'), (SR, 'Right side panel', (430, 0, 0), (0, .6), (420, 0, 0), 'sides', '1 = side panels off'), (SL, 'Left side panel', (-430, 0, 0), (0, .6), (-420, 0, 0), 'sides', '1 = side panels off')):
    a = P.place(c, nm, at(None, 0, 0, 0), off, *win, 'Lift-off cover.' if prop == 'lid' else 'Side panel with rail and lift handles.')[0]; off_button(a, off, win, vec, prop, t)
P.view['ALL'] = (V, (.72, -1, .42)); P.save(sys.argv[1])
