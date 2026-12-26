"""python build.py <out> : builds the whole car. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at, frame, hinge
import studio as st
from photo import lights
import lux, engine_car as E, emat, skin as K, loft as T, struts as U_
from cabin import cabin; from chassis import chassis; from power import power; from battery import battery; from charging import charging; from thermal import thermal; import electronics; from hybrid import hybrid; import flows; from wheel import wheel
reset(); P = Project('Xiaomi SkyNomad N90 Max', 'skynomad_n90_max'); emat.materials(); electronics.extra(); lux.lux_materials(); next(n for n in M['paint'].node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Coat Roughness'].default_value = .025; detail.CELLS[0] = ('IGBT', '', ''); lights(st); Q3 = (-.8, -1, .27)
LD = P.add(T.lid(), (-.7, 1, .7), (-.8, -1, .4)); TN = P.add(T.tent(), (-.8, -1, .35), (-.9, -1, .4)); BD = P.add(K.body(), Q3, (-.95, -1, .4)); BN = P.add(K.bonnet(), (-.55, -1, .7), (-.75, -1, .4)); HT = P.add(K.hatch(), (-.5, 1, .35), (-.95, .8, .35)); DF, DB, DFR, DBR = [P.add(K.door(f, l), ((1 if l else -1), -.5, .18), ((.6 if l else -.6), -1, .3)) for l in (1, 0) for f in (1, 0)]
CB = P.add(cabin(), (-.8, -1, .7), (-.95, -1, .45)); EN = P.add(E.engine(), (-.62, -1, .5), (-.22, -1, .36)); PW = P.add(power(), (-.8, -1, .7), (-.9, -1, .45)); BT = P.add(battery(), (-.6, -1, .7), (-.75, -1, .42)); CH = P.add(chassis(), (-.7, -1, .6), (-.75, -1, .5)); CG = P.add(charging(), (.8, .9, .7), (.7, .9, .5)); HY = P.add(hybrid(), (-.5, -1, .75), (-.5, -1, .6)); TH = P.add(thermal(), (-.8, -1, .8), (-.8, -1, .5)); WH = P.add(wheel(), (1, -.7, .25), (.6, -1, .3)); SA, SB = [P.add(q, (1, -.5, .3)) for q in U_.pair_('STRUT', 'Hood strut', U_.HL_, U_.HP_, 0, 'Compressed gas holds the hood up.')]; TA, TB = [P.add(q, (1, -.5, .3)) for q in U_.pair_('TSTRUT', 'Tailgate strut', U_.TL, U_.TP, 0, 'Holds the tailgate up.')]
LIDZ, TENTZ, UP, MID, SYS, ENZ, BATZ = 5900, 4950, 4100, 2650, 1750, 1230, 640             # layers, following the exploded photo
for o in bpy.data.objects:                                                   # whole-car scale: tiny edge radii go, small ones need one step. Keeps the page quick to load
    for m in list(o.modifiers):
        if m.type == 'BEVEL':
            if m.width <= (1.35 if o.name.startswith('ENGINE') else .85)*U: o.modifiers.remove(m)
            elif m.width < 2.6*U: m.segments = 1
P._assembly()
def prop(k, d):
    if k not in P.ctrl: P.ctrl[k] = 0.; P.ctrl.id_properties_ui(k).update(min=0., max=1., soft_min=0., soft_max=1., description=d)
for k in ('doors', 'hood', 'hatch'): prop(k, '0 = closed, 1 = open')
prop('roof', '0 = tent up, 1 = roof lowered')
def slide(o, d, name, win=(2, 3)):
    """moves away with a slider and disappears at the end: the tent folding into the roof"""
    o['open'] = name; o['slide'] = [float(q) for q in d]; o['hwin'] = list(map(float, win))
    for i, v in enumerate(d):
        if not v: continue
        f = next((q for q in o.animation_data.drivers if q.data_path == 'location' and q.array_index == i), None) if o.animation_data else None; ex = f.driver.expression if f else f'{o.location[i]:.4f}'
        if f is None: f = o.driver_add('location', i); f.driver.type = 'SCRIPTED'
        w = f.driver.variables.new(); w.name = 'k'; w.targets[0].id = P.ctrl; w.targets[0].data_path = f'["{name}"]'; f.driver.expression = f'{ex}+{v*U:.3f}*k'
    for q in [o]+list(o.children_recursive):
        for pth in ('hide_render', 'hide_viewport'): f = q.driver_add(pth); f.driver.type = 'SCRIPTED'; w = f.driver.variables.new(); w.name = 'k'; w.targets[0].id = P.ctrl; w.targets[0].data_path = f'["{name}"]'; f.driver.expression = 'k > .985'
ld = P.place(LD, 'Pop-up roof lid', at(None, *T.LPOS), (0, 0, LIDZ), 0, .66, 'Tilts up at the front to make room for the bed.', skip=('Ceiling light panel',)); a = ld[0]; [tuck(P, n, 'roof') for o, n in ld[1].items() if 'part' in n and n['label'] not in ('Painted roof shell', 'Ultrasonic roof sensors')]; hinge(P, a, (1, 0, 0), T.LDEG, 'roof', (2, 3))
r = P.place(TN, 'Roof tent', at(None, 0, 0, 0), split={'Tent fabric': ((0, 0, TENTZ), 0, .68), 'Tent windows': ((0, 0, TENTZ), 0, .68), 'Support arms': ((0, 0, TENTZ), 0, .68), 'Sleeping mat': ((0, 0, TENTZ), 0, .68), 'Base frame': ((0, 0, TENTZ), 0, .68)}, note='Canvas tent on folding arms.')
for o, n in r[1].items():
    if o.get('grp') and o.get('label') in ('Tent fabric', 'Tent windows', 'Support arms', 'Sleeping mat', 'Base frame'): slide(n, (0, 0, {'Sleeping mat': -110, 'Base frame': -75}.get(o.get('label'), -960)), 'roof')
b = P.place(BD, 'Exterior body', at(None, 0, 0, 0), (0, 0, UP), 0, .7, 'Painted panels, glass, lights and bumpers.')[0]; b['shell'] = 1
for c, k, nm, sg, comp in ((DF, 'DOORF', 'Front door, left', 1, 'DOORF'), (DFR, 'DOORFR', 'Front door, right', -1, 'DOORF'), (DB, 'DOORB', 'Rear door, left', 1, 'DOORB'), (DBR, 'DOORBR', 'Rear door, right', -1, 'DOORB')):
    a = P.place(c, nm, at(None, *K.PLACE[k]), (0, 0, UP), 0, .7, 'Opens forwards on two hinges.', skip=('Window lift', 'Side-impact beam', 'Lock and hinges'))[0]; hinge(P, a, (0, 0, 1), -62*sg, 'doors', (2, 3)); a['shell'] = 1; a['comp'] = comp
hd = P.place(BN, 'Hood', at(None, *K.HH), (0, 0, UP), 0, .7, 'Opens from the nose. The engine is underneath.')[0]; hinge(P, hd, (1, 0, 0), K.HANG, 'hood', (2, 3)); hd['shell'] = 1; tg = P.place(HT, 'Tailgate', at(None, *K.HP), (0, 0, UP), 0, .7, 'Lifts to reach the bed and storage.')[0]; hinge(P, tg, (1, 0, 0), K.TANG, 'hatch', (2, 3)); tg['shell'] = 1
for nm, X, A, B_, pn, H0, L, Q, ang, pr, comp in (('Hood strut', U_.HX, SA, SB, hd, K.HH, U_.HL_, U_.HP_, K.HANG, 'hood', 'BONNET'), ('Tailgate strut', U_.TX, TA, TB, tg, K.HP, U_.TL, U_.TP, K.TANG, 'hatch', 'HATCH')):
    for i, (k, c, r_) in enumerate(((1, A, 0), (1, B_, 1), (-1, A, 0), (-1, B_, 1))): a = P.place(c, f'{nm} {i+1}', at(None, k*X, *(Q if r_ else L)), (0, 0, UP), 0, .7, 'Gas strut that holds the panel up.')[0]; U_.drive_(a, pn, r_, UP, (0, .7), P.ctrl, H0, L, Q, ang, pr, (2, 3)); a['comp'] = comp
P.place(CB, 'Cabin and body structure', at(None, 0, 0, 0), split={g: ((0, 0, UP) if g == 'Roof lining' else (0, 0, MID), 0 if g == 'Roof lining' else .06, .7 if g == 'Roof lining' else .74) for g in CB.groups}, note='Steel structure with seats, dashboard, bed and cabinets.')
P.place(EN, 'Range-extender engine', at(None, 0, -1800, 170), (0, 0, ENZ), .1, .8, 'M15DRE 1.5-litre turbo engine with its generator. It only makes electricity.', skip=E.GHOSTS); P.place(PW, 'Tank, rear motor and cables', at(None, 0, 0, 0), (0, 0, ENZ), .1, .8, 'Fuel tank, 210 kW rear motor and orange cables.'); P.place(BT, 'Battery', at(None, 0, 0, 0), (0, 0, BATZ), .14, .84, '76 kWh pack that forms the floor of the car.'); P.place(CH, 'Chassis and axles', at(None, 0, 0, 0), (0, 0, 0), 0, 1, 'Subframes, air suspension, brakes, front motor and exhaust.')
P.place(CG, 'Charging and V2L', at(None, 0, 0, 0), (0, 0, SYS), .08, .77, 'Charge port, on-board charger, DC-DC converter and camping socket.')
LOFT = ['Loft air duct', 'Loft vents']; FILM = ['Heated floor']; REST = [g for g in TH.groups if g not in LOFT+FILM]
for nm, gs, z, note in (('Heat pump and coolant', REST, SYS, 'One loop heats and cools cabin, battery and motors.'), ('Loft air supply', LOFT, MID, 'Warm or cool air and USB power for the roof tent.'), ('Heated floor', FILM, SYS+240, 'Heating film under the wood floor.')): th = P.place(TH, nm, at(None, 0, 0, 0), (0, 0, z), .07, .76, note, only=gs); nm == 'Loft air supply' and [tuck(P, n, 'roof') for o, n in th[1].items() if 'part' in n and n['label'] != 'Loft air duct']
CH_LOCK = (31., 25.); TURN = frame((-1, 0, 0), (0, -1, 0), (0, 0, 1))
for y, nm, x in ((AXF, 'Front', 859), (AXR, 'Rear', 867)):
    for s_, sd_ in ((1, 'left'), (-1, 'right')): a = P.place(WH, f'{nm} wheel, {sd_}', at(None if s_ > 0 else TURN, s_*x, y, RF), split={'Rim': ((640, 0, 0), .35, 1.), 'Tyre': ((430, 0, 0), .35, 1.), 'Hub': ((120, 0, 0), .35, 1.)}, note='Tyre and black rim with silver edges.')[0]; a['comp'] = 'WHEEL'; nm == 'Front' and steered(a, (0, 0, 1), *CH_LOCK[::s_])
flows.finish(P, {'Painted roof shell', 'Brushed front panel', 'Headlamp glass, left', 'Headlamp glass, right', 'Lower grille frame', 'Black front lip', 'Black side sill, left', 'Black side sill, right', 'Rear pillar trim, left', 'Rear pillar trim, right', 'Cowl panel', 'Roof rail and pillar, left', 'Roof rail and pillar, right', 'Front wing, left', 'Front wing, right', 'Front bumper skin', 'Body side, left', 'Body side, right', 'Rear roof panel', 'Black rear bumper', 'Black glass roof', 'Windscreen glass', 'Door skin', 'Door glass', 'Hood skin', 'Tailgate skin', 'Rear window glass', 'Rear quarter window, left', 'Rear quarter window, right', 'Wheel-arch liners, left', 'Wheel-arch liners, right'})
steering(P); P.view['ALL'] = (Q3, (-.95, -1, .3)); P.save(sys.argv[1])
