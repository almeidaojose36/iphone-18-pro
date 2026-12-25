"""python build.py <out> : builds the whole engine. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emat import *; from studio import Project, at
import studio as st
from photo import lights
import head as H, block as K
from ancillary import *; from generator import *
reset(); P = Project('M15DRE 1.5T range extender', 'm15dre_engine'); materials(); lights(st); Q3 = (-.62, -1, .55); EX = (-.55, -1, .42)
HD, BK, TB, IN, FD, GN, IV, CB, FR = [P.add(f(), v, e) for f, v, e in ((H.head, (-.6, -1, .6), EX), (K.block, (-.6, -1, .5), EX), (turbo, (-.5, -1, .4), EX), (intake, (-.6, .9, .7), (-.6, .9, .5)), (front_drive, (-1, -.7, .3), (-1, -.8, .3)), (generator, (.8, -1, .45), (.55, -1, .4)), (inverter, (-.3, -1, .7), (-.5, -1, .55)), (cables, (.3, -1, .6), (.3, -1, .6)), (frame_, (-.6, -1, .6), Q3))]
P._assembly(); P.ctrl['cut'] = 0.; P.ctrl.id_properties_ui('cut').update(min=0., max=1., soft_min=0., soft_max=1., description='0 = complete, 1 = cut open')
def slide(o, d, win=(2, 3)):
    """panel that comes off for the cutaway: the page slides and hides it, Blender drives the same with `cut` on EXPLODE_CONTROL"""
    o['open'] = 'cut'; o['slide'] = [float(q) for q in d]; o['hwin'] = list(map(float, win)); hidden = [o]+list(o.children_recursive)
    for i, v in enumerate(d):
        if not v: continue
        f = next((q for q in o.animation_data.drivers if q.data_path == 'location' and q.array_index == i), None) if o.animation_data else None; ex = f.driver.expression if f else f'{o.location[i]:.4f}'
        if f is None: f = o.driver_add('location', i); f.driver.type = 'SCRIPTED'
        w = f.driver.variables.new(); w.name = 'k'; w.targets[0].id = P.ctrl; w.targets[0].data_path = '["cut"]'; f.driver.expression = f'{ex}+{v*U:.3f}*k'
    for q in hidden:
        for pth in ('hide_render', 'hide_viewport'): f = q.driver_add(pth); f.driver.type = 'SCRIPTED'; w = f.driver.variables.new(); w.name = 'k'; w.targets[0].id = P.ctrl; w.targets[0].data_path = '["cut"]'; f.driver.expression = 'k > .985'
S = lambda **k: {n.replace('_', ' '): v for n, v in k.items()}
def put(c, nm, sp, note): return P.place(c, nm, at(None, 0, 0, 0), split=sp, note=note)
r = put(HD, 'Cylinder head', {'Ignition coils': ((0, 0, 1060), 0, .6), 'Valve cover': ((0, 0, 900), .03, .65), 'Valve cover, front part': ((0, 0, 900), .03, .65), 'Camshafts': ((0, 0, 700), .08, .7), 'Cylinder head': ((0, 0, 430), .12, .76), 'Cylinder head, front part': ((0, 0, 430), .12, .76), 'Valves': ((0, 0, 270), .16, .82), 'Head gasket': ((0, 0, 200), .2, .85)}, 'Valves, camshafts and spark plugs.')
def node(r, label): return next(n for o, n in r[1].items() if o.get('label') == label and o.get('grp'))
slide(node(r, 'Valve cover, front part'), (0, -420, 160)); slide(node(r, 'Cylinder head, front part'), (0, -420, 0))
r = put(BK, 'Engine block', {'Engine block': ((0, 0, 0), 0, 1), 'Block, front half': ((0, -260, 0), .3, 1), 'Pistons and rods': ((0, -130, 0), .35, 1), 'Crankshaft': ((0, -130, 0), .35, 1), 'Timing chain': ((-170, 0, 0), .2, .85), 'Timing cover': ((-330, 0, 0), .1, .8), 'Oil pan': ((0, 0, -330), .05, .75)}, 'Pistons, crankshaft and oil pan.'); slide(node(r, 'Block, front half'), (0, -420, 0))
a = P.place(TB, 'Turbo and exhaust', at(None, 0, 0, 0), (0, -640, 60), .1, .8, 'Exhaust gas spins the turbo, which pushes more air into the engine.')[0]; slide(a, (0, -420, 0))
P.place(IN, 'Air intake', at(None, 0, 0, 0), (60, 420, 330), .1, .8, 'Spreads air evenly over the four cylinders.')
put(FD, 'Belt drive', {'Alternator': ((-440, -260, 120), .05, .75), 'Pumps': ((-440, -260, -170), .05, .75), 'Pulleys': ((-620, 0, 0), 0, .7), 'Belt': ((-770, 0, 0), 0, .65), 'Coolant hoses': ((-330, -420, -120), .1, .8)}, 'Alternator, pumps and the belt that turns them.')
r = put(GN, 'Generator', {'Bell housing': ((260, 0, 0), .1, .8), 'Stator': ((440, 0, 0), .1, .85), 'Stator, front part': ((440, 0, 0), .1, .85), 'Rotor': ((650, 0, 0), .05, .8), 'Generator housing': ((900, 0, 0), 0, .75), 'Housing, front part': ((900, 0, 0), 0, .75), 'End cover': ((1060, 0, 0), 0, .7)}, 'Turns engine power into electricity.'); slide(node(r, 'Stator, front part'), (0, -420, 0)); slide(node(r, 'Housing, front part'), (0, -420, 0))
r = put(IV, 'Inverter', {'Lid': ((880, 0, 760), 0, .7), 'Lid, front part': ((880, 0, 760), 0, .7), 'Power board': ((880, 0, 560), .05, .75), 'Case': ((880, 0, 330), .1, .8), 'Case, front wall': ((880, 0, 330), .1, .8), 'Connectors': ((880, -170, 330), .1, .8), 'Stand': ((880, 0, 190), .15, .85)}, 'Controls the generator and feeds the car with direct current.'); slide(node(r, 'Lid, front part'), (0, -420, 60)); slide(node(r, 'Case, front wall'), (0, -420, 0))
put(CB, 'Cables and harness', {'Orange cables': ((880, -420, 330), .1, .8), 'Engine harness': ((330, 60, 700), .05, .8), 'Coolant pipes': ((330, -60, 480), .1, .8)}, 'High voltage in orange, sensors in black.')
P.place(FR, 'Test stand', at(None, 0, 0, 0), (0, 0, -560), 0, .7, 'Steel frame from the photos. It is not part of the car.')
P.view['ALL'] = (Q3, (-.34, -1, .4)); P.save(sys.argv[1])
