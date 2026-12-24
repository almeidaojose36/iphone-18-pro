"""python build.py <out> : builds the whole car. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at, frame
import studio as st
from photo import lights
from body import body, hatch, HP; from door import door, doorr, DP, DAX, DANG; from cabin import cabin; from drive import drive; from battery import battery; from wheel import wheel, wheelf
reset(); P = Project('Tesla Cybercab', 'tesla_cybercab'); materials(); lights(st)
Q3 = (.72, -1, .42); BD = P.add(body(), Q3, (.95, -1, .4)); DL = P.add(door(), (1, -.55, .18), (.55, -1, .3)); HT = P.add(hatch(), (.5, 1, .45), (.95, .8, .35)); CB = P.add(cabin(), (.72, -1, .55), (.95, -1, .45)); DV = P.add(drive(), (.7, -1, .6), (.75, -1, .5)); BT = P.add(battery(), (.6, -1, .7), (.75, -1, .42)); WR = P.add(wheel(), (1, -.7, .25), (.6, -1, .3)); WF = P.add(wheelf(), (1, -.7, .25), (.6, -1, .3)); DR_ = P.add(doorr(), (-1, -.55, .18), (-.55, -1, .3))
UP, MID, LOW_ = 2480, 1330, 620                                    # how high the three upper layers lift, following the exploded photo
P._assembly()
for k in ('doors', 'hatch'): P.ctrl[k] = 0.; P.ctrl.id_properties_ui(k).update(min=0., max=1., soft_min=0., soft_max=1., description='0 = closed, 1 = open')
b = P.place(BD, 'Exterior body', at(None, 0, 0, 0), (0, 0, UP), .0, .7, 'Painted panels, glass, lights and bumpers.')[0]; b['shell'] = 1
for c, nm, x, s_ in ((DL, 'Left door', DP[0], 1), (DR_, 'Right door', -DP[0], -1)):
    a = P.place(c, nm, at(None, x, DP[1], DP[2]), (0, 0, UP), .0, .7, 'Butterfly door: swings out and up on one hinge.', skip=('Window regulator', 'Side-impact beams', 'Door actuator'))[0]; hinge(a, P.ctrl, (DAX[0], DAX[1]*s_, DAX[2]*s_), math.degrees(DANG), 'doors', (.3, .85), 'doors'); a['shell'] = 1; a['comp'] = 'DOOR'
a = P.place(HT, 'Rear hatch', at(None, *HP), (0, 0, UP), .0, .7, 'Lifts the whole tail, light strip included.')[0]; hinge(a, P.ctrl, (1, 0, 0), 68, 'hatch', (.35, .9), 'hatch'); a['shell'] = 1
extra = {'Roof frame and headlining': (0, 0, UP), 'Cooling pack': (0, -560, MID), 'Seats': (0, 0, MID), 'Cargo tub': (0, 0, MID)}
P.place(CB, 'Cabin and body structure', at(None, 0, 0, 0), split={g: (extra.get(g, (0, 0, MID)), .0 if g.startswith('Roof') else .08, .7 if g.startswith('Roof') else .76) for g in CB.groups}, note='Black steel frame with seats, screen and cargo tub.')
P.place(DV, 'Drive unit and suspension', at(None, 0, 0, 0), (0, 0, LOW_), .2, .85, 'Front motor, both axles, steering, cables and pipes.', skip=('Stator windings', 'Rotor', 'Motor pinion', 'Middle gear', 'Final gear and differential', 'Inverter board', 'Power switches', 'Controller, film capacitors and choke', 'Small parts and solder', 'Inverter chip markings'))
P.place(BT, 'Battery and charging pad', at(None, 0, 0, 0), (0, 0, 0), 0, 1, 'Flat battery that forms the floor of the car.', skip=('Battery cells', 'Cell terminals', 'Copper busbars', 'Cooling plate', 'Receiver coil', 'Ferrite tiles'))
TURN = frame((-1, 0, 0), (0, -1, 0), (0, 0, 1))
for c, y, z, nm in ((WF, AXF, RF, 'Front'), (WR, AXR, RR, 'Rear')):
    for s_, sd in ((1, 'left'), (-1, 'right')):
        a, new, _ = P.place(c, f'{nm} wheel, {sd}', at(None if s_ > 0 else TURN, s_*738, y, z), split={'Wheel cover': ((1050, 0, 0), .35, 1.), 'Rim': ((720, 0, 0), .35, 1.), 'Tyre': ((430, 0, 0), .35, 1.), 'Hub': ((150, 0, 0), .35, 1.)}, note='Tyre, rim and gold cover.'); a['comp'] = 'WHEEL'
P.view['ALL'] = (Q3, (.95, -1, .34)); P.save(sys.argv[1])
