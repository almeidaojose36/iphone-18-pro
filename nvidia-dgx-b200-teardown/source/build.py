"""python build.py <out> [KEYS] : builds everything. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this). KEYS (e.g. FAN,PSU) builds only those components, for quick tests."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at
import studio as st, shell as sh, net as nt, cx7 as cx, mid as md, rear as rr, fan as fm
from gpumod import gpu; from fan import fan; from drive import drive; from front import front; from psu import psu; from deck import deck; from cpu import cpu
ONLY = sys.argv[2].split(',') if len(sys.argv) > 2 else None
reset(); P = Project('NVIDIA DGX B200', 'nvidia_dgx_b200'); materials(); lights(st); V = (.62, -1, .42); X = (.62, -1, .4)
if ONLY:
    mk = dict(FAN=fan, DRIVE=drive, OSFP=nt.osfp, NET=nt.net, CX7=cx.cx7, NIB=cx.inter, MID=md.mid, DLK=cx.cables, NIC=nt.nic, M2C=nt.m2c, IO=nt.io, PSU=psu, CPU=cpu, GPU=gpu, BASE=sh.base, LID=sh.lid, SIDEL=lambda: sh.side(-1), SIDER=lambda: sh.side(1), DECK=lambda: deck(gpu()), FRONT=lambda: front(fan(), drive()), REAR=rr.rear)
    for k in ONLY: P.add(mk[k](), (-.62, -1, .5) if k == 'SIDEL' else V)
    P.save(sys.argv[1]); sys.exit()
FN = P.add(fan(), (.62, -1, .4), (.95, -1, .4)); DV = P.add(drive(), (.62, -1, .6)); CH = P.add(gpu(), (.6, -1, .6), (.6, -1, .4))
FT = P.add(front(FN, DV), V, (.9, -1, .4)); DK = P.add(deck(CH), V, X); CP = P.add(cpu(), V, X); CX = P.add(cx.cx7(), (.5, -1, .7), (.5, -1, .5)); NB = P.add(cx.inter(), (.5, -1, .7)); MD = P.add(md.mid(), (.6, 1, .5), (.8, 1, .5)); DL = P.add(cx.cables(), (.62, -1, .8)); OP = P.add(nt.osfp(), (.5, -1, .6), (.5, -1, .5)); NT = P.add(nt.net(), (.5, -1, .7), (.5, -1, .6)); NC = P.add(nt.nic(), (.5, -1, .7), (.5, -1, .6)); M2 = P.add(nt.m2c(), (.5, -1, .7), (.5, -1, -.6)); IO = P.add(nt.io(), (.4, -1, .5)); PS = P.add(psu(), (.75, -1, .5), (.95, -1, .45)); RR = P.add(rr.rear(), V, (.9, -1, .4))
BS, SR, SL, LD = P.add(sh.base(), (.62, -1, .75)), P.add(sh.side(1), (.8, -1, .35)), P.add(sh.side(-1), (-.8, -1, .35)), P.add(sh.lid(), (.5, -1, .9))
# ================= the whole server
def joined(c, off, win, extra={}): return {g: (tuple(p+q for p, q in zip(off, extra.get(g, (0, 0, 0)))), *win) for g in c.groups}
def off_button(a, off, win, vec, prop, text):
    """the part follows the explosion, and its own button slides it away and hides it"""
    if prop not in P.ctrl: P.ctrl[prop] = 0.; P.ctrl.id_properties_ui(prop).update(min=0., max=1., description=text)
    a['open'] = prop; a['hwin'] = [2., 3.]; a['slide'] = [float(v) for v in vec]; base = [v for v in a.location]; a.driver_remove('location')
    for path, i, ex in [('location', i, f'{base[i]:.4f}+{off[i]*U:.4f}*smoothstep({win[0]},{win[1]},e)+{vec[i]*U:.4f}*smoothstep(0,1,o)') for i in range(3)]+[('scale', i, '.0001 if o > .98 else 1') for i in range(3)]:
        d = a.driver_add(path, i).driver; d.type = 'SCRIPTED'
        for n, p in (('e', 'explode'), ('o', prop)): v = d.variables.new(); v.name = n; v.targets[0].id = P.ctrl; v.targets[0].data_path = f'["{p}"]'
        d.expression = ex
last = lambda c, names: [o['label'] for o in c.objs if o['label'].split(': ')[-1] in names]
P.place(BS, 'Chassis', at(None, 0, 0, 0), note='Tray, rails, power backplane and bus bars.', split=joined(BS, (0, 0, 0), (0, 1), {'Processor tray': (0, 0, 390)}))
P.place(FT, 'Front panel', at(None, 0, 0, 0), (0, 0, 0), .1, .7, 'Champagne bezel, fans and drives.', skip=last(FT, fm.INNER+('Drive circuit board', 'Flash memory and controller', 'Chip markings', 'Drive label')), split=joined(FT, (0, -190, 0), (.1, .8), {'Gold bezel': (0, -270, 0), 'Centre bar': (0, -200, 0), 'Front drives': (0, -120, 0)}))
P.place(RR, 'Rear panel', at(TURN, 0, -4, 0), (0, 0, 0), .1, .8, 'The hot air of the GPUs leaves through the mesh.', split=joined(RR, (0, -120, 0), (.1, .8), {'Exhaust grille': (0, -140, 0)}))
for i, p in enumerate(rr.PSUX): P.place(PS, f'Power supply {i+1}', at(TURN, -FX(p), YR-.4, rr.PSUZ), (0, 640, -130), .1, .8, f'NVIDIA calls it PSU {i}. Any one can be swapped while the server runs.', skip=('Controllers and small parts', 'Chip markings', 'Power board', 'Mains filter and power coils', 'Main transformer', 'Switch heatsinks', 'Capacitors and relay', 'Supply fan blades', 'Supply fan housing'))
tray = lambda c: at(TURN, -nt.org(c)[0], YR-.8, rr.TRAYZ+nt.org(c)[1]); small = ('Chip markings', 'Power coils')
P.place(IO, 'Motherboard tray panel', at(TURN, 0, YR-.8, rr.TRAYZ), (0, 470, 0), .15, .85, 'Management ports, buttons and card slots.', skip=small)
P.place(OP, 'OSFP port module', tray(nt.OSF), (0, 470, 105), .15, .85, 'Four OSFP ports, eight 400 Gb/s links.', skip=small)
for i in (1, 2): P.place(NT, f'BlueField-3 card, slot {i}', tray(nt.SLOT[i]), (0, 470, 105), .15, .85, 'Two QSFP112 ports for storage and management.', skip=small)
P.place(NC, '100 Gb card, slot 3', tray(nt.SLOT[3]), (0, 470, 160), .15, .85, 'Two 100 Gb/s Ethernet ports.', skip=small)
P.place(M2, 'Boot drive carrier, slot 4', tray(nt.SLOT[4]), (0, 470, 160), .15, .85, 'Two M.2 drives with the operating system, under the board.')
P.place(CP, 'Processor board', at(None, 0, cx.CPUY, cx.CZ-DROP), (0, 0, 0), .15, .85, 'Two Xeon processors and 32 memory sticks.', split=joined(CP, (0, 0, 420), (.12, .85), {'Processor coolers': (0, 0, 60)}), skip=('Socket contacts',))
P.place(NB, 'Network board', at(None, 0, cx.NY, cx.CZ-DROP), (0, 0, 420), .12, .85, 'Carries the two ConnectX-7 modules.')
for i, s in ((1, 1), (0, -1)): P.place(CX, f'Network module {i}', at(None, s*cx.MX, cx.NY+cx.MZ, cx.CZ+cx.STACK-DROP), (0, 0, 0), .1, .85, f'Four ConnectX-7 chips for OSFP ports {"1 and 2" if i else "3 and 4"}.', skip=small, split=joined(CX, (0, 0, 470), (.1, .85), {'Module heatsink': (0, 0, 70), 'ConnectX-7 chips': (0, 0, 25)}))
md_ = P.place(MD, 'Midplane', at(None, 0, md.MIDY, 0), (0, 0, 0), .12, .85, 'Both trays plug into it from the rear.', split=joined(MD, (0, -40, 470), (.1, .85), {k: (0, 45, 20) for k in ('Bridge board', 'Bridge connectors')}))[1]
for k in (MD.groups['Bridge board'], MD.groups['Bridge connectors']): off_button(md_[k], tuple(md_[k]['mm']), tuple(md_[k]['win']), (0, 0, 420), 'deck', '1 = GPU deck lifted out')      # it would hide the network modules
P.place(DL, 'DensiLink cables', at(None, 0, 0, -DROP), (0, 0, 450), .12, .85, 'Four cables from the ConnectX-7 chips to the OSFP ports.')
dk = P.place(DK, 'GPU deck', at(None, 0, sh.DECKY, sh.DECKZ), (0, 0, 0), .1, .8, 'Eight B200 GPUs under their air coolers.', split=joined(DK, (0, 0, 520), (.05, .8), {'Air coolers': (0, 0, 190), 'GPU modules': (0, 0, 75), 'NVSwitch cover': (0, 0, 125)}), skip=['Socket contacts']+last(DK, ('Substrate capacitors', 'Edge contacts', 'Chip markings')))[1]
for g in DK.groups.values(): off_button(dk[g], tuple(dk[g]['mm']), tuple(dk[g]['win']), (0, 0, 420), 'deck', '1 = GPU deck lifted out')
for c, nm, off, win, vec, prop, t in ((LD, 'Top covers', (0, 0, 900), (0, .7), (0, 0, 420), 'lid', '1 = top covers off'), (SR, 'Right side wall', (0, 0, 0), (0, .6), (420, 0, 0), 'sides', '1 = side walls off'), (SL, 'Left side wall', (0, 0, 0), (0, .6), (-420, 0, 0), 'sides', '1 = side walls off')):
    a = P.place(c, nm, at(None, 0, 0, 0), off, *win, 'Three plates with tool-free latches.' if prop == 'lid' else 'Side wall with its slide rail.')[0]; off_button(a, off, win, vec, prop, t)
P.view['ALL'] = (V, (.72, -1, .42)); P.save(sys.argv[1])
