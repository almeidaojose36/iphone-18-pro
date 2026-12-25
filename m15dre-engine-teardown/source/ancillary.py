"""Everything bolted round the engine: turbo and exhaust, intake, belt drive, cables and hoses, test stand."""
from head import *
YT, ZT = -228., 432.                                             # turbo shaft
def comp_part(c): return lambda g, n, b, bev=0, note='', **k: c.part(g, n, b, bev, note, **{'recalc': True, **k})
def volute(b, x, ring, r0, r1, m, a0, sweep_, w=1.):
    """snail-shell housing round the X axis, thickening towards its outlet"""
    n = 64; k = 20; V = []
    for i in range(n+1):
        t = i/n; a = radians(a0+sweep_*t); r = r0+(r1-r0)*t; R = ring+r*.55; cy, cz = YT+R*cos(a), ZT+R*sin(a)
        for j in range(k): q = 2*pi*j/k; V.append((x+r*w*sin(q), cy+r*cos(q)*cos(a), cz+r*cos(q)*sin(a)))
    b.add(V, [[i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j] for i in range(n) for j in range(k)]+[list(range(k))[::-1], [n*k+j for j in range(k)]], m); a = radians(a0+sweep_); R = ring+r1*.55; return Vector((x, YT+R*cos(a), ZT+R*sin(a))), Vector((0, -sin(a), cos(a)))*(1 if sweep_ > 0 else -1)
def wheel_(x0, d, r_in, r_out, L, n, m, twist=50):
    """turbo wheel: hub with curved blades"""
    b = B(); turn(b, [(.01, 0), (r_out*.96, 0), (r_out*.96, 2), (r_out*.5, L*.35), (r_out*.3, L), (.01, L+5)], m, (x0, YT, ZT), 'x', d, 40)
    for i in range(n):
        V = []
        for j in range(9):
            t = j/8; a = 2*pi*i/n+radians(twist)*t*t*d; h = 2+t*(L-3); ri = r_out*(.9-.62*t**.6) if t < 1 else r_out*.28; ro = r_out-(r_out-r_in)*t**1.6
            for r in (ri*.8, ro):
                for s in (-.5, .5): V.append((x0+d*h, YT+r*cos(a)-s*sin(a), ZT+r*sin(a)+s*cos(a)))
        F = [[0, 1, 3, 2], [32, 34, 35, 33]]
        for j in range(8): o = j*4; F += [[o, o+2, o+6, o+4], [o+1, o+5, o+7, o+3], [o+2, o+3, o+7, o+6], [o, o+4, o+5, o+1]]
        b.add(V, F, m)
    return b
