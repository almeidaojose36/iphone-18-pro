"""The complete M15DRE engine from the sister project, moving parts included, as one component of the car. Only its test stand stays behind."""
import os, sys; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'm15dre-engine-teardown', 'source'))
from skin import *
import head as H_, block as K_, ancillary as A_, generator as G_
from layout import layout
GHOSTS = ('Charge pipe', 'Hose couplers', 'EGR cooler', 'EGR hot pipe', 'EGR valve and cold pipe')          # not in the photos: only shown once the engine comes apart
def engine():
    c = Comp('ENGINE', 'Range-extender engine'); WHERE, CUT = {}, []
    def put(key, nm, groups, off, t0, t1, note, cut=None):
        for i, g in enumerate(groups): WHERE[key, g] = (nm+(', front part' if i else '') if i == 0 or 'front' in g else g, off, t0, t1, (cut or {}).get(g))
    layout(put); c.ctrl['cut'] = 0.; c.ctrl.id_properties_ui('cut').update(min=0., max=1., soft_min=0., soft_max=1., description='0 = complete, 1 = cut open')
    class Into:                                              # stands in for Comp while the engine builders run: everything lands in one component
        def __init__(s, key, *a): s.key, s.groups, s.col, s.root, s.ctrl = key, {}, c.col, c.root, c.ctrl
        def group(s, name, *a, ghost=False, **k):
            nm, off, t0, t1, cut = WHERE[s.key, name]; e = s.groups[name] = c.group(nm, off, t0, t1, ghost=ghost)
            if cut: CUT.append((e, cut))
            return e
        def part(s, g, *a, **k): return c.part(s.groups[g] if isinstance(g, str) else g, *a, **k)
    mods = (H_, K_, A_, G_); old = [m.Comp for m in mods]
    for m in mods: m.Comp = Into
    try: H_.head(); K_.block(); A_.turbo(); A_.intake(); A_.front_drive(); G_.generator(); G_.inverter(); A_.cables()
    finally:
        for m, q in zip(mods, old): m.Comp = q
    for e, d in CUT: cutaway(e, d, c.ctrl)
    return c
def cutaway(o, d, ctrl, prop='cut', stay=False):
    """panel that slides off and hides, driven by a slider on the component's control. stay: it only moves, it does not disappear"""
    if stay: o['stay'] = 1
    o['open'] = prop; o['slide'] = [float(q) for q in d]; o['hwin'] = [2., 3.]
    def var(f): w = f.driver.variables.new(); w.name = 'k'; w.targets[0].id = ctrl; w.targets[0].data_path = f'["{prop}"]'
    for i, v in enumerate(d):
        if not v: continue
        f = next((q for q in o.animation_data.drivers if q.data_path == 'location' and q.array_index == i), None) if o.animation_data else None; ex = f.driver.expression if f else f'{o.location[i]:.4f}'
        if f is None: f = o.driver_add('location', i); f.driver.type = 'SCRIPTED'
        var(f); f.driver.expression = f'{ex}+{v*U:.3f}*k'
    for q in [] if stay else [o]+list(o.children_recursive):
        for p in ('hide_render', 'hide_viewport'): f = q.driver_add(p); f.driver.type = 'SCRIPTED'; var(f); f.driver.expression = 'k > .985'
