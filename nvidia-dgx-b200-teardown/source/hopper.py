"""The older eight-GPU board of the DGX H100/H200, for comparison. Order and spacing follow the GPU tray figure in NVIDIA's DGX H100/H200 user guide (dgx-h100-gpu-tray.png): midplane connectors at the front, two rows of GPUs, four NVSwitch chips at the rear edge. Coolers are left out. Small parts are illustrative."""
from common import *
import net as nt
HX = (-156, -52, 52, 156); HPOS = [(x, z) for z in (-110, 56) for x in HX]; SWZ = 186; LIFT = 10.6
def h100():
    c = Comp('H100', 'H100 GPU module'); G, D = 'Module board', 'Package'; c.group(G, rot=FLAT); c.group(D, (0, 0, 60), .1, .8, rot=FLAT); T = -3.6
    b = B(); b.prism(rrect(-50, -74, 50, 74, 2), 0, 2.6, 'pcbk'); [b.prism(rrect(-35, z-9, 35, z+9, 1), 2.6, 9, 'black') for z in (-51, 51)]; c.part(G, 'Module board', b, 0, 'Same outline as the B200 module, with one compute die instead of two.')
    b, k = B(), B()
    for s in (-1, 1):
        for i in range(8): x = -37.1+i*10.6; b.prism(rrect(x-4.7, s*64-4.4, x+4.7, s*64+4.4, .8, 3), -7.2, 0, 'choke'); k.box(x-2.7, x+2.7, -.9, 0, s*54-2.7, s*54+2.7, 'chip')
        [smd(k, -37+i*4.62, s*46.4, 1.3, 2.2, -2.2, 0, 'ceramic') for i in range(17)]
    c.part(G, 'Power inductors', b, .3, 'Smooth the supply for up to 700 watts.'); P = Parts(0., rect(-49, -73, 49, 73), [rect(-41, -36, 41, 36), rect(-43, 43, 43, 70), rect(-43, -70, 43, -43)]); [P.rows(s*x, 0, 1, 24, 1, 2.6, .9, .5) for s in (-1, 1) for x in (43, 46)]; k.join(P.k); c.part(G, 'Small parts', k, 0, 'Layout is illustrative.')
    b = B(); b.prism(rrect(-37, -33, 37, 33, 1), T+.5, 0, 'subst'); b.prism(rrect(-37, -33, 37, 33, 2).difference(rrect(-29, -24, 29, 24, 1)), T-.7, T+.5, 'alu'); c.part(D, 'Package and frame', b, .2, 'Metal ring around the package.')
    b = B(); b.prism(rect(-13, -15.7, 13, 15.7), T-1, T+.5, 'b200'); c.part(D, 'Compute die', b, .06, 'One large die of 814 square millimetres. Blackwell joins two of about 800.')
    b = B(); [b.prism(rect(*sorted((s*14, s*25))[:1], -15.7+i*10.6, *sorted((s*14, s*25))[1:], -5.5+i*10.6), T-1, T+.5, 'hbm') for s in (-1, 1) for i in range(3)]; c.part(D, 'Memory stacks', b, .08, 'Six memory stacks. B200 has eight.'); return c
