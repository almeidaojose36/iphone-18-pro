"""One propeller set: wound motor, copper-red windings, four grey blades, speed controller underneath. Origin = centre of the motor mount, Z up."""
from mech import *
def blade(n=4, r0=34, r1=292, d=1):
    b = B(); S = 14; K = 9
    for q in range(n):
        V = []; A = 2*pi*q/n
        for i in range(S+1):
            s = i/S; r = r0+(r1-r0)*s; ch = np.interp(s, [0, .12, .34, .6, .85, .96, 1], [30, 40, 72, 66, 48, 32, 14]); tw = radians(np.interp(s, [0, .3, 1], [30, 24, 9]))*d; th = np.interp(s, [0, .15, 1], [11, 7, 2.2]); sw = np.interp(s, [0, .4, 1], [0, 6, -26])*d
            for j in range(2*K):
                t = j/K if j < K else (2*K-j)/K; u = (t-.5)*ch; yb = th*(1.48*sqrt_(t)-.63*t-1.76*t*t+1.42*t**3-.51*t**4); z = (yb if j < K else -yb*.35)+3*(1-(2*t-1)**2)
                x, zz = u*cos(tw)-z*sin(tw)*d, z*cos(tw)+u*sin(tw)*d*d; y = x*d+sw; V.append((r*cos(A)-y*sin(A), r*sin(A)+y*cos(A), zz+4*s*s*2))
        k = 2*K; F = [[i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j] for i in range(S) for j in range(k)]+[list(range(k)), [S*k+j for j in range(k)]]; b.add(V, F, 'bladec')
    return b
