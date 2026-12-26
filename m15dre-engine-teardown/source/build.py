"""python build.py <out> : builds the whole engine. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emat import *; from studio import Project, at
import studio as st
from photo import lights
import head as H, block as K
from ancillary import *; from generator import *; from layout import layout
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
KEY = dict(HEAD=HD, BLOCK=BK, TURBO=TB, INTAKE=IN, BELT=FD, GEN=GN, INV=IV, CABLES=CB); layout(lambda k, *a: put(KEY[k], *a))
P.place(FR, 'Test stand', at(None, 0, 0, 0), (0, 0, -720), 0, .6, 'Steel frame from the photos. It is not part of the car.')
P.view['ALL'] = (Q3, (-.22, -1, .36)); P.save(sys.argv[1])
