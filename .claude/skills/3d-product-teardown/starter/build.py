"""Starter: a small USB desk fan. Copy this folder, then replace the parts with the real product's.
Millimetres. X right, -Y towards the viewer, Z up."""
import sys
from lib import *
from detail import *
from studio import Project, at, frame
reset(); P = Project('Desk fan', 'desk_fan'); palette()

def body():
    c = Comp('BODY', 'Fan body'); O = (0, 0, 0)
    c.group('Guard', (0, -75, 0), .0, .5); c.group('Blades', (0, -40, 0), .15, .65); c.group('Motor', (0, -8, 0), .3, .8); c.group('Rear shell', (0, 30, 0), .3, .9); c.groups['Rear shell']['shell'] = 1
    b = B()
    for r in (12, 20, 28, 36, 44): b.lathe([(r+.8*cos(a*pi/4), -16+.8*sin(a*pi/4)) for a in range(9)], 'nickel', n=96)
    for i in range(6): e = B(); e.cyl((0, -16, 11), .8, 34, 'nickel', 'z', 12); b.join(e, Matrix.Rotation(i*pi/3, 4, 'Y'))
    b.lathe([(45, -17), (49, -17), (50, -16), (50, -10), (45, -10), (45, -17)], 'white2', n=96); c.part('Guard', 'Chrome guard', b, 0, 'Keeps fingers out and lets air through.', origin=O)
    ob = c.part('Blades', 'Blades', blades(7, 9, 41, 34, 30, 34, -13, -3, 1.4, 'white2'), 0, 'Seven swept blades.', origin=O, recalc=True, smooth=60); ob['spin'] = 1     # spin: turns in the page
    b = B(); b.cyl((0, -14, 0), 10, 11, 'silver', n=48); ob = c.part('Blades', 'Hub', b, .8, 'Carries the magnet ring.', origin=O); ob['spin'] = 1
    b = B(); stator(b, -2, 6, 3.4, 11, 9, 6, .42); b.cyl((0, -5, 0), 1.2, 16, 'steel', n=20); b.cyl((0, -3, 0), 2.8, 11, 'brass', n=28); c.part('Motor', 'Motor coils and bearing', b, 0, 'Copper coils on a steel core. Illustrative.', origin=O)
    b = B(); b.lathe([(45, -9.5), (50, -9.5), (50, 14), (44, 22), (.01, 22), (.01, 20), (43, 20), (48, 13.4), (48, -8), (45, -8), (45, -9.5)][::-1], 'white2', n=96); c.part('Rear shell', 'Rear shell', b, 0, 'One moulded piece.', origin=O, recalc=True)
    b = B(); [screw(b, 36*cos(a), 22, 36*sin(a), 2.6, 'steel', 'y', 1) for a in (pi/4, 3*pi/4, 5*pi/4, 7*pi/4)]; c.part('Rear shell', 'Screws', b, 0)
    return c

def board():
    c = Comp('BOARD', 'Control board'); G = 'Circuit board'; c.group(G); c.group('Battery', (0, 24, 0), .1, .8); box = (-26, -26, 26, 26); Y = 0.
    art_ = [art(*box, GREEN, i, 16, [([(-6, 4), (-14, 4), (-20, 12)], 9, .7), ([(6, -4), (12, -10), (12, -22)], 8, .7)], [[(2, 24), (20, 24), (20, 6), (2, 6)]], [(-20, -17, 1.8, 'FAN CTRL  REV 1.0')], 50, 26) for i in (1, 2)]; board_mat('pcb1', 'Control PCB', *box, *art_, GREEN['base'])
    b = B(); b.prism(circ(0, 0, 25, 72), Y, Y+1.2, 'pcb1'); c.part(G, 'Board', b, 0, 'Charges the battery and drives the motor.')
    b, k, Q = B(), B(), []; b.box(-5, 5, Y-1.2, Y, -5, 5, 'chip'); leads(k, -5, 5, -5, 5, Y); Q.append((-4.6, 4.6, -4.6, 4.6, Y-1.23, -1, 15)); c.part(G, 'Controller', b, .1, 'Sets the fan speed.')
    b = B(); chokes(b, Q, 11, 14, 3.4, Y, 4.2); c.part(G, 'Inductor', b, .15, 'Smooths the charging current.')
    for x, z in ((-15, 8), (-15, 0), (-15, -8)): can(k, x, z, Y, 2.6, 6)
    R = random.Random(4)
    for _ in range(60):
        x, z = R.uniform(-22, 22), R.uniform(-22, 22)
        if math.hypot(x, z) < 22 and not (abs(x) < 7.5 and abs(z) < 7.5) and not (x > 6 and z > 9) and x > -11: smd(k, x, z, *R.choice([(.9, .5), (.5, .9)]), Y-.6, Y, R.choice(['ceramic', 'chip']))
    k.box(-4.5, 4.5, Y-3.2, Y, -25, -17.6, 'steel'); k.box(-3.4, 3.4, Y-2.5, Y-.8, -25.1, -24.9, 'dark'); c.part(G, 'Capacitors, USB-C and small parts', k, 0); marks(c, G, 'Chip markings', Q, 'Example markings.')
    b = B(); b.prism(rrect(-17, -14, 17, 14, 2.5), 2.6, 8, 'cell'); b.prism(rrect(-12, -8, 12, 8, 1), 2.6, 2.5, 'pad'); c.part('Battery', 'Battery cell', b, .8, 'Lithium cell. Illustrative.')
    return c

BODY, BOARD = P.add(body()), P.add(board(), view=(-.4, -1, .45))
P.place(BODY, 'Body', at(None, 0, 0, 0), split={'Guard': ((0, -150, 0), .0, .4), 'Blades': ((0, -100, 0), .1, .5), 'Motor': ((0, -55, 0), .2, .6), 'Rear shell': ((0, 60, 0), .3, .9)}, note='Shell, blades and motor.')
P.place(BOARD, 'Control board', at(None, 0, 10, 0), (0, 0, 0), .3, .9, 'Sits behind the motor.')
P.save(sys.argv[1])