def turbo():
    c = Comp('TURBO', 'Turbo and exhaust'); G = c.group; P = comp_part(c); G('Heat shield', (0, -210, 60), 0, .6); G('Exhaust manifold', (0, 150, 60), .1, .8); G('Compressor housing', (-190, 0, 0), .05, .7); G('Turbo core'); G('Turbine housing', (150, 0, 0), .05, .7); G('Exhaust pipe', (300, 0, -60), 0, .7); G('Oil and coolant lines', (0, -110, -60), .1, .8)
    b = B()
    for x, tx in zip(CX, (-190, -165, -120, -100)):
        b.prism(rrect(x-36, 524, x+36, 592, 22, 6).difference(circ(x, 558, 19, 32)), -148, -157, 'exh2'); [hexb(b, (x+q, -157, 558+w), 'y', -1, 5.5, 'forged') for q, w in ((-27, -20), (27, 20))]
        pipe(b, [(x, -150, 558), (x, -200, 558), ((x+tx)/2, -212, 552), (tx, -222, 535), (-134, YT, 505), (-134, YT, 488)], 20, 'exh', 34, 22, 6); turn(b, ring_(19, 22.5, 4, .8), 'exh2', (x, -160, 558), 'y')
    turn(b, ring_(18, 42, 9), 'exh2', (-134, YT, 484), 'z'); [hexb(b, (-134+34*cos(a), YT+34*sin(a), 493), 'z', 1, 5, 'forged') for a in np.arange(4)*pi/2+.8]; P('Exhaust manifold', 'Exhaust manifold', b, .5, 'Four steel pipes gather the exhaust and send it into the turbo.', smooth=44)
    b = B(); p, d = volute(b, -134, 33, 13, 23, 'iron', 100, -330); pipe(b, [(-134, YT, 486), (-134, YT-2, 462)], 25, 'iron'); turn(b, ring_(27, 47, 10), 'iron', (-170, YT, ZT)); turn(b, [(24, 0), (45, 0), (45, 12), (32, 20), (32, 38), (24, 38), (24, 0)], 'iron', (-118, YT, ZT)); turn(b, ring_(25, 42, 9), 'iron', (-88, YT, ZT)); [hexb(b, (-79, YT+36*cos(a), ZT+36*sin(a)), 'x', 1, 5, 'forged') for a in np.arange(5)*2*pi/5]; P('Turbine housing', 'Turbine housing', b, .6, 'Cast-iron snail shell. Hot exhaust spins the wheel inside.', smooth=44)
    ob = P('Turbo core', 'Turbine wheel', wheel_(-158, 1, 20, 25, 22, 11, 'exh2'), 0, 'Driven by exhaust gas at more than 100,000 turns a minute.'+ILL_, origin=(-158, YT, ZT), smooth=30); ob['spin'] = 1; ob['axis'] = 'x'
    b = B(); turn(b, [(14, 0), (38, 0), (38, 5), (27, 8), (27, 32), (38, 35), (38, 40), (14, 40), (14, 0)], 'alu2', (-206, YT, ZT)); b.prism(rrect(-198, YT-16, -172, YT+16, 5, 4), ZT+20, ZT+38, 'alu2', 'z'); b.prism(rrect(-198, YT-14, -172, YT+14, 5, 4), ZT-40, ZT-20, 'alu2', 'z'); turn(b, ring_(6, 14, 34), 'bronze', (-203, YT, ZT)); P('Turbo core', 'Bearing housing', b, .8, 'Oil-fed bearings carry the shaft.'+ILL_); b = B(); rod(b, (-232, YT, ZT), (-134, YT, ZT), 5.5, 'ground', 20); P('Turbo core', 'Turbo shaft', b, .3, 'Joins both wheels.'+ILL_)
    ob = P('Turbo core', 'Compressor wheel', wheel_(-212, -1, 18, 27, 24, 12, 'mach'), 0, 'Sucks in fresh air and squeezes it.'+ILL_, origin=(-212, YT, ZT), smooth=30); ob['spin'] = 1; ob['axis'] = 'x'
    b = B(); p, d = volute(b, -226, 35, 9, 19, 'cover', 190, 340); turn(b, ring_(29, 50, 8), 'cover', (-215, YT, ZT)); turn(b, [(27, 0), (46, 0), (46, 10), (34, 20), (32, 60), (35, 62), (35, 68), (27, 70), (25, 40), (27, 0)], 'cover', (-222, YT, ZT), d=-1); [hexb(b, (-207, YT+44*cos(a), ZT+44*sin(a)), 'x', 1, 4) for a in np.arange(6)*pi/3+.3]; pipe(b, [p-d*4, p+d*22, (-240, YT-6, ZT-88), (-240, YT-4, ZT-112)], 19, 'cover', 20); turn(b, ring_(18, 22, 5), 'cover', (-240, YT-4, ZT-112), 'z', -1); P('Compressor housing', 'Compressor housing', b, .6, 'Aluminium snail shell on the cold side.', smooth=44)
    b = B(); pipe(b, [(-84, YT, ZT), (-44, YT-2, ZT-2), (-8, YT-4, ZT-62), (16, YT+2, ZT-106), (34, YT+10, ZT-112)], 27, 'exh', 44, 32, 5, hollow=1.8); d = Vector((.52, 0, -.85)).normalized(); q = Vector((-27, YT-3, ZT-32)); e = B(); e.lathe(ring_(27, 42, 6), 'exh2', n=48); e.lathe([(r, y+9) for r, y in ring_(27, 42, 6)], 'exh2', n=48); [e.cyl((38*cos(a), -4, 38*sin(a)), 4.5, 24, 'forged', 'y', 6) for a in np.arange(3)*2*pi/3]; b.join(e, Matrix.Translation(q) @ Vector((0, 1, 0)).rotation_difference(d).to_matrix().to_4x4()); [turn(b, ring_(26, 29, 3, .5), 'exh2', p_, 'x') for p_ in ((-86, YT, ZT),)]; P('Exhaust pipe', 'Exhaust downpipe', b, .5, 'Leads the spent gas to the catalytic converter.', smooth=44)
    b = B(); rod(b, (-6, YT-14, ZT-30), (12, YT-46, ZT+8), 9, 'steel', 6); rod(b, (12, YT-46, ZT+8), (22, YT-64, ZT+30), 6.5, 'mach', 20); pipe(b, [(22, YT-64, ZT+30), (30, YT-78, ZT+48), (46, YT-60, ZT+74), (52, YT+10, ZT+96)], 2.6, 'blk', 14, 10, 4); P('Exhaust pipe', 'Oxygen sensor', b, .4, 'Checks how cleanly the engine burns.')
    # heat shield: bulged, dimpled sheet with a turned edge
    nx, nz = 34, 40; V = []; W = lambda t: np.interp(t, [0, .12, .3, .5, .7, .86, 1], [30, 46, 60, 61, 64, 60, 46])
    for l in (0, 1.6):
        for i in range(nz+1):
            t = i/nz; z = 424+t*166; cx = -118-6*sin(t*pi)
            for j in range(nx+1): u = 2*j/nx-1; e_ = abs(u)**2.6; x = cx+u*W(t); y = YT-46-l+30*e_+26*max(0, (t-.72)/.28)**1.5*(1-.2*e_)-8*sin(t*pi)*(1-u*u)+2.5*sin(t*9)*(1-abs(u)); V.append((x, y, z))
    k = nx+1; o = (nz+1)*k; F = [[i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j] for i in range(nz) for j in range(nx)]; F += [[q+o for q in f[::-1]] for f in F]; rim = [j for j in range(k)]+[i*k+nx for i in range(1, nz+1)]+[nz*k+j for j in range(nx-1, -1, -1)]+[i*k for i in range(nz-1, 0, -1)]; F += [[rim[i-1], rim[i], rim[i]+o, rim[i-1]+o] for i in range(len(rim))]
    b = B(); b.add(V, F, 'shield'); P('Heat shield', 'Heat shield', b, 0, 'Dimpled sheet that keeps turbo heat away from wires and hoses.', smooth=60); b = B(); [hexb(b, p, 'y', -1, 5.5) or turn(b, ring_(6, 12, 1.5, .3), 'exh2', p, 'y', -1) for p in ((-122, YT-54, 520), (-76, YT-46, 575), (-160, YT-42, 470))]; P('Heat shield', 'Shield bolts', b, .2)
    b = B(); m = 'mach'; pipe(b, [(-185, YT, ZT+38), (-185, YT-12, ZT+80), (-224, YT-30, 536), (-200, YT-34, 588), (-120, YT-20, 600), (-104, -190, 606), (-104, -146, 606)], 4.6, m, 22, 12, 5); [turn(b, solid(9, 14), 'steel', p, 'z', n=6) for p in ((-185, YT, ZT+36), (-104, -152, 598))]; pipe(b, [(-186, YT, ZT-40), (-186, YT-4, ZT-96), (-164, YT, 330), (-132, -190, 262), (-104, -150, 222)], 7, m, 40, 14, 5); turn(b, solid(13, 16), 'steel', (-186, YT, ZT-54), 'z', n=6); turn(b, solid(14, 14), 'mach', (-104, -150, 216), 'y', -1); rod(b, (-104, -166, 216), (-104, -114, 216), 8, 'steel', 6); pipe(b, [(-172, YT-22, ZT+4), (-150, YT-58, ZT+30), (-168, YT-56, 520), (-196, YT-40, 566)], 4.2, m, 18, 12, 5); turn(b, solid(8, 12), 'brass', (-172, YT-14, ZT+4), 'y', -1, 6)
    P('Oil and coolant lines', 'Turbo oil and coolant lines', b, .3, 'Feed the turbo bearings and carry heat away.', smooth=44); return c
