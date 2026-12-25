"""Front drive unit, suspension, steering, brakes, high-voltage cables and coolant pipes, arranged as in the exploded photo. Internals are illustrative."""
from common import *
YF, ZF, YR_, ZR = -1325., 350., 1325., 383.; MY, MZ = -1262, 446     # drawn on a smaller chassis, then moved onto this car by warp()
_sm = lambda t: min(1., max(0., t))**2*(3-2*min(1., max(0., t)))
def warp(p):
    """widens the track by 82 mm a side, moves the axles out by 170 mm and lifts what sits high in the bay"""
    x, y, z = p; x += math.copysign(82*_sm((abs(x)-350)/250), x); f = _sm((-y-820)/140); r = _sm((y-880)/140); return (x, y-175*f+175*r+125*f*_sm((z-590)/50)*(1-_sm((x-195)/73 if x > 0 else (-x-300)/80)), z+22*f-11*r+100*f*_sm((z-560)/44)+(38*r*_sm((z-560)/60)))
def gear(r, n, h, m, x, y, z, bore=16, web=True, helix=0.):
    """spur gear on the X axis with real teeth"""
    k = pi*r*2/n*.5; P = []
    for i in range(n):
        for t, rr in ((-.27, r-k*.62), (-.13, r+k*.5), (.13, r+k*.5), (.27, r-k*.62)): a = 2*pi*(i+t)/n; P.append((rr*cos(a), rr*sin(a)))
    g = Polygon(P).difference(circ(0, 0, bore, 24)); b = B()
    if web and r > 60: g = g.difference(unary_union([circ(r*.55*cos(a), r*.55*sin(a), r*.17, 20) for a in np.arange(6)*pi/3]))
    b.prism(affinity.translate(g, y, z), x, x+h, m, 'x'); return b
def spring(b, p, q, r, w, turns, m):
    """coil spring as a swept round wire"""
    p, q = Vector(p), Vector(q); d = q-p; L = d.length; rot = Vector((0, 0, 1)).rotation_difference(d).to_matrix(); P = []
    for i in range(int(turns*20)+1): t = i/20; k = min(1, max(0, (t-.7)/(turns-1.4))); P.append(p+rot @ Vector((r*cos(2*pi*t), r*sin(2*pi*t), w+(L-2*w)*k)))
    sec = [(w*cos(a), w*sin(a)) for a in np.arange(8)*pi/4]; return sweep(b, P, sec, m)
def brake(b, k, y, z, x, r=164, d=1):
    """vented disc, hat and caliper; outside = +X"""
    lx = lambda prof, m, n=96: b.join(_lathex(prof, m, n), Matrix.Translation((x, y, z)))
    lx([(98, 0), (r, 0), (r, 8), (98, 8), (98, 0)], 'disc'); lx([(98, 16), (r, 16), (r, 24), (98, 24), (98, 16)], 'disc'); lx([(66, 34), (92, 34), (99, 26), (99, 0), (92, 0), (92, 28), (66, 28), (66, 34)], 'body2')
    for i in range(36): e = B(); e.box(8, 16, -2.4, 2.4, 101, r-3, 'disc'); b.join(e, Matrix.Translation((x, y, z)) @ Matrix.Rotation(2*pi*i/36, 4, 'X'))
    cal = Polygon([(r*.62*cos(a), r*.62*sin(a)) for a in np.linspace(-.5, .5, 12)]+[((r+16)*cos(a), (r+16)*sin(a)) for a in np.linspace(.46, -.46, 12)]); e = B(); e.prism(cal, -34, -4, 'arm', 'x'); e.prism(cal, 28, 40, 'arm', 'x'); e.prism(cal.intersection(rect(r+3, -200, r+40, 200)), -34, 40, 'arm', 'x'); e.cyl((-48, r*.82, 0), 27, 16, 'grey', 'x', 32); [e.cyl((-42, r*.8, s*62), 8, 10, 'steel', 'x', 6) for s in (-1, 1)]; k.join(e, Matrix.Translation((x, y, z)) @ Matrix.Rotation(radians(152 if d > 0 else 28), 4, 'X'))
