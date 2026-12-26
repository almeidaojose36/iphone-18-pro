"""The midplane both trays plug into from the rear, and the bridge board that carries it back to the GPU deck.
NVIDIA's service manual names the midplane but no figure shows it. Position and connector places follow from the parts it joins; everything else is illustrative.
Origin: rear face of the midplane, assembled x and z. x right, y rear, z up."""
from common import *
from front import FANP
MIDY = -318                                               # rear face of the midplane (assembled millimetres)
NCON = [(170, 40), (124, 40), (66, 38), (22, 34), (-28, 34), (-72, 40), (-124, 40), (-170, 40)]   # connectors on the network board's front edge (cx7.inter)
DCON = [tuple(sorted((s*a, s*e))) for s in (-1, 1) for a, e in ((38, 81), (90, 121), (131, 185))]  # connectors on the GPU deck's front edge (deck.py)
Z0, Z1, NZ, DZ, BR = -169, 58, -169, 30, 94               # board height, tops of the network board and the GPU baseboard, rear end of the bridge
def mid():
    c = Comp('MID', 'Midplane'); G, H, K = 'Midplane board', 'Bridge board', 'Bridge connectors'
    c.group(G); c.group(H, (0, 60, 30), .1, .8, rot=FLAT); c.group(K, (0, 60, 30), .1, .8)
    bx = (-201, Z0, 201, Z1); cols = sorted({round(x, 1) for x, _ in FANP}); rib = [(a+b)/2 for a, b in zip(cols, cols[1:])]
    MH = [(s*194, z) for s in (-1, 1) for z in (-120, -72, 12, 50)]
    win = [rrect(max(a, -186), z0, min(b, 186), z1, 5) for x in cols for a, b in ((x-32, x+32),) for z0, z1 in ((-132, -66), (-54, 10))]
    hole = unary_union(win+[circ(*q, 2, 14) for q in MH])
    im = [art(*bx, GREEN, s, 6, [([(x, -140), (x, 16)], 9, 1.) for x in rib]+[([(-190, z), (190, z)], 8, 1.) for z in (-60, -139)], [], [(-22, 51, 3.4, 'MIDPLANE')], 190, 110) for s in (91, 92)]; board_mat('midpcb', 'Midplane circuit board', *bx, *im, GREEN['base'])
    b = B(); b.prism(rrect(*bx, 2).difference(hole), -2.6, 0, 'midpcb'); c.part(G, 'Midplane circuit board', b, 0, 'Both trays plug into it from the rear, so they slide out without unplugging a cable. Copper bars bring the power to its lower corners. The openings let air from the fans through.')
    b = B()
    for x, w in NCON:                                     # collars that close over the network board's connectors
        a = w/2+.8; b.prism(rect(x-a-1.1, NZ+.6, x+a+1.1, NZ+21.6).difference(rect(x-a, NZ, x+a, NZ+20.2)), 0, 5, 'black')
    c.part(G, 'Sockets for the motherboard tray', b, .1, 'The network board plugs in here. Its links to the GPUs start here.')
    tabs = [((a+e)/2, (e-a)-4) for a, e in DCON]; b = B()
    for x, w in tabs: b.prism(rect(x-w/2-3, DZ-9, x+w/2+3, DZ+6).difference(rect(x-w/2-.4, DZ-2.9, x+w/2+.4, DZ+.3)), 0, 12, 'black')
    c.part(G, 'Sockets for the bridge board', b, .15, 'Hold the front edge of the bridge board. Illustrative.')
    b = B()
    for s in (-1, 1):
        for z0, z1 in ((-128, -64), (6, 56)): b.box(*sorted((s*188, s*202.6)), .01, 1.4, z0, z1, 'galv'); b.box(*sorted((s*201.2, s*202.6)), 1.4, 16, z0, z1, 'galv')
    [screw(b, x, 1.4, z, 2.8, 'steel', 'y', 1) for x, z in MH]; c.part(G, 'Midplane brackets', b, 0, 'Hold the midplane to the frame. Illustrative.')
    # ---- small parts on the front face, on the solid strips above and below the openings
    used = [circ(*q, 5) for q in MH]+[g.buffer(1) for g in win]+[rect(-26, 47, 26, 58)]+[rect(*sorted((s*186, s*202))[:1], -170, *sorted((s*186, s*202))[1:], -126) for s in (-1, 1)]; P = Parts(-2.6, rect(*bx).buffer(-3), used); P.cells(21, 260, (-198, 14, 198, 55)); P.cells(22, 200, (-198, -166, 198, -135)); c.part(G, 'Small parts', P.k, 0, 'Layout is illustrative.')
    # ---- bridge board, lying flat: local z runs to the rear, y = -height
    Y = -DZ; bb = (-198, 3, 198, BR); im = [art(*bb, GREEN, s, 6, [([(x, 16), (x, 74)], int(w/2.4), 1.) for x, w in tabs], [], [(-20, 40, 3, 'BRIDGE BOARD')], 160, 90) for s in (93, 94)]; board_mat('brpcb', 'Bridge circuit board', *bb, *im, GREEN['base'])
    SH = [(s*192, z) for s in (-1, 1) for z in (22, 84)]; pg = unary_union([rrect(-198, 15, 198, BR, 2)]+[rect(x-w/2, 3, x+w/2, 16) for x, w in tabs]).difference(unary_union([circ(*q, 2, 14) for q in SH]))
    b = B(); b.prism(pg, Y, Y+.4, 'brpcb'); b.prism(pg.buffer(-.05), Y+.4, Y+2.4, 'fr4g'); c.part(H, 'Bridge circuit board', b, 0, 'Carries the links back from the midplane to the GPU deck, about 9 cm further to the rear. Our own assumption: NVIDIA does not show how this gap is closed.')
    g = B(); [g.box(x-w/2+1+j*2, x-w/2+2.2+j*2, Y-.06, Y, 4, 11, 'gold') for x, w in tabs for j in range(int((w-2)/2))]; c.part(H, 'Edge contacts', g, 0)
    b = B(); [screw(b, x, Y, z, 2.8, 'steel') for x, z in SH]; c.part(H, 'Bridge screws', b, 0)
    P = Parts(Y, rrect(-198, 15, 198, BR, 2).buffer(-3), [circ(*q, 5) for q in SH]+[rect(a-2, 74, e+2, BR) for a, e in DCON]+[rect(x-w/2-4, 3, x+w/2+4, 20) for x, w in tabs]+[rect(-24, 36, 24, 46)]); P.cells(23, 260, (-195, 20, 195, 90)); c.part(H, 'Bridge small parts', P.k, 0, 'Layout is illustrative.')
    b = B()
    for a, e in DCON:                                     # one opening for every pin of the deck's connector
        n = int((e-a-4)/3); b.prism(rect(a, DZ, e, DZ+19).difference(unary_union([rect(a+2.2+j*3, DZ+15-q*4, a+4.4+j*3, DZ+17.4-q*4) for j in range(n) for q in range(4)])), 77, 95.6, 'black')
    c.part(K, 'Sockets for the GPU deck', b, .1, 'The connectors on the front edge of the GPU deck push in here: power, PCIe, sensor and control signals.'); return c