def intake():
    c = Comp('INTAKE', 'Air intake'); G = c.group; P = comp_part(c); G('Intake runners'); G('Plenum', (0, 0, 170), .05, .7); G('Throttle body', (190, 0, 170), .05, .8); G('Fuel rail', (0, -190, 60), .1, .8); YP, ZP = 212., 776.
    b = B()
    for x in CX: pipe(b, [(x, 155, 590), (x, 205, 588), (x, 292, 610), (x, 304, 700), (x, 304, 716)], 24, 'cover', 58, 26, 6, rf=lambda t: 1.06-.1*t); b.prism(rrect(x-38, 556, x+38, 626, 22, 6).difference(circ(x, 590, 20, 32)), 154, 165, 'mach'); [hexb(b, (x+q, 165, 590+w), 'y', 1, 5.5) for q, w in ((-28, -22), (28, 22))]
    b.prism(rrect(-344, 276, -12, 332, 16, 5), 706, 717, 'cover', 'z'); b.prism(rrect(-300, 296, -60, 308, 4, 3), 636, 660, 'cover', 'z'); [hexb(b, (x, y, 717), 'z', 1, 5.5, boss=11, bh=16, bm='cover') for x in (-262, -178, -92) for y in (282, 326)]; b.prism(rrect(-262, 303, -92, 312, 3, 3), 662, 700, 'cover', 'z'); P('Intake runners', 'Lower intake runners', b, 1, 'Curved pipes of equal length, one per cylinder.', smooth=44)
    b = B(); b.prism(rrect(-344, 276, -12, 332, 16, 5), 718, 729, 'cover', 'z')
    for x in CX: pipe(b, [(x, 304, 728), (x, 302, 748), (x, 276, ZP+4), (x, YP+22, ZP+2)], 23, 'cover', 34, 26, 5)
    pipe(b, [(-372, YP, ZP-4), (-300, YP, ZP), (-40, YP, ZP), (28, YP-2, ZP)], 40, 'cover', 40, 40, 8, rf=lambda t: math.sqrt(max(.0004, 1-(1-min(1, t/.1))**2.2))); [turn(b, solid(11, 14), 'cover', (x, YP-2, ZP+30), 'z') or hexb(b, (x, YP-2, ZP+44), 'z', 1, 5.5) for x in (-250, -90)]; b.prism(rrect(-54, YP-20, -24, YP+20, 6, 4), ZP+30, ZP+46, 'cover', 'z'); b.prism(rrect(-330, ZP-2, -40, ZP+3, 2, 3), YP+38, YP+42, 'cover')
    [pipe(b, [(x, y, z), (x-s*30, y, z)], 9, 'blk', 10, 18, 4) for x, y, z, s in ((-372, YP, ZP+4, 1), (-356, 290, 600, 1))]; rod(b, (-170, YP+34, ZP), (-170, YP+66, ZP), 9, 'blk', 20); P('Plenum', 'Intake plenum', b, .8, 'Shared air chamber above the four runners.', smooth=44)
    b = B(); A = Matrix.Translation((30, YP-2, ZP)) @ Matrix.Rotation(radians(-9), 4, 'Z'); e = B(); T = lambda pr, m, x, **k: turn(e, pr, m, (x, 0, 0), **k)
    e.prism(rrect(-52, -50, 52, 50, 14, 5).difference(circ(0, 0, 34, 48)), 0, 12, 'mach', 'x'); e.prism(rrect(-50, -48, 50, 48, 16, 5).difference(circ(0, 0, 34, 48)), 13, 50, 'cover', 'x'); T(ring_(34, 41, 50), 'cover', 46); T(ring_(34, 43, 5), 'cover', 90); [hexb(e, (50, y, z), 'x', 1, 5.5, boss=10, bh=48, bm='cover') for y in (-40, 40) for z in (-38, 38)]; e2 = B(); e2.lathe([(.01, -1.2), (33.5, -1.2), (33.5, 1.2), (.01, 1.2)], 'brass', n=48); e.join(e2, Matrix.Translation((66, 0, 0)) @ Matrix.Rotation(radians(16), 4, 'Z') @ AXM['x']); rod(e, (66, 0, -42), (66, 0, 42), 4, 'steel', 14)
    b.join(e, A); P('Throttle body', 'Throttle body', b, 1, 'A motor-driven flap meters the air. The brass disc is that flap.', smooth=40); e = B(); turn(e, [(.01, 0), (36, 0), (36, 14), (32, 18), (32, 26), (14, 30), (.01, 30)], 'blk', (32, -48, -14), 'y', -1); [e.box(32+33*cos(a)-2, 32+33*cos(a)+2, -66, -50, -14+33*sin(a)-2, -14+33*sin(a)+2, 'blk') for a in np.arange(14)*pi/7]; e.prism(rrect(6, -66, 48, -46, 5, 4), -52, -72, 'blk'); b = B().join(e, A); P('Throttle body', 'Throttle motor', b, .8, 'Follows orders from the engine computer.')
    b = B(); b.prism(rrect(166, 664, 196, 692, 7, 4), -366, -12, 'mach', 'x')
    for x in CX: rod(b, (x+30, 180, 666), (x+30, 156, 616), 9, 'blk', 20); rod(b, (x+30, 170, 646), (x+30, 166, 636), 12, 'hvd', 20); b.prism(rrect(x+20, 182, x+40, 206, 3, 3), 640, 654, 'blk', 'z')
    pipe(b, [(-12, 181, 678), (20, 181, 678), (44, 176, 640), (46, 150, 610)], 5.5, 'mach', 16, 12, 5); [hexb(b, (x, 181, 692), 'z', 1, 5.5) for x in (-262, -92)]; P('Fuel rail', 'Fuel rail and injectors', b, .8, 'Delivers petrol to four injectors at high pressure.'); return c
