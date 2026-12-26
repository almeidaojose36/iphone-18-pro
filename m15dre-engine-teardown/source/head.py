"""Top end: valve cover, coils, camshafts, valves and cylinder head."""
from emat import *
from shapely.geometry.polygon import orient
CX = (-305., -220., -135., -50.); CZ = 290.; O = (0, 0, 0)          # cylinder positions along the engine, crankshaft height
ILL_ = ' Illustrative.'
VC = [(150, 0), (150, 34), (132, 66), (96, 90), (40, 98), (-60, 98), (-110, 82), (-138, 46), (-142, 0)]
# valve gear: firing order 1-3-4-2, cylinder i fires at crank angle FIRE[i]. Valves lean towards the middle of the bore, their cams sit straight above them
FIRE = (0., 3*pi, pi, 2*pi); VX, LD, LC = 18, 15., 7.; SIDE = {-48: (-17, 12.5, 250), 58: (15, 14, 470)}      # cam y: (valve y at the seat, valve radius, crank angle of full lift)
def axis_(yc): d = Vector((0, SIDE[yc][0]-yc, 522-636)); return d.normalized(), d.length
def lobe_(yc, i): u, _ = axis_(yc); return math.atan2(u.z, u.y)-(FIRE[i]+math.radians(SIDE[yc][2]))/2
def phase_(yc, i): return -(FIRE[i]+math.radians(SIDE[yc][2]))/2
def cam(b, y, z):
    turn(b, solid(13, 448, 1), 'ground', (-428, y, z)); [turn(b, ring_(12, 17, 20), 'ground', (x-10, y, z)) for x in (-352, -262, -178, -92, -12)]
    for i, c in enumerate(CX):
        for dx in (-VX, VX): a = lobe_(y, i); b.prism(affinity.translate(unary_union([circ(0, 0, 17, 40), circ(LD*cos(a), LD*sin(a), 10, 32)]).convex_hull, y, z), c+dx-8, c+dx+8, 'ground', 'x')
def cog(b, y, z, r, n, x, w, m, hub=True, ph=0.):
    P = []
    for i in range(n):
        for t, q in ((-.3, -4), (-.12, 3), (.12, 3), (.3, -4)): a = 2*pi*(i+t)/n+ph; P.append((y+(r+q)*cos(a), z+(r+q)*sin(a)))
    g = Polygon(P); g = g.difference(unary_union([circ(y+r*.62*cos(a), z+r*.62*sin(a), r*.17, 20) for a in np.arange(5)*2*pi/5])) if hub else g; b.prism(g, x, x+w, m, 'x'); return b
def chain_():
    """timing chain laid tightly round the three sprockets: 2 x 36 and 18 teeth, one link per tooth. ph = tooth phase that seats the rollers"""
    P = 8.3
    for _ in range(12):
        R = 36*P/(2*pi); L = orient(unary_union([circ(-48, 636, R, 64), circ(58, 636, R, 64), circ(0, CZ, R/2, 64)]).convex_hull, 1).exterior; n = 2*round(L.length/8.3/2); P = L.length/n
    ph = {}
    for y, z, t, a in ((-48, 636, 36, pi*.75), (58, 636, 36, pi*.25), (0, CZ, 18, -pi/2)):
        s = L.project(Point(y+R*cos(a), z+R*sin(a))); q = L.interpolate(round(s/P)*P % L.length); ph[y] = math.atan2(q.y-z, q.x-y)-pi/t
    return dict(P=P, n=n, L=L, ph=ph, r=18*P/(2*pi))