def _lathex(prof, m, n): e = B(); e.lathe(prof, m, n=n); f = B(); return f.join(e, Matrix.Rotation(-pi/2, 4, 'Z'))
def boot(b, p, q, r0, r1, m='rubber', n=7):
    """ribbed rubber boot"""
    p, q = Vector(p), Vector(q); L = (q-p).length; prof = [(.01, 0), (r0*.8, 0)]
    for i in range(n): t = i/n; r = r0+(r1-r0)*t; prof += [(r, L*(t+.18/n)), (r, L*(t+.45/n)), (r*.8, L*(t+.72/n)), (r*.8, L*(t+.98/n))]
    e = B(); e.lathe(prof+[(.01, L)], m, n=36); b.join(e, Matrix.Translation(p) @ Vector((0, 1, 0)).rotation_difference(q-p).to_matrix().to_4x4()); return b
def drive():
    c = Comp('DRIVE', 'Drive units and suspension'); G = c.group; part_, tube_, REAR = c.part, c.tube, []
    def part(g, n, b, bev=0, note='', origin=None, **k):
        if isinstance(g, str): b = B().join(b, Matrix.Identity(4)); b.v = [warp(p) for p in b.v]; origin = warp(origin) if origin else None
        if n in ('Motor housing', 'Gear housing') or n.startswith('Half shaft'): REAR.append((n, b, bev))
        return part_(g, n, b, bev, note, **k, **({'origin': origin} if origin else {}))
    c.part = part; c.tube = lambda g, n, P, *a: tube_(g, n, [tuple(warp(q) for q in t) for t in P], *a)
    G('Front subframe', (0, 0, -330), 0, .7); G('Motor housing', (-430, 0, 160), .1, .7); G('Stator', (-200, 0, 160), .2, .8); G('Rotor', (60, 0, 330), .25, .85); G('Reduction gears', (330, 0, 330), .2, .8); G('Gear housing', (520, 0, 130), .1, .7); G('Inverter cover', (0, -60, 820), .1, .7); G('Inverter', (0, -40, 560), .2, .8)
    G('Half shafts', (0, 0, -160), .2, .8); G('Front suspension', (0, -420, 60), .1, .8); G('Steering rack', (0, 330, 120), .2, .8); G('Rear subframe', (0, 300, 0), .1, .7); G('Rear suspension', (0, 620, 110), .1, .8); G('High-voltage cables', (0, 0, 260), .3, .9); G('Coolant pipes', (0, 0, 420), .3, .9)
    # ---- subframe
    b = B(); oc = Polygon([(-250, -1625), (250, -1625), (395, -1500), (395, -1190), (250, -1060), (-250, -1060), (-395, -1190), (-395, -1500)]); legs = [LineString([(k*318, -1130), (k*452, -968), (k*596, -826)]).buffer(50) for k in (-1, 1)]; tri = [Polygon([(k*376, -1096), (k*336, -1050), (k*418, -996)]).buffer(-6).buffer(6) for k in (-1, 1)]+[circ(k*540, -884, 17) for k in (-1, 1)]+[Polygon([(k*352, -1566), (k*300, -1600), (k*376, -1604)]).buffer(5) for k in (-1, 1)]
    fr = unary_union([oc.difference(oc.buffer(-66, join_style=2)), rrect(-476, -1650, 476, -1586, 16, 4)]+legs+[Polygon([(k*250, -1625), (k*420, -1625), (k*395, -1480)]) for k in (-1, 1)]).buffer(10).buffer(-20).buffer(10).difference(unary_union(tri)); b.prism(fr, 200, 230, 'alu', 'z'); b.prism(outline(fr.buffer(-9), 7), 194, 200, 'alu', 'z')
    ln = oc.buffer(-33, join_style=2).exterior; [b.cyl((*ln.interpolate(t, True).coords[0], 190), 9, 10, 'steel', 'z', 6) for t in np.arange(12)/12]
    for s_ in (-1, 1): [b.cyl((s_*x, y, z), 32, 64, 'alu', 'z', 36) or b.cyl((s_*x, y, z-3), 20, 70, 'rubber', 'z', 28) or b.cyl((s_*x, y, z-8), 9, 80, 'steel', 'z', 20) for x, y, z in ((452, -1618, 200), (452, -968, 200), (592, -830, 194))]
    c.part('Front subframe', 'Subframe', b, 2.5, 'Aluminium cradle round the drive unit. Its legs reach back to the battery case.')
    # ---- motor: stator, rotor, housings
    XM = -245; b = B(); shell = [(124, 0), (140, 0), (140, 14), (134, 18), (134, 236), (140, 240), (140, 254), (124, 254), (124, 0)]; b.join(_lathex(shell, 'alu', 96), Matrix.Translation((XM, MY, MZ)))
    for a in np.arange(24)*pi/12: e = B(); e.box(22, 232, -3, 3, 132, 146, 'alu'); b.join(e, Matrix.Translation((XM, MY, MZ)) @ Matrix.Rotation(a, 4, 'X'))
    [b.cyl((XM-6, MY+133*cos(a), MZ+133*sin(a)), 8, 24, 'steel', 'x', 6) for a in np.arange(10)*pi/5]; b.join(_lathex([(20, -26), (66, -26), (74, -18), (134, -12), (138, 0), (20, 0), (20, -26)], 'alum', 96), Matrix.Translation((XM, MY, MZ))); [rod(b, (XM+x, MY-128, MZ+z), (XM+x, MY-176, MZ+z), 15, 'alu', 24) for x, z in ((60, 60), (190, 20))]; beam(b, (XM+60, MY+20, MZ-150), (XM+60, MY+20, MZ-206), 70, 60, 'alu', 8); c.part('Motor housing', 'Motor housing', b, 1.4, 'Cast case with cooling channels in its wall.', recalc=True)
    b, e = B(), B(); stator(e, 26, 226, 74, 104, 24, 5, 2.9); b.join(e, Matrix.Translation((XM, MY, MZ)) @ Matrix.Rotation(-pi/2, 4, 'Z')); b.join(_lathex([(104, 26), (122, 26), (122, 226), (104, 226), (104, 26)], 'can', 96), Matrix.Translation((XM, MY, MZ))); [b.join(_lathex([(120.5, x), (122.8, x), (122.8, x+2), (120.5, x+2), (120.5, x)], 'grey', 72), Matrix.Translation((XM, MY, MZ))) for x in range(32, 224, 8)]; c.part('Stator', 'Stator windings', b, 0, 'Copper coils on a steel core. The current in them drags the rotor round. '+ILL)
    b = B(); b.join(_lathex([(18, 30), (70, 30), (70, 222), (18, 222), (18, 30)], 'can', 72), Matrix.Translation((XM, MY, MZ)))
    for i in range(6):
        for t in (-.17, .17): e = B(); e.box(29, 223, -13, 13, 52, 58, 'magnet'); b.join(e, Matrix.Translation((XM, MY, MZ)) @ Matrix.Rotation(i*pi/3+t, 4, 'X') @ Matrix.Rotation(t*1.6, 4, 'X'))
    [b.join(_lathex([(18, x), (71, x), (71, x+4), (18, x+4), (18, x)], 'brass', 72), Matrix.Translation((XM, MY, MZ))) for x in (25, 223)]; b.cyl((XM-18, MY, MZ), 18, 330, 'steel', 'x', 36); [b.join(_lathex([(18, x), (24, x), (24, x+16), (18, x+16), (18, x)], 'nickel', 48), Matrix.Translation((XM, MY, MZ))) for x in (-6, 262)]; ob = c.part('Rotor', 'Rotor', b, .4, 'Permanent magnets set in a steel stack. '+ILL, origin=(XM, MY, MZ), recalc=True); ob['spin'] = 1; ob['axis'] = 'x'
    X0 = 44; g1 = gear(34, 21, 34, 'steel', X0, MY, MZ, 14, False); i_y, i_z = MY+10, MZ-124; b = B(); b.join(g1); c.part('Reduction gears', 'Motor pinion', b, .3, 'Small gear on the motor shaft.')
    b = gear(88, 55, 30, 'steel', X0+2, i_y, i_z, 16); b.join(gear(36, 21, 40, 'steel', X0+38, i_y, i_z, 14, False)); b.cyl((X0-14, i_y, i_z), 16, 110, 'nickel', 'x', 32); c.part('Reduction gears', 'Middle gear', b, .3, 'First step down in speed. '+ILL)
    b = gear(118, 69, 36, 'steel', X0+40, YF-46, ZF+6, 40); b.join(_lathex([(30, 0), (66, 0), (66, 22), (52, 40), (52, 64), (30, 64), (30, 0)], 'alu', 64), Matrix.Translation((X0+70, YF-46, ZF+6))); c.part('Reduction gears', 'Final gear and differential', b, .3, 'Turns fast motor spin into strong wheel torque and lets the wheels turn at different speeds. '+ILL, recalc=True)
    prof = unary_union([circ(MY, MZ, 96, 64), circ(i_y, i_z, 104, 64), circ(YF-46, ZF+6, 136, 72)]).buffer(30).buffer(-30); b = B(); b.prism(outline(prof.buffer(10), 12), X0-37, X0+88, 'alu', 'x'); b.prism(prof.buffer(10).difference(unary_union([circ(MY, MZ, 22), circ(YF-46, ZF+6, 42)])), X0+88, X0+98, 'alu', 'x'); ribs = unary_union([LineString([(YF-46, ZF+6), (YF-46+170*cos(a), ZF+6+170*sin(a))]).buffer(4) for a in np.arange(12)*pi/6]+[circ(YF-46, ZF+6, 70).difference(circ(YF-46, ZF+6, 62)), circ(MY, MZ, 40).difference(circ(MY, MZ, 33))]).intersection(prof.buffer(4)).difference(circ(YF-46, ZF+6, 44)); b.prism(ribs, X0+98, X0+110, 'alu', 'x')
    ed = prof.buffer(16); [b.cyl((X0+74, *ed.exterior.interpolate(t, True).coords[0]), 11, 20, 'alu', 'x', 24) or b.cyl((X0+94, *ed.exterior.interpolate(t, True).coords[0]), 7, 8, 'steel', 'x', 6) for t in np.arange(14)/14]; c.part('Gear housing', 'Gear housing', b, 1.2, 'Ribbed casting that holds the gears and oil.', recalc=False)
    # ---- inverter
    x0, x1, y0, y1, z0 = -232, 190, -1440, -1130, 604; b = B(); tray = rrect(x0, y0, x1, y1, 24, 6); b.prism(tray, z0, z0+8, 'alu', 'z'); b.prism(outline(tray, 9), z0+8, z0+46, 'alu', 'z'); [b.box(x, x+4, y0+20, y1-20, z0-14, z0, 'alu') for x in range(x0+20, x1-16, 14)]; b.box(x0-34, x0, -1330, -1240, z0+6, z0+40, 'alu'); [rod(b, (x0-34, y, z0+24), (x0-62, y, z0+24), 13, 'hv', 24) for y in (-1308, -1264)]; c.part('Inverter', 'Inverter tray', b, 1.2, 'Cast box bolted on top of the motor.')
    pc = B(); w_, h_ = 390, 280; box = (-w_/2, -h_/2, w_/2, h_/2); ar = [art(*box, GREEN, 30+i, 7, [([(-150, 90), (-40, 90), (20, 30), (150, 30)], 12, 1.4), ([(-150, -80), (0, -80), (60, -20)], 9, 1.4)], [[(-190, 130), (-60, 130), (-60, 60), (-190, 60)]], [(-180, -120, 5, 'DRIVE INVERTER')], 150, 60) for i in (0, 1)]; board_mat('pcbinv', 'Inverter PCB', *box, *ar, GREEN['base'])
    cen = Matrix.Translation(((x0+x1)/2, (y0+y1)/2, z0+26)) @ Matrix.Rotation(-pi/2, 4, 'X'); FL = lambda g, n, bb, bev=0, note='': c.part(g, n, bb, bev, note)
    e = c.group('Inverter electronics', (0, -40, 690), .25, .85); e.location = [0, 0, 0]
    eg = empty('DRIVE | board plane', c.col, .5); eg.parent = e; eg.matrix_local = Matrix.Translation(Vector(warp(cen.translation))*U) @ Matrix.Rotation(-pi/2, 4, 'X'); eg['mount'] = 1; pg = eg
    b = B(); b.prism(rrect(*box, 8, 4).difference(unary_union([circ(sx*(w_/2-9), sz*(h_/2-9), 4, 20) for sx in (-1, 1) for sz in (-1, 1)])), 0, 2, 'pcbinv'); c.part(pg, 'Inverter board', b, 0, 'Switches battery current into three-phase power for the motor.')
    b, k, Q, m = B(), B(), [], B()
    for i in range(6): x = -150+i*52; m.prism(rrect(x-22, -128, x+22, -66, 3, 3), 0, -9, 'chip'); m.box(x-8, x+8, -11, -9, -120, -112, 'copper'); Q.append((x-18, x+18, -108, -72, -9.05, -1, 0)); [k.box(x+q-1.4, x+q+1.4, -3, 0, -66, -58, 'solder') for q in range(-18, 19, 6)]
    for x, z, w2, cell in ((-120, 40, 15, 2), (-60, 70, 9, 1), (-60, 20, 9, 1), (0, 80, 11, 3), (60, 84, 8, 6), (110, 76, 8, 7), (150, 76, 8, 5)): b.box(x-w2, x+w2, -2.4, 0, z-w2, z+w2, 'chip'); leads(k, x-w2, x+w2, z-w2, z+w2, 0, 1.6, 2.6); Q.append((x-w2*.9, x+w2*.9, z-w2*.9, z+w2*.9, -2.45, -1, cell))
    for x in (30, 78, 126): b.prism(rrect(x-21, -22, x+21, 42, 4, 3), 0, -26, 'film')
    for x in (-150, -126, -102): can(k, x, -12, 0, 9, 22)
    chokes(b, Q, 168, 20, 12, 0, 10); R = random.Random(5)
    for _ in range(170):
        x, z = R.uniform(-185, 185), R.uniform(-52, 130)
        if any(abs(x-q[0]/2-q[1]/2) < (q[1]-q[0])/2+7 and abs(z-q[2]/2-q[3]/2) < (q[3]-q[2])/2+7 for q in Q) or (6 < x < 150 and -26 < z < 46) or (x < -90 and z < 0): continue
        smd(k, round(x/3)*3, round(z/3)*3, *R.choice([(1.7, .9), (.9, 1.7)]), -1.2, 0, R.choice(['ceramic', 'chip']))
    c.part(pg, 'Power switches', m, .4, 'Silicon-carbide switches, the heart of the inverter. '+ILL); c.part(pg, 'Controller, film capacitors and choke', b, .4, 'Brain and energy buffers.'); c.part(pg, 'Small parts and solder', k, 0); marks(c, pg, 'Inverter chip markings', Q, 'Example markings.')
    b = B(); b.prism(tray, z0+48, z0+58, 'alu', 'z'); b.prism(outline(tray.buffer(-1), 8), z0+46, z0+48, 'rubber', 'z'); [b.prism(rrect(x0+26, y, x1-26, y+7, 3, 3), z0+58, z0+66, 'alu', 'z') for y in range(y0+34, y1-30, 22)]; [b.cyl((*tray.buffer(-9).exterior.interpolate(t, True).coords[0], z0+58), 5.5, 5, 'steel', 'z', 6) for t in np.arange(16)/16]; b.prism(rrect(-214, -1432, -150, -1398, 4, 3), 670.5, 671.5, 'labely', 'z'); c.part('Inverter cover', 'Inverter cover', b, 1, 'Sealed lid with stiffening ribs.')
    # ---- half shafts
    for s_, n in ((1, 'left'), (-1, 'right')):
        xi = X0+140 if s_ > 0 else XM-52; ys, zs = (YF-46, ZF+6) if s_ > 0 else (YF-46, ZF+6); b = B(); p, q = (xi, ys, zs), (s_*632, YF, ZF); rod(b, p, q, 14, 'steel', 32); d = (Vector(q)-Vector(p)).normalized(); boot(b, p, Vector(p)+d*86, 46, 26); boot(b, q, Vector(q)-d*86, 48, 26); rod(b, Vector(q), Vector(q)+Vector((s_*44, 0, 0)), 44, 'grey', 40); rod(b, Vector(q)+Vector((s_*44, 0, 0)), Vector(q)+Vector((s_*106, 0, 0)), 16, 'steel', 28); rod(b, Vector(p)-d*24, p, 42, 'grey', 40)
        if s_ < 0: rod(b, (X0-20, ys, zs), Vector(p)-d*24, 17, 'steel', 28)
        c.part('Half shafts', f'Half shaft, {n}', b, .5, 'Carries torque to the wheel. Joints in rubber boots let it bend as the wheel moves.', recalc=True)
    # ---- front and rear corners
    def corner(g, yc, zc, front, nm):
        b, k, d, sp_ = B(), B(), B(), B(); y, z = yc, zc
        kn = Polygon([(-52, -150), (52, -150), (74, -60), (74, 60), (50, 150), (24, 236), (-24, 236), (-50, 150), (-74, 60), (-74, -60)]).buffer(-14).buffer(14).difference(circ(0, 0, 44, 40)); b.prism(affinity.translate(kn, y, z), 642, 672, 'alu', 'x'); b.join(_lathex([(44, -30), (66, -30), (66, 34), (44, 34), (44, -30)], 'alu', 56), Matrix.Translation((660, y, z)))
        brake(d, k, y, z, 690, 164 if front else 158, 1 if front else -1)
        inner = 372; yy = (-120, 120) if front else (-60, 150)
        for q in yy: sweep(b, spline([(inner, y+q, 236 if front else 262), (470, y+q*.86, z-128), (580, y+q*.4, z-142), (664, y, z-146)], 26), [(-24, -13), (24, -13), (24, 13), (-24, 13)], 'alu'); b.cyl((inner, y+q-32, 236 if front else 262), 25, 64, 'arm', 'y', 32); b.cyl((inner, y+q-36, 236 if front else 262), 15, 72, 'rubber', 'y', 28)
        b.cyl((664, y, z-164), 27, 40, 'grey', 'z', 32)
        if front:
            lo, hi = (640, y, z+120), (585, y, 800); lo, hi = Vector(lo), Vector(hi); u = (hi-lo).normalized(); rod(b, lo-u*30, lo+u*180, 27, 'arm', 36); rod(b, lo+u*180, hi-u*20, 12, 'nickel', 28); rod(b, lo+u*92, lo+u*100, 78, 'arm', 48, 74); spring(sp_, lo+u*98, hi-u*46, 62, 7.5, 5.4, 'spring'); rod(b, hi-u*46, hi-u*30, 76, 'rubber', 48); rod(b, hi-u*30, hi-u*10, 66, 'arm', 48, 52); [rod(b, hi-u*14+Vector((46*cos(a), 46*sin(a), 0)), hi+u*14+Vector((46*cos(a), 46*sin(a), 0)), 5, 'steel', 12) for a in (.5, 2.6, 4.7)]
        else:
            sweep(b, spline([(372, y+30, 560), (450, y+20, 574), (560, y, 566), (650, y, z+178)], 26), [(-18, -12), (18, -12), (18, 12), (-18, 12)], 'arm'); spring(sp_, (520, y+20, z-118), (520, y+10, 640), 58, 8, 5.2, 'spring'); b.cyl((520, y+20, z-126), 66, 10, 'arm', 'z', 44); b.cyl((520, y+10, 638), 64, 14, 'rubber', 'z', 44); lo, hi = Vector((640, y+92, z-60)), Vector((566, y+30, 790)); u = (hi-lo).normalized(); rod(b, lo, lo+u*250, 26, 'arm', 36); rod(b, lo+u*250, hi, 11, 'nickel', 28); rod(b, hi-u*20, hi, 44, 'rubber', 40); rod(b, hi, hi+u*14, 50, 'arm', 40); b.cyl((640, y+66, z-60), 17, 52, 'arm', 'y', 28)
        for n, bb, bev, note in (('arms and damper', b, 1.2, 'Lets the wheel move up and down while the car stays level.'), ('spring', sp_, 0, 'Coil spring carrying the weight of the car.'), ('brake disc', d, .5, 'Vented disc. Most braking is done by the motor, which charges the battery.'), ('brake caliper', k, 1.2, 'Squeezes the disc.')):
            for s_, w_ in ((1, 'left'), (-1, 'right')): c.part(g, f'{nm} {n}, {w_}', bb if s_ > 0 else mirrored(bb), bev, note+' '+ILL, recalc=n == 'spring')
    corner('Front suspension', YF, ZF, True, 'Front'); corner('Rear suspension', YR_, ZR, False, 'Rear')
    b = B(); P = spline([(-598, -1190, 250), (-560, -1085, 292), (-440, -1040, 300), (0, -1034, 300), (440, -1040, 300), (560, -1085, 292), (598, -1190, 250)], 30); sweep(b, P, [(11*cos(a), 11*sin(a)) for a in np.arange(12)*pi/6], 'arm'); c.part('Front suspension', 'Anti-roll bar', b, 0, 'Twists to keep the body flat in bends.', recalc=True)
    # ---- steering rack
    y, z = -1120, 330; b = B(); rod(b, (-330, y, z), (330, y, z), 28, 'alu', 40); rod(b, (-120, y+8, z+60), (96, y+8, z+60), 46, 'body2', 48); [rod(b, (x, y+8, z+60), (x+8, y+8, z+60), 50, 'alu', 48) for x in (-124, 92)]; b.box(-40, 60, y-40, y-8, z+20, z+80, 'body2'); [beam(b, (x, y, z-30), (x, y, z-62), 60, 40, 'alu', 6) for x in (-240, 240)]
    for s_ in (-1, 1): boot(b, (s_*330, y, z), (s_*440, y, z), 36, 24); rod(b, (s_*440, y, z), (s_*640, YF+118, ZF-8), 9, 'steel', 20); rod(b, (s_*624, YF+128, ZF-8), (s_*650, YF+112, ZF-8), 17, 'arm', 24)
    c.part('Steering rack', 'Electric steering rack', b, .8, 'Motor-driven rack. The driving computer steers through it. '+ILL, recalc=True)
    # ---- rear subframe
    b = B()
    for s_ in (-1, 1): sweep(b, spline([(s_*470, 960, 420), (s_*400, 1090, 330), (s_*352, 1325, 312), (s_*400, 1560, 330), (s_*470, 1690, 420)], 40), [(-34, -30), (34, -30), (34, 30), (-34, 30)], 'alu'); beam(b, (s_*592, 806, 200), (s_*474, 950, 380), 64, 40, 'alu', 8); [b.cyl((s_*474, y, 392), 34, 66, 'arm', 'z', 36) or b.cyl((s_*474, y, 386), 21, 78, 'rubber', 'z', 28) or b.cyl((s_*474, y, 380), 9, 92, 'steel', 'z', 20) for y in (950, 1700)]
    for y, m_ in ((1090, 'arm'), (1580, 'alu')): beam(b, (-392, y, 330), (392, y, 330), 80 if y < 1200 else 54, 56, m_, 10)
    [beam(b, (s_*352, 1200, 318), (s_*372, 1230, 262), 60, 40, 'arm', 6) for s_ in (-1, 1)]; c.part('Rear subframe', 'Rear subframe', b, 2.5, 'Holds the rear arms and the second motor.')
    # ---- cables and pipes
    c.tube('High-voltage cables', 'Battery to inverter, plus', bent([(-90, -790, 300), (-90, -900, 330), (-300, -1000, 520), (-330, -1308, 628), (-292, -1308, 628)], 60), 12, 'hv', 'Orange marks every high-voltage cable.'); c.tube('High-voltage cables', 'Battery to inverter, minus', bent([(-50, -790, 300), (-50, -920, 340), (-300, -1040, 550), (-318, -1264, 628), (-292, -1264, 628)], 60), 12, 'hv', 'Orange marks every high-voltage cable.')
    c.tube('High-voltage cables', 'Battery to rear motor', bent([(120, 830, 322), (120, 930, 430), (60, 1010, 560), (60, 1080, 590)], 50), 12, 'hv', 'Orange marks every high-voltage cable.')
    for k_, x in enumerate((200, 240)): c.tube('Coolant pipes', f'Coolant pipe {k_+1}', bent([(x, -715, 209), (x, -820, 209), (x+130, -900, 268), (x+150, -1000, 380), (x+130, -1470, 300), (102+k_*30, -1560, 280), (102+k_*30, -1640, 300)], 60), 10, 'alum', 'Aluminium pipe between radiator and battery.')
    c.tube('Coolant pipes', 'Radiator to motor hose', bent([(-422, -1790, 520), (-422, -1836, 520), (-300, -1800, 640), (-185, -1640, 560), (-185, -1450, 506)], 60), 17, 'hose', 'Rubber coolant hose.'); c.tube('Coolant pipes', 'Radiator return hose', bent([(422, -1790, 280), (422, -1830, 280), (320, -1800, 420), (120, -1660, 460), (-55, -1560, 466), (-55, -1450, 466)], 60), 17, 'hose', 'Rubber coolant hose.')
    b = B(); ringlathe(b, [(.01, 0), (44, 0), (46, 4), (46, 60), (40, 66), (30, 66), (30, 96), (.01, 96)], 'trimdk', (330, -1560, 330), 1, 48, 'z'); rod(b, (330, -1560, 360), (330, -1620, 360), 14, 'trimdk'); c.part('Coolant pipes', 'Coolant pump', b, 1.5, 'Pushes coolant round the loop. '+ILL, recalc=True)
    b = B(); [b.cyl((x, y, 548), 11, 58, 'alu', 'z', 24) for x in (-205, -60, 60, 165) for y in (-1405, -1165)]; [beam(b, (x, -1420, 560), (x, -1150, 560), 26, 12, 'alu', 3) for x in (-205, 165)]; c.part('Inverter', 'Inverter feet', b, .8, 'Hold the box above the motor.')
    rear_unit(c, REAR); bay_parts(c); return c