def tangent(p, q):
    (a, b, r, s), (c, d, R, S_) = p, q; D = np.array([c-a, d-b]); L = np.hypot(*D); th = math.atan2(D[1], D[0])-math.asin((S_*R-s*r)/L); n = np.array([-sin(th), cos(th)]); return np.array([a, b])-s*r*n, np.array([c, d])-S_*R*n
def belt_path(pul):
    out = []; N = len(pul)
    for i in range(N):
        a, b, r, s = pul[i]; p0 = tangent(pul[i-1], pul[i])[1]; p1 = tangent(pul[i], pul[(i+1) % N])[0]; t0, t1 = [math.atan2(q[1]-b, q[0]-a) for q in (p0, p1)]
        if s > 0:
            while t1 < t0: t1 += 2*pi
        else:
            while t1 > t0: t1 -= 2*pi
        out += [(a+r*cos(t), b+r*sin(t)) for t in np.linspace(t0, t1, max(3, int(abs(t1-t0)*14)))]; nx_ = tangent(pul[i], pul[(i+1) % N])[1]; L = np.hypot(*(nx_-p1)); out += [tuple(p1+(nx_-p1)*t) for t in np.linspace(0, 1, max(3, int(L/20)))[1:-1]]
    return out
AL, WP, IDL, TEN = (-172., 430.), (-168., 232.), (-17., 447.), (-104., 384.); XB = -490.
def grooved(b, y, z, r, w, m, hub, x=XB, rib=True):
    """poly-V pulley"""
    p = [(r-9, -w/2), (r+1.5, -w/2), (r+1.5, -w/2+2)]; n = 6; W = w-6
    if rib:
        for i in range(n): t = -W/2+W*i/n; p += [(r-2.5, t+.3), (r-.3, t+W/n/2), (r-2.5, t+W/n-.2)]
    else: p += [(r, -w/2+2.5), (r, w/2-2.5)]
    p += [(r+1.5, w/2-2), (r+1.5, w/2), (r-9, w/2), (r-9, -w/2)]; turn(b, p, m, (x, y, z), n=72)