def head():
    c = Comp('HEAD', 'Cylinder head'); G = c.group
    G('Ignition coils', (0, 0, 640), 0, .6); G('Valve cover', (0, 0, 500), .04, .66)['shell'] = 1; G('Valve cover, front part', (0, 0, 500), .04, .66)['shell'] = 1; G('Camshafts', (0, 0, 410), .1, .74); G('Spark plugs', (0, 0, 350), .14, .8); G('Valves', (0, 0, 200), .18, .86); G('Cylinder head'); G('Cylinder head, front part'); G('Head gasket', (0, 0, -120), .2, .9)
    P = lambda g, n, b, bev=0, note='', **k: c.part(g, n, b, bev, note, **{'recalc': True, **k}); Z0 = 664
    # ---- valve cover: a hollow shell, with a separate front strip that comes off for the cutaway
    prof = poly([(y, Z0+z) for y, z in VC]).buffer(-10).buffer(10).union(rect(-142, Z0, 150, Z0+12)); inn = prof.buffer(-7).union(rect(-132, Z0-1, 140, Z0+10)); shell = prof.difference(inn); cut = rect(-200, 0, -34, 2000)
    for nm, clip in (('Valve cover', lambda g: g.difference(cut)), ('Valve cover, front part', lambda g: g.intersection(cut))):
        b = B(); b.prism(clip(shell), -398, 12, 'cover', 'x'); [b.prism(clip(prof), *sorted((x, x+s)), 'cover', 'x') for x, s in ((12, 7), (-398, -4))]
        fl = rect(-398, -152, 19, 160).difference(rect(-390, -132, 11, 140)); fl = fl.difference(rect(-500, -200, 100, -34)) if nm == 'Valve cover' else fl.intersection(rect(-500, -200, 100, -34)); b.prism(fl, Z0-4, Z0+9, 'cover', 'z')
        for x in (-330, -245, -160, -75, 0): [b.prism(clip(prof.buffer(3.5)).difference(prof.buffer(-2)).intersection(rect(-200, Z0, 200, Z0+92)), x-4, x+4, 'cover', 'x')]
        if nm != 'Valve cover':
            [hexb(b, (x, -146, Z0+16), 'z', 1, 6, boss=12, bh=20, bm='cover') for x in (-372, -290, -205, -120, -35, 6)]; b.prism(rrect(-330, Z0+34, -20, Z0+44, 4, 4), -146, -128, 'cover')
        else:
            [hexb(b, (x, 155, Z0+16), 'z', 1, 6, boss=12, bh=20, bm='cover') for x in (-372, -290, -205, -120, -35, 6)]
            hump = poly([(148, Z0), (148, Z0+42), (120, Z0+84), (70, Z0+106), (20, Z0+100), (-6, Z0+86), (-34, Z0+104), (-84, Z0+106), (-126, Z0+80), (-142, Z0+40), (-142, Z0)]).buffer(-12).buffer(12); b.prism(hump, -457, -451, 'cover', 'x'); b.prism(hump.difference(hump.buffer(-7).union(rect(-128, Z0-1, 136, Z0+22))), -452, -396, 'cover', 'x'); [b.prism(outline(circ(y, Z0+42, 52, 48), 5).intersection(hump), -460, -453, 'cover', 'x') for y in (72, -70)]
            b.prism(rrect(-460, -156, -396, 162, 14, 5).difference(rect(-450, -128, -404, 136)), Z0-6, Z0+9, 'cover', 'z'); [hexb(b, (x, y, Z0+14), 'z', 1, 6.5, boss=13, bh=22, bm='cover') for x, y in ((-452, 154), (-452, 60), (-452, -56), (-452, -148), (-408, 162), (-408, -156))]
            b.cyl((-372, 58, Z0+80), 29, 38, 'cover', 'z', 40); turn(b, ring_(20, 26, 48), 'cover', (-372, -30, Z0+88), 'z'); b.cyl((-300, -30, Z0+84), 9, 44, 'cover', 'z', 20)
            for x in CX: b.prism(rrect(x-26, -16, x+26, 44, 10, 5), Z0+90, Z0+102, 'cover', 'z'); [b.cyl((x+q, y, Z0+92), 7, 13, 'cover', 'z', 18) for q, y in ((-34, 30), (34, -4))]
        P(nm, 'Cam cover' if nm == 'Valve cover' else 'Cam cover, front strip', b, 1.6, 'Cast lid that keeps oil in. It also covers the timing chain.' if nm == 'Valve cover' else 'Comes off for the cutaway view.')
    b = B(); turn(b, [(.01, 0), (31, 0), (31, 8), (27, 10), (27, 22), (24, 26), (.01, 26)], 'blk', (-372, 58, Z0+118), 'z'); b.prism(rrect(-398, 50, -346, 66, 7, 4), Z0+140, Z0+156, 'blk', 'z'); [b.box(-3, 3, 26.5, 29, 0, 7, 'blk') for _ in ()]; P('Valve cover', 'Oil filler cap', b, 1, 'Twist it off to top up the oil.')
    b, k, w = B(), B(), B()
    for x in CX:
        R_ = Matrix.Translation((x, 14, Z0+103)) @ Matrix.Rotation(radians(-32), 4, 'Z'); e = B(); e.prism(rrect(-21, -26, 21, 28, 5, 4), 0, 26, 'blk', 'z'); e.prism(rrect(-17, -22, 17, 24, 4, 4), 26, 30, 'blk', 'z'); e.prism(rrect(-13, -52, 13, -26, 4, 4), 4, 24, 'blk', 'z'); e.prism(rrect(-9, -58, 9, -52, 2, 3), 7, 21, 'dark', 'z'); e.prism(rrect(-24, 24, -4, 46, 8, 4), 0, 9, 'blk', 'z'); [e.box(-17, 17, y, y+2.5, 30, 32, 'blk') for y in (-14, -6, 2, 10)]; b.join(e, R_); q = R_ @ Vector((-14, 36, 9)); hexb(k, q, 'z', 1, 5); rod(b, (x, 6, Z0+100), (x, 0, Z0+22), 11, 'rubber', 20); q = R_ @ Vector((6, 46, 14))
        for i, m in enumerate(('wred', 'wyellow', 'wbrown')): q0 = R_ @ Vector((-4+i*5, 26, 14)); pipe(w, [q0, q0+Vector((8, 20, 8)), (q0.x+18, 72, Z0+116)], 1.5, m, 14, 8, 5)
    P('Ignition coils', 'Four ignition coils', b, 1.2, 'One coil per cylinder makes the spark, right above its spark plug.'); P('Ignition coils', 'Coil bolts', k, .3); P('Ignition coils', 'Coil wires', w, 0)
    # ---- camshafts
    b = B(); cam(b, -48, 636); kin(P('Camshafts', 'Exhaust camshaft', b, .5, 'Its egg-shaped lobes push the exhaust valves open.'+ILL_, smooth=30, origin=(-204, -48, 636)), 'rot', r=.5); b = B(); cam(b, 58, 636); kin(P('Camshafts', 'Intake camshaft', b, .5, 'Opens the intake valves.'+ILL_, smooth=30, origin=(-204, 58, 636)), 'rot', r=.5)
    for y, nm in ((-48, 'Exhaust'), (58, 'Intake')):
        b = B(); cog(b, y, 636, 46, 36, -433.4, 2.8, 'forged', ph=chain_()['ph'][y]); turn(b, solid(34, 16), 'mach', (-430.6, y, 636)); turn(b, solid(24, 6), 'forged', (-433, y, 636), d=-1); hexb(b, (-439, y, 636), 'x', -1, 9)
        kin(P('Camshafts', nm+' cam sprocket', b, .4, 'Has twice as many teeth as the crankshaft sprocket, so the camshaft turns at half speed.'+ILL_, smooth=25, origin=(-436, y, 636)), 'rot', r=.5)
        b = B(); turn(b, [(.01, 0), (19, 0), (20, 1), (20, 4), (19, 5), (.01, 5)], 'mach', (-438.5, y, 636), d=-1, n=48); [b.cyl((-443.4, y+15*cos(a), 636+15*sin(a)), 2, -1, 'steel', 'x', 12) for a in np.arange(4)*pi/2+pi/4]; b.cyl((-443.4, y, 636), 6, -1.6, 'steel', 'x', 6)
        kin(P('Camshafts', nm+' cam phaser', b, .3, 'Oil pressure inside turns the camshaft a few degrees against the chain, so the valves open earlier or later.'+ILL_, smooth=25, origin=(-442, y, 636)), 'rot', r=.5)
    b = B()
    for x in (-352, -262, -178, -92, -12):
        for y in (-48, 58): b.prism(poly([(y-34, 632), (y-34, 640), (y-20, 646), (y-14, 658), (y+14, 658), (y+20, 646), (y+34, 640), (y+34, 632)]).difference(circ(y, 636, 17.5, 32)), x-7, x+7, 'mach', 'x'); [hexb(b, (x, y+q, 641), 'z', 1, 4.5) for q in (-27, 27)]
    P('Camshafts', 'Bearing caps', b, .8, 'Hold the camshafts down.'+ILL_)
    # ---- head casting in two pieces
    pts = [(-400, -135), (4, -135), (4, 142), (-400, 142)]; full = Polygon(pts); wells = unary_union([circ(x, 0, 14, 24) for x in CX]+[unary_union([circ(x+q, y, 14.4, 24), circ(x+q, SIDE[y][0], 14.4, 24)]).convex_hull for x in CX for q in (-VX, VX) for y in SIDE]); bowl = unary_union([circ(x, 0, 37.8, 64) for x in CX]); seats = unary_union([circ(x, 0, 8, 24) for x in CX]+[circ(x+q, SIDE[y][0], SIDE[y][1]+.6, 32) for x in CX for q in (-VX, VX) for y in SIDE])
    for nm, clip in (('Cylinder head', rect(-900, -28, 900, 900)), ('Cylinder head, front part', rect(-900, -900, 900, -28))):
        b = B(); q = full.intersection(clip); b.prism(q.difference(bowl), 520, 525.5, 'alu', 'z'); b.prism(q.difference(seats), 525.5, 530, 'alu', 'z'); b.prism(q.difference(wells), 530, 600, 'alu', 'z'); b.prism(q.difference(full.buffer(-12)) if nm == 'Cylinder head' else q.difference(rect(-390, -124, -6, 0)), 600, 660, 'alu', 'z'); b.prism(q.difference(rrect(-388, -122, -8, 130, 20, 4)), 654, 660, 'mach', 'z')
        s = -1 if nm != 'Cylinder head' else 1; yf = -135 if s < 0 else 142
        if s < 0:                                    # exhaust side: port flanges, ribs, bosses
            for x in CX: r = rrect(x-34, 528, x+34, 588, 24, 6); b.prism(r.difference(circ(x, 558, 19, 32)), -135, -147, 'mach'); b.prism(circ(x, 558, 19, 32), -133, -136, 'dark')
            [b.box(x-3, x+3, -146, -134, 592, 656, 'alu') for x in np.linspace(-385, -12, 11)]; b.box(-398, 2, -146, -134, 596, 602, 'alu')
            for i in range(9): b.prism(rrect(-383+i*42, 618, -347+i*42, 640, 8, 4), -134, -138, 'shield')
            [hexb(b, (x, -146, 646), 'y', -1, 6, boss=11, bh=12) for x in (-392, -262, -178, -92, -4)]
        else:
            for x in CX: r = rrect(x-34, 560, x+34, 622, 22, 6); b.prism(r.difference(circ(x, 590, 21, 32)), 142, 154, 'mach'); b.prism(circ(x, 590, 21, 32), 140, 143, 'dark')
            [b.box(x-3, x+3, 141, 151, 522, 556, 'alu') for x in np.linspace(-385, -12, 11)]; b.prism(rrect(-20, 530, 120, 650, 16, 5), 4, 26, 'alu', 'x'); turn(b, ring_(17, 22, 42), 'alu', (24, 20, 560)); [hexb(b, (26, y, z), 'x', 1, 6, boss=11) for y, z in ((-8, 640), (108, 640), (108, 540))]
        P(nm, 'Head casting' if s > 0 else 'Head casting, front part', b, 1.8, 'Holds the valves, the ports and channels for oil and coolant.' if s > 0 else 'Exhaust side of the head. It comes off for the cutaway view.')
    for yc, nm in ((-48, 'Exhaust'), (58, 'Intake')):                               # one pair per side and cylinder, each on its own cam timing
        u, D = axis_(yc); tilt = math.atan2(u.y, -u.z); r = SIDE[yc][1]; at_ = lambda x, d: (x, yc+u.y*d, 636+u.z*d)
        for i, x in enumerate(CX):
            p = phase_(yc, i); b, sp, tp = B(), B(), B(); o1, o2, o3 = at_(x, D), at_(x, 65), at_(x, 26)          # built upright on their seat, then leaned over as objects
            for dx in (-VX, VX):
                e = B(); e.lathe([(.01, 0), (r, 0), (r, 2.5), (r*.55, 7), (3.4, 14), (3, 24), (3, D-24), (.01, D-24)], 'ground' if yc > 0 else 'exh2', n=28); b.join(e, Matrix.Translation((x+dx, o1[1], o1[2])) @ AXM['z'])
                sweep(sp, [(x+dx+9.5*cos(2*pi*t), o2[1]+9.5*sin(2*pi*t), o2[2]+1.7+35.6*t/5.5) for t in np.arange(0, 5.51, 1/12)], [(1.7*cos(a), 1.7*sin(a)) for a in np.arange(6)*pi/3], 'steel'); turn(tp, solid(13, 9), 'ground', (x+dx, o3[1], o3[2]), 'z', n=28)
            for ob in (kin(P('Valves', f'{nm} valves {i+1}', b, 0, ('Let burnt gas out of' if yc < 0 else 'Let fresh air into')+f' cylinder {i+1}.'+ILL_, origin=o1), 'lift', u=[0, u.y, u.z], p=p, d=LD, c=LC), kin(P('Valves', f'{nm} valve springs {i+1}', sp, 0, 'Snap the valves shut.'+ILL_, origin=o2), 'spring', p=p, d=LD, c=LC, L=39.), kin(P('Valves', f'{nm} tappets {i+1}', tp, .3, 'Sit between cam lobe and valve.'+ILL_, origin=o3), 'lift', u=[0, u.y, u.z], p=p, d=LD, c=LC)):
                if not isinstance(ob, dict): ob.rotation_euler[0] = tilt
    b = B()
    for x in CX: rod(b, (x, 0, 526), (x, 0, 548), 7, 'steel', 20); rod(b, (x, 0, 548), (x, 0, 560), 10, 'nickel', 6); rod(b, (x, 0, 560), (x, 0, 604), 6.5, 'white2', 20); rod(b, (x, 0, 520), (x, 0, 526), 1.6, 'nickel', 10)
    P('Spark plugs', 'Spark plugs', b, .2, 'Light the mixture of air and petrol.'+ILL_)
    b = B(); g = rrect(-400, -115, 0, 120, 8, 4).difference(unary_union([circ(x, 0, 38.5, 64) for x in CX]+[circ(x+42.5, y, 6, 16) for x in CX[:3] for y in (-62, 62)]+[rrect(x-20, y-4, x+20, y+4, 4, 3) for x in CX for y in (-54, 54)])); b.prism(g, 516.5, 519.5, 'gask', 'z'); [b.prism(outline(circ(x, 0, 41, 64), 2.4), 516, 520, 'mach', 'z') for x in CX]; P('Head gasket', 'Head gasket', b, 0, 'Thin steel seal that holds back combustion pressure.'+ILL_); return c
