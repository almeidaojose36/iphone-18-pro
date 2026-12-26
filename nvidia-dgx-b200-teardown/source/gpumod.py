"""B200 GPU module, 100 x 148 mm, drawn from the exploded photo. Flat groups: local z runs to the rear, local y = -height. The board's top face is y = 0."""
from common import *
from net import text
TOWER = ('Copper base', 'Cooling fins', 'Fin end plates', 'Heat pipes', 'Spring screws')
SHOW = ('Package frame', 'Compute dies', 'Memory stacks', 'Underfill', 'Interposer', 'Package substrate', 'Substrate capacitors', 'Module board', 'Power inductors', 'Large capacitors', 'Power stages and small parts', 'Edge contacts', 'Chip markings')
CORE = [(-16.4, .35, 16.4, 26.2), (-16.4, -26.2, 16.4, -.35)]; HBM = [(s*22.6-5.4, -25.9+i*13.1, s*22.6+5.4, -25.9+i*13.1+12.4) for s in (-1, 1) for i in range(4)]; TOP = -3.6; HOLES = [(a*45, e*36.5) for a in (-1, 1) for e in (-1, 1)]+[(a*45, e*69) for a in (-1, 1) for e in (-1, 1)]
LID = ('Gold module lid', 'Lid lettering')
def gpu():
    c = Comp('GPU', 'B200 GPU module'); F, D, S_, G, K = 'Package frame', 'Dies and memory', 'Package substrate', 'Module board', 'Board connectors'
    c.group('Air cooler', (0, 0, 190), 0, .7, rot=FLAT); L_ = 'Module lid'; c.group(L_, (0, 0, 156), .03, .73, rot=FLAT); c.group(F, (0, 0, 132), .05, .75, rot=FLAT); c.group(D, (0, 0, 112), .08, .8, rot=FLAT); c.group('Silicon bridges', (0, 0, 92), .12, .85, rot=FLAT); I_ = 'CoWoS-L interposer'; c.group(I_, (0, 0, 74), .16, .9, rot=FLAT); c.group(S_, (0, 0, 54), .2, .95, rot=FLAT); c.group(G, rot=FLAT); c.group(K, (0, 0, -40), .2, .95, rot=FLAT)
    cooler(c, 'Air cooler', TOP-4.1, 150)
    b = B(); b.prism(rrect(-40, -40, 40, 40, 2), TOP-4.05, TOP-1.05, 'champ'); b.prism(rrect(-40, -40, 40, 40, 2).difference(rrect(-36, -36, 36, 36, 1.6)), TOP-1.05, -4.3, 'champ'); c.part(L_, 'Gold module lid', b, .5, 'Spreads the heat of both dies and the memory into the cooler. Shape is illustrative.'); b = B(); text(b, 'B200', 0, 0, 9, TOP-4.07, 'inkd'); c.part(L_, 'Lid lettering', b, 0)
    b = B(); b.prism(rrect(-40, -40, 40, 40, 2).difference(rrect(-32.4, -31.4, 32.4, 31.4, 1.6)), -4.3, -1.5, 'alu'); c.part(F, 'Package frame', b, .45, 'A metal ring keeps the large package flat, so the cooler touches every chip evenly.')
    b = B(); [b.prism(rect(*p), TOP-1, TOP, 'b200') for p in CORE]; c.part(D, 'Compute dies', b, .06, 'Two dies side by side, joined so tightly that software sees one GPU.')
    b = B(); [b.prism(rect(*p), TOP-1, TOP, 'hbm') for p in HBM]; c.part(D, 'Memory stacks', b, .08, 'Eight stacks of HBM3e memory, 180 GB in total, millimetres away from the dies.')
    b = B(); al = unary_union([rect(*p).buffer(.02) for p in CORE+HBM]); b.prism(rrect(-29.4, -28, 29.4, 28, 1).difference(al), TOP-.55, TOP, 'fillet'); c.part(D, 'Underfill', b, 0, 'Resin that locks the dies in place.')
    # ---- CoWoS-L interposer with silicon bridges set into it
    BR = [(x-5.4, -2.6, x+5.4, 2.6) for x in (-10.6, 0, 10.6)]+[(s*16.8-2.6, z+1.8, s*16.8+2.6, z+10.6) for s in (-1, 1) for z in [-25.9+i*13.1 for i in range(4)]]; IN = rrect(-30.2, -28.8, 30.2, 28.8, .8)
    k_ = 20; bi = (-31, -30, 31, 30); IL = dict(base=(58, 40, 22), pour=(66, 46, 26), tr=(120, 84, 44), via=(150, 110, 60), silk=(190, 170, 130)); im = art(*bi, IL, 15, k_, [([(-28, z), (28, z)], 10, .35) for z in (-20, -9, 9, 20)], [], [], 90, 0); d = ImageDraw.Draw(im); w = lambda x, z: ((x+31)*k_, (30-z)*k_)
    for x0, y0, x1, y1 in CORE+HBM:                         # landing pads, seen once the dies lift off
        n, m = int((x1-x0-.8)/.66), int((y1-y0-.8)/.66)
        for i in range(n):
            for j in range(m): u, v = w(x0+.4+(i+.5)*(x1-x0-.8)/n, y0+.4+(j+.5)*(y1-y0-.8)/m); d.ellipse((u-3.5, v-3.5, u+3.5, v+3.5), fill=(212, 176, 104))
    board_mat('cowos', 'CoWoS-L interposer', *bi, im, im, IL['base']); b = B(); pk = unary_union([rect(*q) for q in BR]); b.prism(IN.difference(pk.buffer(.03)), TOP, TOP+.3, 'cowos'); b.prism(IN.buffer(-.02), TOP+.3, TOP+.6, 'lami'); c.part(I_, 'Interposer', b, 0, 'Organic layer with fine copper wiring. It holds the dies and the memory side by side.')
    b = B(); [b.prism(rect(*q), TOP+.01, TOP+.29, 'hbm') for q in BR]; c.part('Silicon bridges', 'Silicon bridges', b, 0, 'Small pieces of silicon set into the interposer. Three join the two compute dies at 10 TB/s, eight more link the memory. Number and size are illustrative.')
    # ---- substrate
    bx = (-39, -39, 39, 39); TL = dict(base=(24, 34, 44), pour=(28, 40, 52), tr=(42, 58, 72), via=(70, 78, 80), silk=(170, 186, 190)); k_ = 14; im = art(*bx, TL, 5, k_, [([(s*31, -36), (s*31, 36)], 22, .5) for s in (-1, 1)]+[([(-30, s*31), (30, s*31)], 18, .5) for s in (-1, 1)], [], [], 60, 0); d = ImageDraw.Draw(im); w = lambda x, z: ((x+39)*k_, (39-z)*k_)
    [d.ellipse((*[v-4 for v in w(x, z)], *[v+4 for v in w(x, z)]), fill=(206, 204, 196)) for x in np.linspace(-29.4, 29.4, 50) for z in np.linspace(-28, 28, 48)]      # solder bumps under the interposer
    d.polygon([w(-38, -38), w(-34.5, -38), w(-38, -34.5)], fill=(220, 184, 104)); bk = Image.new('RGB', im.size, TL['base']); e = ImageDraw.Draw(bk); [e.ellipse((u-6, v-6, u+6, v+6), fill=(212, 204, 186)) for u in range(20, im.size[0]-8, 21) for v in range(20, im.size[0]-8, 21)]
    board_mat('sub', 'Package substrate', *bx, im, bk, TL['base']); b = B(); b.prism(rrect(*bx, 1), TOP+1.1, TOP+.6, 'sub'); b.prism(rrect(*bx, 1).buffer(-.05), -.7, TOP+1.1, 'lami'); c.part(S_, 'Package substrate', b, 0, 'A dense miniature board that spreads thousands of tiny die contacts out to the solder balls below.'); b = B(); [b.box(x-.4, x+.4, -.7, -.02, z-.4, z+.4, 'solder') for x in np.linspace(-37, 37, 30) for z in np.linspace(-37, 37, 30)]; c.part(S_, 'Solder balls', b, 0, 'Solder joints carry power and data into the board. Number is illustrative.')
    b = B(); [smd(b, x, s*29.8, .3, .55, TOP+.1, TOP+.6, 'ceramic') for x in np.linspace(-27, 27, 38) for s in (-1, 1)]; [smd(b, s*30.9, z, .55, .3, TOP+.1, TOP+.6, 'ceramic') for z in np.linspace(-26, 26, 38) for s in (-1, 1)]; c.part(S_, 'Substrate capacitors', b, 0, 'Smooth the supply right at the edge of the chip.')
    # ---- module board
    Y = 0.; bx = (-50, -74, 50, 74); bus = [([(s*20, e*40), (s*20, e*58)], 40, .8) for s in (-1, 1) for e in (-1, 1)]+[([(s*40, -30), (s*47, -20), (s*47, 20), (s*40, 30)], 7, .8) for s in (-1, 1)]
    A = [art(*bx, COAL, s, 9, bus, [[(-44, e*46), (44, e*46), (44, e*72), (-44, e*72)] for e in (-1, 1)], [(-16, 4, 5, 'B200')] if s == 8 else [], 90, 40) for s in (7, 8)]; d = ImageDraw.Draw(A[0]); w = lambda x, z: ((x+50)*9, (74-z)*9)
    [d.ellipse((*[v-3 for v in w(x, z)], *[v+3 for v in w(x, z)]), fill=(208, 166, 92)) for x in np.linspace(-37, 37, 56) for z in np.linspace(-37, 37, 56)]
    board_mat('gpub', 'GPU module board', *bx, *A, COAL['base']); g = rrect(*bx, 2).difference(unary_union([circ(x, z, 2, 20) for x, z in HOLES])); b = B(); b.prism(g, Y, Y+.4, 'gpub'); b.prism(g.buffer(-.04), Y+.4, Y+2.2, 'lami'); b.prism(g, Y+2.2, Y+2.6, 'gpub'); c.part(G, 'Module board', b, 0, 'Thick board with many copper layers. It turns the supply of the server into a very low voltage at enormous current.')
    b = B(); [ringlathe(b, [(2, 0), (3.9, 0), (3.9, .3), (2, .3), (2, 0)], 'pads', (x, y, z), s_, 28) for x, z in HOLES for y, s_ in ((0, -1), (2.6, 1))]; [b.box(-44+i*1.6, -43+i*1.6, -.06, 0, *sorted((s*73.7, s*72.4)), 'gold') for i in range(56) for s in (-1, 1)]; c.part(G, 'Edge contacts', b, 0, 'Gold-plated pads and mounting rings.', recalc=True)
    L, C, k, Q = B(), B(), B(), []
    for s in (-1, 1):
        for i in range(8): x = -37.1+i*10.6; L.prism(rrect(x-4.7, s*66-4.4, x+4.7, s*66+4.4, .8, 3), -7.6, -.3, 'choke'); [L.box(x-2.6, x+2.6, -2, 0, *sorted((s*66+t*4.4, s*66+t*5)), 'solder') for t in (-1, 1)]; k.box(x-2.7, x+2.7, -.9, 0, s*56.6-2.7, s*56.6+2.7, 'chip'); leads(k, x-2.7, x+2.7, s*56.6-2.7, s*56.6+2.7, 0, .8, .45); Q.append((x-2.3, x+2.3, s*56.6-2.3, s*56.6+2.3, -.93, -1, 1))
        for i in range(17): C.box; smd(C, -37+i*4.62, s*48.4, 1.3, 2.2, -2.2, 0, 'ceramic')
    for x, z, ce in ((44.6, 51, 0), (-44.6, 51, 2), (44.6, -51, 4), (-44.6, -51, 6)): k.box(x-2.4, x+2.4, -.9, 0, z-2.4, z+2.4, 'chip'); leads(k, x-2.4, x+2.4, z-2.4, z+2.4, 0, .7, .4); Q.append((x-2, x+2, z-2, z+2, -.93, -1, ce))
    P = Parts(0., rect(*bx).buffer(-1), [rect(q[0]-1.4, q[2]-1.4, q[1]+1.4, q[3]+1.4) for q in Q]+[rect(-41, -41, 41, 41), rect(-42.4, 60.6, 42.4, 72), rect(-42.4, -72, 42.4, -60.6), rect(-40, 45.6, 40, 51.2), rect(-40, -51.2, 40, -45.6)]+[circ(x, z, 4.3) for x, z in HOLES])
    for s in (-1, 1): [P.rows(s*x, 0, 1, 24, 1, 2.6, .9, .5) for x in (43, 46, 48.4)]; P.rows(0, s*53, 52, 1, 1.6, 1, .4, .75); P.rows(0, s*42.8, 52, 1, 1.6, 1, .4, .75); P.rows(0, s*60, 40, 1, 2, 1, .7, .35, 'chip', .5); P.rows(s*45.6, 61, 3, 2, 2, 2.2, .4, .7); P.rows(s*45.6, -61, 3, 2, 2, 2.2, .4, .7)
    k.join(P.k); c.part(G, 'Power inductors', L, .3, 'Sixteen coils in moulded blocks smooth the chopped current.'); c.part(G, 'Large capacitors', C, 0, 'Hold a reserve of charge next to the package.'); c.part(G, 'Power stages and small parts', k, 0, 'Fast switches, their controllers and hundreds of tiny support parts. Layout is illustrative.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    b = B(); [smd(b, x, z, 1, .6, 2.6, 3.4, 'ceramic') for x in np.linspace(-26, 26, 18) for z in np.linspace(-24, 24, 18)]; r = random.Random(4); n = 0
    while n < 120:
        x, z = r.uniform(-47, 47), r.uniform(-71, 71)
        if abs(z) < 30 and abs(x) < 30 or 38 < abs(z) < 64 or any(math.hypot(x-a, z-e) < 5 for a, e in HOLES): continue
        smd(b, x, z, *r.choice([(.8, .45), (.45, .8), (1.1, .7)]), 2.6, 3.2, r.choice(['ceramic', 'ceramic', 'chip'])); n += 1
    c.part(G, 'Rear capacitors', b, 0, 'This block sits directly under the GPU and answers its sudden demands for current.')
    b, m, k = B(), B(), B()
    for z in (-51, 51):
        b.prism(rrect(-35, z-9, 35, z+9, 1).difference(rrect(-33, z-7.4, 33, z+7.4, .8)), 2.6, 8.8, 'black'); b.box(-33, 33, 2.6, 5.6, z-7.4, z+7.4, 'black')
        for j in range(4): q = z-5.4+j*3.6; b.box(-32, 32, 5.6, 8.2, q-.4, q+.4, 'black'); [k.box(-31.4+i*1.26, -30.7+i*1.26, 5.8, 8.26, q-.62, q+.62, 'gold') for i in range(50)]
        for s in (-1, 1): m.prism(rrect(*sorted((s*35, s*42))[:1], z-9, *sorted((s*35, s*42))[1:], z+9, 1), 2.6, 4.6, 'steel'); ringlathe(m, [(.01, 4.6), (2, 4.6), (2, 6), (1.2, 6.4), (1.2, 8.8), (.8, 9.4), (.01, 9.4)], 'nickel', (s*38.5, 0, z), 1, 20)
    c.part(K, 'High-speed connectors', b, .1, 'Two connectors join the module to the baseboard without a single cable. Illustrative.', seg=1); c.part(K, 'Connector contacts', k, 0); c.part(K, 'Guide pins', m, 0, 'Line the module up before the contacts touch.', recalc=True)
    return c
