"""Generator with its bell housing, and the inverter on top of it."""
from ancillary import *
PCB_ = dict(GREEN, base=(22, 100, 58), pour=(32, 126, 76), tr=(72, 164, 112)); XG = 292.; CUT = (-40., 38.)                                     # cut-out sector, degrees up from straight ahead
def sector(r, a0, a1): return Polygon([(0, CZ)]+[(-r*cos(radians(a)), CZ+r*sin(radians(a))) for a in np.linspace(a0, a1, 40)])
def generator():
    c = Comp('GEN', 'Generator'); G = c.group; P = comp_part(c); G('Bell housing', (-420, 0, 0), .1, .8); G('Stator', (-120, 0, 0), .15, .85); G('Stator, front part', (-120, 0, 0), .15, .85); G('Rotor', (110, 0, 0), .15, .85); G('Generator housing', (400, 0, 0), .05, .75); G('Housing, front part', (400, 0, 0), .05, .75); G('End cover', (640, 0, 0), 0, .7)
    for g in ('Bell housing', 'Generator housing', 'Housing, front part', 'End cover'): c.groups[g]['shell'] = 1
    ann = lambda r0, r1, n=120: circ(0, CZ, r1, n).difference(circ(0, CZ, r0, n)); an = lambda r, a: (-r*cos(a), CZ+r*sin(a))
    # ---- bell housing
    b = B(); q = circ(0, CZ, 199, 120).union(rrect(-150, 150, 158, 474, 40, 6)).union(rrect(-110, 90, 110, 200, 20, 5)); b.prism(q.difference(circ(0, CZ, 178, 96)), 3, 22, 'mach', 'x'); turn(b, [(184, 20), (197, 20), (195, 40), (182, 100), (179, 148), (192, 150), (192, 164), (166, 164), (166, 150), (172, 96), (184, 40), (184, 20)], 'alu', (3, 0, CZ), n=120)
    for i in range(20):
        t = 2*pi*i/20; e = B(); e.prism(poly([(20, 188), (60, 196), (150, 188), (150, 176), (20, 182)]), -3.5, 3.5, 'alu'); e.v = [(x, y, z) for x, y, z in e.v]; b.join(e, Matrix.Translation((3, 0, CZ)) @ Matrix.Rotation(t, 4, 'X'))
        if i % 2 == 0: r = 201; y, z = an(r, t+.16); hexb(b, (3, y, z), 'x', -1, 7, boss=None); rod(b, (3, y, z), (44, y, z), 14, 'alu', 24, 11); hexb(b, (44, y, z), 'x', 1, 6.5)
    turn(b, [(40, 90), (170, 100), (170, 108), (40, 98), (40, 90)], 'alu2', (3, 0, CZ), n=72); turn(b, ring_(34, 48, 24), 'mach', (86, 0, CZ)); P('Bell housing', 'Bell housing', b, 1.4, 'Joins engine and generator, with the flywheel inside.', smooth=34)
    # ---- housing in two pieces
    sec = sector(260, *CUT); X0, X1 = 170, 414
    for nm, clip in (('Generator housing', lambda g: g.difference(sec)), ('Housing, front part', lambda g: g.intersection(sec))):
        b = B(); b.prism(clip(ann(163, 176)), X0, X1, 'alu', 'x'); [b.prism(clip(ann(172, 192)), x, x+15, 'mach' if 0 else 'alu', 'x') for x in (X0, X1-15)]; [b.prism(clip(ann(172, 181.5)), x-3, x+3, 'alu', 'x') for x in (232, 292, 352)]
        for i in range(24):
            t = 2*pi*i/24+.05; p = Point(*an(184, t)); inside = sec.contains(p)
            if inside != (nm != 'Generator housing'): continue
            b.join(B().box(X0+6, X1-6, -3, 3, 173, 181.5, 'alu'), Matrix.Translation((0, 0, CZ)) @ Matrix.Rotation(-t+pi/2, 4, 'X'))
            if i % 2 == 0:
                y, z = an(193, t)
                for x, d in ((X0, 1), (X1, -1)): rod(b, (x-d*2, y, z), (x+d*46, y, z), 11, 'alu', 22, 8.5); hexb(b, (x-d*2 if d < 0 else x+46, y, z), 'x', 1, 6)
        if nm == 'Generator housing':
            for x in (188, 366):
                for s in (-1, 1): beam(b, (x, s*96, CZ-140), (x, s*128, 128), 40, 26, 'alu', 6); b.prism(rrect(x-30, s*128-24, x+30, s*128+24, 8, 4), 114, 128, 'mach', 'z'); [beam(b, (x+q, s*70, CZ-158), (x+q, s*140, 128), 7, 30, 'alu', 2) for q in (-18, 18)]
            n = Vector((0, -.8, .6)); o = Matrix.Translation((297, -132, 389)) @ Vector((0, -1, 0)).rotation_difference(n).to_matrix().to_4x4(); e = B(); r = rrect(-58, -23, 58, 23, 22, 6); e.prism(r, 14, -7, 'mach'); e.prism(outline(r.buffer(-3), 4), -7, -9, 'alu'); [hexb(e, (x, -7, 0), 'y', -1, 4) for x in (-46, 0, 46)]; b.join(e, o)
            for x in (224, 322): d = Vector((0, -.82, -.57)); p = Vector((x, 0, CZ))+d*168; rod(b, p, p+d*22, 17, 'alu', 28, 15); rod(b, p+d*20, p+d*46, 11.5, 'mach', 28); rod(b, p+d*42, p+d*46, 13, 'mach', 28); rod(b, p+d*45.5, p+d*46.6, 9, 'dark', 24)
        P(nm, 'Generator housing' if nm == 'Generator housing' else 'Housing, front window', b, 1.2, 'Coolant flows inside its wall.' if nm == 'Generator housing' else 'Comes off for the cutaway view.', smooth=34)
    b = B(); n = Vector((0, -.8, .6))
    for x, m in ((276, 'hvd'), (318, 'blk')): p = Vector((x, -142, 397)); rod(b, p-n*6, p+n*7, 19, m, 30); rod(b, p+n*7, p+n*20, 15, 'steel', 6); rod(b, p+n*20, p+n*30, 13.5, 'mach', 30)
    P('Generator housing', 'High-voltage terminals', b, .6, 'The generator output leaves here.')
    # ---- stator
    core = ann(119, 160, 144); ns = 48; slots = unary_union([affinity.rotate(rect(-130, CZ-2.6, -112, CZ+2.6).union(rect(-146, CZ-3.6, -122, CZ+3.6)), 360*i/ns, origin=(0, CZ)) for i in range(ns)]); core = core.difference(slots); B1 = {}
    for nm, inside in (('Stator', False), ('Stator, front part', True)):
        b = B(); b.prism(core.intersection(sec) if inside else core.difference(sec), 226, 356, 'lamx', 'x'); [b.prism((ann(158, 162.6).intersection(sec) if inside else ann(158, 162.6).difference(sec)), x, x+4, 'lam', 'x') for x in (240, 289, 338)]; P(nm, 'Stator core' if not inside else 'Stator core, front', b, .3, 'Stack of thin steel sheets.'+ILL_, smooth=25); b = B()
        for i in range(ns):
            for lay, (r0, r1, h) in enumerate(((124, 140, 25), (131, 147, 19))):
                a0 = 2*pi*(i+.5*0)/ns; a1 = a0+2*pi*5/ns*(1 if lay else -1); am = (a0+a1)/2
                if sec.contains(Point(*an(140, am))) != inside: continue
                for x, d in ((226, -1), (356, 1)): pts = [(x-d*14, *an(r0, a0)), (x+d*6, *an(r0, a0)), (x+d*h, *an((r0+r1)/2+3, am)), (x+d*6, *an(r1, a1)), (x-d*14, *an(r1, a1))]; pipe(b, pts, 3.5, 'copperw', 18, 8, 6)
        for x in (210, 370): b.prism(ann(121, 125).intersection(sec) if inside else ann(121, 125).difference(sec), x-2, x+2, 'tape', 'x')
        P(nm, 'Copper windings' if not inside else 'Copper windings, front', b, 0, 'The turning magnets push current through these coils.'+ILL_, smooth=60)
    # ---- rotor
    b = B(); g = circ(0, CZ, 116, 120).difference(circ(0, CZ, 30, 48)); b.prism(g, 228, 354, 'lamx', 'x'); mg = B()
    for i in range(8):
        for s in (-1, 1): r = affinity.rotate(affinity.rotate(rect(-20, CZ+92, 20, CZ+99), s*17, origin=(0, CZ+96)), 0, origin=(0, 0)); r = affinity.rotate(affinity.translate(r, s*21, 0), 45*i, origin=(0, CZ)); b2 = r; mg.prism(b2, 224.4, 357.6, 'magnet', 'x')
    for x, d in ((228, -1), (354, 1)): turn(b, ring_(30, 114, 4), 'mach', (x, 0, CZ), d=d, n=96); [turn(b, ring_(1, 7, 5), 'steel', (x+d*4, *an(56, a)), d=d, n=20) for a in np.arange(8)*pi/4]
    turn(b, [(.01, 0), (22, 0), (22, 60), (30, 62), (30, 330), (22, 332), (22, 400), (.01, 400)], 'ground', (86, 0, CZ), n=48); turn(b, solid(20, 34), 'ground', (54, 0, CZ), n=48); o = (290, 0, CZ); ob = P('Rotor', 'Rotor', b, .3, 'Spun by the engine. It carries strong magnets.'+ILL_, origin=o, smooth=30); kin(ob, 'rot', r=1.); ob = P('Rotor', 'Magnets', mg, 0, 'Eight pairs of permanent magnets.'+ILL_, origin=o); kin(ob, 'rot', r=1.)
    b = B(); N = 24; P_ = [(q*cos(2*pi*(i+t)/N), CZ+q*sin(2*pi*(i+t)/N)) for i in range(N) for t, q in ((-.3, 19.5), (-.18, 22.6), (.18, 22.6), (.3, 19.5))]; b.prism(Polygon(P_).difference(circ(0, CZ, 17, 32)), 40, 82, 'ground', 'x')
    ob = P('Rotor', 'Input shaft splines', b, 0, 'Lock into the damper hub. The generator turns at engine speed, with no gearbox between.'+ILL_, origin=(61, 0, CZ), smooth=30); kin(ob, 'rot', r=1.); b = B()
    for x in (180, 392): turn(b, ring_(30, 38, 20), 'ground', (x, 0, CZ), n=60); turn(b, ring_(50, 58, 20), 'ground', (x, 0, CZ), n=60); [b.join(_ball(8), Matrix.Translation((x+10, *an(44, a)))) for a in np.arange(12)*pi/6]
    kin(P('Rotor', 'Ball bearings', b, 0, 'Let the rotor spin freely.'+ILL_, smooth=60, origin=(290, 0, CZ)), 'rot', r=.4)
    # ---- end cover
    b = B(); turn(b, [(56, 74), (56, 60), (150, 34), (166, 0), (192, 0), (192, 14), (181, 18), (172, 44), (150, 60), (72, 72), (72, 82), (56, 82), (56, 74)], 'alu', (416, 0, CZ), n=120); turn(b, ring_(52, 72, 5), 'mach', (498, 0, CZ), n=72); turn(b, ring_(40, 54, 8), 'rubber', (488, 0, CZ), n=60); turn(b, ring_(24, 40, 10), 'ground', (484, 0, CZ), n=48); turn(b, solid(23, 14), 'forged', (480, 0, CZ)); rod(b, (494, 0, CZ), (497, 0, CZ), 8, 'dark', 6)
    for i in range(16): b.join(B().prism(poly([(74, 62), (72, 88), (56, 152), (40, 172), (30, 172), (40, 140), (60, 70)]), -3.4, 3.4, 'alu'), Matrix.Translation((416, 0, CZ)) @ Matrix.Rotation(2*pi*i/16, 4, 'X'))
    turn(b, [(112, 50), (118, 50), (118, 70), (112, 72), (112, 50)], 'alu', (416, 0, CZ), n=96)
    for i in range(14): y, z = an(189, 2*pi*i/14+.1); rod(b, (410, y, z), (442, y, z), 13, 'alu', 24, 11); hexb(b, (442, y, z), 'x', 1, 7)
    beam(b, (478, -44, CZ+70), (460, -88, CZ+118), 24, 22, 'alu', 8); rod(b, (440, 0, CZ+150), (440, 0, CZ+206), 17, 'alu', 28); rod(b, (440, 0, CZ+206), (440, 0, CZ+214), 14, 'brass', 6); P('End cover', 'End cover', b, 1.2, 'Ribbed lid with the rear bearing.', smooth=34)
    b = B(); rod(b, (440, 0, CZ+212), (440, 0, CZ+250), 9, 'blk', 20); b.prism(rrect(428, -46, 456, -18, 5, 4), CZ+160, CZ+222, 'blk', 'z'); pipe(b, [(440, 0, CZ+248), (440, 0, CZ+272), (430, 40, CZ+280)], 5, 'blk', 14, 12, 4); P('End cover', 'Speed and temperature sensors', b, .8, 'Report speed and heat to the inverter.'); return c
