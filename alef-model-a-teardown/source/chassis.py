"""Space frame: dark tubes, aluminium nodes and rails, bumper beams, power electronics and wiring, after the exploded photo."""
from mech import *
UP_ = [(0, 748, 448), (430, 748, 448), (860, 742, 452), (1230, 566, 560), (1470, 546, 700), (1830, 540, 700), (2080, 520, 600), (2310, 490, 500)]; LO = [(0, 742, 228), (430, 742, 228), (860, 736, 230), (1230, 560, 236), (1470, 546, 246), (1830, 540, 250), (2080, 520, 300), (2310, 490, 430)]
P_ = lambda t, k, s: (k*t[1], s*t[0], t[2])
def chassis():
    c = Comp('CHASSIS', 'Space frame and electronics'); G = c.group; G('Lower rails', (0, 0, -260), 0, .8); G('Space frame'); G('Frame nodes', (0, 0, 0), 0, 1); G('Bumper beams', (0, 0, 0), .1, .8); G('Inverters', (0, 0, 520), .1, .9); G('Converters', (0, 0, 360), .2, .9); G('Computers', (0, 0, 640), .05, .8); G('Cables', (0, 0, 220), .2, 1.); T, N, R_ = B(), B(), B(); tb = lambda p, q, r=19: rod(T, p, q, r, 'arm', 20)
    def node(p, r=30, dirs=()):
        N.join(_ball(r), Matrix.Translation(p))
        for d in dirs: v = (Vector(d)-Vector(p)).normalized(); along(N, p, Vector(p)+v*56, [(.01, 0), (25, 0), (25, 48), (22, 52), (20, 56), (.01, 56)], 'nodea', 24); e = B(); e.cyl((0, 24, 0), 5, 4.5, 'steel', 'y', 6); rot = Vector((0, 1, 0)).rotation_difference(v.cross(Vector((0, 0, 1))).normalized()).to_matrix().to_4x4(); [N.join(e, Matrix.Translation(Vector(p)+v*x) @ rot) for x in (32, 44)]
    def _ball(r): e = B(); e.lathe([(.01, -r*.96)]+[(r*cos(a), r*sin(a)) for a in np.linspace(-1.2, 1.2, 9)]+[(.01, r*.96)], 'nodea', n=20); return e
    for k in (1, -1):
        for s in (1, -1):
            u = [P_(t, k, s) for t in UP_]; l = [P_(t, k, s) for t in LO]
            for i in range(7): tb(u[i], u[i+1], 21)
            for i in range(2, 7): tb(l[i], l[i+1], 19)
            for i in range(1, 7): tb(u[i], l[i], 16)
            tb(u[7], l[7], 15); tb(l[1], u[0], 15); tb(l[1], u[2], 15); tb(u[2], l[3], 16); tb(l[3], u[4], 16); tb(u[4], l[5], 15); tb(l[5], u[6], 15); tb(u[6], l[7], 15)
            for i in range(1, 8): node(u[i], 27, [u[j] for j in (i-1, i+1) if j < 8]+([l[i]] if i < 7 else []))
            for i in (3, 4, 5, 6, 7): node(l[i], 24, [l[j] for j in (i-1, i+1) if j < 8])
            p, q = (k*592, s*1575, 742), (k*592, s*1721, 742); beam(N, (k*548, s*1500, 716), (k*548, s*1800, 716), 40, 34, 'nodea', 6); [N.join(B().prism(rrect(-34, -5, 34, 5, 3, 2), 700, 790, 'nodea', 'z'), Matrix.Translation((k*596, s*(1648+d), 0))) for d in (-26, 26)]; beam(N, (k*548, s*1648, 716), (k*606, s*1648, 722), 90, 26, 'nodea', 6)
        beam(R_, P_(LO[2], k, -1), P_(LO[2], k, 1), 46, 62, 'alum', 6); [beam(R_, P_(LO[2], k, s), P_(LO[3], k, s), 44, 56, 'alum', 6) for s in (1, -1)]
        for y in np.arange(-780, 781, 130): rod(N, (k*765, y, 228), (k*771, y, 228), 7, 'steel', 6)
    node((748, 0, 448)); node((-748, 0, 448))
    for s in (1, -1):
        for i, cross in ((2, 1), (3, 1), (4, 0), (5, 0), (6, 1)):
            a, b = P_(UP_[i], 1, s), P_(UP_[i], -1, s); tb(a, b, 17) if i in (4, 5) else beam(R_, a, b, 40, 40, 'alum', 5); a, b = P_(LO[i], 1, s), P_(LO[i], -1, s); tb(a, b, 17)
        tb(P_(LO[3], 1, s), P_(LO[6], -1, s), 13); tb(P_(LO[3], -1, s), P_(LO[6], 1, s), 13)
    c.part('Lower rails', 'Lower rails and cross beams', R_, 1, 'Box-section aluminium. The battery hangs between the long rails.', recalc=True); c.part('Space frame', 'Frame tubes', T, 0, 'Triangles of thin tube make a stiff, very light frame. The photo shows the layout; exact tube sizes are illustrative.', recalc=True); c.part('Frame nodes', 'Frame nodes', N, 0, 'Machined aluminium joints that the tubes slot into.', recalc=True, smooth=30)
    for s, nm in ((-1, 'Front'), (1, 'Rear')):
        b, m = B(), B(); A = np.linspace(-1, 1, 25); P = [(x*640, s*(2436-150*abs(x)**2.4), 470) for x in A]; sweep(b, P, [(-24, -48), (24, -48), (28, -44), (28, 44), (24, 48), (-24, 48), (-28, 44), (-28, -44)], 'black_metal'); [b.box(x-30, x+30, *sorted((s*2320, s*2410)), 440, 500, 'black_metal') for x in (-480, 480)]; [m.cyl((x+d, s*2350+0, 498), 6, 6, 'steel', 'z', 6) for x in (-480, 480) for d in (-14, 14)]; [m.cyl((x, s*(2436-150*abs(x/640)**2.4)+s*26, 470+q*24), 7, s*6, 'steel', 'y', 6) for x in (-560, -520, 520, 560) for q in (-1, 1)]
        c.part('Bumper beams', nm+' bumper beam', b, 1, 'Curved beam behind the bodywork that spreads the force of a knock.', recalc=True); c.part('Bumper beams', nm+' beam bolts', m, .4, 'Steel bolts.')
    # electronics
    for s, nm in ((-1, 'Front'), (1, 'Rear')):
        b, f, m = B(), B(), B(); y0, y1 = sorted((s*1000, s*1200)); box_(b, -330, 330, y0, y1, 262, 372, 'black_metal', 12); [f.box(-322+i*14, -318+i*14, y0+8, y1-8, 372, 392, 'anod') for i in range(47)]; [m.cyl((x, s*1200, 316), 15, s*24, 'hv', 'y', 28) for x in (-270, -230, -190, 190, 230, 270)]; [m.cyl((x, s*1200, 300), 9, s*18, 'alu', 'y', 24) for x in (-60, 60)]; [m.cyl((x*318, y0+20+q*160, 372), 5, 5, 'steel', 'z', 6) for x in (-1, 1) for q in (0, 1)]; box_(m, -110, 40, *sorted((s*1200, s*1206)), 340, 362, 'labelw', 2)
        c.part('Inverters', nm+' inverter', b, 1.2, 'Changes battery current for the wheel motors. '+ILL); c.part('Inverters', nm+' inverter fins', f, 0, 'Shed heat into the air from the rotors.'); c.part('Inverters', nm+' inverter plugs', m, .7, 'Orange plugs carry high voltage.')
    b, f, m = B(), B(), B()
    for k in (1, -1):
        for s in (1, -1):
            x0, x1 = sorted((k*640, k*712)); y0, y1 = sorted((s*540, s*790)); box_(b, x0, x1, y0, y1, 268, 418, 'casing', 6)
            for i in range(17): y = y0+8+i*14.4; b.box(*sorted((k*712, k*724)), y, y+4, 274, 412, 'casing')
            [m.cyl((k*676, y0+40+q*42, 418), 11, 12, 'trimdk', 'z', 24) for q in range(3)]; [m.cyl((k*676, y0+40+q*42, 430), 8, 6, 'gold', 'z', 16) for q in range(3)]; [m.cyl((k*(652+q*48), y1-16, 418), 4, 4, 'steel', 'z', 6) for q in (0, 1)]
    c.part('Converters', 'Converters', b, .6, 'Four finned aluminium boxes on the sides of the frame that feed low-voltage systems. '+ILL); c.part('Converters', 'Converter plugs', m, .5, 'Gold contacts under black caps.')
    b, m = B(), B(); box_(b, -260, 260, 1960, 2230, 330, 520, 'black_metal', 14); [b.box(-248+i*31, -240+i*31, 2230, 2238, 340, 510, 'black_metal') for i in range(17)]; box_(m, -244, 244, 1976, 2214, 520, 525, 'casing', 10); [m.cyl((x*232, y, 525), 5, 4, 'steel', 'z', 6) for x in (-1, 1) for y in (1990, 2095, 2200)]; [m.cyl((x, 1960, 420), 13, -16, 'nickel', 'y', 24) for x in (-180, -130, -80, 80, 130, 180)]; c.part('Computers', 'Charger', b, 1.4, 'Charges the battery from a socket. '+ILL); c.part('Computers', 'Charger lid and plugs', m, .6, 'Brushed lid with six screws.')
    n = 0
    for s in (-1, 1):
        for i, x in enumerate((-270, -230, -190, 190, 230, 270)):
            k = 1 if x > 0 else -1; d = i if x < 0 else 5-i; cable(c, 'Cables', f'Motor cable {n+1}', [(x, s*1222, 316), (x, s*(1290+d*16), 316), (k*(420+d*22), s*(1330+d*18), 330+d*10), (k*(500+d*8), s*(1560+d*12), 344+d*10), (k*640, s*(1600+d*12), 352+d*8)], 8, 'hvc', 'High-voltage cable to a wheel motor.', 60); n += 1
        for i, x in enumerate((-136, -44, 48)): cable(c, 'Cables', f'Battery cable {i+1}, '+('front' if s < 0 else 'rear'), [(x, s*996, 350), (x, s*975, 400), (x+30, s*1100, 424), (x*1.5+20, s*1224, 404), (x*1.5+20, s*1236, 330)], 8, 'hvc', 'From the battery to the inverter.', 30)
        for k in (1, -1): cable(c, 'Cables', f'Rotor supply, {"front" if s < 0 else "rear"} {"left" if k > 0 else "right"}', [(k*676, s*600, 440), (k*676, s*600, 480), (k*640, s*840, 500), (k*560, s*1100, 560), (k*520, s*1180, 660), (k*500, s*1190, 780)], 9, 'hvc', 'Climbs to the rotor deck.', 60); cable(c, 'Cables', f'Data loom, {"front" if s < 0 else "rear"} {"left" if k > 0 else "right"}', [(k*560, s*600, 400), (k*600, s*900, 420), (k*470, s*1240, 440), (k*440, s*1700, 470), (k*300, s*1930, 480)], 7, 'braid', 'Sensor and control wires in a braided sleeve.', 60)
    c.scene.view_layers[0].update(); return c
