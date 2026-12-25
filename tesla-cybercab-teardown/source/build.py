"""python build.py <out> : builds the whole car. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at, frame
import studio as st
from photo import lights
from body import body, hatch, HP; from door import door, doorr, DP, DAX, DANG; from cabin import cabin; from drive import drive; from battery import battery; from wheel import wheel, wheelf; import extras as X_, trunk as T_
reset(); P = Project('Tesla Cybercab', 'tesla_cybercab'); materials(); lights(st)
Q3 = (.72, -1, .42); BD = P.add(body(), Q3, (.95, -1, .4)); DL = P.add(door(), (1, -.55, .18), (.55, -1, .3)); HT = P.add(hatch(), (.5, 1, .45), (.95, .8, .35)); CB = P.add(cabin(), (.72, -1, .55), (.95, -1, .45)); DV = P.add(drive(), (.7, -1, .6), (.75, -1, .5)); BT = P.add(battery(), (.6, -1, .7), (.75, -1, .42)); WR = P.add(wheel(), (1, -.7, .25), (.6, -1, .3)); WF = P.add(wheelf(), (1, -.7, .25), (.6, -1, .3)); DR_ = P.add(doorr(), (-1, -.55, .18), (-.55, -1, .3))
BN = P.add(X_.bonnet(), (.55, -1, -.35), (.75, -1, .4)); SA, SB = [P.add(q, (1, -.5, .3)) for q in X_.strut_parts()]; HA, HB = [P.add(q, (1, .5, .3)) for q in T_.struts()]; FLP = P.add(X_.flap(), (1, .5, .3)); CUT = P.add(X_.cutpanel(), (1, .3, .2))
UP, MID, LOW_ = 2480, 1330, 620                                    # how high the three upper layers lift, following the exploded photo
P._assembly()
for k in ('doors', 'hatch', 'hood', 'port', 'cutaway'): P.ctrl[k] = 0.; P.ctrl.id_properties_ui(k).update(min=0., max=1., soft_min=0., soft_max=1., description='0 = closed, 1 = open')
b = P.place(BD, 'Exterior body', at(None, 0, 0, 0), (0, 0, UP), .0, .7, 'Painted panels, glass, lights and bumpers.')[0]; b['shell'] = 1
for c, nm, x, s_ in ((DL, 'Left door', DP[0], 1), (DR_, 'Right door', -DP[0], -1)):
    a = P.place(c, nm, at(None, x, DP[1], DP[2]), (0, 0, UP), .0, .7, 'Butterfly door: swings out and up on one hinge.', skip=('Window regulator', 'Side-impact beams', 'Door actuator'))[0]; hinge(a, P.ctrl, (DAX[0], DAX[1]*s_, DAX[2]*s_), math.degrees(DANG), 'doors', (.3, .85), 'doors'); a['shell'] = 1; a['comp'] = 'DOOR'
a = P.place(HT, 'Rear hatch', at(None, *HP), (0, 0, UP), .0, .7, 'Lifts the whole tail, light strip included.')[0]; hinge(a, P.ctrl, (1, 0, 0), T_.HATCH_ANG, 'hatch', (.35, .9), 'hatch'); a['shell'] = 1
ht = a
for i, (k, c, r_) in enumerate(((1, HA, 0), (1, HB, 1), (-1, HA, 0), (-1, HB, 1))): a = P.place(c, f'Hatch strut {i+1}', at(None, k*545, *(T_.BP if r_ else T_.BL)), (0, 0, UP), .0, .7, 'Powered strut that lifts the hatch.')[0]; T_.strut_drive(a, ht, r_, UP, (0, .7), P.ctrl); a['comp'] = 'HATCH'
hd = P.place(BN, 'Hood', at(None, *X_.HH), (0, 0, UP), .0, .7, 'Opens from the nose. The engine bay is underneath.')[0]; hinge(hd, P.ctrl, (1, 0, 0), X_.HANG, 'hood', (2, 3), 'hood'); hd['shell'] = 1
for i, (k, c, r_) in enumerate(((1, SA, 0), (1, SB, 1), (-1, SA, 0), (-1, SB, 1))): a = P.place(c, f'Hood strut {i+1}', at(None, k*X_.HX, *(X_.HP_ if r_ else X_.HL_)), (0, 0, UP), .0, .7, 'Gas strut that holds the hood up.')[0]; X_.strut_drive(a, hd, r_, UP, (0, .7), P.ctrl); a['comp'] = 'BONNET'
a = P.place(FLP, 'Charge flap', at(None, *X_.FP), (0, 0, UP), .0, .7, 'Painted door over the charging socket.')[0]; hinge(a, P.ctrl, (0, 0, 1), X_.FANG, 'port', (2, 3), 'port'); a['shell'] = 1; a['comp'] = 'BODY'
a, new, _ = P.place(CUT, 'Side panel section', at(None, *X_.cp(780, 700)), (0, 0, UP), .0, .7, 'Lifts away to show the charging cables.'); a['shell'] = 1; a['comp'] = 'BODY'; a['open'] = 'cutaway'; a['slide'] = [320., 0., 0.]; a['hwin'] = [2., 3.]
def cdrive(ob, path, i, ex):
    d = (ob.driver_add(path, i) if i is not None else ob.driver_add(path)).driver; d.type = 'SCRIPTED'; v = d.variables.new(); v.name = 'o'; v.targets[0].id = P.ctrl; v.targets[0].data_path = '["cutaway"]'; d.expression = ex
cdrive(a, 'location', 0, f'({X_.cp(780, 700).x:.2f}+320*o)*{U}')
for o in new.values():
    if o.type == 'MESH': [cdrive(o, p, None, 'o > .98') for p in ('hide_render', 'hide_viewport')]
extra = {'Roof frame and headlining': (0, 0, UP), 'Cooling pack': (0, -560, MID), 'Seats': (0, 0, MID), 'Cargo tub': (0, 0, MID)}
P.place(CB, 'Cabin and body structure', at(None, 0, 0, 0), split={g: (extra.get(g, (0, 0, MID)), .0 if g.startswith('Roof') else .08, .7 if g.startswith('Roof') else .76) for g in CB.groups}, note='Black steel frame with seats, screen and cargo tub.')
P.place(DV, 'Drive unit and suspension', at(None, 0, 0, 0), (0, 0, LOW_), .2, .85, 'Front motor, both axles, steering, cables and pipes.', skip=('Stator windings', 'Rotor', 'Motor pinion', 'Middle gear', 'Final gear and differential', 'Inverter board', 'Power switches', 'Controller, film capacitors and choke', 'Small parts and solder', 'Inverter chip markings'))
P.place(BT, 'Battery and charging pad', at(None, 0, 0, 0), (0, 0, 0), 0, 1, 'Flat battery that forms the floor of the car.', skip=('Battery cells', 'Cell terminals', 'Copper busbars', 'Cooling plate', 'Receiver coil', 'Ferrite tiles'))
TURN = frame((-1, 0, 0), (0, -1, 0), (0, 0, 1))
for c, y, z, nm in ((WF, AXF, RF, 'Front'), (WR, AXR, RR, 'Rear')):
    for s_, sd in ((1, 'left'), (-1, 'right')):
        a, new, _ = P.place(c, f'{nm} wheel, {sd}', at(None if s_ > 0 else TURN, s_*738, y, z), split={'Wheel cover': ((1050, 0, 0), .35, 1.), 'Rim': ((720, 0, 0), .35, 1.), 'Tyre': ((430, 0, 0), .35, 1.), 'Hub': ((150, 0, 0), .35, 1.)}, note='Tyre, rim and gold cover.'); a['comp'] = 'WHEEL'
P.view['ALL'] = (Q3, (.95, -1, .34)); P.save(sys.argv[1])