def rear_unit(c, REAR):
    # second motor: the same castings turned round, as the exploded photo shows a second unit at the back
    c.group('Rear motor', (0, 0, 330), .15, .8); T = Matrix.Rotation(pi, 4, 'Z')
    for n, b, bev in REAR:
        e = B().join(b, T); nn = n.replace('left', 'x').replace('right', 'left').replace('x', 'right') if 'shaft' in n else n; Comp.part(c, 'Rear motor', 'Rear '+nn[0].lower()+nn[1:], e, bev, 'Same design as the front unit, turned round.', recalc='shaft' in n)
    b = B(); bx = rrect(-190, 1190, 180, 1296, 14, 5); b.prism(bx, 520, 604, 'alu', 'z'); [b.prism(rrect(-170, y, 160, y+6, 3, 3), 604, 611, 'alu', 'z') for y in range(1204, 1284, 16)]; [beam(b, (x, 1290, 560), (x, 1340, 560), 40, 50, 'alu', 6) for x in (-120, 100)]; [b.cyl((*bx.buffer(-8).exterior.interpolate(t, True).coords[0], 604), 5, 4, 'steel', 'z', 6) for t in np.arange(12)/12]; Comp.part(c, 'Rear motor', 'Rear inverter', b, 1.2, 'Feeds the rear motor. '+ILL)

