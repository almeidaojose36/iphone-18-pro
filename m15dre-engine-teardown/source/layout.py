"""Where every subassembly of the engine goes when it is taken apart. The engine project and the car both use this list."""
def layout(put):
    """calls put(component key, name, its groups, offset when exploded, start, end, note, panels that come off for the cutaway)"""
    F = lambda z=0: (0, -420, z)
    # middle column, top to bottom: valve gear, head, pistons, block, crankshaft, oil system, stand
    put('HEAD', 'Ignition coils', ['Ignition coils'], (0, 0, 1080), 0, .55, 'One coil per cylinder.')
    put('HEAD', 'Cam cover', ['Valve cover', 'Valve cover, front part'], (0, 0, 940), .03, .6, 'Cast lid of the engine.', {'Valve cover, front part': F(160)})
    put('HEAD', 'Camshafts and sprockets', ['Camshafts'], (0, 0, 850), .06, .65, 'Two overhead camshafts, one for the intake and one for the exhaust valves.')
    put('HEAD', 'Spark plugs', ['Spark plugs'], (0, 0, 800), .09, .7, 'Four plugs, one below each coil.')
    put('HEAD', 'Valves and springs', ['Valves'], (0, 0, 655), .12, .75, 'Sixteen valves with springs and tappets.')
    put('HEAD', 'Cylinder head', ['Cylinder head', 'Cylinder head, front part'], (0, 0, 465), .15, .8, 'Holds valves, ports and spark plugs.', {'Cylinder head, front part': F()})
    put('HEAD', 'Head gasket', ['Head gasket'], (0, 0, 400), .18, .85, 'Seals the head to the block.')
    put('BLOCK', 'Pistons and connecting rods', ['Pistons and rods'], (0, 0, 335), .22, .9, 'Four pistons with rings and rods.')
    put('BLOCK', 'Burning gas', ['Combustion'], (0, 0, 0), 0, 1, 'Fresh air, combustion and exhaust in each cylinder.')
    put('BLOCK', 'Engine block', ['Engine block', 'Block, front half'], (0, 0, 0), 0, 1, 'Four cylinders in one aluminium casting.', {'Block, front half': F()})
    put('BLOCK', 'Crankshaft', ['Crankshaft'], (0, 0, -240), .15, .8, 'Counterweights balance the pistons.')
    put('BLOCK', 'Oil pickup tube', ['Oil pickup'], (0, 0, -340), .08, .74, 'Feeds the oil pump.')
    put('BLOCK', 'Oil pan', ['Oil pan'], (0, 0, -475), .04, .68, 'Holds the engine oil.')
    # left: timing drive and belt drive
    put('BLOCK', 'Timing chain', ['Timing chain'], (-150, 0, 0), .2, .85, 'Links the crankshaft to both camshafts.')
    put('BLOCK', 'Timing cover', ['Timing cover'], (-330, 0, 0), .12, .78, 'Closes the chain case.')
    put('BELT', 'Alternator', ['Alternator'], (-480, -120, 110), .08, .72, 'Charges the 12-volt battery.')
    put('BELT', 'Coolant pump', ['Pumps'], (-480, -120, -170), .08, .72, 'Moves coolant through the engine.')
    put('BELT', 'Pulleys', ['Pulleys'], (-660, 0, 0), .04, .66, 'Driven by the ribbed belt.'); put('BELT', 'Ribbed belt', ['Belt'], (-800, 0, 0), 0, .6, 'Drives alternator and pump.')
    # upper left: air and fuel
    put('INTAKE', 'Intake plenum', ['Plenum', 'Throttle body'], (-690, -60, 790), .02, .62, 'Meters the air and shares it out.')
    put('INTAKE', 'Intake runners', ['Intake runners'], (-690, -60, 660), .06, .68, 'One curved pipe per cylinder.')
    put('INTAKE', 'Direct fuel rail and injectors', ['Fuel rail'], (-690, 0, 500), .1, .74, 'Sprays petrol straight into the cylinders.')
    put('TURBO', 'EGR cooler', ['EGR cooler'], (-740, -20, 490), .14, .8, 'Cools exhaust gas that is breathed in again.')
    # upper middle: exhaust and turbo, spread along the turbo shaft
    put('CABLES', 'Engine harness', ['Engine harness'], (560, 0, 850), .02, .6, 'Sensor and coil wiring.')
    put('TURBO', 'Heat shield', ['Heat shield'], (560, 0, 880), .04, .64, 'Keeps turbo heat away from the wires.', {'Heat shield': F()})
    put('TURBO', 'Exhaust manifold', ['Exhaust manifold'], (610, 0, 640), .08, .7, 'Two pairs of pipes, one pair per turbo channel.', {'Exhaust manifold': F()})
    put('TURBO', 'Turbo compressor housing', ['Compressor housing'], (470, 0, 480), .12, .76, 'Cold side of the turbo.', {'Compressor housing': F()})
    put('TURBO', 'Turbo wheels and shaft', ['Turbo core', 'Oil and coolant lines'], (590, 0, 480), .12, .78, 'Turbine wheel, compressor wheel and bearings.', {'Turbo core': F(), 'Oil and coolant lines': F()})
    put('TURBO', 'Twin-scroll turbine housing', ['Turbine housing'], (720, 0, 480), .12, .8, 'Hot side of the turbo, with two separate channels.', {'Turbine housing': F()})
    put('TURBO', 'Exhaust downpipe', ['Exhaust pipe'], (850, 0, 480), .1, .8, 'Leads the exhaust away.', {'Exhaust pipe': F()})
    put('TURBO', 'Charge pipe', ['Charge pipe'], (1020, 0, -830), .16, .85, 'Carries the squeezed air to the intake.'); put('BELT', 'Turbo hose', ['Coolant hoses'], (440, 0, -260), .16, .82, 'Leaves the turbo at the bottom.')
    # right: from the crankshaft to the generator, along one axis
    put('BLOCK', 'Flywheel', ['Flywheel'], (130, 0, 0), .3, .9, 'Bolted to the crankshaft.'); put('BLOCK', 'Torsional damper', ['Torsional damper'], (225, 0, 0), .25, .86, 'Springs smooth the engine pulses.')
    put('GEN', 'Bell housing', ['Bell housing'], (370, 0, 0), .2, .82, 'Joins engine and generator.')
    put('GEN', 'Generator stator', ['Stator', 'Stator, front part'], (460, 0, 0), .15, .78, 'Copper windings on a laminated steel core.', {'Stator, front part': F()})
    put('GEN', 'Generator rotor and input shaft', ['Rotor'], (720, 0, 0), .1, .74, 'Permanent magnets on a shaft driven straight by the engine.')
    put('GEN', 'Generator housing', ['Generator housing', 'Housing, front part'], (1040, 0, 0), .05, .7, 'Water-cooled aluminium case.', {'Housing, front part': F()})
    put('GEN', 'Generator end cover', ['End cover'], (1130, 0, 0), 0, .66, 'Holds the rear bearing.')
    # upper right: inverter
    IX = 1000
    put('INV', 'Inverter lid', ['Lid', 'Lid, front part'], (IX, 0, 1030), 0, .6, 'Ribbed lid.', {'Lid, front part': F(60)})
    put('INV', 'Inverter circuit board', ['Power board'], (IX, 0, 900), .04, .65, 'Controls the power modules.')
    put('INV', 'DC-link capacitors', ['Capacitors'], (IX, 0, 770), .08, .7, 'Smooth the direct current.')
    put('INV', 'Copper busbars', ['Busbars'], (IX, 0, 650), .12, .76, 'Carry the high current.')
    put('INV', 'SiC power modules', ['Power modules'], (IX, 0, 560), .16, .82, 'Switch the generator current.')
    put('INV', 'Inverter case', ['Case', 'Case, front wall', 'Connectors'], (IX, 0, 360), .2, .86, 'Sealed box with its plugs.', {'Case, front wall': F()}); put('INV', 'Inverter stand', ['Stand'], (IX, 0, 230), .2, .88, 'Legs that carry the inverter above the generator.')
    put('CABLES', 'High-voltage cables', ['Orange cables'], (1330, 0, 330), .1, .8, 'Orange marks high voltage.'); put('CABLES', 'Coolant pipes', ['Coolant pipes'], (640, 0, -430), .1, .8, 'Carry hot coolant away from the head.')
