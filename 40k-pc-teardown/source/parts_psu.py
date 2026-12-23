"""ATX power supply, 86 x 140 x 150 mm, standing upright as it sits in the case. +Y is the rear of the PC, +X the fan side.
The reference pack shows only the empty bay, so this is a standard ATX unit sized to fit it, not a specific product."""
from lib import *

def hexgrid(area, r, wall):
    """hexagon openings that fit fully inside an area"""
    x0, z0, x1, z1 = area.bounds; px = r*3**.5+wall; pz = px*3**.5/2; H = []; j = 0; z = z0+r
    while z < z1:
        x = x0+r+(px/2 if j % 2 else 0)
        while x < x1:
            h = Polygon([(x+r*cos(pi/6+k*pi/3), z+r*sin(pi/6+k*pi/3)) for k in range(6)])
            if area.contains(h): H.append(h)
            x += px
        z += pz; j += 1
    return unary_union(H)

def build_psu():
    mat('tape', 'Transformer tape', (226, 178, 58), 0, .42); mat('cap', 'Capacitor sleeve', (28, 30, 44), 0, .3, coat=.4); mat('pcbg', 'Power supply board', (26, 74, 58), 0, .45); mat('rocker', 'Rocker switch', (24, 24, 27), 0, .28)
    c = Comp('PSU', 'ATX power supply'); X, Y, Z = 43., 70., 75.
    c.group('Fan side', (120, 0, 0), .0, .5); f = c.groups['Fan side']; c.group('Fan', (78, 0, 0), .1, .6); c.groups['Fan'].rotation_euler = (0, 0, radians(90)); c.group('Housing', (-110, 0, 0), .2, .8); c.group('Rear face', (0, 100, 0), .1, .7); c.group('Modular sockets', (0, -90, 0), .1, .7); c.group('Electronics', (0, 0, 0))
    # housing: a folded steel tray, open on the fan side
    b = B(); b.prism(outline(rrect(-X, -Z, X+20, Z, 1.6), 1.2).intersection(rect(-X-1, -Z-1, X-1.4, Z+1)), -Y, Y-1.2, 'white'); c.part('Housing', 'Steel housing', b, 0, 'Folded steel shell. It also shields the rest of the PC from electrical noise.')
    b = B(); b.box(-X-.25, -X, -52, 52, -34, 34, 'silk')
    for i, w in enumerate((60, 84, 84, 84, 40)): b.box(-X-.35, -X-.25, -44, -44+w, 20-i*11, 23-i*11, 'grey')
    c.part('Housing', 'Rating label', b, 0, 'Where the voltages and currents are printed. Left blank here, because the model is not known.')
    # fan side
    sq = rect(-Y, -Z, Y-1.2, Z); hole = circ(0, 0, 62, 96); cs = [(s*52.5, t*52.5) for s in (-1, 1) for t in (-1, 1)]
    b = B(); b.prism(sq.difference(hole).difference(unary_union([circ(y, z, 2, 16) for y, z in cs])), X-1.2, X, 'white', 'x'); c.part('Fan side', 'Fan side panel', b, 0, 'Faces the mesh panel of the case, so the supply breathes cool outside air.')
    b = B()
    for r in range(12, 63, 7): b.prism(circ(0, 0, r+.8, 72).difference(circ(0, 0, r-.8, 72)), X+.4, X+2, 'nickel', 'x')
    b.prism(circ(0, 0, 9, 40), X+.3, X+2.1, 'nickel', 'x')
    for k in range(4): a = pi/4+k*pi/2; b.prism(line([(8*cos(a), 8*sin(a)), (74*cos(a), 74*sin(a))], 2), X, X+1, 'nickel', 'x')
    c.part('Fan side', 'Chrome fan guard', b, .3, 'Keeps cables and fingers out of the blades.'); b = B()
    for y, z in cs: screw(b, X+1, y, z, 3.2, 'steel', 'x', 1)
    c.part('Fan side', 'Fan screws', b, 0)
    # fan, built facing -Y inside a group that is turned to face +X
    y0, y1 = -X+1.8, -X+22; b = B(); fr = rrect(-60, -60, 60, 60, 7).difference(circ(0, 0, 57.5, 96)); b.prism(fr, y0, y0+3, 'black'); b.prism(fr, y1-3, y1, 'black'); b.prism(circ(0, 0, 59.4, 96).difference(circ(0, 0, 57.5, 96)), y0+3, y1-3, 'black')
    for k in range(4): a = k*pi/2+.5; b.prism(line([(18*cos(a), 18*sin(a)), (58*cos(a), 58*sin(a))], 4), y1-2.4, y1-.4, 'black')
    c.part('Fan', 'Fan frame', b, .3, 'A quiet 120 mm fan. It pulls air over the hot parts and pushes it out of the back.')
    ob = c.part('Fan', 'Fan blades', blades(9, 18, 56, -30, 38, 34, y0+3, y1-5, 1.5, 'white2'), 0, 'Seen through the guard.', origin=(0, 0, 0), recalc=True, smooth=60); ob['spin'] = 1
    b = B(); b.lathe([(.01, y0+1.6), (17.5, y0+1.6), (19, y0+3), (19, y1-3.5)], 'white2', n=64); b.lathe([(.01, y0+1.3), (12, y0+1.3), (12, y0+1.7)], 'nickel', n=48); ob = c.part('Fan', 'Fan hub', b, 0, 'Holds the motor.', origin=(0, 0, 0)); ob['spin'] = 1
    # rear face: mains inlet and switch at the bottom, honeycomb above
    face = rrect(-X, -Z, X, Z, 1.6); IN = (-10, -44); SW = (21, -44); inl = cham(IN[0]-14, IN[1]-11, IN[0]+14, IN[1]+11, 3.5); swh = rect(SW[0]-7, SW[1]-11, SW[0]+7, SW[1]+11); hx = hexgrid(rect(-33, -27, 33, 62), 2.9, 1.1); sc = [(-30.2, 69), (30.2, 69), (-30.2, -69), (30.2, -69)]
    b = B(); b.prism(face.difference(unary_union([hx, inl, swh])), Y-1.2, Y, 'white'); c.part('Rear face', 'Rear face', b, 0, 'The honeycomb lets the warm air out. Every opening is real geometry.')
    b = B(); ear = unary_union([inl.buffer(2.2, join_style=2), poly([(IN[0]-24, IN[1]-4), (IN[0]-24, IN[1]+4), (IN[0]-14, IN[1]+12), (IN[0]+14, IN[1]+12), (IN[0]+14, IN[1]-12), (IN[0]-14, IN[1]-12)])]).intersection(rect(-34, -70, SW[0]-9.6, 0)); cav = cham(IN[0]-12, IN[1]-8.5, IN[0]+12, IN[1]+8.5, 3.5)
    b.prism(ear.difference(cav), Y, Y+2.2, 'black'); b.prism(outline(inl, 1.4), Y-20, Y, 'black'); b.prism(inl, Y-21, Y-19, 'black'); c.part('Rear face', 'Mains inlet', b, .4, 'Standard IEC C14 socket for the wall cable.')
    b = B()
    for x, z in ((-7, -1.5), (0, 3), (7, -1.5)): b.box(IN[0]+x-1, IN[0]+x+1, Y-19, Y-3, IN[1]+z-2.4, IN[1]+z+2.4, 'nickel')
    c.part('Rear face', 'Inlet pins', b, .2, 'Live, neutral and earth.')
    b = B(); b.prism(outline(swh.buffer(1.8, join_style=2), 2.6), Y, Y+1.8, 'black'); b.prism(swh, Y-14, Y-1.2, 'black'); c.part('Rear face', 'Switch frame', b, .3); b = B(); k = B()
    k.prism(poly([(Y-1, -10), (Y+1.2, -10), (Y+1.6, 0), (Y+4.4, 10), (Y-1, 10)]), SW[0]-6, SW[0]+6, 'rocker', 'x'); b.join(k, Matrix.Translation((0, 0, SW[1]))); c.part('Rear face', 'Power switch', b, .3, 'Cuts the mains completely. Turn it off before opening a PC.')
    b = B(); b.prism(line([(SW[0], SW[1]+3.2), (SW[0], SW[1]+7.6)], 1.1), Y+2.2, Y+4.2, 'silk'); b.prism(circ(SW[0], SW[1]-5, 2.5, 28).difference(circ(SW[0], SW[1]-5, 1.6, 28)), Y+1, Y+1.75, 'silk'); c.part('Rear face', 'Switch marks', b, 0)
    # modular panel on the inside end
    sock = [(-16, 52, 13, 5), (14, 52, 6, 4), (-18, 27, 4, 4), (8, 27, 4, 4), (-18, 4, 4, 4), (8, 4, 4, 4), (-18, -19, 6, 3), (10, -19, 6, 3), (-18, -42, 6, 3), (10, -42, 6, 3)]
    sock = [(-14, 56, 12, 2), (-22, 38, 4, 2), (4, 38, 4, 2), (-22, 20, 4, 2), (4, 20, 4, 2), (-9, 2, 8, 2), (-22, -16, 6, 1), (8, -16, 6, 1), (-22, -34, 6, 1), (8, -34, 6, 1)]; R_ = []
    for x, z, nx, nz in sock: w = nx*4.2+2.4; R_.append((max(-37, min(x-6, 37-w)), z-5.5, w, 11, nx, nz))
    b = B(); b.prism(face.difference(unary_union([rect(x, z, x+w, z+h) for x, z, w, h, _, _ in R_])), -Y, -Y+1.2, 'white'); c.part('Modular sockets', 'Socket panel', b, 0, 'Detachable cables plug in here, so only the ones you need go in the case.')
    b = B(); g = B()
    for x, z, w, h, nx, nz in R_:
        r = rect(x, z, x+w, z+h); b.prism(outline(r, 1), -Y-3, -Y+12, 'black'); b.prism(r, -Y+9, -Y+12, 'black')
        for i in range(nx):
            for j in range(2): cx, cz = x+2.4+i*4.2+1, z+3+j*5; b.prism(outline(rrect(cx-1.9, cz-1.9, cx+1.9, cz+1.9, .5), .55), -Y-2, -Y+9, 'black'); g.box(cx-.5, cx+.5, -Y+1, -Y+9, cz-.5, cz+.5, 'gold')
    c.part('Modular sockets', 'Sockets', b, 0, 'Wide ones feed the motherboard, processor and graphics card. Slim ones feed drives.'); c.part('Modular sockets', 'Socket pins', g, 0)
    # electronics, laid out like a typical unit; illustrative
    n = 'Illustrative: based on how a typical supply is laid out.'; P = -36.
    b = B(); b.prism(rect(-64, -70, 60, 70), P-.8, P+.8, 'pcbg', 'x'); c.part('Electronics', 'Main board', b, 0, 'Carries every stage of the conversion from mains to 12 volts. '+n)
    b = B(); cap = lambda y, z, r, h, m='cap': (b.cyl((P+.8, y, z), r, h, m, 'x', 40), b.cyl((P+.8+h, y, z), r*.86, .3, 'steel', 'x', 40))
    cap(30, 40, 14, 38); cap(30, 9, 14, 38); c.part('Electronics', 'Main capacitors', b, .5, 'Store energy so the supply rides through short dips. They can hold a dangerous charge long after the plug is pulled. '+n)
    b = B(); b.box(P+1, P+34, -20, 14, -34, -4, 'black'); b.box(P+7, P+28, -20.8, 14.8, -30, -8, 'tape'); c.part('Electronics', 'Main transformer', b, .8, 'Steps the voltage down and keeps the mains side fully separated from the PC side. '+n)
    b = B()
    for y in (-34, 56):
        b.box(P+1, P+40, y-1.5, y+1.5, -30, 60, 'fin')
        for i in range(9): b.box(P+4+i*4, P+5.2+i*4, y+1.5, y+7, -30, 60, 'fin') if y < 0 else b.box(P+4+i*4, P+5.2+i*4, y-7, y-1.5, 36, 60, 'fin')
    c.part('Electronics', 'Heatsinks', b, .2, 'Aluminium bars that cool the switching transistors. '+n)
    ring = lambda y, z, r0, r1, m: b.prism(circ(y, z, r1, 48).difference(circ(y, z, r0, 32)), P+3, P+16, m, 'x'); b = B(); ring(36, -28, 6, 14, 'copper'); ring(40, -56, 5, 10, 'copper')
    for a_ in range(18): t = a_*pi/9; b.prism(line([(36+6*cos(t), -28+6*sin(t)), (36+14.6*cos(t), -28+14.6*sin(t))], 1.3), P+2.2, P+16.8, 'copper', 'x')
    c.part('Electronics', 'Copper coils', b, .4, 'Filter electrical noise and smooth the current. '+n)
    b = B()
    for i in range(5): cap(-52, 48-i*17, 5, 22, 'slot'); cap(-20, 54-i*13, 4, 17, 'slot') if i < 4 else None
    c.part('Electronics', 'Output capacitors', b, .3, 'Smooth the 12 volt output. '+n)
    b = B(); b.box(P+1, P+15, 6, 26, -62, -48, 'tape'); b.box(P+1, P+13, -8, 2, -62, -46, 'chip'); b.box(P+1, P+30, -46, -44, -66, -36, 'pcbg'); b.box(P+8, P+18, -47.2, -46, -58, -48, 'chip'); c.part('Electronics', 'Filter and control parts', b, .3, 'A small controller watches the output and shuts down if anything goes wrong. '+n)
    return c