sqrt_ = lambda t: math.sqrt(max(t, 0))
def rotor():
    c = Comp('ROTOR', 'Rotor and motor'); G = c.group; G('Propeller', (0, 0, 260), 0, .7); G('Motor bell', (0, 0, 130), .1, .8); G('Stator', (0, 0, 20), .15, .85); G('Motor mount', (0, 0, -70), .2, .9); G('Speed controller', (0, 0, -190), .1, .9)
    def sp(ob): ob['spin'] = 1; ob['axis'] = 'z'; return ob
    O = (0, 0, 0)
    b = blade(); b.v = [(x, y, z+92) for x, y, z in b.v]; sp(c.part('Propeller', 'Propeller blades', b, 0, 'Four slim blades push air straight down for take-off.', origin=O, recalc=True, smooth=50))
    b = B(); lz(b, [(.01, 122), (10, 122), (17, 118), (22, 108), (24, 100), (38, 98), (40, 95), (40, 84), (38, 81), (20, 80), (20, 74), (.01, 74)], 'black_metal', 48); lz(b, [(9, 120), (13, 122), (13, 132), (9, 134), (.01, 134)], 'nickel', 6)
    for i in range(4): a = pi/2*i+.0; [b.cyl((26+k*9, 0, 98), 3.4, 4, 'steel', 'z', 6) if 0 else None for k in (0, 1)]; [b.join(B().cyl((30, s*9, 96), 3.2, 5, 'steel', 'z', 6), Matrix.Rotation(a, 4, 'Z')) for s in (-1, 1)]
    sp(c.part('Propeller', 'Propeller hub', b, .5, 'Clamps the blade roots.', origin=O, recalc=True))
    # bell: ring with magnets, open spoked top so the windings stay visible
    b = B(); lz(b, sect(84, 92, 18, 58, 1.5), 'bellm', 96); lz(b, sect(83.5, 92.6, 50, 53, .6), 'nickel', 96); lz(b, sect(83.5, 92.6, 21, 23, .6), 'nickel', 96); sp1 = B()
    for i in range(8): e = B(); e.prism(Polygon([(18, -7), (86, -5), (86, 5), (18, 7)]), 56, 63, 'bellm', 'z'); b.join(e, Matrix.Rotation(i*pi/4, 4, 'Z'))
    lz(b, sect(8, 27, 54, 74, 2), 'bellm', 48); [b.join(B().cyl((21, 0, 73), 2.6, 3, 'steel', 'z', 6), Matrix.Rotation(i*pi/3, 4, 'Z')) for i in range(6)]
    sp(c.part('Motor bell', 'Motor bell', b, .6, 'The outer ring of the motor. It turns with the propeller.', origin=O, recalc=True))
    b = B(); [b.join(B().prism(Polygon([(83.6*cos(a), 83.6*sin(a)) for a in np.linspace(-.085, .085, 5)]+[(79.6*cos(a), 79.6*sin(a)) for a in np.linspace(.085, -.085, 5)]), 22, 54, 'magnet', 'z'), Matrix.Rotation(2*pi*i/28, 4, 'Z')) for i in range(28)]; sp(c.part('Motor bell', 'Magnets', b, 0, 'Strong magnets on the inside of the ring.', origin=O, recalc=True))
    e = B(); stator(e, 26, 50, 34, 77, 12, 7, 2.3); b = B().join(e, Matrix.Rotation(pi/2, 4, 'X')); b.v = [(x, y, z) if z > 0 else (x, y, z) for x, y, z in b.v]; c.part('Stator', 'Stator windings', b, 0, 'Copper wire wound on steel teeth. Current here pulls the magnets round. '+ILL, origin=O, recalc=True)
    b = B(); lz(b, [(.01, 6), (9, 6), (9, 82), (6, 86), (.01, 86)], 'steel', 32); lz(b, sect(9.5, 20, 28, 38, 1), 'nickel', 40); lz(b, sect(9.5, 20, 46, 54, 1), 'nickel', 40); c.part('Stator', 'Shaft and bearings', b, .4, 'Steel shaft on two ball bearings.', origin=O, recalc=True)
    b = B(); lz(b, [(.01, 0), (80, 0), (82, 2), (82, 8), (78, 12), (36, 14), (33, 24), (.01, 24)], 'nodea', 80); [b.join(B().cyl((66, 0, 11), 5, 5, 'steel', 'z', 6), Matrix.Rotation(i*pi/4+pi/8, 4, 'Z')) for i in range(8)]; [b.join(B().prism(rrect(70, 12.5, 86, 18, 2, 2).buffer(0), 2, 14, 'nodea', 'z'), Matrix.Rotation(i*pi/2, 4, 'Z')) for i in range(4)]; c.part('Motor mount', 'Motor mount', b, .8, 'Bolts the motor to the four carbon arms of the duct.', origin=O, recalc=True)
    # controller can with cooling fins, copper leads
    b = B(); lz(b, [(.01, -8), (46, -8), (48, -10), (48, -20), (.01, -20)], 'nodea', 48)
    for i in range(24): b.join(B().box(43, 56, -1.1, 1.1, -62, -16, 'casing'), Matrix.Rotation(2*pi*i/24, 4, 'Z'))
    lz(b, [(.01, -16), (44, -16), (44, -64), (40, -68), (.01, -68)], 'black_metal', 48); c.part('Speed controller', 'Speed controller', b, .3, 'Turns battery power into timed pulses that set the motor speed. '+ILL, origin=O, recalc=True)
    b = B()
    for i in range(3):
        a = 2*pi*i/3+.4; ca, sa = cos(a), sin(a); P = spline([(34*ca, 34*sa, 30), (60*ca, 60*sa, 6), (63*ca, 63*sa, -14), (52*ca, 52*sa, -34), (40*ca, 40*sa, -40)], 5); sweep(b, P, [(3.6*cos(t), 3.6*sin(t)) for t in np.arange(8)*pi/4], 'hvc')
    c.part('Speed controller', 'Phase leads', b, 0, 'Three thick wires, one for each phase of the motor.', origin=O, recalc=True); b = B(); b.cyl((0, 0, -68), 17, -13, 'hv', 'z', 24); b.cyl((0, 0, -81), 12, -8, 'trimdk', 'z', 24); c.part('Speed controller', 'Power plug', b, .8, 'High-voltage plug. Orange marks high voltage.', origin=O, recalc=True); return c
