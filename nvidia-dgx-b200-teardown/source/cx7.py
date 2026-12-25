"""The two internal network modules with four ConnectX-7 chips each, the board they plug into and the four DensiLink cables to the OSFP ports.
Arrangement follows the network and motherboard tray figures in NVIDIA's DGX B200 user guide. Flat groups: local z -> rear, y = -height."""
from common import *
import net as nt
CPUY, CZ, NY = 22, -150, -253                             # processor board centre, board height, network board centre (assembled millimetres)
MX, MZ, STACK = 101, -4, 8                                # module centres on the network board, height of the connectors between them
CHX = [59, 20, -19, -58]                                  # chips CX0 to CX3, from the right as seen from the front
PLUG = [14, -62]                                          # cable sockets beside CX1 and CX3
def cx7():
    c = Comp('CX7', 'ConnectX-7 network module'); G, H = 'Module board', 'Module heatsink'; c.group(G, rot=FLAT); c.group('ConnectX-7 chips', (0, 0, 26), .1, .7, rot=FLAT); c.group(H, (0, 0, 72), 0, .8, rot=FLAT); bx = (-82, -41, 82, 41); Y = -5
    im = [art(*bx, GREEN, s, 9, [([(x, 12), (x, 24), (x*.96+dx, 32)], 9, .9) for x, dx in ((59, -34), (20, -6), (-19, -32), (-58, -5))]+[([(x, -14), (x, -34)], 12, .9) for x in CHX], [], [(-45, 39.5, 2.6, 'NETWORK MODULE')]+[(x-5, -15.5, 2.4, f'CX{i}') for i, x in enumerate(CHX)], 120, 80) for s in (71, 72)]; board_mat('cxpcb', 'Network module board', *bx, *im, GREEN['base'])
    b = B(); pl = rrect(*bx, 2); b.prism(pl, Y, Y+1.8, 'cxpcb'); b.prism(pl.buffer(-.8), Y+1.8, 0, 'black_metal'); c.part(G, 'Network module board', b, 0, 'One of two. Each carries four ConnectX-7 network chips, one for every GPU in the server.')
    b = B(); b.box(-37, 37, -.01, STACK-2.6, 21, 30, 'black'); b.box(-37, 37, -.01, STACK-2.6, -30, -21, 'black'); c.part(G, 'Board connectors', b, .1, 'Two wide connectors press into the network board below.')
    b, t = B(), B()
    for i, x in enumerate(CHX): b.prism(rrect(x-13, -12, x+13, 14, 1), Y-1.5, Y, 'subst'); b.prism(rrect(x-10.5, -9.5, x+10.5, 11.5, 1.2), Y-3.6, Y-1.5, 'black_metal'); text(t, 'ConnectX-7', x, 2.6, 2.3, Y-3.66); text(t, '400 Gb/s', x, -2, 1.7, Y-3.66)
    c.part('ConnectX-7 chips', 'ConnectX-7 chips', b, 0, 'Each moves 400 Gb/s and can copy data straight into GPU memory without bothering the processors.'); c.part('ConnectX-7 chips', 'Chip lettering', t, 0, 'Lettering is illustrative.')
    b, k = B(), B()
    for x in PLUG: b.prism(rect(x-8, 32, x+8, 42).difference(rect(x-7.2, 33, x+7.2, 42.1)), Y-6.4, Y, 'cagef'); b.box(x-8, x+8, Y-6.9, Y-6.4, 32, 42, 'cagef'); k.box(x-7.2, x+7.2, Y-3.6, Y-2.6, 33, 41, 'black'); [k.box(x-6.4+i*1.1, x-5.8+i*1.1, Y-3.7, Y-3.6, 35, 41, 'gold') for i in range(12)]
    c.part(G, 'Cable sockets', b, 0, 'Each DensiLink cable carries the links of two chips to one OSFP port.'); c.part(G, 'Cable socket contacts', k, 0)
    b, Q, L_ = B(), [], B(); used = [rect(x-14, -13, x+14, 15) for x in CHX]+[rect(x-10, 30, x+10, 41) for x in PLUG]+[circ(x, z, 4) for x in (-78, -38.5, 39.5, 78) for z in (-34, 24)]
    for x in (-68, -48, -28, 28, 48, 68): chipset(b, Q, x-3.6, x+3.6, -39, -32, Y, 6); used.append(rect(x-5, -40.6, x+5, -30))
    for x in (-10, 0, 10): chokes(L_, Q, x, -34, 3.6, Y, 4.); used.append(rect(x-5, -40, x+5, -28))
    P = Parts(Y, rect(*bx).buffer(-1.5), used); [P.rows(x, z, 9, 2, 2.4, 2.2, .45, .8) for x in CHX for z in (-18, 18)]; P.cells(7, 160, (-80, -39, 80, 39)); b.join(P.k); c.part(G, 'Power coils', L_, .2); c.part(G, 'Module chips and small parts', b, 0, 'Layout is illustrative.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    T = Y-3.7; b = B(); b.prism(rrect(-76, -28, 76, 29, 1), T-2.6, T, 'alu')      # stepped fin blocks, one above each chip, lower fins towards the cables
    for i, cx in enumerate(CHX):
        for j in range(16):
            x = cx-18.2+j*2.4; cut = j < 5; b.box(x, x+.75, T-36, T-2.6, -28 if not cut else -17, 13 if j < 11 else 7, 'alu'); b.box(x, x+.75, T-21, T-2.6, 13 if j < 11 else 7, 29, 'alu')
            if cut: b.box(x, x+.75, T-21, T-2.6, -28, -17, 'alu')
    c.part(H, 'Module heatsink', b, 0, 'Four stepped blocks of fins, one above each chip. The front fans blow straight through them.')
    b = B(); [ringlathe(b, [(.01, 0), (2.6, 0), (2.6, 1.6), (1.7, 2.2), (1.7, 6), (.01, 6)], 'nickel', (x, T-2.6, z), -1, 14) for x in (-74, 74) for z in (-25, 26)]; c.part(H, 'Heatsink screws', b, 0, recalc=True); return c

def inter():
    c = Comp('NIB', 'Network board'); G = 'Network board'; c.group(G, rot=FLAT); c.group('Link chip heatsinks', (0, 0, 40), 0, .8, rot=FLAT); bx = (-204, -62, 204, 62); Y = 0.
    MH = [(x, z) for x in (-198, 0, 198) for z in (-54, 40)]; im = [art(*bx, GREEN, s, 6, [([(x, 26), (x, 44)], 26, 1.1) for x in (-101, 101)]+[([(x, -34), (x, -48)], 26, 1.1) for x in (-101, 101)], [], [(-16, -36, 3, 'NETWORK BOARD')], 190, 110) for s in (81, 82)]; board_mat('nibpcb', 'Network carrier board', *bx, *im, GREEN['base'])
    b = B(); pg = rrect(*bx, 2).difference(unary_union([circ(*q, 2, 14) for q in MH])); b.prism(pg, Y, Y+.4, 'nibpcb'); b.prism(pg.buffer(-.05), Y+.4, Y+2.4, 'fr4g'); c.part(G, 'Network carrier board', b, 0, 'Holds both network modules and links them to the processors on one side and to the GPUs on the other.')
    b = B(); [screw(b, x, Y, z, 2.8, 'steel') for x, z in MH]; c.part(G, 'Board screws', b, 0)
    b, k = B(), B()
    for s in (-1, 1):
        for z in (-25.5, 25.5):                            # sockets under the modules
            x0, x1 = s*MX-38, s*MX+38; b.prism(rect(x0, MZ+z-5.5, x1, MZ+z+5.5).difference(unary_union([rect(x0+2, MZ+z-4+i*2.2, x1-2, MZ+z-2.9+i*2.2) for i in range(4)])), Y-2.5, Y, 'black')
    c.part(G, 'Module sockets', b, 0, 'The network modules press into these from above.')
    b = B(); used = [circ(*q, 5) for q in MH]+[rect(s*MX-83, MZ-42, s*MX+83, MZ+42) for s in (-1, 1)]
    def block(x, w, z0, z1, h, d):
        b.box(x-w/2, x+w/2, Y-h, Y, z0, z1, 'black'); n = int(w/5); [b.box(x-w/2+i*w/n-.5, x-w/2+i*w/n+.5, Y-h-.8, Y, *sorted((z1 if d > 0 else z0, (z1+1.2) if d > 0 else (z0-1.2))), 'black') for i in range(n+1)]; used.append(rect(x-w/2-1, z0-1, x+w/2+1, z1+1))
    [block(x, w, 47, 64, 15, 1) for x, w in ((186, 28), (77, 38), (145, 26), (0, 34), (-40, 26), (-125, 36), (-190, 20))]; c.part(G, 'Connectors to the processors', b, .15, 'Half of the chips talk to one processor and half to the other.')
    b = B(); [block(x, w, -63, -49, 19, -1) for x, w in ((170, 40), (124, 40), (66, 38), (22, 34), (-28, 34), (-72, 40), (-124, 40), (-170, 40))]; c.part(G, 'Connectors to the GPU deck', b, .15, 'PCIe links to the GPUs run through the midplane.')
    b = B()
    for x, z, w, d in ((0, 14, 26, 18), (0, -14, 26, 18), (193.5, 10, 15, 26), (-193.5, 10, 15, 26)): b.box(x-w/2, x+w/2, Y-3.4, Y-1.2, z-d/2, z+d/2, 'alu'); [b.box(x-w/2+i*2.6, x-w/2+i*2.6+.9, Y-20, Y-3.4, z-d/2, z+d/2, 'alu') for i in range(int(w/2.6)+1) if i*2.6+.9 <= w]; b.box(x-w/2+1, x+w/2-1, Y-1.2, Y, z-d/2+1, z+d/2-1, 'chip'); used.append(rect(x-w/2-2, z-d/2-2, x+w/2+2, z+d/2+2))
    c.part('Link chip heatsinks', 'Link chip heatsinks', b, 0, 'Cool the chips that refresh the fast PCIe signals.')
    Q, L_ = [], B(); P = Parts(Y, rect(*bx).buffer(-3), used); P.cells(9, 700, (-200, -58, 200, 58)); c.part(G, 'Small parts', P.k, 0, 'Layout is illustrative.'); return c

def cables():
    """drawn in assembled position: x, y, z of the whole server"""
    c = Comp('DLK', 'DensiLink cables'); g = 'Cables'; c.group(g); c.group('Cable clips', (0, 0, 40), 0, .8); b, k = B(), B(); top = CZ+STACK+5; ox, oz = nt.org(nt.OSF); yb = YR-.8-128; q = [nt.R(*p) for p in nt.CAG][0].bounds[1]
    zc = -112.7+q-.3+6.7                                   # top of the sockets on the OSFP carrier board
    #          OSFP socket x, side, module socket, lane towards the ports, height past the processors
    for lx, s, px, lane, z in ((-42, 1, PLUG[0], 246, -108.), (-16, 1, PLUG[1], 236, -100.), (36, -1, PLUG[1], 246, -108.), (10, -1, PLUG[0], 236, -100.)):
        xo = -(ox+lx); xm = s*MX+px; yp = NY+MZ+42; zm = top+3.4; za = zc+2.6
        pipe(b, [(xo, yb-6, za), (xo, lane, za), (xo, lane, z) if abs(za-z) > 1e-6 else (xo, lane-1, z), (s*150, lane, z), (s*150, -112, z), (xm, -158, z), (xm, yp+24, zm), (xm, yp+9, zm)], 3.2, 'dlink', 11, 14, 6)
        k.box(xm-7, xm+7, yp-7, yp+9, zm-2.4, zm+2.6, 'galv'); k.box(xm-5, xm+5, yp+9, yp+13, zm-3, zm+3, 'black'); k.box(xo-8, xo+8, yb-6, yb+5, zc, zc+5.4, 'galv'); k.box(xo-5, xo+5, yb-10, yb-6, zc, zc+5.6, 'black')
    c.part(g, 'DensiLink cables', b, 0, 'Four cables, two 400 Gb/s links in each. They carry the network from the ConnectX-7 chips, past the processors, to the OSFP ports. Exact path is illustrative.'); c.part(g, 'Cable plugs', k, .2)
    b = B()
    for s in (-1, 1):
        for y in (-90, 85, 170): b.box(s*150-4.4, s*150+4.4, y-2.5, y+2.5, -112.2, -111.2, 'black'); b.box(s*150-4.4, s*150+4.4, y-2.5, y+2.5, -96.8, -95.8, 'black'); [b.box(s*150+a*3.8-.6, s*150+a*3.8+.6, y-2.5, y+2.5, -112.2, -95.8, 'black') for a in (-1, 1)]
    c.part('Cable clips', 'Cable clips', b, 0); return c
from net import text
