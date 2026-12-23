from common import *
from board import MEM
def heatsink():
    c = Comp('HEATSINK', 'Heatsink'); c.group('Front frame', (0, -42, 0), .0, .7); c.group('Fins'); c.group('Heat pipes', (0, 0, 78), .15, .9); c.group('Vapour chamber', (0, 62, 0), .2, 1); c.group('Thermal pads', (0, 92, 0), .2, 1)
    def fins(n, x0, x1, y0, y1, z0, z1, note):
        p = 1.9; k = int((x1-x0)/p)+1; b = B(); t = 2*(y1-y0)/25; b.prism(Polygon([(x0, y0), (x0+.4, y0), (x0+.4+t, y1), (x0+t, y1)]), z0, z1, 'bronze', 'z')      # fins lean 4 degrees, so they look dense from the front
        for z in (z0+7, z1-7): b.box(x0+.4, x0+p, y0, y0+.4, z-1.3, z+1.3, 'bronze')      # folded tabs keep the fins evenly spaced
        c.part('Fins', n, b, 0, note, arr=(k, (p, 0, 0)))
    fins('Left fin stack', -153, -32, -7.6, 17.4, -60, 62, 'Sits over the GPU and takes the most heat.'); fins('Middle fin stack', -15, 1, -7.6, 17.4, -60, 62, 'Full-depth section beside the heat pipe bend.')
    fins('Shallow fin stack', 3, 73, -7.6, 14.5, -60, 62, 'Cut back to clear the power connector and the end of the circuit board.'); fins('Flow-through fin stack', 75, 156, -7.6, 18.4, -60, 62, 'Nothing sits behind these fins, so air passes straight through to the rear fan.')
    b = B()
    for x, s in ((-154.6, -1), (157.4, 1)): b.prism(rrect(-7.4, -60, 14 if s < 0 else 18.4, 62, 1.2), x, x+s*1.2, 'aub', 'x')
    for i in range(36): z = -54.5+i*3.1; b.box(158.6, 161.6, -4, 15, z, z+.5, 'bronze')
    b.box(159, 160, -4, -3, -55, 55, 'aud'); b.box(159, 160, 14, 15, -55, 55, 'aud'); c.part('Fins', 'End plates', b, .12, 'Close both ends of the fin stack.')
    N = ' Liquid inside boils at the hot end and condenses at the cool end, moving heat far faster than solid copper.'
    for i, z in enumerate((-42, -15, 13, 41)):             # starts in the left stack, turns back at the bracket end, then crosses to the right stack
        c.tube('Heat pipes', f'Long heat pipe {i+1}', [((-28, 1, z), (-20, 1, z), (-60, 1, z)), ((-152, 1, z), (-120, 1, z), (-159, 1, z)), ((-163.5, 6.6, z), (-163.5, 3, z), (-163.5, 10.5, z)), ((-152, 12.4, z), (-159, 12.4, z), (-120, 12.4, z)), ((-34, 12.4, z), (-60, 12.4, z), (-24, 12.4, z)), ((-14, 1, z+2), (-24, 1, z+2), (0, 1, z+2)), ((160, 1, z+2), (100, 1, z+2), (164, 1, z+2))], 3., 'pipe', 'One of four pipes that loop through the left fins and cross to the far end.'+N)
        c.tube('Heat pipes', f'Short heat pipe {i+1}', [((-31, 15., z+8), (-40, 15., z+8), (-22, 15., z+8)), ((2, 10, z+9), (-8, 10, z+9), (20, 10, z+9)), ((161, 10, z+9), (100, 10, z+9), (165, 10, z+9))], 3., 'pipe', 'Carries heat straight from the vapour chamber to the rear fan section.'+N)
    b = B()
    for z in (-42, -15, 13, 41): b.cyl((160, 1, z+2), 3, 4.5, 'pipe', 'x', 28, .8); b.cyl((161, 10, z+9), 3, 4.5, 'pipe', 'x', 28, .8); b.cyl((-28, 1, z), 3, 6, 'pipe', 'x', 28, .8)
    c.part('Heat pipes', 'Pipe tips', b, .1, 'Each pipe is sealed by a pinched, soldered tip.')
    # frame facing the fans
    b, k = B(), B(); y0, y1 = -8.9, -7.7
    for s in (-1, 1): b.prism(rrect(-156, s*55-2.2, 158, s*55+2.2, 1), y0, y1, 'frame')
    for x in (-153.5, -102, -30, 40, 88, 156): b.prism(rrect(x-3, -56, x+3, 56, .8), y0-.35, y1, 'frame'); [screw(k, x, y0-.35, z, 1.5, 'steel') for z in (-55, -8, 8, 55)]
    c.part('Front frame', 'Retaining frame', b, .15, 'Nickel-plated frame that squares up the fins and holds the fans.'); c.part('Front frame', 'Frame screws', k, 0)
    b = B()
    for x0, x1 in ((-150, -105), (-99, -33), (3, 37), (43, 85), (91, 153)): b.perf(x0, -3.2, int((x1-x0)/1.6), 4, 1.6, .56, y0, y0+.7, 'aub', seg=8)
    c.part('Front frame', 'Perforated strips', b, 0, 'Bridge the fin tops along the middle.')
    # vapour chamber: one plate over GPU, memory and power stages
    g = rrect(-168, -58, 56, 60, 3).difference(rect(26, 45, 60, 70)).difference(unary_union([circ(GX+sx*31.5, GZ+sz*35, 4.4, 28) for sx in (-1, 1) for sz in (-1, 1)])).difference(rect(-170, -60, -158, -20)); b = B(); b.prism(g, 18, 21.4, 'copper'); b.prism(cham(GX-27, GZ-26, GX+27, GZ+26, 3), 21.4, 24.6, 'copper'); b.prism(rrect(GX-15, GZ-15, GX+15, GZ+15, 1), 24.6, 25.95, 'cumill')
    ch = unary_union([rrect(x0, z0, x1, z1, 1.2) for x0, x1, z0, z1 in ((-160, -112, 48, 55), (-18, 22, 48, 55), (-160, -112, -55, -48), (-18, 50, -55, -48))]); b.prism(outline(ch, .5), 21.4, 21.7, 'copper'); c.part('Vapour chamber', 'Vapour chamber', b, .3, 'A flat, sealed copper box with a little liquid inside. It spreads the heat of the GPU over its whole surface.')
    b = B(); b.prism(rrect(GX-13, GZ-13.5, GX+13, GZ+13.5, .6), 25.95, 26.05, 'paste'); c.part('Vapour chamber', 'GPU thermal pad', b, 0, 'Phase-change pad. It softens when warm and fills tiny gaps above the chip.')
    b, k = B(), B()
    for x0, x1, z0, z1 in MEM+[(-133.5, -126.5, -52, 46), (4.5, 11.5, -52, 46), (-17.4, -11, -52, 46)]: b.prism(rrect(x0+.6, z0+.6, x1-.6, z1-.6, .4), 26.3, 28.3, 'tpad'); k.prism(rrect(x0+.2, z0+.2, x1-.2, z1-.2, .8), 21.3, 26.3, 'copper')
    c.part('Thermal pads', 'Thermal pads', b, .1, 'Soft pads carry heat from the memory and power stages to the copper.'); c.part('Vapour chamber', 'Contact blocks', k, .3, 'Raised copper reaches down to the memory and power stages.')
    return c

