"""python build.py <out> : builds the whole card. Needs the skill's kit folder on PYTHONPATH (kit/make.sh does this)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from studio import Project, at
import studio as st
from shroud import shroud; from board import board; from heatsink import heatsink; from backplate import backplate
reset(); P = Project('ROG Astral RTX 5090 Dhahab', 'rtx_5090_dhahab'); materials()
_studio = st.studio
def studio(S, size, name, views, refs=None):
    """kit studio plus broad soft lights, so the gold reads as gold straight on from every side"""
    c0 = Vector(views['_c'])*U; _studio(S, size, name, views, refs); k = size*U; col = bpy.data.collections[name+' studio']
    for nm, d, p in (('Front', (-.25, -1, .32), 22), ('Rear', (.25, 1, .32), 22), ('Left', (-1, -.1, .2), 14), ('Right', (1, -.1, .2), 14)):
        l = bpy.data.lights.new(name+' '+nm, 'AREA'); l.energy = p*k*k; l.size = k*2.8; o = bpy.data.objects.new(name+' '+nm, l); col.objects.link(o); v = Vector(d).normalized(); o.location = c0+v*k*4.2; o.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
    for nm, d, dist, w, h, r, p in (('Strip front', (-.35, -1, .2), .95, .22, 1.5, -.45, 3.4), ('Strip front low', (.5, -1, -.52), 1.5, .5, 1.5, .3, 6), ('Strip rear', (.4, 1, .2), .95, .22, 1.5, .45, 3.4), ('Strip rear low', (-.5, 1, -.5), 1.5, .5, 1.5, -.3, 5)):   # close softboxes: a sheen across the flat gold
        l = bpy.data.lights.new(name+' '+nm, 'AREA'); l.shape = 'RECTANGLE'; l.energy = p*k*k; l.size = k*w; l.size_y = k*h; o = bpy.data.objects.new(name+' '+nm, l); col.objects.link(o); v = Vector(d).normalized(); o.location = c0+v*k*dist; o.rotation_euler = ((-v).to_track_quat('-Z', 'Y') @ Matrix.Rotation(r, 3, 'Z').to_quaternion()).to_euler(); o.visible_camera = False
    for o in col.objects:
        if o.get('view') == 'Top': o.rotation_euler = (0, 0, 0)          # long-edge lettering the right way up
st.studio = studio
def onefan():
    c = Comp('FAN', 'Front fan'); c.group('Rotor', (0, -34, 0), .1, 1); c.group('Motor', (0, -12, 0), .2, .9); c.group('Frame', (0, 24, 0), .1, .9); fan(c, ('Rotor', 'Motor', 'Frame'), 0, -33.6); return c
SH = P.add(shroud(), (-.45, -1, .5), (-.8, -1, .6)); FN = P.add(onefan(), (-.5, -1, .4), (-1.1, -.8, .5)); HS = P.add(heatsink(), (-.5, -1, .6), (-.8, -1, .75)); BD = P.add(board(), (-.45, -1, .55), (-.6, -1, .5)); BP = P.add(backplate(), (.5, 1, .45), (1.0, 1, .5))
P.place(SH, 'Front shroud', at(None, 0, 0, 0), (0, -255, -78), .0, .7, 'Gold frame with turquoise inlay and light bar.')
for i, x in enumerate(FANS): P.place(FN, f'Front fan {i+1}', at(None, x, 0, 0), (0, -125, -32), .08+i*.05, .75+i*.05, 'One of three fans that push air into the heatsink.')
P.place(HS, 'Heatsink', at(None, 0, 0, 0), (0, 0, 0), .1, .9, 'Vapour chamber, eight heat pipes and the fin stack.')
P.place(BD, 'Circuit board', at(None, 0, 0, 0), (0, 0, 0), .2, .9, 'GPU, memory and power supply.', split={'Circuit board': ((0, 105, 46), .2, .9), 'I/O bracket': ((-34, 105, 46), .2, 1), 'X bracket': ((0, 150, 66), .2, 1)})
P.place(BP, 'Backplate and rear fan', at(None, 0, 0, 0), (0, 215, 100), .25, 1, 'Engraved plate and the fourth fan.')
P.view['ALL'] = ((-.42, -1, .5), (-.8, -1, .5)); P.save(sys.argv[1])
