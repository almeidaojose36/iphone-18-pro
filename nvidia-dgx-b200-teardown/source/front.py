"""Front of the server, traced from the front photo. Coordinates are those of the whole server: the rack ears' face is y = -430."""
from common import *
import fan as fanmod, drive as drivemod
FANP = [(FX(x), FZ(y)) for y in ROWS for x in COLS]; BAYS = [(FX(x), FZ(y)) for y in (850, 887) for x in (240, 421, 602, 782)]
def front(FAN, DRV):
    c = Comp('FRONT', 'Front panel'); E, Z_ = 'Rack ears and frame', 'Gold bezel'; c.group(E); c.group(Z_, (0, -330, 0), 0, .7); c.group('Centre bar', (0, -210, 0), .05, .75); c.group('Fan modules', (0, 190, 0), .1, .85); c.group('Front drives', (0, -170, 0), .1, .85); C_ = 'Drive cage'; c.group(C_, (0, 250, 0), .2, .9); y = YF
    # ---- ears
    b, k, m = B(), B(), B()
    for s in (-1, 1):
        X = lambda p: s*abs(FX(p)); g = FR(52, 140, 99, 919, 3).difference(unary_union([rrect(FX(68)-4.8, FZ(p)-3.4, FX(68)+4.8, FZ(p)+3.4, 3.3) for p in (198, 314, 678, 762, 863)]+[circ(FX(77), FZ(p), 1.9, 18) for p in (361, 652)])); g = g if s < 0 else affinity.scale(g, -1, 1, origin=(0, 0)); sheet_axis(b, g, y, y+3, 'ear'); b.box(*sorted((s*216.4, s*219)), y+3, y+34, -221, 221, 'ear')
        x = X(67); pipe(k, [(x, y+3, FZ(589)), (x, y-37, FZ(589)), (x, y-37, FZ(440)), (x, y+3, FZ(440))], 4.9, 'black', 15, 20, 7)
        [recess_screw(m, X(px), y, FZ(p), 2) for px, p in ((67, 164), (74, 253), (74, 834), (68, 896))]
        for p in (405, 622): ringlathe(m, [(.01, 0), (5, 0), (5, 1), (4.4, 1.6), (4.4, 6.6), (3.8, 7.2), (.01, 7.2)], 'black_metal', (X(68), y, FZ(p)), -1, 28); screw(m, X(68), y-7.2, FZ(p), 2.6, 'gunscrew')
    c.part(E, 'Rack ears', b, .4, 'Bolt the 10U server to the front posts of a 19-inch rack.'); c.part(E, 'Pull handles', k, 0, 'For sliding the server out of the rack.', recalc=True); c.part(E, 'Ear screws and thumbscrews', m, 0, 'The four thumbscrews fix the server in the rack.', recalc=True)
    # ---- frame with fan and drive openings
    b, k = B(), B(); usb = [rrect(FX(u-12), FZ(822.5), FX(u+12), FZ(811.5), .5) for u in (283, 327)]; dr = [rect(x-40.6, z-10, x+40.6, z+10) for x, z in BAYS]; vg = poly([(FX(679), FZ(808.5)), (FX(709), FZ(808.5)), (FX(706.5), FZ(822)), (FX(681.5), FZ(822))]).buffer(-.6).buffer(.9); bt = [(FX(u), FZ(816)) for u in (745, 773)]
    top = rect(-214, FZ(803), 214, 221).difference(unary_union([rect(x-39.7, z-39.7, x+39.7, z+39.7) for x, z in FANP])); low = rect(-214, -221, 214, FZ(803)).difference(unary_union(dr+usb+[vg]+[circ(a, e, 4, 24) for a, e in bt])); sheet_axis(b, top, y+1, y+3, 'shell2'); sheet_axis(b, low, y-1.5, y+1, 'shell'); b.box(-214, 214, y+1, y+36, 219.6, 221, 'shell'); b.box(-214, 214, y+1, y+36, -221.4, -220, 'shell'); [b.box(*sorted((s*214, s*212.6)), y+3, y+36, -220, 219.6, 'shell') for s in (-1, 1)]; c.part(E, 'Front frame', b, 0, 'Black steel frame that holds twenty fans and eight drives.')
    b = B(); z0, z1 = FZ(790), FZ(168); xs = [(FX(a)+FX(e))/2 for a, e in zip(COLS, COLS[1:])]
    for lo, hi, zc in ((FZ(447), FZ(170), FZ(310)), (FZ(790), FZ(505), FZ(647))): [b.box(x-.45, x+.45, y+.2, y+1, lo, hi, 'steel') for x in xs]; b.box(FX(130), FX(894), y+.2, y+1, zc-.45, zc+.45, 'steel')
    c.part(E, 'Steel fan guides', b, 0, 'Bright steel edges between the fan bays.')
    b = B()
    for q in usb: x0, z0, x1, z1 = q.bounds; b.prism(q.buffer(.7).difference(q), y-2.1, y+12, 'hexgold'); b.box(x0+.8, x1-.8, y, y+10, z1-2.6, z1-1.2, 'black'); [b.box(x0+2+i*2.6, x0+3.2+i*2.6, y+.5, y+8, z1-2.7, z1-2.6, 'gold') for i in range(4)]; b.prism(q, y+11, y+12, 'black')
    b.prism(vg.buffer(.8).difference(vg), y-4.5, y+4, 'hexgold'); b.prism(vg, y-3.6, y+3, 'black'); b.prism(rrect(FX(668), FZ(823), FX(721), FZ(809), 2).difference(vg), y-2.3, y-1.5, 'hexgold'); [b.cyl((FX(694.5)+(i-2)*2.2+(.5 if j == 1 else 0), y-3.6, FZ(815.5)+(1-j)*2), .42, -.1, 'gold', n=8) for i in range(5) for j in range(3)]
    for s in (-1, 1): ringlathe(b, [(.01, 0), (2.2, 0), (2.2, 3.4), (.01, 3.4)], 'hexgold', (FX(694.5+s*22), y-2.3, FZ(816)), -1, 6)
    c.part(E, 'Front USB and display ports', b, 0, 'For a keyboard and monitor when standing at the rack.'); b = B(); [b.cyl((a, y-1.9, e), 3.7, 3.2, 'shell2', n=32) for a, e in bt]; c.part(E, 'Power and ID buttons', b, 0, recalc=True)
    b = B(); [b.box(FX(u)-1.1, FX(u)+1.1, y-1.62, y-1.4, FZ(816)-1.1, FZ(816)+1.1, 'gled' if i < 2 else 'gund') for i, u in enumerate((591, 606, 621, 636))]; [b.box(FX(u)-1, FX(u)+1, y-1.62, y-1.4, FZ(v)-1, FZ(v)+1, 'cagef') for u in (152, 333, 514, 694) for v in (850, 887)]; c.part(E, 'Status lights and bay marks', b, 0)
    # ---- fault light on the right ear, where NVIDIA's bezel figure shows it
    fx, fz = 224, 105; tri = lambda q: Polygon([(fx+q*sin(k*2*pi/3), fz+q*cos(k*2*pi/3)) for k in range(3)]).buffer(.5); b = B(); b.prism(tri(3.2).difference(tri(2.3)), y-.5, y+.2, 'black'); b.prism(tri(2.3), y-.2, y+.2, 'gund'); c.part(E, 'Fault light', b, 0, 'Lights up amber when something fails, such as a power supply. Position from NVIDIA\'s guide.')
    L_ = 'Fault light on'; c.group(L_); b = B(); b.prism(tri(2.35), y-.6, y-.21, 'aledx'); c.part(L_, 'Fault light, lit', b, 0, 'Amber: something needs attention.'); c.groups[L_].scale = (.0001,)*3
    # ---- champagne bezel: two hexagon grilles standing 27 mm proud, sides slanted
    yb, yf = y-.5, y-27; xo, xi = 213.6, FX(890)+1.2
    for nm, v0, v1, w0, w1, holes in (('Upper', 153, 453, 172, 446, lambda q: lattice(267, 99, q, 5.1)), ('Lower', 494, 803, 503, 788, lambda q: lattice(619, 88, q, 5.1))):
        zt, zb = FZ(v0), FZ(v1); inner = rect(-FX(890)-.4, FZ(w1), FX(890), FZ(w0)); b = B(); sheet_axis(b, rect(-xi, zb, xi, zt).difference(holes(inner)), yf, yf+3, 'champ')
        for s in (-1, 1): p = [(s*xi, yf), (s*xo, yf+17), (s*xo, yb), (s*(xo-2.4), yb), (s*(xo-2.4), yf+18), (s*(xi-1), yf+3), (s*(xi-1), yf)]; b.prism(poly(p), zb, zt, 'champ', 'z')
        tz = poly([(-xi, yf+3), (xi, yf+3), (xo-2.4, yf+18), (xo-2.4, yb), (-xo+2.4, yb), (-xo+2.4, yf+18)]); b.prism(tz, *((zt-2.2, zt) if nm == 'Upper' else (zb, zb+2.2)), 'champ', 'z'); c.part(Z_, nm+' bezel', b, .5, 'Brushed champagne metal. The large hexagons are the family look of DGX systems and leave most of the front open for air.')
    b = B(); zt, zb = FZ(453.6), FZ(493.4); q = poly([(-xi, yf+3), (xi, yf+3), (xo, yf+19), (xo, yb), (-xo, yb), (-xo, yf+19)]); b.prism(q, zb, zt, 'shell', 'z'); c.part('Centre bar', 'Centre bar', b, .8, 'Black bar that joins the two halves of the bezel.')
    # ---- fans and drives: linked copies
    for i, (x, z) in enumerate(FANP): embed(c, 'Fan modules', FAN, None, Matrix.Translation((x, y+1.6, z)), f'Fan {i+1}')
    for i, (x, z) in enumerate(BAYS): embed(c, 'Front drives', DRV, None, Matrix.Translation((x, y-2.6, z)), f'Drive {i+1}')
    # ---- cage and backplane
    b = B(); x0 = [FX(240)-41, FX(421)-41, FX(602)-41, FX(782)-41]
    for a in x0: b.prism(outline(rect(a, FZ(908), a+82, FZ(830)), .9), y+1.2, y+114, 'galv'); b.box(a+1, a+81, y+2, y+114, FZ(868.5)-.4, FZ(868.5)+.4, 'galv')
    c.part(C_, 'Drive cage', b, .1, 'Galvanised sleeves that guide each drive to its connector.')
    bx = (-190, FZ(914), 190, -178); im = [art(*bx, GREEN, s, 6, [([(a+30, -205), (a+30, -186)], 14, 1.2) for a in x0], [], [], 100, 30) for s in (5, 9)]; board_mat('bpl', 'Drive backplane', *bx, *im, GREEN['base']); yy = y+117; b = B(); sheet_axis(b, rect(*bx).difference(unary_union([rrect(x+22, z-5, x+36, z+5, 2) for x, z in BAYS])), yy, yy+2, 'bpl'); c.part(C_, 'Drive backplane', b, 0, 'Links the drives to the processor board. Slots let the air through.')
    b = B()
    for x, z in BAYS: b.prism(rrect(x-18, z-3.4, x+18, z+3.4, 1).difference(rect(x-16.4, z-1.6, x+16.4, z+1.6)), yy-5, yy, 'black'); [b.box(x-15+i*2, x-13.8+i*2, yy-4.4, yy-3, z-2.6, z-2.4, 'gold') for i in range(15)]; b.box(x-14, x+12, yy+2, yy+10, z-3.4, z+3.4, 'black'); b.box(x-12, x+10, yy+10, yy+10.2, z-1.4, z+1.4, 'gold'); [smd(b, x-34+i*3, z+2, .6, 1.1, yy+2, yy+3, 'ceramic') for i in range(5)]
    c.part(C_, 'Backplane connectors', b, .1, 'One socket per drive.', seg=1); return c
