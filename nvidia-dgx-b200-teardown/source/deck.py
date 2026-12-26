"""GPU deck: eight B200 modules under air coolers on one baseboard. Flat groups. Origin on the baseboard's top face.
The order front to back (midplane connectors, GPUs, NVSwitch chips, GPUs) and the spacing follow the GPU tray figure in NVIDIA's user guide."""
from common import *
import gpumod as gm
from net import text
POS = [(x, z) for z in (-106, 147) for x in (-156, -52, 52, 156)]; LIFT = 11.8
def deck(CH):
    c = Comp('DECK', 'GPU deck'); c.group('Air coolers', (0, 0, 330), 0, .7, rot=FLAT); c.group('GPU lids', (0, 0, 205), .1, .82, rot=FLAT); c.group('GPU modules', (0, 0, 160), .12, .85, rot=FLAT); N_ = 'NVSwitch cover'; c.group(N_, (0, 0, 245), .06, .75, rot=FLAT); G = 'GPU baseboard'; c.group(G, (0, 0, 50), .2, .95, rot=FLAT); S_ = 'Steel deck'; c.group(S_)
    for i, (x, z) in enumerate(POS): m = Matrix.Translation((x, -LIFT, z)); embed(c, 'GPU modules', CH, gm.SHOW, m, f'GPU {i+1}'); embed(c, 'GPU lids', CH, gm.LID, m, f'Lid {i+1}'); embed(c, 'Air coolers', CH, gm.TOWER, m, f'Cooler {i+1}')
    Y = 0.; bx = (-209, -250, 209, 250); MH = [(x, z) for x in (-104, 0, 104) for z in (-168, -22, 158, 243)]+[(x, -243) for x in (-126, 0, 126)]+[(x, z) for x in (-204, 204) for z in (-168, -22, 158)]
    bus = [([(x*1.5, -34), (x*1.5, -20), (x, -8)], 26, 1.2) for x in (-104, -36, 36, 104)]+[([(x, 44), (x*1.5, 58), (x*1.5, 76)], 26, 1.2) for x in (-104, -36, 36, 104)]
    TH = dict(COAL, tr=(56, 57, 58), via=(120, 104, 70)); im = [art(*bx, TH, s, 5, bus, [[(s_*205, -246), (s_*20, -246), (s_*20, -178), (s_*205, -178)] for s_ in (-1, 1)], [(-52, 230, 4, 'DGX B200  GPU BASEBOARD')], 260, 170) for s in (1, 2)]; board_mat('deckb', 'GPU baseboard', *bx, *im, COAL['base'])
    pg = rrect(*bx, 3).difference(unary_union([circ(x, z, 2, 16) for x, z in MH])); b = B(); b.prism(pg, Y, Y+.5, 'deckb'); b.prism(pg.buffer(-.05), Y+.5, Y+3.2, 'fr4g'); c.part(G, 'GPU baseboard', b, 0, 'Joins all eight GPUs, so each one can use the memory of the other seven.')
    b = B(); [screw(b, x, Y, z, 3, 'steel') for x, z in MH]; c.part(G, 'Board screws', b, 0)
    b, k, f, p = B(), B(), B(), B(); used = [circ(x, z, 5) for x, z in MH]+[rect(x-50, z-74, x+50, z+74) for x, z in POS]
    for x, z in POS:                                        # what the exploded photo shows under each GPU: bright frame, dark field, gold plate
        f.prism(rrect(x-38, z-33, x+38, z+33, 2).difference(rrect(x-29, z-25, x+29, z+25, 1)), Y-1.6, Y, 'alu'); f.prism(rrect(x-29, z-25, x+29, z+25, 1), Y-.4, Y, 'pcbk'); p.prism(rrect(x-15, z-12, x+15, z+12, .6), Y-1.4, Y-.4, 'goldpl')
        for e in (-51, 51):
            b.prism(rrect(x-35, z+e-9, x+35, z+e+9, 1).difference(rect(x-32.6, z+e-6.8, x+32.6, z+e+6.8)), Y-5.8, Y, 'black'); b.box(x-32.6, x+32.6, Y-1.6, Y, z+e-6.8, z+e+6.8, 'black'); [k.box(x-31.2+i*2.1, x-30.1+i*2.1, Y-4.4, Y-1.6, z+e+o-.45, z+e+o+.45, 'gold') for i in range(30) for o in (-4, 0, 4)]
        for a, e in [(a*45, e*69) for a in (-1, 1) for e in (-1, 1)]+[(a*45, e*36.5) for a in (-1, 1) for e in (-1, 1)]: ringlathe(f, [(.01, 0), (3.4, 0), (3.4, 8.8), (.01, 8.8)], 'brass', (x+a, Y, z+e), -1, 6)
    c.part(G, 'Module sockets', b, .15, 'Two high-density sockets under each GPU.', seg=1); c.part(G, 'Socket contacts', k, 0); c.part(G, 'Module support frames', f, .2, 'Stiffen the board under each GPU and carry its screws.', seg=1); c.part(G, 'Thermal pads', p, .1, 'Gold-plated pads that draw heat out of the board.')
    # ---- front: copper bars, capacitors, power switches
    cu, b, Q, L_, hb, rt, rm = B(), B(), [], B(), B(), B(), B()
    for s in (-1, 1):
        cu.box(*sorted((s*22, s*158)), Y-17, Y-1, -194, -182, 'cu'); [cu.prism(circ(s*q, -188, 3.4, 6), Y-20, Y-17, 'steel') for q in (32, 74, 106, 148)]; b.box(*sorted((s*159, s*174)), Y-15, Y, -195, -181, 'polycan'); used.append(rect(*sorted((s*20, s*176))[:1], -197, *sorted((s*20, s*176))[1:], -179))
        for i in range(10): can(b, s*(28+i*15), -207, Y, 4.8, 13, 'can', 'chip')
        used.append(rect(*sorted((s*22, s*170))[:1], -213, *sorted((s*22, s*170))[1:], -201))
        for i in range(4):                                  # PCIe retimers, one per GPU, between the midplane connectors and the GPUs
            x = s*(42+i*37); rt.prism(rrect(x-11.4, -228, x+11.4, -219, .4), Y-.9, Y, 'subst'); rt.prism(rrect(x-10.4, -227.2, x+10.4, -219.8, .4), Y-2, Y-.9, 'chip'); text(rm, 'ASTERA LABS', x, -222.3, 1.9, Y-2.03); text(rm, 'PCIe Gen5 RETIMER', x, -225.1, 1.2, Y-2.03); [smd(b, x-10+j*2, z, .5, .9, Y-.8, Y, 'ceramic') for j in range(11) for z in (-230.2, -216.9)]
        used.append(rect(*sorted((s*22, s*175))[:1], -232, *sorted((s*22, s*175))[1:], -215))
        for i in range(3): [b.prism(rrect(s*(186+j*9)-3.8, -233+i*17, s*(186+j*9)+3.8, -219+i*17, .8), Y-13, Y, 'polycan') for j in (0, 1)]
        used.append(rect(*sorted((s*181, s*201))[:1], -242, *sorted((s*181, s*201))[1:], -190))
    m, g = B(), B()
    for s in (-1, 1):                                       # three blocks on each side, as in the figure
        for a, e in ((38, 81), (90, 121), (131, 185)):
            x0, x1 = sorted((s*a, s*e)); m.prism(rrect(x0, -263, x1, -238, 1), Y-19, Y, 'black'); used.append(rect(x0-1, -263, x1+1, -236)); n = int((e-a-4)/3); [g.box(x0+2.6+j*3, x0+4+j*3, Y-17+q*4, Y-15.4+q*4, -266, -263, 'gold') for j in range(n) for q in range(4)]
    c.part(G, 'Midplane connectors', m, .3, 'Bring power, PCIe, sensor and control signals in from the midplane at the front of the tray.', seg=1); c.part(G, 'Midplane contacts', g, 0)
    # ---- between the two rows of GPUs: two NVSwitch chips, copper bars, coils
    for x in (-52, 52):
        z = 20; b.box(x-22, x+22, Y-1.8, Y, z-22, z+22, 'subst'); b.box(x-14, x+14, Y-3.2, Y-1.8, z-14, z+14, 'nickel'); hb.box(x-29, x+29, Y-6.4, Y-3.2, z-25, z+25, 'alu'); [hb.box(x-29+i*2.9, x-28.1+i*2.9, Y-34, Y-6.4, z-25, z+25, 'alu') for i in range(21) if abs(i-10) < 11]; [post(hb, x+a*33, Y-3.4, z+a*18, 2.4, 9) for a in (-1, 1)]; [hb.prism(rrect(x+a*31-5, z+a*18-4, x+a*31+5, z+a*18+4, 2), Y-5, Y-3.4, 'alu') for a in (-1, 1)]; used.append(rect(x-38, z-27, x+38, z+27))
    c.part(G, 'NVSwitch heatsinks', hb, 0, 'Cool the two NVSwitch chips that let every GPU talk to every other at full speed.')
    for s in (-1, 1):
        cu.box(*sorted((s*96, s*200)), Y-17, Y-1, -8, 3, 'cu'); [cu.prism(circ(s*q, -2.5, 3.4, 6), Y-20, Y-17, 'steel') for q in (106, 148, 190)]; used.append(rect(*sorted((s*94, s*202))[:1], -11, *sorted((s*94, s*202))[1:], 6))
        for i in range(7): chokes(L_, Q, s*(104+i*14.6), 18, 5.4, Y, 8)
        used.append(rect(*sorted((s*96, s*200))[:1], 10, *sorted((s*96, s*200))[1:], 26)); [can(b, s*(104+i*12), 36, Y, 4.4, 12, 'can', 'chip') for i in range(8)]; used.append(rect(*sorted((s*98, s*195))[:1], 30, *sorted((s*98, s*195))[1:], 42))
    for x0, z0, w, h, ce in ((-7, 30, 14, 14, 3), (-6, 52, 12, 10, 4), (-7, 6, 14, 12, 0), (-8, -226, 16, 16, 2), (-6, -200, 12, 10, 5)): chipset(b, Q, x0, x0+w, z0, z0+h, Y, ce); used.append(rect(x0-2, z0-2, x0+w+2, z0+h+2))
    used += [rect(q[0]-2, q[2]-2, q[1]+2, q[3]+2) for q in Q]; P = Parts(Y, rect(*bx).buffer(-3), used); [P.ring(q) for q in Q if q[6] not in (10, 11, 13)]
    for x, z in POS: P.rows(x, z-81*(1 if z > 0 else -1), 26, 2, 3.4, 2.4, .5, .9)
    P.cells(8, 260, (-205, -16, 205, 60)); P.cells(10, 150, (-205, 223, 205, 246)); P.cells(9, 200, (-205, -246, 205, -168)); b.join(P.k)
    c.part(G, 'PCIe retimers', rt, .05, 'Eight Astera Labs chips. They receive the worn PCIe Gen5 signals from the processors and send them on clean and strong. Position and number are illustrative.'); c.part(G, 'Retimer lettering', rm, 0)
    c.part(G, 'Copper power bars', cu, .4, 'Solid copper carries hundreds of amps across the board.'); c.part(G, 'Power coils', L_, .25, 'Smooth the current for the switch chips.'); c.part(G, 'Capacitors and small parts', b, 0, 'Layout is illustrative.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    b = B(); b.prism(rrect(-207, -29, 207, 69, 2).difference(unary_union([circ(x, -22, 2.2, 16) for x in (-204+6, 0, 204-6)])), Y-40.5, Y-39, 'shell'); [b.box(-207, 207, Y-39, Y-36, *q, 'shell') for q in ((-29, -27.8), (67.8, 69))]; [b.box(*sorted((s*207, s*205.8)), Y-39, Y-3, -14, 60, 'shell') for s in (-1, 1)]; c.part(N_, 'NVSwitch cover', b, .3, 'One black cover over both NVSwitch chips. It is open at the front and rear, so air still reaches their heatsinks.')
    b = B(); st = B(); gh = [rrect(x-34, z-52, x+34, z+52, 8) for x, z in POS]; sheet_axis(b, rect(-210, -254, 210, 254).difference(unary_union(gh)), -12.6, -11.2, 'galv', 'z'); [b.box(*sorted((s*210, s*208.6)), -254, 254, -24, -12.6, 'galv') for s in (-1, 1)]; [b.box(-208, 208, *q, -22, -12.6, 'galv') for q in ((-254, -252.6), (252.6, 254))]; c.part(S_, 'Steel deck', b, 0, 'A galvanised shelf carries the eight GPUs and more than twenty kilograms of coolers.'); [st.cyl((x, z, -11.2), 3.2, 8, 'brass', 'z', 6) for x, z in MH]; c.part(S_, 'Brass standoffs', st, 0, 'Hold the board clear of the steel.')
    return c