def _ball(r, n=12):
    e = B(); e.lathe([(max(.01, r*sin(a)), -r*cos(a)) for a in np.linspace(0, pi, 9)], 'steel', n=n); return e
def inverter():
    c = Comp('INV', 'Inverter'); G = c.group; P = comp_part(c); G('Lid', (0, 0, 640), 0, .65)['shell'] = 1; G('Lid, front part', (0, 0, 640), 0, .65)['shell'] = 1; G('Power board', (0, 0, 510), .05, .72); G('Capacitors', (0, 0, 380), .1, .78); G('Busbars', (0, 0, 270), .15, .84); G('Power modules', (0, 0, 180), .2, .9); G('Case')['shell'] = 1; G('Case, front wall')['shell'] = 1; G('Connectors', (0, -150, 0), .1, .8); G('Stand', (0, 0, -170), .1, .8)
    X0, X1, Y0, Y1, Z0, Z1 = 170, 448, -168, 172, 594, 716; o = rrect(X0, Y0, X1, Y1, 16, 6); wall = outline(o, 7); front = rect(182, -400, 436, -158)
    for nm, clip in (('Case', lambda g: g.difference(front)), ('Case, front wall', lambda g: g.intersection(front))):
        b = B(); b.prism(clip(wall), Z0+7, Z1, 'alu', 'z'); b.prism(clip(outline(o.buffer(7), 15)), Z1-9, Z1, 'mach', 'z')
        if nm == 'Case':
            b.prism(o, Z0, Z0+7, 'alu', 'z'); [b.prism(rrect(x-14, y-14, x+14, y+14, 9, 4), Z0-1, Z0+9, 'alu', 'z') or hexb(b, (x, y, Z0+9), 'z', 1, 6) for x in (166, 452) for y in (-176, 0, 180)]; [beam(b, (x, y, Z0+10), (x+(9 if x < 300 else -9), y, Z1-10), 24, 8, 'alu', 2, up=(1, 0, 0)) for x in (164, 454) for y in (-120, -60, 60, 120)]; [beam(b, (x, 176, Z0+10), (x, 170, Z1-10), 8, 24, 'alu', 2) for x in (210, 270, 350, 410)]; hexb(b, (230, 173, 668), 'y', 1, 9, boss=16, bh=2); hexb(b, (400, 173, 668), 'y', 1, 7, boss=13, bh=2); b.prism(rrect(388, 620, 412, 654, 3, 3), 173, 178, 'mach')
        ln = o.buffer(3).exterior; bolts(b, LineString([]) if 0 else ln, 16, 'z', 1, lambda x, y: (x, y, Z1-9), 4.2, boss=9, bh=22) if nm == 'Case' else [b.cyl((x, -170, Z1-30), 9, 21, 'alu', 'z', 20) for x in (240, 310, 380)]
        if nm != 'Case': [beam(b, (x, -169, Z0+10), (x, -172, Z1-12), 6, 14, 'alu', 2) for x in (196, 264, 350, 424)]
        P(nm, 'Inverter case' if nm == 'Case' else 'Case front wall', b, 1.1, 'Sealed aluminium box.' if nm == 'Case' else 'Comes off for the cutaway view.', smooth=34)
    lf = rect(150, -400, 470, -70)
    for nm, clip in (('Lid', lambda g: g.difference(lf)), ('Lid, front part', lambda g: g.intersection(lf))):
        b = B(); lid = o.buffer(8); b.prism(clip(lid), Z1+1, Z1+9, 'cover', 'z'); b.prism(clip(lid.buffer(-10)), Z1+9, Z1+14, 'cover', 'z'); flat = unary_union([rrect(262, -30, 372, 30, 4, 3), rrect(262, 90, 372, 130, 4, 3), rrect(262, -120, 372, -84, 4, 3)])
        for x in range(190, 436, 13): b.prism(clip(rrect(x-3, -150, x+3, 154, 3, 3).difference(flat)), Z1+13, Z1+20, 'cover', 'z')
        [b.prism(clip(q), Z1+13, Z1+17, 'cover', 'z') for q in polys(flat)]
        ln = o.buffer(1).exterior
        for t in np.arange(18)/18:
            p = ln.interpolate(t, True)
            if lf.contains(p) == (nm != 'Lid'): hexb(b, (p.x, p.y, Z1+9), 'z', 1, 4.6, boss=9.5, bh=12, bm='cover')
        P(nm, 'Inverter lid' if nm == 'Lid' else 'Lid, front part', b, .9, 'Ribs shed heat and stiffen the lid.')
    # ---- board: drawn upright, laid flat by a mount
    w, h = 250, 300; box = (-w/2, -h/2, w/2, h/2); ar = [art(*box, PCB_, 40+i, 7, [([(-100, 110), (-20, 110), (20, 60), (90, 60)], 12, 1.4), ([(-100, -60), (0, -60), (50, -10), (50, 60)], 9, 1.4)], [[(-118, 142), (-30, 142), (-30, 84), (-118, 84)], [(20, -80), (118, -80), (118, -140), (20, -140)]], [(-112, -128, 6, 'GEN INVERTER')], 170, 80) for i in (0, 1)]; board_mat('pcbgen', 'Inverter PCB', *box, *ar, PCB_['base'])
    e = empty('INV | board plane', c.col, .5); e.parent = c.groups['Power board']; e.matrix_local = Matrix.Translation(Vector((309, 2, 676))*U) @ Matrix.Rotation(-pi/2, 4, 'X'); e['mount'] = 1; F = lambda n, b, bev=0, note='': c.part(e, n, b, bev, note)
    e2 = empty('INV | capacitor plane', c.col, .5); e2.parent = c.groups['Capacitors']; e2.matrix_local = Matrix.Translation(Vector((309, 2, 676))*U) @ Matrix.Rotation(-pi/2, 4, 'X'); e2['mount'] = 1
    b = B(); b.prism(rrect(*box, 6, 3).difference(unary_union([circ(s*(w/2-9), t*(h/2-9), 4, 20) for s in (-1, 1) for t in (-1, 1)])), 0, 2.4, 'pcbgen'); F('Inverter board', b, 0, 'Switches the generator current thousands of times a second.'+ILL_)
    b, k, Q, cp, m = B(), B(), [], B(), B()
    for x in range(3):
        for z in range(4): can(cp, 0, 0, 0, 1, 1) if 0 else cp.join(_cap(17, 56), Matrix.Translation((-92+x*40, 2.6, 118-z*42)))
    for z in (30, 74, 118): cp.prism(rrect(48, z-18, 108, z+18, 4, 3), 2.6, 44, 'film' if z == 74 else 'capb')
    for x, z, s, cell in ((40, 20, 15, 2), (86, 14, 10, 1), (0, -40, 11, 4), (-60, 60, 9, 3), (70, 96, 11, 6), (-96, -30, 9, 8), (96, 60, 8, 5), (20, 110, 9, 15)): b.box(x-s, x+s, -2.6, 0, z-s, z+s, 'chip'); leads(k, x-s, x+s, z-s, z+s, 0, 1.6, 2.6); Q.append((x-s*.9, x+s*.9, z-s*.9, z+s*.9, -2.65, -1, cell))
    chokes(b, Q, -20, 70, 13, 0, 11); chokes(b, Q, 20, 66, 13, 0, 11); [can(k, x, z, 0, 8, 18) for x, z in ((-100, 110), (-80, 110), (-60, 110), (100, 120))]; [toroid(b, Matrix.Translation((x, 0, z)) @ Matrix.Rotation(pi, 4, 'Z'), 9, 18, 10, 22, .9, 'coregreen') for x, z in ((-92, 20), (60, -40))]
    for q in range(6): b.prism(rrect(-104+q*34, -134, -80+q*34, -104, 3, 2), 0, -8, 'chip'); Q.append((-101+q*34, -83+q*34, -130, -108, -8.05, -1, 0)); [k.box(-104+q*34+3+j*6, -104+q*34+6+j*6, -4, 0, -104, -96, 'solder') for j in range(4)]
    R = random.Random(8)
    for _ in range(230):
        x, z = R.uniform(-116, 116), R.uniform(-90, 140)
        if any(abs(x-(q[0]+q[1])/2) < (q[1]-q[0])/2+7 and abs(z-(q[2]+q[3])/2) < (q[3]-q[2])/2+7 for q in Q) or (x < -50 and z > 98) or math.hypot(x+92, z-20) < 24 or math.hypot(x-60, z+40) < 24 or (x > 88 and z > 108): continue
        smd(k, round(x/3)*3, round(z/3)*3, *R.choice([(1.7, .9), (.9, 1.7)]), -1.3, 0, R.choice(['ceramic', 'chip']))
    c.part(e2, 'DC-link capacitors', cp, .3, 'Twelve black cans store a little charge and smooth the current for the battery.'+ILL_); F('Controller and coils', b, .3); F('Small parts and solder', k, 0); marks(c, e, 'Chip markings', Q, 'Example markings.'); b = B(); b.prism(rrect(186, -152, 432, 158, 6, 3), Z0+7, Z0+12, 'mach', 'z'); [beam(b, (x, y, Z0+10), (x, y, 674), 8, 8, 'brass', 2) for x in (194, 424) for y in (-146, 152)]
    # three half-bridge modules, one per phase, on the cooling plate
    mk, k2 = B(), B()
    for q in range(3):
        x0, x1 = 206+q*70, 270+q*70; xm = (x0+x1)/2; b.prism(rrect(x0-2, -142, x1+2, -32, 4, 3), Z0+12, Z0+15, 'copper', 'z'); mk.prism(rrect(x0, -128, x1, -46, 5, 4), Z0+15, Z0+31, 'sic', 'z'); mk.prism(rrect(x0+7, -120, x1-7, -54, 4, 3), Z0+31, Z0+34, 'sic', 'z'); [hexb(k2, (x, y, Z0+15), 'z', 1, 4) for x in (x0+6, x1-6) for y in (-136, -38)]
        [k2.prism(rrect(xm+u*18-9, -54, xm+u*18+9, -40, 2, 3), Z0+31, Z0+33.5, 'copper', 'z') for u in (-1, 1)]; k2.prism(rrect(xm-14, -140, xm+14, -118, 2, 3), Z0+31, Z0+33.5, 'copper', 'z'); [k2.cyl((x0+12+i*8, y, Z0+34), 1, 14, 'gold', 'z', 8) for i in range(6) for y in (-104, -70)]; mk.prism(rrect(xm-16, -96, xm+16, -80, 2, 3), Z0+34, Z0+34.3, 'white2', 'z')
    P('Power modules', 'Cooling plate and posts', b, .4, 'Coolant under this plate carries heat out of the power modules.'+ILL_); P('Power modules', 'SiC power modules', mk, .6, 'Three modules, one per phase. They switch thousands of times a second to turn generator current into direct current.'+ILL_); P('Power modules', 'Module terminals', k2, .2, 'Copper tabs carry the power, gold pins the control signals.'+ILL_)
    b, bi = B(), B()                                                                       # laminated plus and minus plates, then one bar per phase
    for y0, y1, zz, u in ((-64, -29, 646, -1), (-60, -28, 652, 1)): g = rrect(200, y0, 418, y1, 6, 4).difference(unary_union([circ(x, y, 4.5, 20) for x in range(220, 410, 24) for y in (-36,)])); b.prism(g, zz, zz+2.6, 'copper', 'z'); [b.prism(rrect(206+q*70+32+u*18-8, y0-(0 if u < 0 else 4), 206+q*70+32+u*18+8, y0+10, 2, 3), Z0+35, zz+2.6, 'copper', 'z') for q in range(3)]
    bi.prism(rrect(198, -66, 420, -26.5, 6, 4), 649.2, 651.4, 'film', 'z')
    for x, x2, zz in ((236, 236, 646), (318, 318, 652)): b.prism(rrect(x-10, -154, x+10, -40, 3, 3), zz+3, zz+6, 'copper', 'z'); b.prism(rrect(x-10, -156, x+10, -151, 2, 3), zz+3, zz+26, 'copper', 'z'); hexb(b, (x, -154, zz+18), 'y', -1, 4)
    for q in range(3): xm = 238+q*70; b.prism(rrect(xm-12, -150, xm+12, -122, 3, 3), Z0+34, Z0+37, 'copper', 'z')
    P('Busbars', 'DC busbars', b, .4, 'Wide copper plates, plus above minus, lead direct current to the battery plugs.'+ILL_); P('Busbars', 'Busbar insulation', bi, 0, 'Thin film keeps plus and minus apart.'+ILL_)
    # ---- connectors
    b = B(); e = B(); r = rrect(-23, -23, 23, 23, 5, 4); e.prism(r, 0, -5, 'blk'); [hexb(e, (x, -5, z), 'y', -1, 3) for x in (-17, 17) for z in (-17, 17)]; turn(e, ring_(8, 18, 22), 'blk', (0, -5, 0), 'y', -1); turn(e, ring_(10, 21, 8), 'blk', (0, -16, 0), 'y', -1); b.join(e, Matrix.Translation((236, -170, 664))); pipe(b, [(236, -190, 664), (236, -228, 658), (236, -234, 640)], 12, 'blk', 24, 20, 4); P('Connectors', 'Battery plug, minus', b, .6)
    b = B(); b.prism(rrect(292, 632, 344, 690, 7, 4), -170, -182, 'hvd'); b.prism(rrect(298, 652, 338, 686, 6, 4), -182, -226, 'hvd'); b.prism(rrect(302, 604, 334, 660, 7, 4), -190, -232, 'hvd'); [b.box(300+q*8, 304+q*8, -234, -230, 610, 648, 'hvd') for q in range(4)]; b.prism(rrect(306, 668, 330, 692, 3, 3), -196, -222, 'hvd'); [hexb(b, (x, -182, z), 'y', -1, 3.4) for x in (297, 339) for z in (640, 684)]; P('Connectors', 'Battery plug, plus', b, 1, 'Orange plug to the high-voltage battery.')
    b = B(); b.prism(rrect(372, 640, 418, 684, 5, 4), -170, -176, 'mach'); b.prism(outline(rrect(378, 646, 412, 678, 6, 4), 3), -176, -190, 'mach'); [rod(b, (384+q*7, -174, 654+w*8), (384+q*7, -187, 654+w*8), 1.4, 'gold', 8) for q in range(4) for w in range(3)]; P('Connectors', 'Data socket', b, .4, 'Talks to the car computer.')
    for i, y in enumerate((-112, -62)): b = B(); b.prism(rrect(y-22, 644, y+22, 692, 6, 4), 452, 462, 'hvd', 'x'); b.prism(rrect(y-18, 650, y+18, 686, 8, 4), 462, 496, 'hvd', 'x'); [b.box(466+q*7, 469+q*7, y-20, y+20, 648, 688, 'hvd') for q in range(4)]; P('Connectors', f'Generator plug {i+1}', b, 1, 'Brings in the generator current.')
    b = B(); b.prism(rrect(12, 630, 60, 690, 5, 4), 164, 140, 'blk', 'x'); b.prism(rrect(20, 640, 52, 680, 4, 3), 140, 122, 'blk', 'x'); P('Connectors', 'Signal plug', b, .8)
    b = B(); b.prism(rrect(148, -190, 470, 196, 8, 4), 572, 582, 'mach', 'z'); b.prism(outline(rrect(152, -186, 466, 192, 8, 4), 9), 582, 593, 'alu', 'z')
    for x in (195, 393):
        for s in (-1, 1): y = s*158; b.prism(outline(rrect(x-15, y-15, x+15, y+15, 3, 3), 3.4), 392, 573, 'mach', 'z'); b.box(x-15, x+15, *sorted((y+s*11, y+s*15)), 372, 420, 'mach'); hexb(b, (x, y+s*15, 390), 'y', s, 8); beam(b, (x, s*150, 396), (x, s*118, 396), 26, 22, 'alu', 4)
    P('Stand', 'Inverter stand', b, .8, 'Four aluminium legs hold the inverter above the generator.'); return c
def _cap(r, h):
    e = B(); e.lathe([(.01, 0), (r, 0), (r, h-5), (r*.95, h-3), (r, h-1.5), (r*.9, h), (.01, h)], 'capb', n=28); e.prism(circ(0, 0, r*.86, 28), h, h+.2, 'can'); return e