def front_drive():
    c = Comp('BELT', 'Belt drive'); G = c.group; P = comp_part(c); G('Belt', (-330, 0, 0), 0, .65); G('Pulleys', (-170, 0, 0), .1, .75); G('Alternator', (0, -60, 130), .1, .8); G('Pumps', (0, -60, -130), .1, .8); G('Coolant hoses', (170, -120, 0), .1, .8); O_ = lambda y, z: (XB, y, z); sp = lambda ob: ob.__setitem__('spin', 1) or ob.__setitem__('axis', 'x')
    pul = [(0, CZ, 84, 1), (*IDL, 34, 1), (*TEN, 36, -1), (*AL, 28, 1), (*WP, 42, 1)]; path = belt_path([(a, b, r+2.4, s) for a, b, r, s in pul]); b = B(); sweep(b, [(XB, y, z) for y, z in path], [(-10, -2), (10, -2), (10, 2), (-10, 2)], 'belt', True, up=(1, 0, 0)); [sweep(b, [(XB+q, y, z) for y, z in path], [(-1, -3.1), (1, -3.1), (1, 3.1), (-1, 3.1)], 'belt', True, up=(1, 0, 0)) for q in (-6, -2, 2, 6)]; P('Belt', 'Ribbed belt', b, 0, 'One belt drives the alternator and the pump from the crankshaft.', smooth=50)
    b = B(); grooved(b, 0, CZ, 84, 24, 'blk', 30); turn(b, ring_(58, 76, 20), 'rubber', (XB-10, 0, CZ)); g = circ(0, CZ, 60, 72).difference(unary_union([Polygon([(34*cos(t), CZ+34*sin(t)) for t in np.linspace(a, a+1.1, 10)]+[(51*cos(t), CZ+51*sin(t)) for t in np.linspace(a+1.1, a, 10)]).buffer(3) for a in (.35, 1.92, 3.49, 5.06)])); b.prism(g, XB-4, XB+4, 'blk', 'x'); turn(b, solid(29, 16), 'blk', (XB-4, 0, CZ), d=-1); turn(b, solid(22, 4), 'mach', (XB-20, 0, CZ), d=-1); rod(b, (XB-24, 0, CZ), (XB-34, 0, CZ), 16, 'mach', 6); turn(b, ring_(20, 30, 40), 'blk', (XB+4, 0, CZ)); sp(P('Pulleys', 'Crankshaft pulley', b, .6, 'Rubber inside it soaks up vibration.', origin=O_(0, CZ)))
    for (y, z), r, nm in ((IDL, 34, 'Guide pulley'), (TEN, 36, 'Belt tensioner')):
        b = B(); grooved(b, y, z, r, 24, 'blk', 12, rib=False); turn(b, ring_(14, r-9, 8), 'blk', (XB-4, y, z)); turn(b, ring_(9, 19, 14), 'mach', (XB-7, y, z)); [b.box(*sorted((XB-6, XB-4)), y+(r-12)*cos(a)-1.5, y+(r-12)*cos(a)+1.5, z+(r-12)*sin(a)-1.5, z+(r-12)*sin(a)+1.5, 'blk') for a in np.arange(12)*pi/6]; hexb(b, (XB-7, y, z), 'x', -1, 9); sp(P('Pulleys', nm, b, .4, 'Keeps the belt tight.' if r > 34 else 'Guides the belt round the corner.', origin=O_(y, z))); b = B(); turn(b, solid(14, 22), 'alu', (XB+8, y, z)); P('Pulleys', nm+' mount', b, .5)
    y, z = AL; b = B(); grooved(b, y, z, 28, 24, 'forged', 10); turn(b, solid(16, 6), 'forged', (XB-6, y, z), d=-1); hexb(b, (XB-12, y, z), 'x', -1, 8); rod(b, (XB, y, z), (XB+30, y, z), 9, 'ground', 20); sp(P('Pulleys', 'Alternator pulley', b, .4, 'Small, so the alternator spins fast.', origin=O_(y, z))); b = B(); y, z = WP; grooved(b, y, z, 42, 24, 'blk', 10); b.prism(circ(y, z, 34, 48).difference(unary_union([circ(y+22*cos(a), z+22*sin(a), 7, 20) for a in np.arange(5)*2*pi/5])), XB-3, XB+3, 'blk', 'x'); hexb(b, (XB-3, y, z), 'x', -1, 9); rod(b, (XB, y, z), (XB+34, y, z), 10, 'ground', 20); sp(P('Pulleys', 'Pump pulley', b, .4, 'Turns the coolant pump.', origin=O_(y, z)))
    # alternator with real cooling slots and windings behind them
    y, z = AL; b = B(); T = lambda pr, m, x, d=1, n=72: turn(b, pr, m, (x, y, z), d=d, n=n); ns = 22
    for x0, x1, d in ((-466, -420, -1), (-376, -340, 1)):
        a_, e_ = (x0, x1) if d < 0 else (x1, x0); T(ring_(58, 64, 8), 'cover', e_-(4 if d < 0 else 4)); T(ring_(20, 34, 9), 'cover', a_-4); T(ring_(46, 56, 6), 'cover', a_+(0 if d < 0 else -6))
        for i in range(ns):
            t = 2*pi*i/ns; e = B(); e.box(min(a_, e_), max(a_, e_), -2.6, 2.6, 55, 63, 'cover')
            if i % 2 == 0: e.box(a_-3, a_+3, -2.6, 2.6, 30, 60, 'cover')
            b.join(e, Matrix.Translation((0, y, z)) @ Matrix.Rotation(t, 4, 'X'))
    P('Alternator', 'Alternator housing', b, .6, 'Slots let cooling air through.', smooth=34); b = B(); T(ring_(40, 65, 40), 'blk', -418); [T(ring_(64, 66, 5), 'lam', x) for x in (-420, -381)]; T(ring_(36, 53, 40), 'altwire', -462, n=60); T(ring_(36, 53, 32), 'altwire', -374, n=60); P('Alternator', 'Stator and windings', b, .3, 'Copper coils glimpsed through the slots.'); b = B(); T([(.01, 0), (56, 0), (56, 20), (48, 32), (30, 36), (.01, 36)], 'blk', -342); [b.box(-310, -304, y+20*cos(a)-3, y+20*cos(a)+3, z+20*sin(a)-3, z+20*sin(a)+3, 'blk') for a in np.arange(8)*pi/4]; b.prism(rrect(-336, z+20, -308, z+44, 4, 3), y-58, y-40, 'blk'); hexb(b, (-318, y-10, z+48), 'z', 1, 6); P('Alternator', 'Rear cover', b, 1, 'Hides the rectifier and voltage regulator.')
    b = B()
    for x in (-458, -384): b.prism(poly([(y-18, z+56), (y+18, z+56), (y+34, z+88), (y+14, z+100), (y-12, z+88)]).buffer(-3).buffer(3), x-8, x+8, 'cover', 'x'); b.prism(poly([(y-16, z-56), (y+16, z-56), (y+20, z-82), (y+2, z-92), (y-16, z-82)]).buffer(-3).buffer(3), x-8, x+8, 'cover', 'x')
    rod(b, (-470, y+14, z+84), (-370, y+14, z+84), 9, 'cover', 24); hexb(b, (-470, y+14, z+84), 'x', -1, 7); rod(b, (-470, y+2, z-76), (-370, y+2, z-76), 9, 'cover', 24); hexb(b, (-470, y+2, z-76), 'x', -1, 7); beam(b, (-420, y+14, z+84), (-420, -112, z+70), 26, 16, 'cover', 4, up=(1, 0, 0)); beam(b, (-420, y+4, z-76), (-420, -112, z-70), 26, 16, 'cover', 4, up=(1, 0, 0)); P('Alternator', 'Alternator bracket', b, 1.2)
    y, z = WP; b = B(); T([(.01, 0), (24, 0), (24, 14), (50, 20), (54, 24), (54, 44), (46, 50), (46, 92), (38, 100), (.01, 100)], 'cover', -462); [b.join(B().box(-444, -418, -3, 3, 18, 52, 'cover'), Matrix.Translation((0, y, z)) @ Matrix.Rotation(a, 4, 'X')) for a in np.arange(9)*2*pi/9]; [hexb(b, (-442, y+56*cos(a), z+56*sin(a)), 'x', -1, 5.5, boss=11, bh=26, bm='cover') for a in np.arange(6)*pi/3+.2]
    b.prism(rrect(-420, z-36, -372, z+38, 8, 4), y+30, -112, 'cover'); pipe(b, [(-378, y-20, z+6), (-340, y-30, z+6), (-318, y-32, z+4)], 21, 'cover', 16, 24, 4); turn(b, ring_(19, 23, 5), 'cover', (-322, y-32, z+4)); beam(b, (-440, y-10, z-46), (-440, y+4, z-66), 40, 20, 'cover', 5); [hexb(b, (x, y-52, z+q), 'y', -1, 6, boss=12, bh=20, bm='cover') for x, q in ((-436, 40), (-436, -40), (-384, -40))]; P('Pumps', 'Coolant pump', b, 1, 'Pushes coolant through engine and radiator.', smooth=40)
    b = B(); pipe(b, [(-388, y+12, z+44), (-388, y+4, z+76), (-364, y-6, z+90)], 9, 'blk', 12, 18, 4); b.prism(rrect(-376, y-22, -346, y+6, 5, 4), z+84, z+104, 'blk', 'z'); pipe(b, [(-352, y-8, z+96), (-318, -146, 372), (-286, -126, 410)], 6, 'rubber', 20, 14, 4, rib=1., pitch=5); P('Pumps', 'Pump sensor', b, .6)
    b = B(); pipe(b, [(-240, YT-4, ZT-108), (-240, YT-4, ZT-190), (-262, -206, 236), (-322, -200, 236)], 24, 'rubber', 48, 28, 5); clamp(b, (-240, YT-4, ZT-124), (0, 0, 1), 24.4); clamp(b, (-306, -200, 236), (1, 0, 0), 24.4); P('Coolant hoses', 'Turbo hose', b, 0, 'Reinforced rubber hose with steel clamps.', smooth=50); return c