def bay_parts(c):
    """reservoirs, fuse box and their cables around the drive unit"""
    c.group('Fluids and fuse box', (0, -160, 1330), .15, .85); g = 'Fluids and fuse box'; b = B()
    cushion(b, -556, -392, -1634, -1494, 596, 690, 'coolant', n=4.5); cushion(b, -554, -394, -1632, -1496, 664, 742, 'tankw', n=4.5); b.box(-558, -390, -1566, -1560, 610, 728, 'tankw'); b.cyl((-474, -1564, 738), 34, 10, 'tankw', 'z', 40); b.cyl((-474, -1564, 748), 31, 18, 'dark', 'z', 24); b.cyl((-474, -1564, 766), 14, 5, 'dark', 'z', 20); c.part(g, 'Coolant tank', b, 0, 'See-through tank, so the level is easy to read.', recalc=True)
    c.tube(g, 'Tank hose', bent([(-400, -1530, 700), (-340, -1530, 712), (-330, -1600, 560), (-240, -1640, 500), (-190, -1500, 470)], 50), 13, 'hose', 'Rubber coolant hose.'); c.tube(g, 'Overflow hose', bent([(-474, -1500, 700), (-474, -1420, 740), (-360, -1240, 720), (-330, -1130, 600)], 50), 8, 'hose')
    b = B(); P = spline([(-590, -1610, 470), (-592, -1650, 560), (-566, -1690, 630), (-548, -1690, 700)], 14); sweep(b, P, [(17*cos(a), 17*sin(a)) for a in np.arange(20)*pi/10], 'tankw'); b.cyl((-548, -1690, 696), 25, 8, 'tankw', 'z', 32); b.cyl((-548, -1690, 704), 27, 13, 'capblue', 'z', 32); b.box(-554, -542, -1718, -1712, 704, 717, 'capblue'); c.part(g, 'Washer filler', b, .5, 'Blue cap: windscreen washer fluid.', recalc=True)
    b = B(); cushion(b, 268, 392, -1152, -1070, 716, 776, 'tankw', n=5); b.cyl((330, -1111, 774), 34, 6, 'tankw', 'z', 36); b.cyl((330, -1111, 780), 32, 14, 'dark', 'z', 24); b.cyl((330, -1111, 794), 20, 1.4, 'labely', 'z', 32); b.prism(rrect(286, -1146, 374, -1066, 10, 4), 600, 720, 'alu', 'z'); rod(b, (330, -1066, 650), (330, -960, 650), 58, 'trimdk', 48); c.part(g, 'Brake fluid tank', b, .8, 'Sits on the electric brake unit. '+ILL, recalc=True)
    b = B(); b.prism(rrect(398, -1580, 556, -1432, 12, 5), 580, 690, 'trimdk', 'z'); b.prism(rrect(392, -1586, 562, -1426, 14, 5), 690, 716, 'trimdk', 'z'); [b.box(410, 544, y, y+5, 716, 719, 'trimdk') for y in range(-1566, -1440, 20)]; [b.box(*q, 676, 704, 'dark') for q in ((386, 392, -1520, -1490), (562, 568, -1520, -1490))]; b.prism(rrect(430, -1540, 500, -1500, 4, 3), 719, 720, 'labelw', 'z'); b.box(404, 420, -1430, -1418, 640, 672, 'hv'); c.part(g, 'Fuse box', b, 1.4, 'Low-voltage battery and fuses. '+ILL)
    for i, (y, z) in enumerate(((-1376, 652), (-1342, 652), (-1308, 652))): c.tube(g, f'Orange cable {i+1}', bent([(188, y, z-20), (236, y, z-18), (300+i*18, y-20, z+44), (372+i*16, -1404+i*6, z+20), (404+i*18, -1424+i*4, 610)], 44), 11, 'hv', 'High-voltage cable from the inverter.')
    b = B(); [b.cyl((186, y, 632), 16, 20, 'hv', 'x', 28) for y in (-1376, -1342, -1308)]; c.part(g, 'Cable plugs', b, .5)
