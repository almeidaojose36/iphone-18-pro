"""Accelerator deck: eight Ascend 950DT modules under copper towers on one baseboard. Flat groups: local z runs to the rear, local y = -height. Origin on the baseboard's top face."""
from common import *
import chip as chipmod
POS = [(x, z) for z in (-158, 16) for x in (-160.5, -53.5, 53.5, 160.5)]; LIFT = 9.6
def npu(CH):
    c = Comp('DECK', 'Accelerator deck'); c.group('Air coolers', (0, 0, 330), 0, .7, rot=FLAT); c.group('Accelerator modules', (0, 0, 150), .12, .85, rot=FLAT); G = 'Baseboard'; c.group(G, (0, 0, 62), .2, .95, rot=FLAT); S_ = 'Steel deck'; c.group(S_)
    R90 = Matrix.Rotation(pi/2, 4, 'Y')
    for i, (x, z) in enumerate(POS):
        m = Matrix.Translation((x, -LIFT, z)) @ R90; embed(c, 'Accelerator modules', CH, chipmod.SHOW, m, f'Ascend {i+1}'); embed(c, 'Air coolers', CH, chipmod.TOWER, m, f'Cooler {i+1}')
    # ---- baseboard
    Y = 0.; bx = (-213.5, -246, 213.5, 246); MH = [(x, z) for x in (-107, 0, 107) for z in (-71, 114, 236, -242+3)]+[(x, z) for x in (-208, 208) for z in (114, 236)]
    bus = [([(x, -150+o), (x, 10+o)], 34, 1.3) for x in (-160.5, -53.5, 53.5, 160.5) for o in (0, 0)][:4]+[([(x, 60), (x, 150), (x*.7, 180)], 30, 1.4) for x in (-160.5, -53.5, 53.5, 160.5)]+[([(-190, 128), (190, 128)], 14, 1.2)]
    im = [art(*bx, GREEN if s == 1 else GREEN, s, 5, bus, [[(-214, 200), (-120, 200), (-120, 245), (-214, 245)], [(120, 200), (214, 200), (214, 245), (120, 245)]], [(-60, 121, 4, 'ATLAS 650E  ACCELERATOR BASEBOARD')], 260, 170) for s in (1, 2)]; board_mat('npub', 'Accelerator baseboard', *bx, *im, GREEN['base'])
    pg = rrect(*bx, 3).difference(unary_union([circ(x, z, 2, 16) for x, z in MH])); b = B(); b.prism(pg, Y, Y+.5, 'npub'); b.prism(pg.buffer(-.05), Y+.5, Y+3, 'fr4g'); c.part(G, 'Accelerator baseboard', b, 0, 'Wires every accelerator directly to the other seven, a full mesh.')
    b = B(); [screw(b, x, Y, z, 3, 'steel') for x, z in MH]; c.part(G, 'Board screws', b, 0)
    b, k = B(), B()
    for x, z in POS:
        for s in (-1, 1):
            u = x+s*27.1; b.prism(rrect(u-6.8, z-33, u+6.8, z+33, 1).difference(rect(u-4.6, z-30.6, u+4.6, z+30.6)), Y-5.4, Y, 'black'); b.box(u-4.6, u+4.6, Y-1.6, Y, z-30.6, z+30.6, 'black'); [k.box(u+o-.45, u+o+.45, Y-4.4, Y-1.6, z-29.6+i*2., z-28.6+i*2., 'gold') for i in range(30) for o in (-2.8, 0, 2.8)]
        for a in (-1, 1):
            for e in (-1, 1): ringlathe(b, [(.01, 0), (3.6, 0), (3.6, 6), (.01, 6)], 'brass', (x+a*37.7, Y, z+e*61.3), -1, 6)
    c.part(G, 'Module sockets', b, .15, 'Two high-density sockets under each accelerator.', seg=1); c.part(G, 'Socket contacts', k, 0)
    # ---- rear zone: link chips, power entry
    b, Q, L_, hb, cu = B(), [], B(), B(), B(); used = [rect(x-44, z-70, x+44, z+70) for x, z in POS]+[circ(x, z, 5) for x, z in MH]
    for x in (-80, 0, 80):
        z = 168; b.box(x-17, x+17, Y-1.6, Y, z-17, z+17, 'subst'); b.box(x-11, x+11, Y-3, Y-1.6, z-11, z+11, 'nickel'); hb.box(x-24, x+24, Y-6, Y-3, z-20, z+20, 'alu'); [hb.box(x-24+i*3.36, x-23.1+i*3.36, Y-24, Y-6, z-20, z+20, 'alu') for i in range(15)]; [post(hb, x+a*27.5, Y-3, z+a*14, 2.4, 8) for a in (-1, 1)]; [hb.prism(rrect(x+a*27.5-4, z+a*14-4, x+a*27.5+4, z+a*14+4, 2), Y-4.4, Y-3, 'alu') for a in (-1, 1)]; used.append(rect(x-34, z-23, x+34, z+23))
    c.part(G, 'Link chip heatsinks', hb, .1, 'Cool the chips that carry data to the processors and the network. Illustrative.', seg=1)
    for s in (-1, 1):
        x = s*166; b.prism(rrect(x-38, 204, x+38, 232, 2), Y-15, Y, 'black'); [cu.box(x-34+i*18, x-22+i*18, Y-26, Y-6, 209, 227, 'cu') for i in range(4)]; [cu.prism(circ(x-28+i*18, 218, 3.2, 6), Y-29, Y-26, 'steel') for i in range(4)]; used.append(rect(x-40, 202, x+40, 246))
        for i in range(8): z_ = 188; can(b, s*(134+i*10.4), z_, Y, 4.6, 15, 'can', 'chip')
        used.append(rect(*sorted((s*127, s*213))[:1], 181, *sorted((s*127, s*213))[1:], 195))
        for i in range(6): chokes(L_, Q, s*(136+i*13.6), 172, 5.4, Y, 8); used.append(rect(s*(136+i*13.6)-7, 165, s*(136+i*13.6)+7, 179))
        [chipset(b, Q, s*(136+i*13.6)-3, s*(136+i*13.6)+3, 154, 160, Y, 1, 1., .9) for i in range(6)]
    used += [rect(q[0]-2, q[2]-2, q[1]+2, q[3]+2) for q in Q]
    for x0, z0, w, h, ce in ((-34, 214, 16, 16, 3), (4, 216, 13, 13, 4), (30, 218, 12, 10, 2), (-52, 220, 10, 8, 5), (-6, 134, 12, 10, 6)): chipset(b, Q, x0, x0+w, z0, z0+h, Y, ce); used.append(rect(x0-2, z0-2, x0+w+2, z0+h+2))
    for x in (-88, 62): b.box(x, x+26, Y-10, Y, 226, 240, 'black'); [b.box(x+2+i*2.2, x+3.2+i*2.2, Y-10.2, Y-4, 229, 237, 'gold') for i in range(10)]; used.append(rect(x-2, 224, x+28, 246))
    P = Parts(Y, rect(*bx).buffer(-3), used); [P.ring(q) for q in Q if q[6] not in (10, 11)]
    for x, z in POS:
        for a in (-1, 1): P.rows(x+a*47.5, z, 2, 44, 2.4, 3, .8, .5); P.rows(x, z+a*77, 22, 3, 3.4, 2.6, .55, .95)
    for x in (-80, 0, 80): P.rows(x, 142, 20, 2, 2.6, 2.6, .5, .9); P.rows(x, 195, 20, 2, 2.6, 2.6, .5, .9)
    P.cells(8, 500, (-208, 118, 208, 242)); b.join(P.k); c.part(G, 'Power coils', L_, .25, 'Smooth the current for the link chips.'); c.part(G, 'Link chips and small parts', b, 0, 'Link chips, controllers and hundreds of support parts. Illustrative.'); c.part(G, 'Copper power terminals', cu, .3, 'Bolted copper blocks bring hundreds of amps on to the board.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    # ---- deck
    b = B(); st = B(); gh = [rrect(x-30, z-50, x+30, z+50, 8) for x, z in POS]+[rrect(x-34, 140, x+34, 220, 8) for x in (-107, 0, 107)]; sheet_axis(b, rect(-214, -262, 214, 262).difference(unary_union(gh)), -12.4, -11, 'galv', 'z'); [b.box(*sorted((s*214, s*212.6)), -262, 262, -40, -12.4, 'galv') for s in (-1, 1)]; [b.box(-212, 212, *q, -34, -12.4, 'galv') for q in ((-262, -260.6), (260.6, 262))]; c.part(S_, 'Steel deck', b, 0, 'A galvanised shelf carries more than twenty kilograms of copper and boards.')
    [st.cyl((x, z, -11), 3.2, 7.8, 'brass', 'z', 6) for x, z in MH]; c.part(S_, 'Brass standoffs', st, 0, 'Hold the board clear of the steel.')
    return c
