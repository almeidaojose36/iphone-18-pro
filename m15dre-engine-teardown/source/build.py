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
def node(r, label): return next(n for o, n in r[1].items() if o.get('label') == label and o.get('grp'))
def put(c, nm, groups, off, t0, t1, note, cut=None):
    """one entry of the parts list. groups = the component groups it holds, off = where it goes when fully exploded"""
    r = P.place(c, nm, at(None, 0, 0, 0), split={g: (off, t0, t1) for g in groups}, only=groups, note=note)
    for g, d in (cut or {}).items(): slide(node(r, g), d)
    for i, g in enumerate(groups):                                              # plain names in the parts list and on the labels
        if i == 0 or 'front' in g: node(r, g)['label'] = nm+(', front part' if i else '')
F = lambda z=0: (0, -420, z)
# middle column, top to bottom: valve gear, head, pistons, block, crankshaft, oil system, stand
put(HD, 'Ignition coils', ['Ignition coils'], (0, 0, 1080), 0, .55, 'One coil per cylinder.')
put(HD, 'Cam cover', ['Valve cover', 'Valve cover, front part'], (0, 0, 940), .03, .6, 'Cast lid of the engine.', {'Valve cover, front part': F(160)})
put(HD, 'Camshafts and sprockets', ['Camshafts'], (0, 0, 850), .06, .65, 'Two overhead camshafts, one for the intake and one for the exhaust valves.')
put(HD, 'Spark plugs', ['Spark plugs'], (0, 0, 800), .09, .7, 'Four plugs, one below each coil.')
put(HD, 'Valves and springs', ['Valves'], (0, 0, 655), .12, .75, 'Sixteen valves with springs and tappets.')
put(HD, 'Cylinder head', ['Cylinder head', 'Cylinder head, front part'], (0, 0, 465), .15, .8, 'Holds valves, ports and spark plugs.', {'Cylinder head, front part': F()})
put(HD, 'Head gasket', ['Head gasket'], (0, 0, 400), .18, .85, 'Seals the head to the block.')
put(BK, 'Pistons and connecting rods', ['Pistons and rods'], (0, 0, 335), .22, .9, 'Four pistons with rings and rods.')
put(BK, 'Engine block', ['Engine block', 'Block, front half'], (0, 0, 0), 0, 1, 'Four cylinders in one aluminium casting.', {'Block, front half': F()})
put(BK, 'Crankshaft', ['Crankshaft'], (0, 0, -240), .15, .8, 'Counterweights balance the pistons.')
put(BK, 'Oil pickup tube', ['Oil pickup'], (0, 0, -340), .08, .74, 'Feeds the oil pump.')
put(BK, 'Oil pan', ['Oil pan'], (0, 0, -475), .04, .68, 'Holds the engine oil.')
P.place(FR, 'Test stand', at(None, 0, 0, 0), (0, 0, -720), 0, .6, 'Steel frame from the photos. It is not part of the car.')
# left: timing drive and belt drive
put(BK, 'Timing chain', ['Timing chain'], (-150, 0, 0), .2, .85, 'Links the crankshaft to both camshafts.')
put(BK, 'Timing cover', ['Timing cover'], (-330, 0, 0), .12, .78, 'Closes the chain case.')
put(FD, 'Alternator', ['Alternator'], (-480, -120, 110), .08, .72, 'Charges the 12-volt battery.')
put(FD, 'Coolant pump', ['Pumps'], (-480, -120, -170), .08, .72, 'Moves coolant through the engine.')
put(FD, 'Pulleys', ['Pulleys'], (-660, 0, 0), .04, .66, 'Driven by the ribbed belt.'); put(FD, 'Ribbed belt', ['Belt'], (-800, 0, 0), 0, .6, 'Drives alternator and pump.')
# upper left: air and fuel
put(IN, 'Intake plenum', ['Plenum', 'Throttle body'], (-690, -60, 790), .02, .62, 'Meters the air and shares it out.')
put(IN, 'Intake runners', ['Intake runners'], (-690, -60, 660), .06, .68, 'One curved pipe per cylinder.')
put(IN, 'Direct fuel rail and injectors', ['Fuel rail'], (-690, 0, 500), .1, .74, 'Sprays petrol straight into the cylinders.')
put(TB, 'EGR cooler', ['EGR cooler'], (-740, -20, 490), .14, .8, 'Cools exhaust gas that is breathed in again.')
# upper middle: exhaust and turbo, spread along the turbo shaft
put(CB, 'Engine harness', ['Engine harness'], (560, 0, 850), .02, .6, 'Sensor and coil wiring.')
put(TB, 'Heat shield', ['Heat shield'], (560, 0, 880), .04, .64, 'Keeps turbo heat away from the wires.', {'Heat shield': F()})
put(TB, 'Exhaust manifold', ['Exhaust manifold'], (610, 0, 640), .08, .7, 'Two pairs of pipes, one pair per turbo channel.', {'Exhaust manifold': F()})
put(TB, 'Turbo compressor housing', ['Compressor housing'], (470, 0, 480), .12, .76, 'Cold side of the turbo.', {'Compressor housing': F()})
put(TB, 'Turbo wheels and shaft', ['Turbo core', 'Oil and coolant lines'], (590, 0, 480), .12, .78, 'Turbine wheel, compressor wheel and bearings.', {'Turbo core': F(), 'Oil and coolant lines': F()})
put(TB, 'Twin-scroll turbine housing', ['Turbine housing'], (720, 0, 480), .12, .8, 'Hot side of the turbo, with two separate channels.', {'Turbine housing': F()})
put(TB, 'Exhaust downpipe', ['Exhaust pipe'], (850, 0, 480), .1, .8, 'Leads the exhaust away.', {'Exhaust pipe': F()})
put(TB, 'Charge pipe', ['Charge pipe'], (1020, 0, -830), .16, .85, 'Carries the squeezed air to the intake.'); put(FD, 'Turbo hose', ['Coolant hoses'], (440, 0, -260), .16, .82, 'Leaves the turbo at the bottom.')
# right: from the crankshaft to the generator, along one axis
put(BK, 'Flywheel', ['Flywheel'], (130, 0, 0), .3, .9, 'Bolted to the crankshaft.'); put(BK, 'Torsional damper', ['Torsional damper'], (225, 0, 0), .25, .86, 'Springs smooth the engine pulses.')
put(GN, 'Bell housing', ['Bell housing'], (370, 0, 0), .2, .82, 'Joins engine and generator.')
put(GN, 'Generator stator', ['Stator', 'Stator, front part'], (460, 0, 0), .15, .78, 'Copper windings on a laminated steel core.', {'Stator, front part': F()})
put(GN, 'Generator rotor and input shaft', ['Rotor'], (720, 0, 0), .1, .74, 'Permanent magnets on a shaft driven straight by the engine.')
put(GN, 'Generator housing', ['Generator housing', 'Housing, front part'], (1040, 0, 0), .05, .7, 'Water-cooled aluminium case.', {'Housing, front part': F()})
put(GN, 'Generator end cover', ['End cover'], (1130, 0, 0), 0, .66, 'Holds the rear bearing.')
# upper right: inverter
IX = 1000
put(IV, 'Inverter lid', ['Lid', 'Lid, front part'], (IX, 0, 1030), 0, .6, 'Ribbed lid.', {'Lid, front part': F(60)})
put(IV, 'Inverter circuit board', ['Power board'], (IX, 0, 900), .04, .65, 'Controls the power modules.')
put(IV, 'DC-link capacitors', ['Capacitors'], (IX, 0, 770), .08, .7, 'Smooth the direct current.')
put(IV, 'Copper busbars', ['Busbars'], (IX, 0, 650), .12, .76, 'Carry the high current.')
put(IV, 'SiC power modules', ['Power modules'], (IX, 0, 560), .16, .82, 'Switch the generator current.')
put(IV, 'Inverter case', ['Case', 'Case, front wall', 'Connectors'], (IX, 0, 360), .2, .86, 'Sealed box with its plugs.', {'Case, front wall': F()}); put(IV, 'Inverter stand', ['Stand'], (IX, 0, 230), .2, .88, 'Legs that carry the inverter above the generator.')
put(CB, 'High-voltage cables', ['Orange cables'], (1330, 0, 330), .1, .8, 'Orange marks high voltage.'); put(CB, 'Coolant pipes', ['Coolant pipes'], (640, 0, -430), .1, .8, 'Carry hot coolant away from the head.')
P.view['ALL'] = (Q3, (-.22, -1, .36)); P.save(sys.argv[1])