def cables():
    c = Comp('CABLES', 'Cables and harness'); G = c.group; P = comp_part(c); G('Orange cables', (120, -120, 0), 0, .7); G('Engine harness', (-60, 0, 130), 0, .7); G('Coolant pipes', (0, 60, -90), .1, .8); hv = lambda pts, r=11.5, R=60: pipe(B(), pts, r, 'hv', R, 20, 4, rib=1.5, pitch=6.5)
    n = Vector((0, -.8, .6))
    for i, (x, y1, z1) in enumerate(((276, -112, 668), (318, -62, 668))): p = Vector((x, -142, 397)); P('Orange cables', f'Generator cable {i+1}', hv([p+n*12, p+n*62, (x+34, -196+i*10, 520-i*14), (430, -150+i*24, 540-i*18), (540+i*14, y1, 560), (552+i*12, y1, z1), (492, y1, z1)], 12.5, 66), 0, 'Carries generator current. Orange means high voltage.', smooth=60)
    P('Orange cables', 'Battery cable, plus', hv([(236, -232, 640), (236, -262, 626), (268, -262, 540), (232, -232, 486), (150, -206, 486), (96, -120, 540), (84, -70, 590)], 11.5, 62), 0, 'Orange marks every high-voltage cable.', smooth=60); P('Orange cables', 'Battery cable, minus', hv([(318, -236, 604), (318, -240, 560), (290, -240, 500), (232, -214, 470), (160, -190, 468), (110, -110, 520), (96, -58, 570)], 11.5, 62), 0, 'Orange marks every high-voltage cable.', smooth=60)
    b = B(); [clamp(b, p, d, r, 'blk', 14) for p, d, r in (((150, -206, 486), (1, .3, -.2), 13), ((430, -138, 530), (1, .3, .3), 15))]; P('Orange cables', 'Cable clips', b, .4)
    bk = lambda pts, r, R=30, **k: pipe(B(), pts, r, 'blk', R, 16, 4, rib=1., pitch=4.6)
    P('Engine harness', 'Coil harness', bk([(-326, 76, 776), (-200, 78, 780), (-60, 78, 780), (10, 70, 776), (66, 40, 744), (110, 10, 680), (112, -20, 560), (140, -60, 500), (170, -110, 478)], 7.5, 46), 0, 'Carries signals for coils and sensors.', smooth=60); P('Engine harness', 'Throttle harness', bk([(-90, 170, 800), (-90, 130, 812), (-20, 110, 800), (60, 80, 740), (84, 60, 660), (80, 20, 640)], 6.5, 40), 0, 'Joins the throttle and intake sensors.', smooth=60)
    b = B(); turn(b, [(.01, 0), (52, 0), (52, 26), (46, 34), (46, 50), (20, 56), (.01, 56)], 'blk', (26, 10, 632)); [b.join(B().box(30, 74, -2, 2, 48, 54, 'blk'), Matrix.Translation((0, 10, 632)) @ Matrix.Rotation(a, 4, 'X')) for a in np.arange(18)*pi/9]; b.prism(rrect(-16, 668, 20, 700, 5, 4), 40, 66, 'blk', 'x'); b.prism(rrect(-98, 168, -80, 190, 4, 3), 792, 816, 'blk', 'z'); P('Engine harness', 'Vacuum pump', b, .8, 'Drives the brake booster and valves.'+ILL_)
    b = B(); pipe(b, [(40, -20, 560), (92, -20, 560), (104, -44, 528), (104, -50, 494)], 21, 'rubber', 34, 26, 5); clamp(b, (56, -20, 560), (1, 0, 0), 21.4); P('Coolant pipes', 'Coolant outlet hose', b, 0, 'Hot coolant leaves the head here.', smooth=50); b = B(); pipe(b, [(40, 90, 560), (96, 100, 560), (120, 110, 520), (120, 110, 440)], 21, 'rubber', 34, 26, 5); clamp(b, (120, 110, 456), (0, 0, 1), 21.4); pipe(b, [(-300, 150, 512), (-262, 158, 505), (-222, 152, 470), (-216, 150, 420), (-220, 148, 330)], 6, 'mach', 26, 14, 5); pipe(b, [(-220, 148, 334), (-220, 156, 300), (-196, 168, 268), (-176, 170, 250)], 17, 'exh', 26, 24, 5, hollow=1.5); b.prism(rrect(-330, 502, -296, 524, 5, 4), 140, 162, 'blk'); P('Coolant pipes', 'Rear pipes', b, .3, 'Coolant and exhaust-return pipes on the intake side.', smooth=50); return c
