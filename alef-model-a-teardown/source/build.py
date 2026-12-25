"""python build.py <out> : builds the whole car. Needs the skill's kit folder on PYTHONPATH (source/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at, hinge
import studio as st
from photo import lights
from body import body, winglets; from door import door, DP, DAX, DANG; from pod import pod, gull, HG; from seat import seat; from gimbal import gimbal; from deck import deck; from rotor import rotor; from mech import FRONTR, REARR, RZ; from chassis import chassis; from battery import battery; from axle import axle; from wheel import wheel; from avionics import avionics
YR = 1648.
reset(); P = Project('Alef Model A', 'alef_model_a'); materials(); lights(st); Q3 = (.72, -1, .42); V = (.72, -1, .55)
BD = P.add(body(), Q3, (.95, -1, .4)); DL = P.add(door(1), (1, -.55, .3), (.7, -1, .4)); DR = P.add(door(-1), (-1, -.55, .3), (-.7, -1, .4)); PD = P.add(pod(), Q3, (.9, -1, .4)); GL = P.add(gull(1), (1, -.4, .4), (.7, -1, .4)); GR = P.add(gull(-1), (-1, -.4, .4), (-.7, -1, .4)); ST = P.add(seat(), (.75, -1, .4)); GM = P.add(gimbal(), V); DK = P.add(deck(), V, (.8, -1, .6)); RT = P.add(rotor(), (.6, -1, .6), (.6, -1, .3)); CH = P.add(chassis(), V, (.8, -1, .6)); BT = P.add(battery(), (.6, -1, .7), (.75, -1, .42)); AX = P.add(axle(), (.6, -1, .5)); WH = P.add(wheel(), (1, -.7, .25), (.7, -1, .3)); AV = P.add(avionics(), (.5, -1, .9), (.6, -1, .5)); WL = P.add(winglets(), (.6, 1, .5))
BODY_, POD_, GIM, DECK_, ROT, BAT, CHA = 4300, 2550, 2280, 1480, 1700, 1000, 600             # how high each layer lifts, in the order of the exploded photo
P._assembly()
for k, t in (('doors', '0 = closed, 1 = open'), ('cruise', '0 = on its wheels, 1 = on its side, as it flies')): P.ctrl[k] = 0.; P.ctrl.id_properties_ui(k).update(min=0., max=1., soft_min=0., soft_max=1., description=t)
a = P.place(BD, 'Exterior body', at(None, 0, 0, 0), (0, 0, BODY_), 0, .7, 'Graphite shell with an open mesh above the propellers.')[0]; a['shell'] = 1
g_ = WL.groups['Tail winglets']; g_['ghost'] = 1          # the placed copy stays hidden until the car comes apart
P.place(WL, 'Tail winglets', at(None, 0, 0, 0), split={'Tail winglets': ((0, 60, BODY_+160), 0, .75)}, note='Seen only in the exploded picture.')[0]['comp'] = 'BODY'; del g_['ghost']
for c, n, k in ((DL, 'left', 1), (DR, 'right', -1)):
    a = P.place(c, f'Lower door, {n}', at(None, k*DP[0], DP[1], DP[2]), (0, 0, BODY_), 0, .7, 'Swings forward and up.')[0]; hinge(P, a, (DAX[0], DAX[1]*k, DAX[2]*k), DANG, 'doors'); a['shell'] = 1
for c, n, k in ((GL, 'left', 1), (GR, 'right', -1)): a = P.place(c, f'Roof window, {n}', at(None, k*HG[0], HG[1], HG[2]), (0, 0, POD_), .05, .75, 'Hinged at the roof.')[0]; hinge(P, a, (0, 1, 0), -72*k, 'doors'); a['shell'] = 1
P.place(PD, 'Cabin pod', at(None, 0, 0, 0), off=(0, 0, POD_), t0=.05, t1=.75, note='Carbon tub, glass canopy and cockpit.')
SP = (0., 285., 890.); GS = SP                                                                   # the seats turn about this point when the car rolls on its side
for k, n in ((1, 'driver'), (-1, 'passenger')):
    # origin of the placed copy = swivel point, so the seat meshes sit in a child offset
    a, new, col = P.place(ST, f'Seat, {n}', at(None, *SP), (0, 0, POD_), .05, .75, 'Bucket seat on a swivel ring.'); base = Vector((k*255-SP[0], 100-SP[1], 456-SP[2]))
    for g in [q for q in new.values() if q.parent == a]: P_ = g.parent; e = bpy.data.objects.new(f'{g.name} mount', None); e['mount'] = 1; col.objects.link(e); e.empty_display_size = .5; e.parent = a; e.location = base*U; g.parent = e
    hinge(P, a, (-1, 1, -1), 120, 'cruise')
P.place(GM, 'Cabin gimbal', at(None, 0, 0, 0), (0, 0, GIM), .08, .8, 'Turns the cabin so the seats stay upright in flight.')
P.place(DK, 'Rotor deck', at(None, 0, 0, 0), (0, 0, DECK_), .15, .85, 'Carbon frame with eight ducts.')
for i, (x, y) in enumerate(FRONTR+REARR): P.place(RT, f'Rotor {i+1}', at(None, x, y, RZ), (0, 0, ROT), .12, .85, 'Motor and propeller.')
P.place(BT, 'Battery', at(None, 0, 0, 0), (0, 0, BAT), .2, .9, 'Floor battery between the axles.')
P.place(AV, 'Flight computer', at(None, 0, -1960, 372), (0, 0, CHA+330), .2, .9, 'Keeps the car level by adjusting all eight motors.')
P.place(CH, 'Space frame', at(None, 0, 0, 0), (0, 0, CHA), .2, .9, 'Tubes, rails and power electronics.')
for y, n in ((-YR, 'Front'), (YR, 'Rear')):
    P.place(AX, f'{n} axle', at(None, 0, y, 0), (0, 0, 0), 0, 1, 'Suspension, brakes and wheel motors.', skip=() if y < 0 else ('Steering rack',))
    for k, sd in ((1, 'left'), (-1, 'right')): P.place(WH, f'{n} wheel, {sd}', at(None if k > 0 else Matrix.Rotation(pi, 4, 'Z'), k*848, y, 380), (k*420, 0, 0), .3, 1, 'Hidden behind a cover when driving.')
def roll(P, h0=900., h1=1560.):
    """'cruise' slider: roll the whole car 90 degrees on to its side and lift it off the ground"""
    t = P.top; t.rotation_mode = 'AXIS_ANGLE'; t.rotation_axis_angle = (0, 0, 1, 0); s = 'smoothstep(0,1,o)'
    for path, i, ex in (('rotation_axis_angle', 0, f'-{pi/2:.6f}*{s}'), ('location', 0, f'{h0*U:.3f}*sin({pi/2:.6f}*{s})'), ('location', 2, f'{h0*U:.3f}*(1-cos({pi/2:.6f}*{s}))+{(h1-h0)*U:.3f}*{s}')):
        d = t.driver_add(path, i).driver; d.type = 'SCRIPTED'; v = d.variables.new(); v.name = 'o'; v.targets[0].id = P.ctrl; v.targets[0].data_path = '["cruise"]'; d.expression = ex
roll(P); P.view['ALL'] = (Q3, (.95, -1, .3)); P.save(sys.argv[1])
