"""Bottom end: block, crankshaft, rods, pistons, timing drive and cover, oil pan."""
from head import *
lv = lambda x, y: ((510-x)*1.13, CZ+(730-y)*1.011)                      # left photo pixels -> (y, z)
TCOV = [(376, 357), (642, 357), (642, 402), (626, 440), (598, 490), (590, 560), (602, 620), (624, 690), (624, 806), (394, 806), (388, 720), (398, 640), (410, 580), (410, 500), (386, 440), (376, 400)]
TH = (0., pi, pi, 0.); THR, ROD = 40., 148.          # flat-plane crank: throw radius, rod length
def block():
    c = Comp('BLOCK', 'Engine block'); G = c.group
    G('Engine block'); G('Block, front half'); G('Pistons and rods', (0, 0, 330), .2, .9); G('Crankshaft', (0, 0, -150), .15, .8); G('Timing chain', (-170, 0, 0), .15, .75); G('Timing cover', (-300, 0, 0), .05, .7); G('Oil pan', (0, 0, -330), 0, .7); c.groups['Timing cover']['shell'] = 1
    P = lambda g, n, b, bev=0, note='', **k: c.part(g, n, b, bev, note, **{'recalc': True, **k}); Z1, Z0, ZM = 516, 205, 352
    full = rect(-402, -112, 2, 118); bores = unary_union([circ(x, 0, 38, 72) for x in CX]); jack = unary_union([circ(x, 0, 52, 48) for x in CX]).buffer(3).difference(unary_union([circ(x, 0, 45, 48) for x in CX]))
    for nm, clip, s in (('Engine block', rect(-900, 0, 900, 900), 1), ('Block, front half', rect(-900, -900, 900, 0), -1)):
        b = B(); q = full.intersection(clip); d = q.difference(bores); b.prism(d.difference(jack), ZM+14, Z1-6, 'alu2', 'z'); b.prism(d.difference(unary_union([circ(x+42.5, y, 5, 16) for x in CX[:3] for y in (-62, 62)])), Z1-6, Z1, 'mach', 'z'); b.prism(d, ZM, ZM+14, 'alu2', 'z')
        [b.prism(outline(circ(x, 0, 41.5, 72), 3.4).intersection(clip), ZM+2, Z1+.2, 'hone', 'z') for x in CX]
        yo = 118 if s > 0 else -112; wall = lambda y0, y1, z0, z1, x0=-402, x1=2: b.box(x0, x1, *sorted((y0, y1)), z0, z1, 'alu2'); wall(yo, yo-s*10, Z0, ZM); wall(0, yo, Z0, Z0+14) if False else None; [wall(0, yo-s*9, Z0, ZM, x0, x0+10) for x0 in (-402, -8)]
        for x in (-262, -178, -92): b.prism(poly([(0, Z0+20), (0, ZM), (yo-s*8, ZM), (yo-s*8, Z0+60), (yo-s*30, Z0+20)]).difference(circ(0, CZ, 33, 40)), x-7, x+7, 'alu2', 'x')
        b.prism(outline(rect(-414, -128, 14, 134), 24).intersection(clip), Z0, Z0+13, 'mach', 'z')
        # outside of the casting: ribs, oil gallery, core plugs, bosses
        f = lambda x0, x1, z0, z1, h: b.box(x0, x1, *sorted((yo-s*2, yo+s*h)), z0, z1, 'alu2'); [f(x-4, x+4, Z0+10, Z1-4, 11) for x in (-388, -347, -262, -178, -92, -12)]; [f(-400, 0, z-3.5, z+3.5, 9) for z in (ZM+4, 440, Z0+58)]
        beam(b, (-398, yo+s*7, 300), (0, yo+s*7, 300), 22, 22, 'alu2', 9); [turn(b, [(.01, 5), (15, 5), (18, 2), (18, -6), (25, -6), (25, 9), (21, 11), (18, 9)][::-1], 'alu2', (x, yo-s*1, 402), 'y', s, 36) for x in (-305, -220, -135, -50)]; [turn(b, [(.01, 3), (14, 3), (17, 7), (17, -2), (.01, -2)], 'brass' if x == -50 else 'mach', (x, yo+s*3, 402), 'y', s, 36) for x in (-305, -220, -135, -50)]
        for x, z in ((-376, 476), (-284, 474), (-114, 476), (-30, 470), (-376, 330), (-200, 330), (-30, 330), (-300, 246), (-135, 250), (-60, 244)): rod(b, (x, yo-s*4, z), (x, yo+s*18, z), 12, 'alu2', 24, 10); rod(b, (x, yo+s*18, z), (x, yo+s*18.6, z), 6, 'dark', 18); b.prism(outline(circ(x, z, 9.4, 20), 2.6), yo+s*17.6, yo+s*19, 'mach')
        for x0, z0, x1, z1 in ((-370, 430, -320, 360), (-190, 430, -240, 360), (-60, 440, -10, 360)): beam(b, (x0, yo+s*2, z0), (x1, yo+s*2, z1), 7, 16, 'alu2', 2)
        [hexb(b, (x, yo+s*8, Z0+13), 'z', 1, 5.5) for x in range(-392, 10, 56)]
        fl = circ(0, CZ, 193, 96).union(rrect(-150, 130, 150, 470, 30, 5)).intersection(rect(-900, 0, 0, 900) if s < 0 else rect(0, 0, 900, 900)).difference(circ(0, CZ, 60, 48)); b.prism(fl, -14, 2, 'mach', 'x'); [beam(b, (-14, q*s, z), (-92, (yo*s-6)*s, z*.8+60), 8, 30, 'alu2', 2) for q, z in ((150, 210), (165, 300), (150, 390))]
        P(nm, 'Block casting' if s > 0 else 'Block casting, front half', b, 1.6, 'Aluminium block with four 1.5-litre-class cylinders and cooling channels round them.' if s > 0 else 'The front half comes off for the cutaway view.', smooth=34)
    b = B(); y = 118; turn(b, [(.01, 0), (40, 0), (40, 10), (36, 14), (36, 66), (30, 74), (.01, 74)], 'mach', (-352, y+4, 404), 'y'); b.cyl((-352, y+78, 404), 14, 14, 'steel', 'y', 6); [b.box(-352+34*cos(a)-1, -352+34*cos(a)+1, y+18, y+70, 404+34*sin(a)-2, 404+34*sin(a)+2, 'mach') for a in np.arange(18)*pi/9]; P('Engine block', 'Oil filter', b, .5, 'Cleans the engine oil.')
    # ---- crankshaft
    b = B(); turn(b, solid(16, 80), 'ground', (-520, 0, CZ)); turn(b, ring_(1, 26, 24), 'ground', (-440, 0, CZ)); mains = [-352, -262, -178, -92, -12]; mains[0] = -355
    [turn(b, ring_(1, 27, 24, .8), 'ground', (x-12, 0, CZ)) for x in mains]; [turn(b, ring_(27.2, 31, 18, .5), 'bronze', (x-9, 0, CZ)) for x in mains]
    for x, a in zip(CX, TH):
        dy, dz = THR*sin(a), THR*cos(a); turn(b, ring_(1, 22, 26, .6), 'ground', (x-13, dy, CZ+dz))
        web = unary_union([circ(0, THR, 30, 40), circ(0, 0, 32, 40)]).convex_hull.union(Polygon([(0, -4)]+[(74*cos(t), 74*sin(t)) for t in np.linspace(-pi+.42, -.42, 24)]).buffer(2)); web = affinity.translate(affinity.rotate(web, -math.degrees(a), origin=(0, 0)), 0, CZ); [b.prism(web, *q, 'forged', 'x') for q in ((x-30, x-13), (x+13, x+30))]
    turn(b, solid(44, 14), 'ground', (0, 0, CZ)); [hexb(b, (14, 32*cos(t), CZ+32*sin(t)), 'x', 1, 5) for t in np.arange(8)*pi/4]; P('Crankshaft', 'Crankshaft', b, 1, 'Turns the up-and-down push of the pistons into rotation for the generator.'+ILL_, smooth=34)
    b = B(); turn(b, ring_(40, 176, 7), 'forged', (16, 0, CZ), n=96); turn(b, ring_(150, 188, 16), 'forged', (14, 0, CZ), n=96)
    for i in range(110): a = 2*pi*i/110; e = B(); e.box(0, 11, -2.6, 2.6, 187, 194, 'forged'); b.join(e, Matrix.Translation((16, 0, CZ)) @ Matrix.Rotation(a, 4, 'X'))
    P('Crankshaft', 'Flywheel', b, .4, 'Smooths the pulses of the four cylinders.'+ILL_)
    # ---- pistons
    for i, (x, a) in enumerate(zip(CX, TH)):
        dy, dz = THR*sin(a), THR*cos(a); zp = CZ+dz+ROD; b = B(); e = B(); e.lathe([(.01, 34), (33, 34), (37.2, 32), (37.2, 27), (34.6, 27), (34.6, 24), (37.2, 24), (37.2, 19), (34.6, 19), (34.6, 16), (37.2, 16), (37.2, 11), (35, 11), (35, 8), (37.2, 8), (37.2, -16), (34, -18), (33, -6), (30, 14), (.01, 20)], 'mach', n=64); b.join(e, Matrix.Translation((x, 0, zp)) @ AXM['z']); [turn(b, ring_(34.8, 37.8, 2.4, .2), 'dark' if q else 'ground', (x, 0, zp+z), 'z', n=64) for q, z in enumerate((24.3, 16.3, 8.4))]; P('Pistons and rods', f'Piston {i+1}', b, .3, 'Pushed down by the burning mixture. Three rings seal it.'+ILL_, smooth=30)
        b = B(); sh = unary_union([circ(0, 0, 17, 40), circ(0, -ROD, 31, 48), Polygon([(-9, 0), (9, 0), (14, -ROD), (-14, -ROD)])]).difference(unary_union([circ(0, 0, 10, 32), circ(0, -ROD, 22.4, 40)])); web = Polygon([(-5, -22), (5, -22), (8, -ROD+38), (-8, -ROD+38)]); L_ = math.hypot(dy, ROD); t = math.degrees(math.atan2(dy, ROD)); q = lambda g: affinity.translate(affinity.rotate(g, t, origin=(0, 0)), 0, zp); b.prism(q(sh.difference(web)), x-9, x+9, 'forged', 'x'); b.prism(q(web), x-3.5, x+3.5, 'forged', 'x'); rod(b, (x-27, 0, zp), (x+27, 0, zp), 9.6, 'ground', 28)
        [rod(b, (x, s*26, CZ+dz-24), (x, s*26, CZ+dz+16), 5, 'steel', 12) for s in (-1, 1)]; P('Pistons and rods', f'Connecting rod {i+1}', b, .9, 'Links the piston to the crankshaft.'+ILL_)
    # ---- timing drive
    X = -432; b = B(); cog(b, 0, CZ, 23, 18, X-4, 8, 'forged', False); path = [(-46, 636+0), (-48, 684), (58, 684), (106, 640), (26, CZ-10), (-2, CZ-26), (-25, CZ+6)]; hull = unary_union([circ(-48, 636, 49, 40), circ(58, 636, 49, 40), circ(0, CZ, 26, 32)]).convex_hull; L_ = hull.exterior; n = int(L_.length/8)
    for i in range(n):
        p, q = L_.interpolate(i/n, True), L_.interpolate((i+.82)/n, True); m = LineString([p, q]).buffer(3.2, 4); w = (5.5, 3.6) if i % 2 else (3.4, 1.6); [b.prism(m, *sorted((X+s*w[0], X+s*w[1])), 'chain', 'x') for s in (-1, 1)]; rod(b, (X-3.6, p.x, p.y), (X+3.6, p.x, p.y), 2.2, 'ground', 8)
    P('Timing chain', 'Timing chain and gears', b, 0, 'Keeps valves and pistons in step.'+ILL_); b = B()
    sweep(b, [(X, y, z) for y, z in ((62, 392), (74, 440), (84, 500), (94, 560), (100, 600))], [(-6, -4), (6, -4), (6, 4), (-6, 4)], 'blk', up=(1, 0, 0)); sweep(b, [(X, y, z) for y, z in ((-40, 370), (-54, 440), (-66, 520), (-78, 590))], [(-6, -4), (6, -4), (6, 4), (-6, 4)], 'blk', up=(1, 0, 0)); P('Timing chain', 'Chain guides', b, 1, 'Slippery rails that stop the chain from whipping.'+ILL_)
    # ---- timing cover
    g = poly([lv(*p) for p in TCOV]).buffer(-14).buffer(14); hol = g.buffer(-13); b = B(); b.prism(g.difference(hol), -452, -404, 'alu', 'x'); b.prism(g.difference(circ(0, CZ, 30, 40)), -458, -450, 'alu', 'x'); b.prism(outline(g.buffer(9), 16), -412, -402, 'mach', 'x')
    for p, q in (((435, 560), (515, 640)), ((515, 470), (480, 560)), ((515, 470), (560, 560)), ((420, 700), (560, 700)), ((440, 420), (440, 520)), ((590, 420), (560, 520))): beam(b, (-461, *lv(*p)), (-461, *lv(*q)), 8, 7, 'alu', 2, up=(1, 0, 0))
    for p, r in (((437, 640), 20), ((488, 602), 26), ((455, 500), 24)): b.cyl((-456, *lv(*p)), r, -8, 'alu', 'x', 40); b.prism(outline(circ(*lv(*p), r, 40), 3), -466, -463, 'alu', 'x')
    turn(b, ring_(30, 44, 12), 'alu', (-455, 0, CZ), d=-1); turn(b, ring_(18, 30, 9), 'rubber', (-456, 0, CZ), d=-1)
    ln = g.buffer(2).exterior; bolts(b, ln, 18, 'x', -1, lambda y, z: (-458, y, z), 6.5, boss=13, bh=46, t0=.3); [hexb(b, (-460, *lv(*p)), 'x', -1, 7, boss=15, bh=8) for p in ((516, 460), (525, 495))]
    br = poly([lv(*p) for p in ((470, 398), (606, 398), (600, 420), (572, 428), (560, 470), (500, 470), (490, 428), (470, 420))]).buffer(-3).buffer(3); b.prism(br, -512, -456, 'alu', 'x'); b.prism(rrect(-530, -110, -430, 52, 12, 4), 618, 632, 'mach', 'z'); [rod(b, (-508, y, 632), (-508, y, 684), 7, 'steel', 18) or b.cyl((-508, y, 632), 11, 12, 'steel', 'z', 6) for y in (-88, 28)]
    rod(b, (-440, 146, 350), (-440, 200, 346), 14, 'alu', 24, 11); rod(b, (-440, 200, 346), (-440, 214, 345), 8, 'brass', 6); P('Timing cover', 'Timing cover', b, 1.6, 'Closes the chain case. The engine mount bolts onto its upper part.', smooth=34)
    # ---- oil pan
    b = B(); X0, X1 = -412, 12; xs = np.array([X0, X0+14, X0+26, -220, -160, -125, -90, -20, X1-12, X1]); zb = np.array([204, 110, 82, 82, 84, 98, 140, 152, 156, 204.]); hw0 = np.array([122, 120, 118, 118, 118, 118, 120, 122, 122, 124.]); q = 14; V = []
    def lay(inset, lift):
        for i, x in enumerate(xs):
            xx = np.clip(x, X0+inset, X1-inset); h = hw0[i]-inset; z = min(zb[i]+lift, 200)
            for t in np.linspace(0, 1, q): a = pi*t; e_ = .32; yy = -h*math.copysign(abs(cos(a))**e_, cos(a)); V.append((xx, yy+3, 205-(205-z)*abs(sin(a))**e_))
    lay(0, 0); n = len(xs); lay(6, 7); f = lambda o, fl: [[o+i*q+j, o+i*q+j+1, o+(i+1)*q+j+1, o+(i+1)*q+j][::fl] for i in range(n-1) for j in range(q-1)]; o = n*q; F = f(0, 1)+f(o, -1)+[[j, j+1, o+j+1, o+j] for j in range(q-1)]+[[(n-1)*q+j, (n-1)*q+j+1, o+(n-1)*q+j+1, o+(n-1)*q+j] for j in range(q-1)]+[[i*q+j, (i+1)*q+j, o+(i+1)*q+j, o+i*q+j] for i in range(n-1) for j in (0, q-1)]; b.add(V, F, 'alu2')
    b.prism(outline(rect(-416, -132, 16, 138), 20), 190, 204, 'mach', 'z'); [hexb(b, (x, y, 190), 'z', -1, 5.5, boss=10, bh=0) for x in range(-400, 14, 58) for y in (-126, 132)]
    for x in range(-392, -140, 42): [b.box(x-2.5, x+2.5, *sorted((s*117+3, s*124+3)), 104, 190, 'alu2') for s in (-1, 1)]
    for x in range(-110, 0, 34): [b.box(x-2.5, x+2.5, *sorted((s*118+3, s*125+3)), 158, 190, 'alu2') for s in (-1, 1)]
    turn(b, [(.01, 12), (10, 12), (12, 8), (12, 4), (17, 4), (17, -6), (.01, -6)][::-1], 'steel', (-253, -118, 104), 'y', -1, 6); turn(b, ring_(1, 21, 8), 'alu2', (-253, -112, 104), 'y', -1); P('Oil pan', 'Oil pan', b, 1, 'Holds the engine oil. The bolt at the front drains it.', smooth=42)
    b = B(); pipe(b, [(-250, 0, 100), (-250, 0, 180), (-300, 10, 230), (-390, 10, 250)], 10, 'blk', 30); turn(b, solid(30, 14), 'blk', (-250, 0, 94), 'z'); P('Oil pan', 'Oil pickup', b, .5, 'Straw that feeds the oil pump.'+ILL_)
    return c