def frame_():
    c = Comp('FRAME', 'Test stand'); G = c.group; P = comp_part(c); G('Welded frame'); G('Rubber mounts', (0, 0, 130), 0, .7); b = B(); sq = lambda p, q: beam(b, p, q, 44, 42, 'frame', 4)
    for y in (-233, 233): sq((-416, y, 21), (422, y, 21))
    for x in (-394, 158, 400): sq((x, -212, 21), (x, 212, 21))
    post = [(-394, -150, 118), (-394, 150, 118), (176, -128, 78), (176, 128, 78), (366, -128, 78), (366, 128, 78)]; [b.prism(rrect(x-20, y-20, x+20, y+20, 4, 3).difference(rrect(x-16, y-16, x+16, y+16, 3, 3)), 40, z, 'frame', 'z') for x, y, z in post]; [b.prism(outline(rrect(x-23, y-23, x+23, y+23, 5, 3), 3.4), 41.5, 46, 'forged', 'z') for x, y, _ in post]; [b.prism(rrect(x-26, *sorted((y-24, math.copysign(228, y))), x+26, 3) if 0 else rect(x-20, min(y, math.copysign(228, y)), x+20, max(y, math.copysign(228, y))), 22, 41, 'frame', 'z') for x, y, _ in post if x == 366 or x == 176 or 1]
    P('Welded frame', 'Welded frame', b, 1, '860 x 510 mm steel frame, only for display and testing.'); b = B()
    for x, y, z in post: turn(b, [(.01, 0), (22, 0), (18, 8), (22, 16), (.01, 16)], 'rubber', (x, y, z), 'z', n=36); turn(b, solid(24, 4), 'mach', (x, y, z+16), 'z'); hexb(b, (x, y, z+20), 'z', 1, 8)
    P('Rubber mounts', 'Rubber mounts', b, .4, 'Stop vibration from reaching the frame.'); return c