def hopper(H):
    c = Comp('HOP', 'Hopper board (H100/H200)'); G, M_, S_ = 'Hopper baseboard', 'H100 modules', 'NVSwitch heatsinks'; c.group(G, rot=FLAT); c.group(M_, (0, 0, 90), .1, .8, rot=FLAT); c.group(S_, (0, 0, 60), .15, .85, rot=FLAT); Y = 0.; bx = (-209, -286, 209, 286)
    for i, (x, z) in enumerate(HPOS): embed(c, M_, H, None, Matrix.Translation((x, -LIFT, z)), f'H100 {i+1}')
    MH = [(x, z) for x in (-104, 0, 104) for z in (-196, -27, 142, 232)]+[(x, z) for x in (-204, 204) for z in (-276, -27, 142, 276)]
    im = [art(*bx, GREEN, s, 4, [([(x, 120), (x, 160)], 30, 1.2) for x in HX]+[([(-190, 146), (190, 146)], 14, 1.2)], [[(-205, -282), (205, -282), (205, -196), (-205, -196)]], [(-40, 270, 4, 'H100 / H200  GPU BASEBOARD')], 260, 170) for s in (61, 62)]; board_mat('hopb', 'Hopper baseboard', *bx, *im, GREEN['base'])
    pg = rrect(*bx, 3).difference(unary_union([circ(*q, 2, 16) for q in MH])); b = B(); b.prism(pg, Y, Y+.4, 'hopb'); b.prism(pg.buffer(-.05), Y+.4, Y+3, 'fr4g'); c.part(G, 'Hopper baseboard', b, 0, 'The board of the previous generation. All eight GPUs reach the switch chips at the far edge, so the front row has the longest traces.')
    b = B(); [screw(b, x, Y, z, 3, 'steel') for x, z in MH]; c.part(G, 'Board screws', b, 0)
    used = [circ(*q, 5) for q in MH]+[rect(x-51, z-75, x+51, z+75) for x, z in HPOS]+[rect(x-40, SWZ-40, x+40, SWZ+40) for x in HX]; b, k, cu, g = B(), B(), B(), B()
    for x, z in HPOS: [k.prism(rrect(x-36, z+e-10, x+36, z+e+10, 1), Y-1.5, Y, 'black') for e in (-51, 51)]
    for s in (-1, 1):
        for a, e in ((38, 81), (90, 121), (131, 185)): x0, x1 = sorted((s*a, s*e)); k.prism(rrect(x0, -299, x1, -272, 1), Y-19, Y, 'black'); used.append(rect(x0-1, -299, x1+1, -270)); [g.box(x0+2.6+j*3, x0+4+j*3, Y-17+q*4, Y-15.4+q*4, -302, -299, 'gold') for j in range(int((e-a-4)/3)) for q in range(4)]
        cu.box(*sorted((s*36, s*196)), Y-17, Y-1, -214, -202, 'cu'); used.append(rect(*sorted((s*34, s*198))[:1], -217, *sorted((s*34, s*198))[1:], -199)); [can(b, s*(42+i*15), -230, Y, 4.8, 13, 'can', 'chip') for i in range(11)]; used.append(rect(*sorted((s*36, s*198))[:1], -237, *sorted((s*36, s*198))[1:], -223))
        for i in range(9): x = s*(46+i*17); b.prism(rrect(x-6.6, -258, x+6.6, -245, 1), Y-9, Y, 'choke')
        used.append(rect(*sorted((s*38, s*192))[:1], -260, *sorted((s*38, s*192))[1:], -243))
    b.box(-24, 24, Y-4, Y, -262, -214, 'alu'); [b.box(-24+i*3.2, -23+i*3.2, Y-26, Y-4, -262, -214, 'alu') for i in range(16)]; used.append(rect(-26, -264, 26, -212))
    [k.prism(rrect(-196+i*26.1-10, 250, -196+i*26.1+10, 262, .8), Y-9, Y, 'black') for i in range(16)]; used.append(rect(-208, 248, 208, 264))
    P = Parts(Y, rect(*bx).buffer(-4), used); P.cells(31, 240, (-205, 134, 205, 246)); P.cells(32, 160, (-205, -282, 205, -188)); b.join(P.k)
    c.part(G, 'Connectors', k, .2, 'Midplane connectors at the front, module sockets under the GPUs.', seg=1); c.part(G, 'Connector contacts', g, 0); c.part(G, 'Copper power bars', cu, .4); c.part(G, 'Capacitors and small parts', b, 0, 'Layout is illustrative.')
    b, k = B(), B()
    for x in HX: k.box(x-25, x+25, Y-1.8, Y, SWZ-25, SWZ+25, 'subst'); k.box(x-13, x+13, Y-3.2, Y-1.8, SWZ-13, SWZ+13, 'nickel'); b.box(x-35, x+35, Y-7, Y-3.2, SWZ-35, SWZ+35, 'alu'); [b.box(x-35+i*3, x-34+i*3, Y-38, Y-7, SWZ-35, SWZ+35, 'alu') for i in range(24)]
    c.part(G, 'NVSwitch chips', k, .1, 'Four switch chips of the third NVSwitch generation. Blackwell needs only two, and puts them in the middle.'); c.part(S_, 'NVSwitch heatsinks', b, 0, 'One cooler for each of the four switch chips.'); return c
