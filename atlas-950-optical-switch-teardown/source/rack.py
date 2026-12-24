"""Atlas 950 optical switch cabinet without its trays: frame, doors, side panels, fibre, management row and power inlet panel. Origin on the floor under the middle."""
from shared import *
K = 800/637; TX, TY = (lambda p: (p-512)*K), (lambda p: (511.5-p)*K)     # top photo: 637 px wide, rear edge at the top
OFF = dict(stack=(0, -860, 0), sw=(.2, .85))
YF, YR = -400, 200
RY, TXR, TXF = 290, 311, 306                               # rear trunk depth, trunk distance from the middle, rear and front
CL_R, CL_F = [218, 310, 438, 538, 674, 761], [310, 438, 538, 674]
def bundle(rx, ry, r, seed):
    """fibre positions packed in an ellipse, nearest the middle first"""
    P = [(i*2*r+(j % 2)*r, j*1.74*r) for i in range(-20, 21) for j in range(-20, 21)]; return sorted([p for p in P if (p[0]/rx)**2+(p[1]/ry)**2 <= 1], key=lambda p: (p[0]/rx)**2+(p[1]/ry)**2)
def rack():
    c = Comp('CABINET', 'Cabinet frame and fibre'); A = 'Frame'; c.group(A); c.group('Front doors', (0, -1420, 0), 0, .6); c.group('Left side panel', (-600, 0, 0), .05, .6); c.group('Right side panel', (980, 0, 0), .05, .6); SK = 'Rack uprights'; FF = 'Front fibre'; MG = 'Management row'
    for g in ('Front doors', 'Left side panel', 'Right side panel'): c.groups[g]['shell'] = 1
    for g in (SK, FF, MG): c.group(g, OFF['stack'], *OFF['sw'])
    RF = 'Rear fibre trunks'; c.group(RF, (0, 720, 0), .15, .9); PN = 'Power inlet panel'; c.group(PN)
    # ================= frame
    b = B()
    for sx in (-1, 1):
        for sy in (-1, 1): b.prism(Polygon([(sx*W, sy*(D-24)), (sx*(W-46), sy*(D-24)), (sx*(W-46), sy*(D-30)), (sx*(W-6), sy*(D-30)), (sx*(W-6), sy*(D-72)), (sx*W, sy*(D-72))]), Z0+42, Z1-46, 'cab', 'z')
        b.prism(rect(min(sx*(W-34), sx*W), D-24, max(sx*(W-34), sx*W), D-1), Z0+42, Z1-46, 'cab', 'z')
    c.part(A, 'Corner posts', b, 1, 'Four folded steel posts carry the full weight.')
    b = B(); ring = rect(-W, -D+22, W, D-22).difference(rect(-W+46, -D+80, W-46, D-80)); b.prism(ring, Z0, Z0+42, 'cab', 'z'); b.prism(rect(-W+1, -D, W-1, -D+23), Z0, Z0+44, 'cab', 'z'); b.prism(rect(-W+1, D-23, W-1, D), Z0, Z0+44, 'cab', 'z'); b.prism(ring, Z1-60, Z1-48, 'cab2', 'z'); b.prism(rect(-W+20, -D+30, W-20, D-30), Z0+3, Z0+5, 'cab2', 'z'); c.part(A, 'Base and top ring', b, 1.2, 'The base spreads the load to the feet.')
    b = B(); [b.prism(unary_union([Polygon([(-218+i*13, Z0+11), (-213+i*13, Z0+11), (-204+i*13, Z0+29), (-209+i*13, Z0+29)]) for i in range(34)]), sx*W, sx*(W+.4), 'black', 'x') for sx in (-1, 1)]; [screw(b, x, sy*D, Z0+20, 3, 'gunscrew', 'y', sy) for x in (-312, -218, 218, 312) for sy in (-1, 1)]; c.part(A, 'Base vents and screws', b, 0)
    b = B()
    for sx in (-1, 1):
        for y, d_ in ((YF+3, 1), (YR+4, -1)):
            x0, x1 = sorted((sx*242, sx*284)); zz = np.arange(Z0+75, Z1-80, PITCH/2); g = rect(x0, Z0+44, x1, Z1-60).difference(unary_union([rect(sx*258-4.5, z-4.5, sx*258+4.5, z+4.5) for z in zz])); b.prism(g, y, y+2.4, 'cab2'); b.box(*sorted((sx*282, sx*284)), *sorted((y+1.2+d_*1.2, y+1.2+d_*46)), Z0+44, Z1-60, 'cab2')
    c.part(A, 'Mounting rails', b, 0, 'Square holes set the spacing for every tray.')
    b = B()
    for sx in (-1, 1):
        for z in (Z0+70, Z(700), Z(385), Z1-100):
            x0, x1 = sorted((sx*(W-10), sx*(W-26))); g = rect(-D+30, z-26, D-30, z+26).difference(unary_union([rrect(y-9, z-6, y+9, z+6, 5) for y in range(-440, 441, 40)])); b.prism(g, sx*(W-10), sx*(W-12), 'cab2', 'x'); [b.box(x0, x1, -D+30, D-30, z+o-1, z+o+1, 'cab2') for o in (-26, 26)]
            for y in (YF+46, YR-60): b.box(*sorted((sx*284, sx*(W-12))), y, y+16, z-12, z+12, 'cab2')
    c.part(A, 'Cross braces', b, .5, 'Stop the tall frame from twisting.')
    b = B(); [b.box(-W+46, W-46, -D+25, -D+27, a, e, 'cab2') for a, e in ((Z0+40, Z0+62), (Z1-62, Z1-40))]; b.box(-268, 268, YR+7, YR+10, Z(142), Z(108), 'cab2'); b.prism(rect(-W+46, Z(106), W-46, Z(93)), D-70, D-66, 'cab2'); b.box(-268, 268, YR+7, YR+10, Z(876), Z(859), 'cab2'); b.box(-268, 268, YR+7, YR+10, Z(521), Z(500.6), 'cab2'); b.box(-248, 248, YR+4.4, YR+6.4, Z(539), Z(519), 'cab2')
    for sx in (-1, 1): g = rect(sx*352-10, Z(890), sx*352+10, Z(112)).difference(unary_union([rrect(sx*352-4, z-14, sx*352+4, z+14, 3.5) for z in np.arange(Z(870), Z(125), 62)])); b.prism(g, D-90, D-87, 'cab2')
    [b.box(*sorted((sx*284.5, sx*(W-13))), YF+5, YF+7, Z(e), Z(a), 'cab2') for sx in (-1, 1) for a, e in ((92, 172), (428, 572), (828, 925))]
    c.part(A, 'Blanking plates', b, .4, 'Close unused openings so air cannot take a short cut.')
    b = B(); [screw(b, sx*256, YR+10, Z(p), 4.4, 'gunscrew', 'y', 1) for sx in (-1, 1) for p in (113, 137, 504, 515, 863, 872)]
    for z in UPPER+LOWER+[Z(529.4)]:
        for sx in (-1, 1): g = rrect(sx*257-9, z-PITCH/2+.4, sx*257+9, z+PITCH/2-.4, 1).difference(rrect(sx*257-4, z-5, sx*257+4, z+5, 3)); b.prism(g, YR+6.6, YR+8.4, 'cagef'); [screw(b, sx*257, YR+8.4, z+o, 2.6, 'steel', 'y', 1) for o in (-14, 14)]
    c.part(A, 'Rear tray brackets', b, 0, 'Support the back of every tray.')
    b = B()
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx*(W-34), sy*(D-34); e = B(); e.lathe([(.01, 0), (24, 0), (25, 2), (25, 8), (22, 12), (10, 16), (9, 17), (9, 44), (.01, 44)], 'black_metal', n=36); b.join(e, Matrix.Translation((x, y, 0)) @ Matrix.Rotation(pi/2, 4, 'X')); b.cyl((x, y, 14), 6.5, Z0-10, 'steel', 'z', 24); b.cyl((x, y, 46), 15, 12, 'steel', 'z', 6)
            x, y = sx*(W-122), sy*(D-86); [b.cyl((x+o-9, y, 30), 30, 18, 'rubber', 'x', 40) for o in (-12, 12)]; b.cyl((x-24, y, 30), 13, 48, 'steel', 'x', 28); b.box(x-27, x+27, y-22, y+22, 62, Z0, 'black_metal'); [b.prism(Polygon([(y-20, 62), (y+20, 62), (y+10, 22), (y-10, 22)]), x+t-1.5, x+t+1.5, 'black_metal', 'x') for t in (-25.5, 25.5)]
    c.part(A, 'Feet and castors', b, .4, 'Roll it into place, then wind the feet down to take the weight.', recalc=True)
    # ================= roof, part of the frame as in the exploded photo
    O = 'Roof'; c.group(O, rot=FLAT); t = -Z1; y0, y1 = -(D-22), D; rf = rect(-W, y0, W, y1); br = [(230, 204, 327, 440), (697, 204, 794, 440), (230, 584, 327, 821), (697, 584, 794, 821)]; brh = [rect(TX(a+15), TY(f-14), TX(e-15), TY(d+14)) for a, d, e, f in br]; vent = rect(TX(370), TY(605), TX(656), TY(420)); inn = rf.buffer(-9, join_style=2); ho = unary_union(brh+[vent])
    b = B(); b.prism(inn.difference(ho), t, t+4, 'cab'); b.prism(rf.difference(inn.buffer(-1, join_style=2)), t+5, t+46, 'cab'); b.prism(outline(rf, 3), t+1, t+5, 'cab'); b.prism(rect(-W+24, y0+24, W-24, y1-24).difference(ho), t-1.4, t, 'cab')
    for (a, d, e, f), h in zip(br, brh): b.prism(rrect(TX(a), TY(f), TX(e), TY(d), 5).difference(h), t-4.4, t-1.4, 'cab')
    for sx in (-1, 1):
        for zz, d in ((TY(108), -1), (TY(916), 1)): b.prism(Polygon([(sx*(W-4), zz), (sx*(W-102), zz), (sx*(W-102), zz+d*40), (sx*(W-46), zz+d*109), (sx*(W-4), zz+d*109)]), t-5, t-1.4, 'cab')
    c.part(O, 'Roof panel', b, .7, 'Fibres leave through the four brush openings.')
    b = B(); honey(b, vent.bounds[0]-3, vent.bounds[2]+3, vent.bounds[1]-3, vent.bounds[3]+3, 11.8, t+.6, t+1, 'cab', .42); c.part(O, 'Roof vent', b, 0, 'Lets rising warm air out.')
    b = B()
    for sy in (-1, 1):
        for x0 in (-341, 147):
            for i in range(27): b.prism(rect(x0+i*7.2, (y1 if sy > 0 else y0)-.25, x0+i*7.2+3.6, (y1 if sy > 0 else y0)+.25), t+14, t+32, 'black')
    [b.prism(unary_union([Polygon([(t+32, -225+i*13), (t+32, -220+i*13), (t+14, -211+i*13), (t+14, -216+i*13)]) for i in range(34)]), sx*(W-.2), sx*(W+.3), 'black', 'x') for sx in (-1, 1)]; c.part(O, 'Vent slots', b, 0)
    b = B(); b.prism(vent.buffer(6), t+14, t+16, 'black'); c.part(O, 'Dust filter', b, 0, 'Catches dust under the vent.')
    b = B(); r = random.Random(3)
    for h in brh:
        x0, z0, x1, z1 = h.bounds; xm = (x0+x1)/2; n = 130; hw = (x1-x0)/2
        for i in range(n):
            for s_ in (-1, 1): z = z0+(i+.5)*(z1-z0)/n; w = r.uniform(.8, 1.2); o = r.uniform(-1.6, 1.6); y = t+1+r.uniform(-1, 1); q = [(xm+s_*hw, y, z-w), (xm+s_*hw, y, z+w), (xm+s_*1.2, y, z+w+o), (xm+s_*1.2, y, z-w+o)]; b.add(q if s_ > 0 else q[::-1], [(3, 2, 1, 0)], 'brushes')
        b.prism(h, t+8, t+9, 'black')
    c.part(O, 'Brush strips', b, 0, 'Bristles close around the fibres and keep dust out.')
    b = B()
    for x, z in ((224, 139), (799, 139), (224, 886), (799, 886)):
        e = B(); e.lathe([(18+4.6*cos(a*pi/6), 4.6*sin(a*pi/6)) for a in range(13)], 'gund', n=40); b.join(e, Matrix.Translation((TX(x), t-35, TY(z))) @ Matrix.Rotation(pi/2, 4, 'Z')); ringlathe(b, [(.01, 0), (15, 0), (15, 5), (8, 9), (6, 16), (.01, 16)], 'gund', (TX(x), t-5, TY(z)), -1, 32)
    c.part(O, 'Lifting eyes', b, 0, 'A crane hooks on here.', recalc=True)
    b = B(); [flatscrew(b, TX(x), t-5, TY(z), 4.4) for x, z in ((263, 133), (215, 183), (760, 133), (808, 183), (263, 891), (215, 842), (760, 891), (808, 842))]; [flatscrew(b, TX(x), t-1.4, TY(z), 3.6) for x, z in ((299, 141), (724, 141), (299, 884), (724, 884), (227, 512), (796, 512))]; [flatscrew(b, TX(x), t-4.4, TY(z), 3.6) for a, d, e, f in br for x in (a+7, e-7) for z in (d+7, (d+f)/2, f-7)]; c.part(O, 'Roof screws', b, 0, recalc=True)
    # ================= doors and side panels
    cm.door(c, 'Front doors', -1, True)
    for sx, g in ((-1, 'Left side panel'), (1, 'Right side panel')):
        b = B(); zb, zt = Z(924), Z(89); xa = sorted((sx*(W-1.4), sx*(W-4.4))); e_ = D-26
        [b.prism(rect(min(s*374.9, s*e_), zb, max(s*374.9, s*e_), zt), *xa, 'cab', 'x') for s in (-1, 1)]
        if sx < 0: ps = [rect(a+.6, zb, e-.6, zt) for a, e in ((-374.3, -158), (-158, 158), (158, 374.3))]
        else: ps = [rect(-373.6, Z(495), 373.6, zt), rect(-373.6, Z(516.6), 373.6, Z(496)), rect(-373.6, zb, 373.6, Z(517.6))]
        [b.prism(p, *xa, 'cab', 'x') for p in ps]; b.prism(rect(-e_, zb, e_, zt), *sorted((sx*(W-4.4), sx*(W-5.8))), 'cab2', 'x'); [b.prism(rect(y-7, zb+20, y+7, zt-20), *sorted((sx*(W-5.8), sx*(W-9))), 'cab2', 'x') for y in (-370, -158, 158, 370)]; c.part(g, 'Side cover', b, .8, 'Lifts off for service.' if sx < 0 else 'Two covers on this side, so half can stay closed during service.')
        b = B(); lk = [107] if sx < 0 else [107, 537]; la = [211, 592] if sx < 0 else [216, 645]
        for y in (-331, 331):
            for p in la: z = Z(p); b.prism(rrect(y-28, z-17, y+28, z+17, 3).difference(rrect(y-13, z-11, y+13, z+11, 2)), *sorted((sx*(W-1.4), sx*W)), 'black_metal', 'x'); b.prism(rrect(y-13, z-11, y+13, z+11, 2), *sorted((sx*(W-1.4), sx*(W-1))), 'black', 'x'); b.prism(rect(y-9, z-1, y+9, z+8), *sorted((sx*(W-1), sx*(W-.2))), 'gund', 'x')
        for p in lk: ringlathe(b, [(.01, 0), (17, 0), (17, 1.4), (15, 2.2), (9, 2.2), (9, 1), (.01, 1)], 'black_metal', (sx*(W-1.4), 0, Z(p)), sx, 40, 'x'); ringlathe(b, [(.01, 0), (8.6, 0), (8.6, 1.8), (.01, 1.8)], 'steel', (sx*(W-1.4), 0, Z(p)), sx, 30, 'x'); b.box(*sorted((sx*(W+.38), sx*(W+.55))), -1, 1, Z(p)-5, Z(p)+5, 'black')
        c.part(g, 'Latches and locks', b, 0, 'Slide latches at the edges and key locks in the middle.', recalc=True)
    # ================= front of the stack: uprights, blank plates, management row
    b = B()
    for sx in (-1, 1): x0, x1 = sorted((sx*269.5, sx*300)); g = rect(x0, Z(915), x1, Z(108)).difference(unary_union([circ(sx*285+o, z, 3, 10) for z in np.arange(Z(905), Z(115), PITCH) for o in (-7, 7)])); b.prism(g, YF-3, YF-1, 'cab2'); b.box(*sorted((sx*299, sx*300)), YF-1, YF+30, Z(915), Z(108), 'cab2')
    c.part(SK, 'Uprights', b, .3, 'Tie all the trays into one block.')
    b = B(); [b.box(-268, 268, YF-3, YF-1, Z(e), Z(a), 'cab2') for a, e in ((108, 143), (500.6, 518.6), (859, 877), (878, 896), (897, 915))]; [screw(b, sx*258, YF-3, Z(p), 4, 'gunscrew') for sx in (-1, 1) for p in (114, 137, 509.6, 868, 887, 906)]; c.part(SK, 'Blank plates', b, .4, 'Close the unused rows. The two power shelves sit behind the middle one.')
    z = Z(529.4); b, q, l = B(), B(), B(); port_face(b, q, l, YF, z); [b.box(x0, x1, YF, YF+1, z-20.4, z+20.4, 'gun') for x0, x1 in ((-172.5, -167), (-87, -82), (-2.5, 2.5), (82, 87), (167, 172.5))]; b.box(-236, 236, YF+1, YF+190, z-21, z-20, 'alu'); b.box(-236, 236, YF+1, YF+190, z+20, z+21, 'alu'); [b.box(*sorted((sx*236, sx*235)), YF+1, YF+190, z-20, z+20, 'alu') for sx in (-1, 1)]; [b.box(*sorted((sx*236, sx*268)), YF-2, YF+.4, z-20.8, z+20.8, 'cagef') for sx in (-1, 1)]
    c.part(MG, 'Management switch', b, .2, 'Runs the cabinet itself: settings, health and alarms.'); c.part(MG, 'Management ports', q, 0); c.part(MG, 'Management port lights', l, 0)
    def cards(y, d, X0, X1, name, g):
        """small plug-in cards: bright faces with sockets, lights and levers"""
        b, k = B(), B(); Q = lambda a, e: sorted((y+d*a, y+d*e)); x = X0; r = random.Random(4); i = 0
        while x < X1-20:
            w = (38, 26, 26, 32)[i % 4]; w = min(w, X1-x); b.prism(rrect(x+.6, z-20, x+w-.6, z+20, 1), *Q(-2, 0), 'gund'); [screw(b, x+4, y, z+o, 1.8, 'steel', 'y', d) for o in (-16, 16)]; k.box(x+w-5, x+w-2, *Q(0, 9), z-17, z-6, 'cagef')
            for o in (-7, 7): k.prism(rect(x+8, z+o-5.5, x+w-8, z+o+5.5).difference(rect(x+9.4, z+o-4.1, x+w-9.4, z+o+4.1)), *Q(0, 2), 'cagef'); k.box(x+9.4, x+w-9.4, *Q(0, .3), z+o-4.1, z+o+4.1, 'black'); [k.box(x+11+j*1.8, x+11.8+j*1.8, *Q(.3, .7), z+o+1.5, z+o+3.6, 'gold') for j in range(int((w-22)/1.8))]
            [k.cyl((x+9+j*4, y, z+17), .9, d*.5, r.choice(('ledg', 'ledg', 'ledy')), 'y', 10) for j in range(3)]; x += w; i += 1
        c.part(g, name, b, .2, 'Small controller cards.'); c.part(g, name+' sockets', k, 0)
    cards(YF, -1, -236, -172.5, 'Left control cards', MG); cards(YF, -1, 172.5, 236, 'Right control cards', MG); c.group('Rear control cards'); cards(YR+10, 1, -236, 236, 'Control cards', 'Rear control cards')
    # ================= fibre. Upper trays bend down, lower trays bend up, as in the photos
    r = random.Random(11); fp, rp = {}, {}
    for sx in (-1, 1):
        sd = 'left' if sx < 0 else 'right'
        for rows, d, nm in ((UPPER, -1, 'upper'), (LOWER, 1, 'lower')):
            F_, R_ = [], []
            for z0 in rows:
                for j, (cx, cz) in enumerate(CON):
                    o = j*4.; w = r.uniform(-3, 3); F_.append([(sx*cx, YF-25, z0+cz), (sx*(cx+4), YF-46-o, z0+cz+1), (sx*(248+o), YF-58-o*.6+w, z0+cz*.6+4+w), (sx*(286+o), YF-48-o*.5, z0+d*(26+o)), (sx*(298+o*.9), YF-34-o*.5, z0+d*(92+o*2)), (sx*(300+o), YF-32-o*.4, z0+d*(170+o*4))])
                    R_.append([(sx*cx, YR+25, z0+cz), (sx*(cx+4), YR+46+o, z0+cz+1), (sx*(236+o), YR+66+o*.6+w, z0+cz*.6+5+w), (sx*(274+o), YR+84+o, z0+d*(24+o)), (sx*(288+o*.9), RY+4+o, z0+d*(86+o*2)), (sx*(292+o), RY+6+o, z0+d*(150+o*4))])
            strands(c, FF, f'Front fibres, {sd} {nm}', F_, 1.7, 'fibre', 'Glass fibres guide light from every tray into the trunk.', 4); strands(c, RF, f'Rear fibres, {sd} {nm}', R_, 1.7, 'fibre', 'Four fibres from each end of a tray.', 4)
        P = bundle(20, 13, 2.2, 1); T = []
        for i, (a, e) in enumerate(P): hi = Z(r.uniform(190, 330)); lo = Z(r.uniform(620, 800)); w = [r.uniform(-1.6, 1.6) for _ in range(8)]; T.append([(sx*296, YF-9, hi+30)]+[(sx*TXF+a+w[k_], YF-34+e+w[k_+1]*.6, hi+(lo-hi)*k_/6) for k_ in range(7)]+[(sx*296, YF-9, lo-30)])
        strands(c, FF, f'Front trunk, {sd}', T, 2.1, 'fibre', 'The fibres are grouped so they stay clear of the airflow.', 3)
        P = bundle(30, 20, 2.7, 1); T = []
        for i, (a, e) in enumerate(P):
            lo = Z(r.uniform(640, 850)) if i > len(P)*.35 else Z(r.uniform(820, 862)); w = [r.uniform(-2, 2) for _ in range(12)]; zs = np.linspace(lo, Z(165), 8); p = [(sx*TXR+a+w[k_], RY+e+w[k_+1]*.6, z_) for k_, z_ in enumerate(zs)]
            p += [(sx*(TXR-10)+a*.9, RY+e, Z(136)-sx*a*.25), (sx*(TXR-60)+a*.6, RY-6+e, Z(112)-sx*a*.62), (sx*(TXR-135), RY-26+e, Z(104)-sx*a*.8), (sx*122, RY-60+e, Z(97)-sx*a*.75), (sx*96, RY-84+e*.6, Z(84))]; T.append(p)
        strands(c, RF, f'Rear trunk, {sd}', T, 2.6, 'fibre', 'Hundreds of fibres leave through the roof towards the compute cabinets.', 4)
        # clamps, slotted channel
        b = B(); xs = lambda a, e: sorted((sx*a, sx*e))
        for p in CL_F: z_ = Z(p); b.prism(rrect(sx*TXF-25, YF-52, sx*TXF+25, YF-16, 8).difference(rrect(sx*TXF-22, YF-49, sx*TXF+22, YF-19, 6)), z_-9, z_+9, 'black_metal', 'z'); b.box(*xs(280, 302), YF-19, YF-3, z_-9, z_+9, 'black_metal')
        c.part(FF, f'Front fibre clamps, {sd}', b, .6, 'Soft-edged clamps hold the bundle without squeezing the glass.')
        b = B(); z0_, z1_ = Z(866), Z(150)
        b.box(*xs(TXR-38, TXR-36), RY-42, RY-20, z0_, z1_, 'cab2')
        for x in (sx*(TXR+37),): g = rect(RY-42, z0_, RY+26, z1_).difference(unary_union([rrect(RY-30, z_-24, RY+12, z_+24, 9) for z_ in np.arange(z0_+45, z1_-30, 74)])); b.prism(g, x-1, x+1, 'cab2', 'x')
        [b.box(sx*TXR-37, sx*TXR+37, RY-42, RY-40, z_-7, z_+7, 'cab2') for z_ in np.arange(z0_+8, z1_, 148)]; c.part(RF, f'Fibre channel, {sd}', b, .4, 'Open windows let fibres join the trunk at any height.')
        b = B()
        for p in CL_R: z_ = Z(p); b.prism(rrect(sx*TXR-35.8, RY-26, sx*TXR+35.8, RY+29, 9).difference(rrect(sx*TXR-32.5, RY-22.5, sx*TXR+32.5, RY+25.5, 7)), z_-10, z_+10, 'black_metal', 'z'); b.box(*xs(TXR+30, TXR+52), RY+26, RY+29, z_-10, z_+10, 'black_metal')
        c.part(RF, f'Rear fibre clamps, {sd}', b, .6, 'Straps keep the heavy trunk from sagging.')
    # ================= power inlet panel, rear bottom
    b, k, m = B(), B(), B(); y = YR+10; b.box(-268, 268, y-3, y-1, Z(916), Z(877), 'cab2'); [b.prism(rrect(X(a), Z(913), X(e), Z(879), 1), y-1, y+1, 'gund') for a, e in ((411, 511), (513, 611))]; [screw(m, sx*256, y-1, Z(p), 4, 'gunscrew', 'y', 1) for sx in (-1, 1) for p in (882, 896, 911)]
    for px, py in ((428, 887), (492, 887), (531, 887), (596, 887), (531, 905)):
        x, z = -X(px), Z(py); k.prism(rrect(x-22, z-14, x+22, z+14, 2).difference(rrect(x-16, z-10, x+16, z+10, 3)), y+1, y+5, 'black'); k.box(x-16, x+16, y+1, y+1.4, z-10, z+10, 'dark'); [m.box(x+a-1.2, x+a+1.2, y+1.4, y+4, z+o-3, z+o+3, 'steel') for a, o in ((-8, -2), (8, -2), (0, 3))]; [screw(m, x+s*28, y+1, z, 2.4, 'steel', 'y', 1) for s in (-1, 1)]
    for px, py in ((461, 887), (563, 887), (563, 905)):
        x, z = -X(px), Z(py); k.prism(rrect(x-19, z-14, x+19, z+14, 1), y+1, y+4, 'black'); [(k.box(x-17+i*9, x-10+i*9, y+4, y+6, z-11, z+11, 'dark'), k.box(x-15.5+i*9, x-11.5+i*9, y+6, y+12, z, z+7, 'black_metal')) for i in range(4)]
    x, z = -X(462), Z(905); k.prism(rrect(x-26, z-12, x+26, z+12, 1), y+1, y+4, 'black'); k.box(x-22, x+22, y+4, y+4.3, z-8, z+8, 'gloss'); [m.prism(outline(rect(x-20+i*5.6, z-5, x-16+i*5.6, z+5), .7), y+4.3, y+4.4, 'ledg') for i in range(8)]
    for px in (425, 597):
        x = -X(px); m.prism(rrect(x-24, z-12, x+24, z+12, 2), y+1, y+4, 'cagef'); [ringlathe(m, [(.01, 0), (7, 0), (7, 5), (4, 5), (4, 12), (.01, 12)], 'steel', (x+a, y+4, z+2), 1, 6) for a in (-14, 14)]; c.tube(PN, f'Earth cable {1 if px < 500 else 2}', [(x, y+8, z), (x, y+30, z-6), (x+3, y+36, z-26), (x+6, y+34, Z0+36)], 6.5, 'rubber', 'Safety earth.', res=8)
    x = -X(493); ringlathe(m, [(.01, 0), (9, 0), (9, 8), (7, 10), (7, 20), (.01, 20)], 'nickel', (x, y+1, z), 1, 20); c.tube(PN, 'Supply cable', [(x, y+18, z), (x, y+34, z-4), (x+1, y+40, z-24), (x+2, y+36, Z0+36)], 5, 'rubber', 'Feeds the monitoring unit.', res=8)
    c.part(PN, 'Inlet panel', b, .4, 'Mains power enters here.'); c.part(PN, 'Inlets, breakers and meter', k, .3, 'Breakers cut the power if something shorts.'); c.part(PN, 'Terminals and screws', m, .1, recalc=True)
    return c
