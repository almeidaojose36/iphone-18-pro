"""python build.py <out> : builds the whole car. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at, frame, hinge
import studio as st
from photo import lights
from body import body, hatch, bonnet, HP, HH, HANG; import door as D, sensors as N, struts as K
from cabin import cabin; from compute import compute; from drive import drive; from battery import battery; from wheel import wheel
reset(); P = Project('Waymo Jaguar I-PACE', 'waymo_ipace'); materials(); lights(st); Q3 = (.72, -1, .42); BK = (.62, 1, .42)
ROOF = P.add(N.roofkit(), (.72, -1, .3), (.95, -1, .32)); PF = P.add(N.podf(), (1, -.9, .25), (1, -.7, .3)); PR = P.add(N.podr(), (.9, 1, .25), (.9, .8, .3)); BD = P.add(body(), Q3, (.95, -1, .4)); DF_ = P.add(D.doorf(), (1, -.55, .18), (.55, -1, .3)); DB_ = P.add(D.doorb(), (1, -.45, .18), (.55, -1, .3)); BN = P.add(bonnet(), (.55, -1, -.35), (.75, -1, .4)); HT = P.add(hatch(), (.5, 1, .45), (.95, .8, .35)); CB = P.add(cabin(), (.72, -1, .55), (.95, -1, .45)); CP = P.add(compute(), (.5, 1, .55), (.7, 1, .4)); DV = P.add(drive(), (.7, -1, .6), (.75, -1, .5)); BT = P.add(battery(), (.6, -1, .7), (.75, -1, .42)); WH = P.add(wheel(), (1, -.7, .25), (.6, -1, .3))
PFR = P.add(N.podfr(), (-1, -.9, .25)); PRR = P.add(N.podrr(), (-.9, 1, .25)); DFR = P.add(D.doorfr(), (-1, -.55, .18)); DBR = P.add(D.doorbr(), (-1, -.45, .18)); SA, SB = [P.add(q, (1, -.5, .3)) for q in K.hood_struts()]; TA, TB = [P.add(q, (1, -.5, .3)) for q in K.tail_struts()]
TOP, UP, MID, LOW_ = 3200, 2350, 1180, 0                          # layers, following the exploded photo
P._assembly()
for k in ('doors', 'hood', 'hatch'): P.ctrl[k] = 0.; P.ctrl.id_properties_ui(k).update(min=0., max=1., soft_min=0., soft_max=1., description='0 = closed, 1 = open')
P.place(ROOF, 'Roof sensor unit', at(None, 0, 0, 0), (0, 0, TOP), 0, .7, 'Spinning lidar, camera ring, radars and forward cameras.', skip=('Sensor hub board', 'Sensor hub board chips', 'Sensor hub board small parts', 'Sensor hub board markings', 'Cooling plate and power units', 'Lidar motor', 'Lidar head', 'Radar boards'))
for c, k, nm, off, key in ((PF, 'podf', 'Front corner sensors, left', (520, -900, UP+900), 'PODF'), (PFR, 'podfr', 'Front corner sensors, right', (-520, -300, UP+900), 'PODF'), (PR, 'podr', 'Rear corner sensors, left', (620, 600, UP+900), 'PODR'), (PRR, 'podrr', 'Rear corner sensors, right', (-620, 600, UP+900), 'PODR')): a = P.place(c, nm, at(None, *N.PLACE[k]), off, 0, .7, 'Laser, radar and camera for the corner of the car.', skip=('Radar', 'Corner lidar', 'Rear corner lidar'))[0]; a['comp'] = key
b = P.place(BD, 'Exterior body', at(None, 0, 0, 0), (0, 0, UP), 0, .7, 'Painted panels, glass, lights and bumpers.')[0]; b['shell'] = 1
for c, k, nm, sg, front in ((DF_, 'doorf', 'Front door, left', 1, 1), (DFR, 'doorfr', 'Front door, right', -1, 1), (DB_, 'doorb', 'Rear door, left', 1, 0), (DBR, 'doorbr', 'Rear door, right', -1, 0)):
    a = P.place(c, nm, at(None, *D.PLACE[k]), (0, 0, UP), 0, .7, 'Opens forwards on two hinges.', skip=('Window lift', 'Side-impact beam', 'Lock and hinges'))[0]; hinge(P, a, (0, 0, 1), -64*sg, 'doors', (2, 3)); a['shell'] = 1; a['comp'] = 'DOORF' if front else 'DOORB'
hd = P.place(BN, 'Hood', at(None, *HH), (0, 0, UP), 0, .7, 'Opens from the nose. The motor bay is underneath.')[0]; hinge(P, hd, (1, 0, 0), HANG, 'hood', (2, 3)); hd['shell'] = 1
tg = P.place(HT, 'Tailgate', at(None, *HP), (0, 0, UP), 0, .7, 'Lifts to show the driving computers.')[0]; hinge(P, tg, (1, 0, 0), K.TANG, 'hatch', (2, 3)); tg['shell'] = 1
for nm, X, A, B_, pn, H0, L, Q, ang, prop, comp in (('Hood strut', K.HX, SA, SB, hd, HH, K.HL_, K.HP_, HANG, 'hood', 'BONNET'), ('Tailgate strut', K.TX, TA, TB, tg, HP, K.TL, K.TP, K.TANG, 'hatch', 'HATCH')):
    for i, (k, c, r_) in enumerate(((1, A, 0), (1, B_, 1), (-1, A, 0), (-1, B_, 1))): a = P.place(c, f'{nm} {i+1}', at(None, k*X, *(Q if r_ else L)), (0, 0, UP), 0, .7, 'Gas strut that holds the panel up.')[0]; K.drive_(a, pn, r_, UP, (0, .7), P.ctrl, H0, L, Q, ang, prop, (2, 3)); a['comp'] = comp
P.place(CB, 'Cabin and body structure', at(None, 0, 0, 0), split={g: ((0, 0, UP) if g.startswith('Roof') else (0, 0, MID), 0 if g.startswith('Roof') else .08, .7 if g.startswith('Roof') else .76) for g in CB.groups}, note='Black steel frame with seats, dashboard and passenger screen.')
P.place(CP, 'Boot computers', at(None, 0, 0, 0), (0, 420, MID+260), .08, .76, 'The computers that drive the car.', skip=[o['label'] for o in CP.objs if 'board' in o['label'] or 'plate' in o['label'] or 'sinks' in o['label']])
P.place(DV, 'Drive units and suspension', at(None, 0, 0, 0), (0, 0, LOW_), 0, 1, 'Two motors, both axles, steering, cables and pipes.', skip=('Stator windings', 'Rotor', 'Motor pinion', 'Middle gear', 'Final gear and differential', 'Inverter board', 'Power switches', 'Controller, film capacitors and choke', 'Small parts and solder', 'Inverter chip markings'))
P.place(BT, 'Battery', at(None, 0, 0, 0), (0, 0, 0), 0, 1, 'Flat battery that forms the floor of the car.', skip=('432 pouch cells', 'Cell tabs', 'Copper busbars', 'Cooling plate'))
TURN = frame((-1, 0, 0), (0, -1, 0), (0, 0, 1))
for y, nm in ((AXF, 'Front'), (AXR, 'Rear')):
    for s_, sd in ((1, 'left'), (-1, 'right')): a = P.place(WH, f'{nm} wheel, {sd}', at(None if s_ > 0 else TURN, s_*820, y, RF), split={'Rim': ((780, 0, 0), .35, 1.), 'Tyre': ((560, 0, 0), .35, 1.), 'Hub': ((180, 0, 0), .35, 1.)}, note='Tyre and black fifteen-spoke rim.')[0]; a['comp'] = 'WHEEL'
P.view['ALL'] = (Q3, (.95, -1, .34)); P.save(sys.argv[1])
