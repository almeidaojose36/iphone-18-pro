"""Processor board: two Xeon processors under towers and 32 memory sticks. Same flat-group convention as deck.py. Reworked from the Atlas 650E teardown."""
from common import *
CPUX, CPUZ = 104, -24
def cpu():
    c = Comp('CPU', 'Processor board'); c.group('Processor coolers', (0, 0, 230), 0, .7, rot=FLAT); c.group('Memory', (0, 0, 130), .05, .75, rot=FLAT); c.group('Processors', (0, 0, 75), .15, .85, rot=FLAT); G = 'Main board'; c.group(G, rot=FLAT)
    Y = 0.; bx = (-209, -208, 209, 208); MH = [(x, z) for x in (-204, 0, 204) for z in (-202, -104, 62, 202)]
    dx = [s*CPUX+t*(45+i*7.5) for s in (-1, 1) for t in (-1, 1) for i in range(8)]
    bus = [([(s*CPUX+t*30, CPUZ-30+j*0), (s*CPUX+t*94, CPUZ-30)], 40, 1.2) for s in (-1, 1) for t in (-1, 1) for j in (0,)]+[([(s*CPUX, 20), (s*CPUX, 90), (s*60, 130)], 34, 1.3) for s in (-1, 1)]+[([(s*CPUX, -80), (s*CPUX, -190)], 44, 1.3) for s in (-1, 1)]
    im = [art(*bx, GREEN, s, 5, bus, [[(150, 150), (206, 150), (206, 206), (150, 206)], [(-60, -206), (60, -206), (60, -170), (-60, -170)]], [(-52, 66, 4, 'DGX B200  MAIN BOARD')], 280, 190) for s in (41, 42)]; board_mat('cpub', 'Processor main board', *bx, *im, GREEN['base'])
    b = B(); pg = rrect(*bx, 3).difference(unary_union([circ(x, z, 2, 16) for x, z in MH])); b.prism(pg, Y, Y+.4, 'cpub'); b.prism(pg.buffer(-.05), Y+.4, Y+2.4, 'fr4g'); c.part(G, 'Main board', b, 0, 'Joins the two processors to memory, drives, network and the GPUs above.'); b = B(); [screw(b, x, Y, z, 3, 'steel') for x, z in MH]; c.part(G, 'Board screws', b, 0)
    used = [circ(x, z, 5) for x, z in MH]+[rect(s*CPUX-40, CPUZ-52, s*CPUX+40, CPUZ+52) for s in (-1, 1)]+[rect(x-3.8, CPUZ-73, x+3.8, CPUZ+73) for x in dx]
    # ---- sockets, processors, coolers
    b, k = B(), B()
    for s in (-1, 1):
        x = s*CPUX; b.prism(rrect(x-38, CPUZ-49, x+38, CPUZ+49, 2).difference(rrect(x-29, CPUZ-38, x+29, CPUZ+38, 1)), Y-5, Y, 'nickel'); k.prism(rrect(x-29, CPUZ-38, x+29, CPUZ+38, 1), Y-2.6, Y, 'black')
        for i in range(24):
            for j in range(32):
                if abs(i-11.5) < 4 and abs(j-15.5) < 5: continue
                k.box(x-27+i*2.3, x-25.8+i*2.3, Y-3, Y-2.6, CPUZ-36+j*2.3, CPUZ-34.8+j*2.3, 'gold')
        [post(b, x+a*33.5, Y-5, CPUZ+e*43.5, 3, 7) for a in (-1, 1) for e in (-1, 1)]
    c.part(G, 'Processor sockets', b, .3, 'Clamp frames that hold thousands of contacts together.'); c.part(G, 'Socket contacts', k, 0, 'Gold contacts touch the underside of the processor. Number is illustrative.')
    im = Image.new('RGB', (512, 640), (190, 186, 178)); d = ImageDraw.Draw(im); F_ = ImageFont.load_default; [d.text((256, y_), t, fill=(88, 86, 82), font=F_(sz), anchor='mm') for y_, t, sz in ((250, 'XEON', 110), (350, 'PLATINUM', 56))]; 
    b = B(); lid = B(); mk = B(); mat('kunp', 'Processor lid lettering', (190, 186, 178), .9, .36, tex=img('xeon_lid', im), uv=lambda p, n: (((p[0]-CPUX if p[0] > 0 else p[0]+CPUX)+20)/40, (p[2]-CPUZ+25)/50))
    for s in (-1, 1): x = s*CPUX; b.prism(rrect(x-28.6, CPUZ-37.6, x+28.6, CPUZ+37.6, 1), Y-4.6, Y-3.1, 'subst'); lid.prism(rrect(x-25, CPUZ-33, x+25, CPUZ+33, 2), Y-7, Y-4.6, 'plate'); mk.box(x-20, x+20, Y-7.04, Y-7, CPUZ-25, CPUZ+25, 'kunp'); [smd(b, x+a*26.6, CPUZ-30+j*3.3, .5, .9, Y-5.2, Y-4.6, 'ceramic') for a in (-1, 1) for j in range(19)]
    c.part('Processors', 'Processor substrate', b, 0, 'Fans the tiny contacts of the chip out to the socket.'); c.part('Processors', 'Processor lid', lid, .4, 'Two Intel Xeon Platinum 8570 processors run the system and feed the GPUs. Package shape and lettering are illustrative.'); c.part('Processors', 'Processor lettering', mk, 0)
    for s, nm in ((-1, 'Left '), (1, 'Right ')):
        n0 = len(c.objs); tower(c, 'Processor coolers', 37, 52, Y-7.1, 112, 4, pre=nm, bolts=[(a*33.5, e*43.5) for a in (-1, 1) for e in (-1, 1)])
        for o in c.objs[n0:]: o.location += Vector((s*CPUX, 0, CPUZ))*U
    # ---- memory
    b, k, l, g = B(), B(), B(), B()
    for x in dx:
        k.prism(rect(x-3.1, CPUZ-70, x+3.1, CPUZ+70).difference(rect(x-.9, CPUZ-66.6, x+.9, CPUZ+66.6)), Y-7, Y, 'black'); k.box(x-.9, x+.9, Y-2, Y, CPUZ-66.6, CPUZ+66.6, 'black')
        for e in (-1, 1): z0, z1 = sorted((CPUZ+e*66.7, CPUZ+e*72)); l.box(x-2.7, x+2.7, Y-19, Y-6.5, z0, z1, 'ivory'); l.box(x-2.7, x+2.7, Y-22, Y-19, *sorted((CPUZ+e*68.4, CPUZ+e*74)), 'ivory')
        b.box(x-.65, x+.65, Y-35, Y-3.4, CPUZ-66.4, CPUZ+66.4, 'dimm')
        for j in range(10): z = CPUZ-57+j*11.4+(5 if j > 4 else 0)-2.5; b.box(x-1.9, x+1.9, Y-29, Y-17, z-4.4, z+4.4, 'chip')
        b.box(x-1.6, x+1.6, Y-28, Y-21, CPUZ-2.4, CPUZ+2.4, 'chip'); [b.box(x-1.1, x+1.1, Y-14.6, Y-13, CPUZ-60+j*6, CPUZ-57+j*6, 'cer2') for j in range(21)]; [g.box(x-.72, x+.72, Y-7.8, Y-4, CPUZ-63+j*2.1, CPUZ-61.7+j*2.1, 'gold') for j in range(61) if j != 31]
    c.part('Memory', 'Memory sticks', b, 0, 'Working memory for the two processors: 32 sticks, 16 for each.'); c.part('Memory', 'Memory contacts', g, 0); c.part(G, 'Memory sockets', k, .1, seg=1); c.part(G, 'Memory latches', l, .3, 'Clip each stick into place.', seg=1)
    # ---- rest of the board
    b, Q, L_, hd, gp, hb = B(), [], B(), B(), B(), B()
    def chipat(x0, z0, w, h, ce): chipset(b, Q, x0, x0+w, z0, z0+h, Y, ce); used.append(rect(x0-2, z0-2, x0+w+2, z0+h+2))
    x, z = -30, 96; b.box(x-19, x+19, Y-2, Y, z-19, z+19, 'subst'); hb.box(x-23, x+23, Y-5, Y-2, z-23, z+23, 'black_metal'); [hb.box(x-23+i*4.2, x-21.2+i*4.2, Y-17, Y-5, z-23+j*4.2, z-21.2+j*4.2, 'black_metal') for i in range(11) for j in range(11)]; [post(hb, x+a*27, Y-2, z-a*27, 2.2, 8) for a in (-1, 1)]; [hb.prism(line([(x+a*18, z-a*18), (x+a*27, z-a*27)], 5), Y-4, Y-2.4, 'black_metal') for a in (-1, 1)]; used.append(rect(x-32, z-32, x+32, z+32)); c.part(G, 'Bridge chip heatsink', hb, 0, 'Cools the chip that links drives, network and management. Illustrative.')
    [chipat(*q) for q in ((36, 84, 20, 20, 3), (66, 88, 13, 13, 8), (40, 116, 10, 8, 5), (60, 114, 12, 12, 4), (-100, 78, 14, 14, 13), (150, 84, 14, 14, 6), (-20, -196, 14, 14, 0), (4, -194, 10, 10, 14), (-42, -194, 12, 12, 0), (30, -194, 12, 12, 0))]
    for s in (-1, 1):
        for i in range(8): chokes(L_, Q, s*CPUX-52+i*14.6, -124, 5.8, Y, 8.6); used.append(rect(s*CPUX-60+i*14.6, -132, s*CPUX-44+i*14.6, -115)); chipset(b, Q, s*CPUX-55+i*14.6, s*CPUX-49+i*14.6, -142, -136, Y, 1, 1., .9); used.append(rect(s*CPUX-57+i*14.6, -144, s*CPUX-47+i*14.6, -134))
        for i in range(9): can(b, s*CPUX-54+i*13.4, -156, Y, 4.6, 13, 'can', 'chip')
        used.append(rect(s*CPUX-61, -162, s*CPUX+61, -150))
        for i in range(3):                                  # high-speed cable sockets towards the drives
            x = s*(70+i*48); hd.prism(rrect(x-17, -204, x+17, -190, 1), Y-11, Y, 'black'); hd.box(x-14, x+14, Y-12.4, Y-11, -201, -193, 'galv'); used.append(rect(x-19, -207, x+19, -188)); [pipe(hd, [(x-10.5+j*7, Y-11, -197), (x-10.5+j*7, Y-34-i*5, -197), (x-10.5+j*7, Y-34-i*5, -228)], 2.7, 'wblue' if j == 3 else 'black', 12, 8, 4) for j in range(4)]; hd.box(x-14, x+14, Y-39-i*5, Y-29-i*5, -238, -228, 'black')
    # power entry, coin cell, M.2 drive, pin headers
    b.prism(rrect(162, 172, 204, 204, 2), Y-16, Y, 'black'); [gp.box(166+i*12.4, 176+i*12.4, Y-28, Y-5, 178, 198, 'cu') for i in range(3)]; [gp.prism(circ(171+i*12.4, 188, 3, 6), Y-31, Y-28, 'steel') for i in range(3)]; used.append(rect(159, 169, 207, 207)); [can(b, 168+i*11, 160, Y, 4.6, 15, 'can', 'chip') for i in range(4)]; used.append(rect(161, 153, 208, 167))
    ringlathe(b, [(.01, 5.4), (9.2, 5.4), (10, 4.8), (10, 2), (.01, 2)][::-1], 'steel', (-186, Y, 84), -1, 36); ringlathe(b, [(10.4, 0), (12, 0), (12, 4), (10.4, 4), (10.4, 0)], 'black', (-186, Y, 84), -1, 36); used.append(rect(-199, 71, -173, 97))
    for X0 in (-190, -162):                                 # two M.2 drives hold the operating system
        b.box(X0, X0+22, Y-6.4, Y-5, 112, 192, 'pcbk'); b.box(X0, X0+22, Y-9, Y, 104, 113, 'black'); [b.box(X0+3, X0+19, Y-7.8, Y-6.4, z_, z_+20, 'chip') for z_ in (118, 142)]; b.box(X0+3, X0+19, Y-7.6, Y-6.4, 166, 180, 'nickel'); b.cyl((X0+11, Y, 189), 2.6, -6.6, 'brass', n=6); screw(b, X0+11, Y-6.4, 189, 2.6); used.append(rect(X0-3, 101, X0+25, 196))
    for x0, z0, n_ in ((84, 122, 8), (112, 122, 6), (-196, -92-20, 5), (178, -112, 5)): hd.box(x0-1.2, x0+n_*2.54-1.3, Y-2.5, Y, z0-2.5, z0+2.5, 'black'); [gp.box(x0+i*2.54-.32, x0+i*2.54+.32, Y-8.5, Y, z0+o-.32, z0+o+.32, 'gold') for i in range(n_) for o in (-1.27, 1.27)]; used.append(rect(x0-3, z0-4, x0+n_*2.54+1, z0+4))
    for x in (-108, -66, -24, 18, 60, 102):                  # cable sockets towards the network modules at the rear
        hd.prism(rrect(x-17, 186, x+17, 202, 1), Y-11, Y, 'black'); hd.box(x-14, x+14, Y-12.4, Y-11, 190, 198, 'galv'); used.append(rect(x-19, 184, x+19, 206)); [pipe(hd, [(x-10.5+j*7, Y-11, 194), (x-10.5+j*7, Y-30, 194), (x-10.5+j*7, Y-30, 228)], 2.7, 'wblue' if j == 0 else 'black', 12, 8, 4) for j in range(4)]; hd.box(x-14, x+14, Y-35, Y-25, 228, 240, 'black')
    c.part(G, 'Cable sockets and cables', hd, .15, 'Looms run to the drives at the front and the network modules at the rear. Illustrative.', seg=1); c.part(G, 'Copper power terminals and pins', gp, 0, 'Where power from the six supplies arrives.')
    P = Parts(Y, rect(*bx).buffer(-3), used); [P.ring(q) for q in Q if q[6] not in (10, 11)]
    for s in (-1, 1): [P.rows(s*CPUX, CPUZ+e*55.5, 26, 2, 2.6, 2.6, .5, .95) for e in (-1, 1)]; [P.rows(s*CPUX, CPUZ+e*78, 60, 2, 3, 2.8, .5, .95) for e in (-1, 1)]; P.rows(s*CPUX, -170, 40, 3, 2.8, 2.8, .5, .95)
    P.cells(12, 700, (-203, 50, 203, 204)); P.cells(13, 260, (-203, -204, 203, -88)); b.join(P.k); c.part(G, 'Power coils', L_, .25, 'Sixteen power stages feed the two processors.'); c.part(G, 'Chips and small parts', b, 0, 'Management controller, clocks, power chips and support parts. Layout is illustrative.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    return c
