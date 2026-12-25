"""Rear of the server, drawn facing the viewer from the rear photo and turned round by build.py. The rear face is y = -450 here."""
from common import *
from front import COLX, FANZ
def rear(FAN):
    c = Comp('REAR', 'Rear frame and fans'); E = 'Rear frame'; c.group(E); c.group('Upper grille', (0, -260, 40), 0, .7); c.group('Rear fans', (0, -170, 0), .1, .85); c.group('Exhaust fans', (0, 190, 0), .1, .9); y = YF
    b = B(); b.prism(rect(-216, -309, 216, 309).difference(rect(-213.6, -320, 213.6, 306)), y, y+16, 'shell'); c.part(E, 'Rear edge', b, .3, 'Folded steel edge.')
    b = B(); b.prism(rect(-213.6, -309, 213.6, 306).difference(rect(-209.6, -320, 209.6, 302.4)), y+1.2, y+14, 'redf'); c.part(E, 'Rear red trim', b, .4, 'Repeats the red line of the front.')
    b, k = B(), B(); outer = FR(229.4, 278.6, 794.6, 718.6); win = [rect(x-47.8, z-54.4, x+47.8, z+54.4) for x in COLX for z in FANZ]+[FR(243, 580, 780.6, 691)]; sheet_axis(b, outer.difference(unary_union(win)), y+3, y+5.5, 'shell'); [b.box(FX(p)-(1 if p > 300 else 6), FX(p)+(1 if p < 700 else 6), y+3, y+5.5, -309, FZ(718.6), 'shell') for p in (237, 333.5, 424, 514.5, 603.5, 693.5, 786.8)]; b.box(-208.4, 208.4, y+3, y+14, -311, FZ(917.6), 'shell'); b.box(-208.4, 208.4, y+5.5, y+18, FZ(280.6), FZ(278.6), 'shell')
    b.prism(FR(247, 693.5, 777, 713, 1), y+1.6, y+3.2, 'shell2')
    for x0, x1, a, e in ((455, 555, 468, 540), (575, 675, 589, 661)): b.prism(outline(FR(x0, 695, x1, 711.5, 1.6), .8), y+.9, y+1.6, 'shell'); b.prism(FR(a, 696.5, e, 710, .8), y+.2, y+1.6, 'shell2'); [recess_screw(k, FX(p), y+1.6, FZ(703.5), 2.1) for p in (x0+5, x1-6)]
    for p in (283, 302, 721, 741): ringlathe(k, [(.01, 0), (4.3, 0), (4.3, 1.2), (3.6, 2), (.01, 2)], 'hpipe', (FX(p), y+1.6, FZ(703.5)), -1, 28); screw(k, FX(p), y-.4, FZ(703.5), 2.1, 'hpipe')
    c.part(E, 'Rear centre frame', b, .25, 'Openings for the fans, the network modules and six power supplies.'); [recess_screw(k, FX(p), y+3, FZ(q), 2.3) for p in (235.5, 788.5) for q in (305, 398, 461, 553, 600, 674)]; c.part(E, 'Rear screws and earth studs', k, 0, 'The four copper-coloured studs are earth points.', recalc=True)
    b = B(); hexplate(b, FR(229.4, 113, 794.6, 277.6, 1.2), FR(251, 122.5, 773, 270), 8.05, y+2, y+4, 'shell2'); [b.box(FX(229.4)+.6, FX(794.6)-.6, y+4, y+14, z, z+1.4, 'shell2') for z in (FZ(277), FZ(115))]; c.part('Upper grille', 'Upper exhaust grille', b, 0, 'Warm air from the accelerators leaves here.')
    for i, (z, x) in enumerate([(z, x) for z in FANZ for x in COLX]): embed(c, 'Rear fans', FAN, None, Matrix.Translation((x, y+2.2, z)), f'Rear fan {i+1}')
    for i, x in enumerate(COLX): embed(c, 'Exhaust fans', FAN, ('Front blades', 'Front hub', 'Fan housing', 'Front motor coils', 'Rear blades', 'Rear hub', 'Blind-mate connector'), Matrix.Translation((x, y+2, FZ(200))), f'Exhaust fan {i+1}')
    return c
