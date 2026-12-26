"""The M15DRE engine from the sister project, without its stand and hidden insides, as one component of the car."""
import os, sys; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'm15dre-engine-teardown', 'source'))
from skin import *
import head as H_, block as K_, ancillary as A_, generator as G_
HIDE = ('Exhaust valve', 'Intake valve', 'Exhaust tappets', 'Intake tappets', 'Exhaust cam', 'Intake cam', 'Piston ', 'Connecting rod', 'Crankshaft sprocket', 'Timing chain', 'Belt markings', 'Flywheel', 'Torsional', 'Damper', 'Input shaft', 'Oil pickup')
SKIP = {'Sixteen valves', 'Valve springs', 'Tappets', 'Spark plugs', 'Head gasket', 'Crankshaft', 'Timing chain and gears', 'Chain guides', 'Oil pickup', 'Turbine wheel', 'Compressor wheel', 'Turbo shaft', 'Exhaust camshaft', 'Intake camshaft', 'Cam gears', 'Bearing caps', 'Copper windings', 'Copper windings, front', 'Stator core', 'Stator core, front', 'Rotor', 'Magnets', 'Input gear', 'Ball bearings', 'Small parts and solder', 'Chip markings', 'Controller and coils', 'Capacitor bank', 'Power switches', 'Inverter board', 'Copper bars and posts', 'Bearing housing'} | {f'Piston {i}' for i in range(1, 5)} | {f'Connecting rod {i}' for i in range(1, 5)}
SET = [('Ignition coils', ['Ignition coils'], (0, 0, 900)), ('Cam cover', ['Valve cover', 'Valve cover, front part'], (0, 0, 640)), ('Cylinder head', ['Cylinder head', 'Cylinder head, front part'], (0, 0, 330)), ('Engine block', ['Engine block', 'Block, front half'], (0, 0, 0)), ('Timing cover', ['Timing cover'], (-300, 0, 0)), ('Oil pan', ['Oil pan'], (0, 0, -300)), ('Turbo and exhaust', ['Heat shield', 'Exhaust manifold', 'Compressor housing', 'Turbo core', 'Turbine housing', 'Exhaust pipe', 'Oil and coolant lines'], (0, -560, 0)), ('Air intake', ['Intake runners', 'Plenum', 'Throttle body', 'Fuel rail'], (0, 420, 200)), ('Alternator and pumps', ['Alternator', 'Pumps', 'Coolant hoses'], (-420, -220, 0)), ('Belt and pulleys', ['Belt', 'Pulleys'], (-640, 0, 0)), ('Bell housing', ['Bell housing'], (200, 0, 0)), ('Generator', ['Generator housing', 'Housing, front part'], (520, 0, 0)), ('Generator end cover', ['End cover'], (760, 0, 0)), ('Inverter', ['Lid', 'Lid, front part', 'Case', 'Case, front wall', 'Connectors', 'Stand'], (520, 0, 330)), ('Orange cables', ['Orange cables'], (520, -360, 330)), ('Harness and hoses', ['Engine harness', 'Coolant pipes'], (240, 0, 520))]
def engine():
    c = Comp('ENGINE', 'Range-extender engine'); M_ = {}
    for i, (n, src, o_) in enumerate(SET): c.group(n, o_, .02*(i % 5), .7+.02*(i % 5)); M_.update({q: n for q in src})
    class Into:                                              # stands in for Comp while the engine builders run
        def __init__(s, *a): s.groups = {k: dict(v) if isinstance(v, dict) else {} for k, v in {}.items()}; s.col = c.col; s.objs = []; s.root = c.root
        def group(s, name, *a, **k): s.groups[name] = {}; return s.groups[name]
        def part(s, g, name, b, bevel=0, note='', **k):
            if name in SKIP or name.startswith(HIDE) or not isinstance(g, str) or g not in M_: return {}
            return c.part(M_[g], name, b, bevel, note.replace('Comes off for the cutaway view.', 'Front part of the casting.'), **k)
    mods = (H_, K_, A_, G_); old = [m.Comp for m in mods]
    for m in mods: m.Comp = Into
    try: H_.head(); K_.block(); A_.turbo(); A_.intake(); A_.front_drive(); G_.generator(); inv_(G_); A_.cables()
    finally:
        for m, q in zip(mods, old): m.Comp = q
    return c
def inv_(G):
    e0, b0, m0_ = G.empty, G.board_mat, G.marks; dummy = type('D', (dict,), {'__setattr__': lambda s, k, v: None})
    G.empty = lambda *a, **k: dummy(); G.board_mat = lambda *a, **k: None; G.marks = lambda *a, **k: None; M.setdefault('pcbgen', M['chip'])
    try: G.inverter()
    finally: G.empty, G.board_mat, G.marks = e0, b0, m0_
