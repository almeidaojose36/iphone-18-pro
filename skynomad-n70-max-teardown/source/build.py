"""python build.py <out> : builds the whole car. Mechanical parts come from the sister project (N90 Max) and are fitted to this shorter wheelbase. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); N90 = os.path.join(HERE, '..', '..', 'skynomad-n90-max-teardown', 'source'); sys.path[:] = [N90]+[p for p in sys.path if os.path.abspath(p or '.') != HERE]
# 1. mechanical modules, still in the N90's own coordinates
import chassis as CH_, power as PW_, battery as BT_, charging as CG_, thermal as TH_, engine_car as E, emat, electronics, flows as FL
from photo import lights
# 2. everything the N70 has of its own
for m in ('surf', 'common', 'lux', 'skin', 'cabin', 'wheel', 'struts'): sys.modules.pop(m, None)
sys.path.insert(0, HERE)
from common import *; from studio import Project, at, frame, hinge
import studio as st, lux, skin as K, struts as U_
from cabin import cabin; from wheel import wheel
DY = 65.; DROP = {'Loft air duct', 'Loft vents'}
def fit(p, key):
    """N90 position -> N70 position: both axles move in by 65 mm, wheels follow the narrower track, a few parts move to their own place on this body"""
    x, y, z = p; a = abs(x); q = y-math.copysign(DY, y) if abs(y) >= 950 else y*(1-DY/950)
    if key == 'CHASSIS': t = float(sm_((a-560)/140)); x -= math.copysign((19 if y < 0 else 25)*t, x); z -= 6*t; q += 80*float(sm_((-2040-q)/60))*float(z < 420); z += 78*float(sm_((y-2300)/90))*float(z < 300 and a > 500); q -= .86*max(q-2215, 0) if q > 2215 and z < 420 else 0
    if key == 'CHARGE' and y > 1500: t = float(sm_((a-700)/90)*sm_((z-690)/130)); q -= 201*t; z += 236*t; x += math.copysign((12 if a > 860 else 48)*t, x); q -= 119*float(sm_((y-2150)/300)); q -= 75*float(sm_((y-2190)/90)*sm_((2530-y)/30))
    if key == 'POWER' and y > 1200 and a > 600: t = float(sm_((z-720)/240)); q -= 110*t; z += 92*t; x -= math.copysign(14*t, x)
    return (x, q, z)
class Fit(Comp):
    def part(s, g, name, b, *a, **k):
        if isinstance(g, str) and g in DROP: return {}
        if not isinstance(g, str) and g.get('mount'):                      # circuit boards sit on their own mount: move the mount once, leave the board as drawn
            if not g.get('fitted'): g.location = Vector(fit(tuple(g.location/U), s.key))*U; g['fitted'] = 1
            return super().part(g, name, b, *a, **k)
        b.v = [fit(p, s.key) for p in b.v]
        if k.get('origin') is not None: k['origin'] = fit(k['origin'], s.key)
        return super().part(g, name, b, *a, **k)
for m in (CH_, PW_, BT_, CG_, TH_): m.Comp = Fit
for m in (electronics,): m.Comp = Fit
FL.REAR, FL.RL, FL.RR, FL.LINK, FL.FRONT, FL.FL, FL.FR, FL.FUEL = [[fit(p, 'BATTERY') for p in L] for L in (FL.REAR, FL.RL, FL.RR, FL.LINK, FL.FRONT, FL.FL, FL.FR, FL.FUEL)]; FL.PORT, FL.PACK, FL.CAMP = [[fit(p, 'CHARGE') for p in L] for L in (FL.PORT, FL.PACK, FL.CAMP)]; FL.GEN, FL.CRANK = [[(x, y+DY, z) for x, y, z in L] for L in (FL.GEN, FL.CRANK)]
reset(); P = Project('Xiaomi SkyNomad N70 Max', 'skynomad_n70_max'); emat.materials(); electronics.extra(); lux.lux_materials(); detail.CELLS[0] = ('IGBT', '', ''); lights(st); Q3 = (-.8, -1, .27)
bpy.data.materials.remove(M['paint']); mat('paint', 'Metallic blue paint', (45, 74, 112), .62, .36, coat=1.); next(n for n in M['paint'].node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Coat Roughness'].default_value = .025
bpy.data.materials.remove(M['paintin']); mat('paintin', 'Paint, inside face', (28, 46, 72), .2, .55); mat('belt', 'Seat belt webbing', (120, 108, 94), 0, .7)
BD = P.add(K.body(), Q3, (-.95, -1, .4)); BN = P.add(K.bonnet(), (-.55, -1, .7), (-.75, -1, .4)); HT = P.add(K.hatch(), (-.5, 1, .35), (-.95, .8, .35)); DF, DB, DFR, DBR = [P.add(K.door(f, l), ((1 if l else -1), -.5, .18), ((.6 if l else -.6), -1, .3)) for l in (1, 0) for f in (1, 0)]
CB = P.add(cabin(), (-.8, -1, .7), (-.95, -1, .45)); EN = P.add(E.engine(), (-.62, -1, .5), (-.22, -1, .36)); PW = P.add(PW_.power(), (-.8, -1, .7), (-.9, -1, .45)); BT = P.add(BT_.battery(), (-.6, -1, .7), (-.75, -1, .42)); CH = P.add(CH_.chassis(), (-.7, -1, .6), (-.75, -1, .5)); CG = P.add(CG_.charging(), (.8, .9, .7), (.7, .9, .5)); TH = TH_.thermal()
for g in DROP: bpy.data.objects.remove(TH.groups.pop(g))
P.add(TH, (-.8, -1, .8), (-.8, -1, .5)); WH = P.add(wheel(), (1, -.7, .25), (.6, -1, .3)); SA, SB = [P.add(q, (1, -.5, .3)) for q in U_.pair_('STRUT', 'Hood strut', U_.HL_, U_.HP_, 0, 'Compressed gas holds the hood up.')]; TA, TB = [P.add(q, (1, -.5, .3)) for q in U_.pair_('TSTRUT', 'Tailgate strut', U_.TL_, U_.TP, 0, 'Holds the tailgate up.')]
UP, MID, SYS, ENZ, BATZ = 4100, 2650, 1750, 1230, 640             # layers, following the exploded photo
for o in bpy.data.objects:                                                   # whole-car scale: tiny edge radii go, small ones need one step. Keeps the page quick to load
    for m in list(o.modifiers):
        if m.type == 'BEVEL':
            if m.width <= (1.35 if o.name.startswith('ENGINE') else .85)*U: o.modifiers.remove(m)
            elif m.width < 2.6*U: m.segments = 1
P._assembly()
def prop(k, d):
    if k not in P.ctrl: P.ctrl[k] = 0.; P.ctrl.id_properties_ui(k).update(min=0., max=1., soft_min=0., soft_max=1., description=d)
for k in ('doors', 'hood', 'hatch'): prop(k, '0 = closed, 1 = open')
b = P.place(BD, 'Exterior body', at(None, 0, 0, 0), (0, 0, UP), 0, .7, 'Painted panels, glass, lights and bumpers.')[0]; b['shell'] = 1
for c, k, nm, sg, comp in ((DF, 'DOORF', 'Front door, left', 1, 'DOORF'), (DFR, 'DOORFR', 'Front door, right', -1, 'DOORF'), (DB, 'DOORB', 'Rear door, left', 1, 'DOORB'), (DBR, 'DOORBR', 'Rear door, right', -1, 'DOORB')):
    a = P.place(c, nm, at(None, *K.PLACE[k]), (0, 0, UP), 0, .7, 'Opens forwards on two hinges.', skip=('Window lift', 'Side-impact beam', 'Lock and hinges'))[0]; hinge(P, a, (0, 0, 1), -62*sg, 'doors', (2, 3)); a['shell'] = 1; a['comp'] = comp
hd = P.place(BN, 'Hood', at(None, *K.HH), (0, 0, UP), 0, .7, 'Opens from the nose. The engine is underneath.')[0]; hinge(P, hd, (1, 0, 0), K.HANG, 'hood', (2, 3)); hd['shell'] = 1; tg = P.place(HT, 'Tailgate', at(None, *K.HP), (0, 0, UP), 0, .7, 'Lifts to reach the boot.')[0]; hinge(P, tg, (1, 0, 0), K.TANG, 'hatch', (2, 3)); tg['shell'] = 1
for nm, X, A, B_, pn, H0, L, Q, ang, pr, comp in (('Hood strut', U_.HX, SA, SB, hd, K.HH, U_.HL_, U_.HP_, K.HANG, 'hood', 'BONNET'), ('Tailgate strut', U_.TX, TA, TB, tg, K.HP, U_.TL_, U_.TP, K.TANG, 'hatch', 'HATCH')):
    for i, (k, c, r_) in enumerate(((1, A, 0), (1, B_, 1), (-1, A, 0), (-1, B_, 1))): a = P.place(c, f'{nm} {i+1}', at(None, k*X, *(Q if r_ else L)), (0, 0, UP), 0, .7, 'Gas strut that holds the panel up.')[0]; U_.drive_(a, pn, r_, UP, (0, .7), P.ctrl, H0, L, Q, ang, pr, (2, 3)); a['comp'] = comp
P.place(CB, 'Cabin and body structure', at(None, 0, 0, 0), split={g: ((0, 0, UP) if g == 'Roof lining' else (0, 0, MID), 0 if g == 'Roof lining' else .06, .7 if g == 'Roof lining' else .74) for g in CB.groups}, note='Steel structure with five seats, dashboard and boot.')
P.place(EN, 'Range-extender engine', at(None, 0, -1800+DY, 170), (0, 0, ENZ), .1, .8, 'M15DRE 1.5-litre turbo engine with its generator. It only makes electricity.', skip=E.GHOSTS); P.place(PW, 'Tank, rear motor and cables', at(None, 0, 0, 0), (0, 0, ENZ), .1, .8, 'Fuel tank, 210 kW rear motor and orange cables.'); P.place(BT, 'Battery', at(None, 0, 0, 0), (0, 0, BATZ), .14, .84, '76 kWh pack that forms the floor of the car.'); P.place(CH, 'Chassis and axles', at(None, 0, 0, 0), (0, 0, 0), 0, 1, 'Subframes, air suspension, brakes, front motor and exhaust.')
P.place(CG, 'Charging and V2L', at(None, 0, 0, 0), (0, 0, SYS), .08, .77, 'Charge port, on-board charger, DC-DC converter and power socket.'); FILM = ['Heated floor']
for nm, gs, z, note in (('Heat pump and coolant', [g for g in TH.groups if g not in FILM], SYS, 'One loop heats and cools cabin, battery and motors.'), ('Heated floor', FILM, SYS+240, 'Heating film under the carpet.')): P.place(TH, nm, at(None, 0, 0, 0), (0, 0, z), .07, .76, note, only=gs)
CH_LOCK = (31., 25.); TURN = frame((-1, 0, 0), (0, -1, 0), (0, 0, 1))
for y, nm, x in ((AXF, 'Front', 840), (AXR, 'Rear', 842.5)):
    for s_, sd_ in ((1, 'left'), (-1, 'right')): a = P.place(WH, f'{nm} wheel, {sd_}', at(None if s_ > 0 else TURN, s_*x, y, RF), split={'Rim': ((640, 0, 0), .35, 1.), 'Tyre': ((430, 0, 0), .35, 1.), 'Hub': ((120, 0, 0), .35, 1.)}, note='Tyre and five-spoke rim.')[0]; a['comp'] = 'WHEEL'; nm == 'Front' and steered(a, (0, 0, 1), *CH_LOCK[::s_])
FL.finish(P, {q+s for q in ('Front wing', 'Headlamp glass', 'Body side', 'Roof rail and pillar', 'Rear pillar trim', 'Rear quarter window', 'Dark arch trim', 'Black side sill', 'Tail lamp', 'Wheel-arch liners') for s in (', left', ', right')} | {'Front bumper skin', 'Lower grille frame', 'Black front lip', 'Cowl panel', 'Rear roof panel', 'Black rear bumper', 'Black roof panel', 'Panoramic glass', 'Windscreen glass', 'Door skin', 'Door glass', 'Hood skin', 'Tailgate skin', 'Rear window glass', 'Light bar housing', 'Roof spoiler'})
steering(P); P.view['ALL'] = (Q3, (-.95, -1, .3)); P.save(sys.argv[1])
