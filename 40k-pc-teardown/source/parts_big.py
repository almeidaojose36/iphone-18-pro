"""Graphics card, motherboard and case."""
from lib import *

# ================================================================= GPU
def build_gpu():
    c = Comp('GPU', 'Triple-fan graphics card'); S = 320/902
    T = lambda p: tr(p, 529, 516.5, S); K = lambda p: tr(p, 497, 516.5, 320/905, -1)     # front view, back view (mirrored)
    c.group('Fans', (0, -160, -50), .0, .5); c.group('Shroud', (0, -80, -25), .1, .65); c.group('Heatsink', (0, 0, 0), .3, .8); c.group('Circuit board', (0, 80, 78), .4, .9); c.group('Backplate', (0, 160, 150), .45, 1.); c.group('IO bracket', (-75, 80, 60), .2, .7)
    out = poly(T([(78, 372), (115, 343), (945, 343), (980, 377), (980, 657), (945, 690), (115, 690), (78, 661)])); FC = T([(238, 518), (528, 518), (820, 518)]); R = 48.6
    H = unary_union([circ(x, z, R, 72) for x, z in FC])
    slats, vents = [], []
    for a, sg in ((T([(305, 350), (420, 350), (462, 372), (372, 405)]), 1), (T([(598, 658), (690, 627), (752, 684), (640, 684)]), 1)):
        v = poly(a); vents.append(v); x0, z0, x1, z1 = v.bounds
        n = 13; slats.append(unary_union([line([(x0-14+i*(x1-x0+28)/n, z1+2), (x0+8+i*(x1-x0+28)/n, z0-2)], 1.7) for i in range(n+1)]).intersection(v))
    V = unary_union(vents)
    b = B(); b.prism(out.difference(H).difference(V), -26.5, -17, 'white'); c.part('Shroud', 'Front shroud', b, 2.2, 'Guides air from the three fans down through the fin stack.', seg=3)
    b = B(); b.prism(unary_union(slats), -26, -22, 'white'); b.prism(V, -18, -17.6, 'dark'); c.part('Shroud', 'Vent slats', b, .3)
    # long sides: a tall wall with narrow framed slots, as in the pack's side view. The backplate flange closes most of what is left
    rim = outline(out, 3.2); b = B(); b.prism(rim, -17, -8, 'white'); TZ = out.bounds[3]; cut = lambda *r: rim.intersection(unary_union([rect(*q) for q in r])).difference(rect(150, -44, 170, 44))
    ends = ((-165, -70, -148, 70), (140, -70, 165, 70)); top = (-165, 30, 165, 70)      # one merged outline per height, so no walls overlap
    b.prism(cut(*ends, top, (-165, -70, 165, -30)), -8, 4, 'white'); b.prism(cut(*ends, top), 4, 7, 'white'); b.prism(cut(*ends, (-34, 30, -22, 70)), 7, 19, 'white')
    c.part('Shroud', 'Side walls', b, .6, 'Nearly closed along the long side. The narrow slots let warm air leave.')
    b = B(); q = TZ+.12
    for pts in ([(-150, -15), (-104, -15), (-92, -9), (-52, -9), (-45, -5), (-138, -5)], [(150, -15), (96, -15), (84, -9), (34, -9), (27, -5), (138, -5)]): b.prism(Polygon(pts), TZ-.3, q, 'silver', 'z')
    for i in range(7): b.prism(Polygon([(-33+i*6, -13), (-30.6+i*6, -13), (-26.6+i*6, -7), (-29+i*6, -7)]), TZ-.3, q, 'dark', 'z')
    c.part('Shroud', 'Side inlays', b, 0, 'Brushed metal accents on the side you see through the glass.')
    b = B(); br = []
    fr = lambda i, p: poly(T(p)).difference(circ(*FC[i], R+4.2, 72))
    L = [[(84, 445), (84, 428), (176, 360), (290, 360), (402, 450), (402, 470), (346, 480), (130, 480)], [(84, 578), (84, 604), (176, 676), (290, 676), (420, 590), (420, 604), (300, 688), (330, 688), (440, 604), (398, 566), (130, 560)]]
    L[1] = [(84, 590), (84, 606), (176, 676), (285, 676), (415, 600), (398, 575), (340, 556), (130, 556)]
    RR = [[(1058-x, y) for x, y in p] for p in L]
    br = [fr(0, L[0]), fr(0, L[1]), fr(2, RR[0]), fr(2, RR[1])]
    br += [poly(T(p)) for p in ([(640, 432), (672, 398), (752, 346), (762, 346), (690, 412), (650, 442)], [(292, 688), (384, 626), (420, 600), (430, 612), (392, 636), (316, 688)])]
    g = unary_union([outline(q.buffer(0), 1.1) for q in br]); k = unary_union([q.buffer(-1.5, join_style=2) for q in br])
    b.prism(k.intersection(out.buffer(-3)).difference(V), -26.9, -26.3, 'silver'); c.part('Shroud', 'Brushed inlays', b, 0, 'Brushed metal accents around the outer fans.')
    b = B(); b.prism(g.intersection(out.buffer(-2.4)).difference(V).difference(H), -27, -26.3, 'ridge'); c.part('Shroud', 'Inlay outlines', b, 0)
    b = B()
    for x, z in FC: b.lathe([(R-.8, -19), (R-.8, -27.6), (R+.8, -27.6), (R+.8, -26.4)][::-1], 'nickel', (x, 0, z), 96); b.lathe([(R+.8, -27.3), (R+2.6, -27.3), (R+2.6, -26.4)], 'nickel', (x, 0, z), 96)
    c.part('Shroud', 'Fan rings', b, 0, 'Metal trim rings.')
    # fans
    bl = blades(9, 15, 46, -34, 36, 38, -23.5, -11, 1.6, 'white2'); hb = B()
    hb.lathe([(.01, -25.6), (13.6, -25.6), (14.2, -25.2), (14.2, -24.6)], 'white2', n=64); hb.lathe([(14.2, -25), (15.6, -25.3), (16.9, -24.4), (17, -11)], 'nickel', n=64)
    for i, (x, z) in enumerate(FC):
        for nm, m, nt in (('blades', bl, 'Pushes air straight down into the fins.'), ('hub', hb, 'Motor hub with a machined ring.')):
            if i == 0: ob = c.part('Fans', f'Fan 1 {nm}', m, 0, nt, origin=(0, 0, 0), recalc=nm == 'blades', smooth=60); ob['spin'] = -1
            else: s = bpy.data.objects[f'GPU Fan 1 {nm}']; ob = s.copy(); ob.name = f'GPU Fan {i+1} {nm}'; ob['label'] = f'Fan {i+1} {nm}'; c.col.objects.link(ob); c.objs.append(ob)
            ob.location = Vector((x, 0, z))*U
    # heatsink: plate fins across the card, five heat pipes along it
    PZ = [40, 21, 2, -19, -40]; b = B(); fin = cham(-8, -54, 19, 54, 3).difference(unary_union([circ(7+(0 if i % 2 else 3), z, 3.3, 14) for i, z in enumerate(PZ)]))
    b.prism(fin, -147, -146.55, 'fin', 'x'); c.part('Heatsink', 'Fin stack', b, 0, 'Over a hundred thin aluminium fins give the heat a large surface to leave from. Array modifier.', smooth=5, arr=(134, (2.2, 0, 0)))
    for i, z in enumerate(PZ):
        y = 7+(0 if i % 2 else 3); c.tube('Heatsink', f'Heat pipe {i+1}', [((-149, y, z), (-154, y, z), (-100, y, z)), ((151, y, z), (100, y, z), (153, y, z))], 3.1, 'copper', 'Copper pipe with a little fluid inside. It boils at the GPU, travels as vapour, then condenses in the fins.')
    c.tube('Heatsink', 'Return bend A', [((-149, 10, 40), (-140, 10, 40), (-156, 10, 40)), ((-149, 7, 21), (-156, 7, 21), (-140, 7, 21))], 3.1, 'nickel'); c.tube('Heatsink', 'Return bend B', [((-149, 7, -19), (-140, 7, -19), (-156, 7, -19)), ((-149, 10, -40), (-156, 10, -40), (-140, 10, -40))], 3.1, 'nickel')
    DX, DZ = K([(340, 516)])[0]; b = B(); b.box(DX-46, DX+46, 13, 18.6, -42, 42, 'nickel'); b.box(DX-22, DX+22, 18.4, 19.8, DZ-22, DZ+22, 'copper'); c.part('Heatsink', 'Vapour chamber base', b, .4, 'Presses on the GPU and spreads its heat to every pipe.')
    b = B()
    for x0, x1, z0, z1 in ((DX-44, DX-30, -36, 36), (DX+30, DX+44, -36, 36), (DX-26, DX+26, 29, 40)): b.box(x0, x1, 18.6, 20, z0, z1, 'pad')
    c.part('Heatsink', 'Thermal pads', b, .2, 'Carry heat from the memory chips into the base.')
    # circuit board
    win = poly(K([(740, 392), (866, 392), (906, 432), (906, 602), (866, 641), (740, 641), (697, 598), (697, 435)]))
    fing = [poly(T([(228, 688), (490, 688), (490, 731), (270, 731), (270, 712), (264, 712), (264, 731), (228, 731)])), poly(T([(497, 688), (540, 688), (540, 706), (530, 721), (497, 721)]))]
    # the photo shows the key notch near the bracket end
    pcb = unary_union([out.buffer(-2.5, join_style=2).intersection(rect(-300, -53, 300, 70)), poly(T([(120, 356), (940, 356), (940, 682), (560, 682), (520, 700), (190, 700), (190, 715), (88, 715), (88, 640), (120, 640)]))]+fing).buffer(0); pcb = pcb.difference(win.buffer(1)).difference(poly(T([(204, 700), (228, 700), (228, 740), (204, 740)])))
    b = B(); b.prism(pcb, 21.8, 23.4, 'pcbk'); c.part('Circuit board', 'Board', b, 0, 'Carries the GPU, its memory and the power stages. The parts on its hidden face are illustrative.')
    b = B()
    for y0, y1 in ((21.7, 21.8), (23.4, 23.5)):
        for a, z, zz in ((230, 262, 729), (272, 488, 729), (499, 528, 719)):
            n = int((z-a)/2.82)
            for i in range(n): p = T([(a+(i+.14)*2.82, zz), (a+(i+.86)*2.82, 709)]); b.box(p[0][0], p[1][0], y0, y1, p[0][1], p[1][1], 'gold')
    c.part('Circuit board', 'PCIe contacts', b, 0, 'Sixteen lanes of PCI Express.')
    b = B(); b.box(DX-24, DX+24, 20.9, 21.8, DZ-24, DZ+24, 'dark'); b.box(DX-24, DX+24, 20.6, 21.8, DZ-24, DZ-22, 'nickel'); b.box(DX-24, DX+24, 20.6, 21.8, DZ+22, DZ+24, 'nickel'); b.box(DX-14, DX+14, 20.1, 20.9, DZ-11.5, DZ+11.5, 'gloss')
    c.part('Circuit board', 'GPU package', b, .1, 'The graphics processor. The bare die sits face down on the vapour chamber.')
    b = B()
    for i in range(4):
        for sx in (-1, 1): b.box(DX+sx*37-6, DX+sx*37+6, 20.6, 21.8, -33+i*17, -20+i*17, 'chip')
    for i in range(3): b.box(DX-22+i*15.5, DX-9+i*15.5, 20.6, 21.8, 28.5, 40, 'chip')
    c.part('Circuit board', 'Graphics memory', b, .2, 'Memory chips crowd around the GPU to keep the wires short.')
    b = B()
    for i in range(9): b.box(-40+i*10.2, -32+i*10.2, 16.5, 21.8, 44, 52, 'grey'); b.box(-40+i*10.2, -33+i*10.2, 20.6, 21.8, 35, 41, 'chip') if -40+i*10.2 < DX-24 else None
    for i in range(6): b.box(-36, -28, 16.5, 21.8, -40+i*11, -32+i*11, 'grey'); b.box(-46, -39, 20.6, 21.8, -40+i*11, -33+i*11, 'chip'); b.cyl((-52, 21.8, -36+i*11), 3, -5.5, 'black', n=20)
    c.part('Circuit board', 'Power stages', b, .3, 'Chokes and power chips turn 12 volts into the roughly 1 volt the GPU needs.')
    random.seed(9); b = B(); area = pcb.buffer(-3).difference(unary_union([rect(DX-46, -42, DX+46, 54), rect(-56, -44, 60, 54)]))
    for _ in range(300):
        x, z = random.uniform(-155, 158), random.uniform(-60, 56)
        if area.contains(Point(x, z)): w, h = random.choice([(1.6, .8), (.8, 1.6), (2.2, 1.2)]); smd(b, x, z, w, h, 21, 21.8, random.choice(['ceramic', 'ceramic', 'chip', 'grey']))
    c.part('Circuit board', 'Small components', b, 0)
    b = B(); x, z = 31, 55; b.box(x-9.5, x+9.5, 11.5, 21.8, z-9, z+3.5, 'black')
    for i in range(6):
        for j in range(2): b.box(x-8+i*2.9, x-6+i*2.9, 13+j*3.6, 15+j*3.6, z+3.4, z+3.7, 'nickel')
    c.part('Circuit board', 'Power connector', b, .3, 'High-current 12-volt input for the card.')
    b = B(); b.box(DX-15, DX+15, 23.4, 23.9, DZ-15, DZ+15, 'caps'); UVF['caps'] = lambda p, n: ((p[0]-DX)/30+.5, (p[2]-DZ)/30+.5); c.part('Circuit board', 'Rear capacitor field', b, 0, 'Decoupling capacitors directly behind the GPU smooth out sudden current swings.')
    # backplate
    bo = poly(K([(45, 372), (78, 343), (430, 343), (524, 350), (524, 362), (704, 362), (704, 346), (948, 346), (948, 690), (530, 690), (520, 680), (445, 680), (438, 690), (80, 690), (45, 660)]))
    X = unary_union([line(K([(258, 432), (418, 600)]), 15, 1), line(K([(418, 432), (258, 600)]), 15, 1), poly(K([(284, 462), (392, 462), (404, 476), (404, 562), (392, 574), (284, 574), (272, 562), (272, 476)]))])
    scr = K([(90, 393), (90, 641), (308, 669), (580, 674), (676, 457), (676, 576), (511, 364), (930, 366)])
    b = B(); b.prism(bo.difference(win).difference(X), 27.6, 29, 'white'); fl = bo.difference(bo.buffer(-1.6, join_style=2))
    for x0, x1 in ((-160, 17), (45, 160)): b.prism(fl.intersection(rect(x0, 45, x1, 75)), 13, 27.7, 'white')
    b.prism(fl.intersection(rect(-160, -75, 160, -45)).difference(rect(-140, -75, 20, -45)), 20, 27.7, 'white')
    c.part('Backplate', 'Backplate', b, .35, 'Stiffens the card and helps cool the rear of the board.')
    ib = [[(62, 420), (92, 380), (220, 380), (232, 388), (322, 388), (322, 379), (432, 379), (722, 672), (870, 672), (938, 602), (938, 428), (872, 362), (742, 362), (612, 458), (640, 488), (692, 532), (692, 520), (634, 458), (748, 372), (866, 372), (926, 432), (926, 598), (864, 660), (726, 660), (440, 390)]]
    lines = [line(K(p), w*S, 2) for p, w in (([(72, 420), (96, 384), (436, 384), (722, 664), (868, 664), (934, 600), (934, 432), (870, 368), (745, 368), (622, 458), (693, 524)], 14), ([(72, 420), (72, 604), (152, 646), (640, 646), (680, 684)], 11), ([(90, 540), (188, 634)], 9))]
    b = B(); b.prism(unary_union(lines+[poly(K([(518, 500), (606, 580), (590, 586), (560, 586), (518, 520)])), poly(K([(545, 458), (582, 458), (690, 566), (690, 606)]))]).difference(win.buffer(1.5)).difference(X.buffer(1)).intersection(bo.buffer(-1)), 29, 29.12, 'silver'); c.part('Backplate', 'Backplate inlays', b, 0)
    b = B(); b.prism(outline(win.buffer(2), 1.6), 28.9, 29.4, 'nickel'); 
    for i in range(6): p = K([(224+i*15, 390), (230+i*15, 378)]); b.prism(line(p, 2), 29.1, 29.25, 'white')
    p = K([(690, 517), (890, 517)]); b.prism(line(p, 4), 27.8, 28.8, 'grey'); c.part('Backplate', 'Flow-through window trim', b, 0, 'Behind this opening there is no circuit board, so air blows straight through the fins and out.')
    br = X.buffer(-1.6).difference(unary_union([poly(K([(300, 472), (378, 472), (384, 480), (384, 556), (378, 564), (300, 564), (294, 556), (294, 480)]))])); b = B(); b.prism(br, 25, 28.4, 'nickel')
    for p in K([(258, 432), (418, 432), (258, 600), (418, 600)]): screw(b, p[0], 28.4, p[1], 3.2, 'steel', 'y', 1)
    c.part('Backplate', 'GPU retention bracket', b, .5, 'Four spring screws pull the cooler evenly against the GPU.')
    b = B()
    for p in scr: screw(b, p[0], 29, p[1], 2.3, 'steel', 'y', 1)
    c.part('Backplate', 'Backplate screws', b, 0)
    # IO bracket: plate in the YZ plane at the left end. Ports sit 8 mm lower than the photo so all four clear the case slot
    BX = -164.5; YZ = lambda p: [((x-253)*.285-16, (1025-y)*.285) for x, y in p]
    pl = poly(YZ([(253, 868), (398, 868), (398, 1250), (392, 1290), (387, 1332), (345, 1332), (345, 1305), (324, 1288), (302, 1305), (302, 1332), (267, 1332), (253, 1290)])); pl = affinity.scale(pl, -1, 1, origin=(6, 0)); ys = lambda x: 12-((x-253)*.285-16)
    hexs = unary_union([Polygon([(ys(306+i*18.5)+2.35*cos(pi/6+k*pi/3), (1025-(906+j*16+(8 if i % 2 else 0)))*.285+2.35*sin(pi/6+k*pi/3)) for k in range(6)]) for i in range(5) for j in range(20) if 306+i*18.5 < 386])
    ports = [(966, 0), (1049, 0), (1132, 0), (1216, 1)]; ph = unary_union([rect(ys(275)-3, (1025-z)*.285-9, ys(275)+3, (1025-z)*.285+9) for z, _ in ports])
    b = B(); b.prism(pl.difference(hexs).difference(ph), BX-1, BX, 'steel', 'x'); q = pl.bounds; b.box(BX-12, BX, q[0]+1, q[2]-1, q[3]-1, q[3], 'steel'); c.part('IO bracket', 'Bracket plate', b, .15, 'Two-slot bracket that screws to the case. The hexagon holes let air out.')
    b = B()
    for z, hd in ports:
        zc = (1025-z)*.285; yc = ys(275); o = cham(yc-3.4, zc-9.4, yc+3.4, zc+9.4, 1.6); b.prism(outline(o, .8), BX-1.8, BX+14, 'black', 'x'); b.prism(o.buffer(-.8), BX+8, BX+14, 'black', 'x'); b.prism(outline(o.buffer(-.8), .35), BX-1.3, BX+8, 'steel', 'x'); b.box(BX-.6, BX+8, yc-.6, yc+.6, zc-6.4, zc+6.4, 'black')
    c.part('IO bracket', 'DisplayPort and HDMI ports', b, 0, 'Three DisplayPort outputs and one HDMI output.')
    b = B()
    for y, z in ((ys(338), 974), (ys(338), 1060), (ys(338), 1142)): screw(b, BX-1, y, (1025-z)*.285, 2, 'steel', 'x', -1)
    c.part('IO bracket', 'Bracket screws', b, 0)
    return c

# ================================================================= motherboard
def build_mobo():
    c = Comp('MOBO', 'White ATX motherboard'); S = 244/668; T = lambda p: tr(p, 524, 528, S)
    c.group('Printed circuit board', (0, 0, 0)); c.group('IO cover', (0, -112, 0), .0, .55); c.group('VRM heatsinks', (0, -66, 0), .2, .7); c.group('M.2 and chipset covers', (0, -78, 0), .1, .65); c.group('CPU socket', (0, -44, 0), .4, .9); c.group('Memory and PCIe slots', (0, -30, 0), .45, .95); c.group('Socket backplate', (0, 46, 0), .4, .9)
    F = -.8; hp = T([(278, 128), (638, 128), (838, 128), (217, 568), (638, 568), (838, 568), (217, 900), (638, 900), (838, 900)]); bd = rrect(-122, -152.5, 122, 152.5, 4)
    b = B(); b.prism(bd.difference(unary_union([circ(x, z, 2, 20) for x, z in hp])), -.8, .8, 'pcbw')
    for i, k in enumerate(b.f):
        pass
    ob = c.part('Printed circuit board', 'Board', b, 0, 'Standard ATX size, 305 x 244 mm. The rear artwork comes from the reference photo.'); me = ob.data; me.materials.append(M['pcbback']); me.materials.append(M['pcbedge'])
    uv = me.uv_layers[0].data
    for p in me.polygons:
        if p.normal.y > .5:
            p.material_index = 1
            for l in p.loop_indices: q = me.vertices[me.loops[l].vertex_index].co/U; uv[l].uv = (122-q.x)/244, (q.z+152.5)/305
        elif abs(p.normal.y) < .5: p.material_index = 2
    b = B()
    for x, z in hp: b.prism(circ(x, z, 4.4, 28).difference(circ(x, z, 2, 20)), F, F-.08, 'silk')
    pth = lambda p, w: b.prism(line(T(p), w), F, F-.06, 'gold'); pth([(203, 622), (203, 780), (222, 790), (222, 812)], .5); pth([(262, 850), (282, 866), (282, 940)], .5); c.part('Printed circuit board', 'Mounting rings and audio guard line', b, 0, 'The gold line isolates the quiet audio circuits from the rest of the board.')
    def P(x, y): return T([(x, y)])[0]
    def pbox(b, x0, y0, x1, y1, h, m, base=0): p, q = P(x0, y1), P(x1, y0); b.box(p[0], q[0], F-base-h, F-base, p[1], q[1], m)
    # ---- small parts
    c.ctl = []
    b = B()
    for x0, y0, x1, y1, h in ((222, 708, 266, 750, 1.6), (234, 618, 254, 640, 1.4), (410, 486, 426, 504, 1.2), (674, 150, 690, 166, 1.2), (706, 136, 720, 154, 1.2), (732, 150, 746, 164, 1.2), (761, 128, 775, 141, 1.2), (808, 154, 825, 172, 1.2), (822, 238, 840, 252, 1.6), (824, 256, 840, 272, 1.6), (783, 242, 800, 260, 1.6), (782, 262, 798, 278, 1.6), (787, 358, 797, 368, 1), (808, 456, 820, 466, 1), (820, 603, 830, 614, 1), (834, 603, 844, 614, 1), (228, 789, 242, 801, 1), (428, 907, 443, 922, 1.4), (458, 907, 472, 922, 1.4), (484, 912, 500, 924, 1.4), (663, 900, 678, 918, 1.4), (696, 900, 710, 918, 1.4), (725, 900, 739, 918, 1.4), (744, 868, 764, 884, 1.4), (682, 868, 700, 878, 1), (682, 574, 694, 588, 1)): pbox(b, x0, y0, x1, y1, h, 'chip'); c.ctl.append((P(x0, y1), P(x1, y0), h))
    c.part('Printed circuit board', 'Controller chips', b, .1, 'Audio, network, USB and power controllers. Positions follow the reference photo.')
    b = B(); pbox(b, 203, 806, 257, 860, 2.6, 'nickel'); pbox(b, 781, 322, 805, 350, 2.2, 'grey'); pbox(b, 716, 573, 741, 599, 2.2, 'grey'); pbox(b, 262, 598, 272, 622, 2.6, 'nickel'); c.part('Printed circuit board', 'Audio shield and inductors', b, .3, 'A metal can shields the audio codec.')
    b = B()
    for x, y in [(243, 872), (263, 872), (243, 891), (263, 891), (243, 910), (263, 910)]: b.cyl((*P(x, y)[:1], F, P(x, y)[1]), 3.4, -9, 'gold', n=28); b.cyl((P(x, y)[0], F-9, P(x, y)[1]), 2.9, -.15, 'black', n=28)
    c.part('Printed circuit board', 'Audio capacitors', b, .3, 'Gold capacitors that smooth power for the audio circuit.')
    b = B()
    for x, y in [(410, 248+i*24.4) for i in range(10)]+[(791, 160), (791, 207), (791, 229), (791, 290), (791, 309), (816, 496), (621, 932)]: q = P(x, y); b.cyl((q[0], F, q[1]), 3.5, -8.5, 'slot', n=28); b.prism(circ(q[0], q[1], 3, 24).intersection(rect(q[0]-4, q[1], q[0]+4, q[1]+4)), F-8.5, F-8.62, 'silk')
    c.part('Printed circuit board', 'Solid capacitors', b, .3, 'Ten of them stand beside the CPU to steady its supply.')
    random.seed(21); b = B()
    keep = unary_union([poly(T(p)) for p in ([(190, 85), (400, 85), (400, 545), (190, 545)], [(335, 100), (670, 100), (670, 212), (335, 212)], [(440, 225), (640, 225), (640, 520), (440, 520)], [(672, 160), (782, 160), (782, 572), (672, 572)], [(272, 535), (858, 535), (858, 940), (272, 940)][:0] or [(272, 535), (820, 535), (820, 885), (272, 885)], [(820, 285), (858, 285), (858, 440), (820, 440)])]+[circ(x, z, 6) for x, z in hp]); area = bd.buffer(-3).difference(keep); mn = 0
    while mn < 420:
        x, z = random.uniform(-119, 119), random.uniform(-149, 149)
        if area.contains(Point(x, z)): w, h = random.choice([(.9, .5), (.5, .9), (1.3, .7), (.7, 1.3)]); smd(b, x, z, w, h, F-.7, F, random.choice(['ceramic', 'chip', 'chip', 'grey', 'slot'])); mn += 1
    c.part('Printed circuit board', 'Resistors and capacitors', b, 0, 'Scattered surface-mount parts. Exact positions are illustrative.')
    # ---- connectors
    def header(b, x0, y0, x1, y1, nx, ny, h=9, open_=True, pin='gold'):
        p, q = P(x0, y1), P(x1, y0); g = rect(p[0], p[1], q[0], q[1]); b.prism(g, F, F-(2.4 if open_ else h-4), 'slot')
        if not open_: b.prism(outline(g, 1), F-(h-4), F-h, 'slot')
        for i in range(nx):
            for j in range(ny): x = p[0]+(q[0]-p[0])*(i+.5)/nx; z = p[1]+(q[1]-p[1])*(j+.5)/ny; b.box(x-.32, x+.32, F-h+(1 if not open_ else 0), F, z-.32, z+.32, pin)
    b = B()
    for a in ((238, 922, 274, 940, 5, 2), (296, 924, 330, 940, 5, 2), (346, 928, 376, 940, 4, 1), (390, 928, 420, 940, 4, 1), (432, 928, 460, 940, 4, 1), (472, 924, 502, 940, 4, 2), (698, 924, 728, 942, 4, 1), (732, 924, 762, 942, 4, 1), (770, 922, 846, 940, 10, 2), (662, 118, 692, 134, 4, 1), (698, 118, 728, 134, 4, 1), (786, 118, 818, 132, 5, 1), (838, 152, 848, 184, 1, 5), (838, 192, 848, 224, 1, 5), (838, 864, 850, 890, 1, 3)): header(b, *a)
    for a in ((514, 918, 556, 944, 5, 2), (566, 918, 608, 944, 5, 2), (634, 918, 690, 944, 8, 2)): header(b, *a, 9, False)
    c.part('Printed circuit board', 'Fan, RGB and front-panel headers', b, 0, 'Small headers for the case buttons, fans and lights.')
    def power(b, x0, y0, x1, y1, nx, ny):
        p, q = P(x0, y1), P(x1, y0); b.box(p[0], q[0], F-13, F, p[1], q[1], 'slot'); w, h = (q[0]-p[0])/nx, (q[1]-p[1])/ny
        for i in range(nx):
            for j in range(ny): x, z = p[0]+w*(i+.5), p[1]+h*(j+.5); b.prism(cham(x-w*.4, z-h*.4, x+w*.4, z+h*.4, .5), F-13, F-13.1, 'black'); b.box(x-.6, x+.6, F-13.2, F-13, z-.6, z+.6, 'gold')
    b = B(); power(b, 823, 284, 852, 437, 2, 12); q0, q1 = P(852, 437), P(852, 284); zm = (q0[1]+q1[1])/2; b.box(q0[0], q0[0]+1.5, F-12, F-7.4, zm-9, zm+9, 'white2'); b.box(q0[0], q0[0]+2.6, F-9.6, F-8, zm-9, zm+9, 'white2')
    for i in range(13): zc = q0[1]+(q1[1]-q0[1])*i/12; b.box(q0[0], q0[0]+.35, F-7, F-.2, zc-.35, zc+.35, 'white2')
    for y in (152, 192):
        a, e = P(0, y+32)[1], P(0, y)[1]; X = P(848, 0)[0]; b.box(X, X+1.4, F-9.6, F-.2, a+1.5, e-1.5, 'white2'); b.box(X+1.4, X+1.5, F-7, F-3, a+3.4, e-3.4, 'cav')
    c.part('Printed circuit board', '24-pin power connector', b, .2, 'The main feed from the power supply.')
    b = B(); power(b, 298, 109, 338, 138, 3, 2); power(b, 343, 109, 396, 138, 4, 2); c.part('Printed circuit board', 'CPU power connectors', b, .2, 'Dedicated 12-volt inputs for the processor.')
    # the edge that faces the front glass, laid out as in the assembled front photo
    EX = P(862, 0)[0]; zz = lambda y: P(0, y)[1]
    def edge_pins(b, y0, y1, n, x0=828, h=12.6):
        a, e = zz(y1), zz(y0); X = P(x0, 0)[0]; bo = rect(F-h, a, F, e); ca = rect(F-h+1.3, a+1.3, F-1.2, e-1.3); b.prism(bo, X, EX-5, 'slot', 'x'); b.prism(bo.difference(ca).difference(rect(F-h-1, (a+e)/2-2.2, F-h+2, (a+e)/2+2.2)), EX-5, EX, 'slot', 'x'); b.prism(ca, EX-5, EX-4.9, 'cav', 'x')
        for i in range(n):
            for j in range(2): y = F-h/2+(j-.5)*3.6; z = a+2.6+(e-a-5.2)*i/(n-1); b.box(EX-5, EX-.8, y-.42, y+.42, z-.42, z+.42, 'steel')
    b = B()
    for y0, y1 in ((452, 488), (506, 544)):
        a, e = zz(y1), zz(y0); X0, X1 = P(828, 0)[0], P(848, 0)[0]; b.box(X0, X1, F-10.5, F, a, e, 'slot'); b.box(X0+1.6, X1-1.6, F-10.55, F-10.4, a+1.6, e-1.6, 'black'); b.box(X0+3, X1-3, F-11, F-10.4, a+2.6, e-2.6, 'steel'); b.prism(outline(rect(F-8.6, a+2, F-2, e-2), .9), X1, X1+1, 'slot', 'x'); b.prism(rect(F-7.7, a+2.9, F-2.9, e-2.9), X1, X1+.1, 'cav', 'x')
    c.part('Printed circuit board', 'USB-C and internal headers', b, .2, 'Front-panel USB-C and a spare header.')
    b = B(); edge_pins(b, 604, 662, 9); c.part('Printed circuit board', 'Front USB 3 header', b, .15, 'Nineteen pins that feed the USB ports on the case.')
    b = B()
    for y0, y1 in ((667, 711), (713, 757), (759, 803)):
        a, e = zz(y1), zz(y0); X = P(824, 0)[0]; H = 14.2; bo = rect(F-H, a, F, e); cs = [rect(F-H+.9+k*6.7, a+1, F-H+.9+k*6.7+5.6, e-1) for k in (0, 1)]
        b.prism(bo, X, EX-4.5, 'slot', 'x'); b.prism(bo.difference(unary_union(cs)), EX-4.5, EX+.6, 'slot', 'x')
        for k, q in enumerate(cs):
            u = q.bounds; b.prism(q, EX-4.5, EX-4.4, 'cav', 'x'); b.prism(unary_union([rect(u[0]+2.6, u[1]+2.2, u[0]+3.9, u[3]-2.2), rect(u[0]+2.6, u[1]+2.2, u[2]-.2, u[1]+3.4)]), EX-4.5, EX+.1, 'slot', 'x'); b.box(EX-4.4, EX-.6, u[0]+2.35, u[0]+2.6, u[1]+3.4, u[3]-2.8, 'gold')
    c.part('Printed circuit board', 'SATA ports', b, .12, 'Six right-angle ports for storage drives, stacked in pairs.')
    b = B(); edge_pins(b, 808, 860, 8); c.part('Printed circuit board', 'Lower front-panel header', b, .15, 'Second pin header on the front edge, as in the assembled photo.')
    b = B(); pbox(b, 788, 536, 819, 590, 6, 'slot'); pbox(b, 794, 564, 816, 588, 4, 'white', 6); c.part('Printed circuit board', 'PCIe release button', b, .7, 'Press it to unlatch the graphics card.')
    # ---- socket
    b = B(); q = [P(457, 477), P(612, 274)]; so = rrect(q[0][0], q[0][1], q[1][0], q[1][1], 2); W = rrect(*P(480, 426), *P(588, 319), 2); 
    b.prism(so.difference(W.buffer(-3)), F, F-2.2, 'black'); w0, w1 = P(484, 422), P(584, 323); b.box(w0[0], w1[0], F-1.6, F, w0[1], w1[1], 'lga'); UVF['lga'] = lambda p, n: ((p[0]-w0[0])/(w1[0]-w0[0]), (p[2]-w0[1])/(w1[1]-w0[1]))
    c.part('CPU socket', 'Socket and contact field', b, .2, 'Spring contacts press against flat pads under the processor.')
    b = B(); lp = poly(T([(462, 300), (480, 280), (528, 280), (534, 290), (548, 290), (554, 280), (590, 280), (608, 300), (608, 452), (592, 470), (566, 470), (556, 456), (516, 456), (506, 470), (478, 470), (462, 452)])); b.prism(lp.difference(W), F-3.2, F-4.6, 'steel'); b.prism(outline(W.buffer(4), 1.4), F-4.6, F-5.1, 'steel'); c.part('CPU socket', 'Load plate', b, .5, 'Folds down and clamps the processor with even pressure.')
    b = B()
    for x, y in ((474, 291), (592, 291), (474, 456), (592, 456)): screw(b, P(x, y)[0], F-4.6, P(x, y)[1], 3)
    c.part('CPU socket', 'Socket screws', b, 0)
    c.tube('CPU socket', 'Lever', [(x, F-4, z) for x, z in T([(500, 466), (520, 452), (556, 452), (572, 474), (606, 476), (615, 466), (615, 330), (632, 302), (626, 288)])], .75, 'steel', 'Locks the load plate.')
    for p in c.objs[-1].data.splines[0].bezier_points: p.handle_left_type = p.handle_right_type = 'VECTOR'
    b = B()
    for y, sg in ((248, 1), (497, -1)):
        g = unary_union([poly(T([(458, y-9), (606, y-9), (606, y+9), (458, y+9)])), circ(*P(458, y), 5), circ(*P(606, y), 5), poly(T([(518, y-sg*18), (546, y-sg*18), (552, y+sg*14), (510, y+sg*14)]))]); b.prism(g, F-3, F-8, 'white2')
        for x in (458, 606): b.cyl((P(x, y)[0], F, P(x, y)[1]), 3.4, -3, 'white2', n=24); screw(b, P(x, y)[0], F-8, P(x, y)[1], 2.8)
    c.part('CPU socket', 'Cooler mounting rails', b, .8, 'The liquid cooler clamps onto these.')
    # ---- slots
    b, l = B(), B()
    for x in (690, 716, 742, 768):
        for y0, y1 in ((186, 374), (380, 548)): p, q = P(x-8.5, y1), P(x+8.5, y0); xc = (p[0]+q[0])/2; g = rect(p[0], p[1], q[0], q[1]).difference(rect(xc-1, p[1]+1.5, xc+1, q[1]-1.5)); b.prism(g, F-2, F-8.4, 'slot'); b.box(p[0], q[0], F-2, F, p[1], q[1], 'slot'); 
        for y0, y1 in ((186, 374), (380, 548)):
            z1, z0 = P(0, y0+6)[1], P(0, y1-6)[1]; n = 60
            for i in range(n): z = z0+(z1-z0)*i/n; b.box(P(x, 0)[0]-1.7, P(x, 0)[0]-1, F-8.46, F-8.4, z, z+.6, 'gold'); b.box(P(x, 0)[0]+1, P(x, 0)[0]+1.7, F-8.46, F-8.4, z, z+.6, 'gold')
        pbox(l, x-9.5, 546, x+9.5, 568, 13, 'slot'); pbox(l, x-6, 550, x+6, 560, 1.4, 'pad', 13); pbox(l, x-9.5, 166, x+9.5, 188, 11, 'slot')
    c.part('Memory and PCIe slots', 'DDR5 memory slots', b, 0, 'Four slots, two channels.'); c.part('Memory and PCIe slots', 'Memory latches', l, .5, 'One-sided latches, so the graphics card does not block them.')
    b, l = B(), B()
    for y0, y1, m in ((605, 633, 'steel'), (770, 795, 'slot'), (880, 906, 'slot')):
        p, q = P(303, y1), P(548, y0); zc = (p[1]+q[1])/2; xk = P(343, 0)[0]
        g = rect(p[0], p[1], q[0], q[1]).difference(unary_union([rect(p[0]+1.5, zc-1, xk-.8, zc+1), rect(xk+.8, zc-1, q[0]-1.5, zc+1)])); b.prism(g, F-2, F-11, 'slot'); b.box(p[0], q[0], F-2, F, p[1], q[1], 'slot')
        if m == 'steel': b.prism(outline(rect(p[0], p[1], q[0], q[1]).buffer(.5, join_style=2), .5), F-1, F-10.6, 'steel')
        n = 82
        for i in range(n):
            x = p[0]+1.8+(q[0]-p[0]-3.6)*i/n
            if abs(x-xk) > 1.4: b.box(x, x+.5, F-11.06, F-11, zc+1.05, zc+1.9, 'gold'); b.box(x, x+.5, F-11.06, F-11, zc-1.9, zc-1.05, 'gold')
        yc = (y0+y1)/2; pbox(l, 548, yc-5, 575, yc+5, 9, 'slot'); l.prism(poly(T([(560, yc-14), (574, yc-14), (580, yc-19), (597, yc-19), (597, yc+18), (560, yc+18), (560, yc+8), (574, yc+8), (574, yc-6), (560, yc-6)])), F-2, F-13, 'slot')
    c.part('Memory and PCIe slots', 'PCIe slots', b, 0, 'The top slot is steel-reinforced to carry a heavy graphics card.'); c.part('Memory and PCIe slots', 'PCIe latches', l, .4, 'Lock the card in place.')
    # ---- M.2 and chipset covers
    def cover(name, pts, h0, h1, bands, note, screws=(), m='brush', shards=()):
        g = poly(T(pts)); b = B(); b.prism(g, F-h0, F-h1, m); ob = c.part('M.2 and chipset covers', name, b, .8, note); d = B(); f = F-h1
        for w, x, k in bands:
            z1, z0 = g.bounds[3]+3, g.bounds[1]-3; L = (z1-z0); X = P(x, 0)[0]; d.prism(line([(X-L*.42, z1), (X+L*.42, z0)], w).intersection(g.buffer(-.7)), f, f-.12, k)
        for s in shards: d.prism(poly(T(s)).intersection(g.buffer(-.7)), f, f-.14, 'white')
        for x, y in screws: d.prism(circ(*P(x, y), 3.4, 24), f, f-.1, 'grey'); screw(d, P(x, y)[0], f, P(x, y)[1], 2.5)
        if d.v: c.part('M.2 and chipset covers', name+' trim', d, 0)
    cover('M.2 heatsink A', [(275, 537), (608, 537), (620, 549), (620, 597), (275, 597)], 4, 13, [(1.6, 352, 'silver'), (1.6, 366, 'silver'), (1.6, 380, 'silver'), (9, 408, 'white')], 'Cools the fastest SSD slot. No drive is shown because the references do not include one.', [(288, 566), (594, 551)], 'brush', [[(424, 541), (470, 541), (506, 584), (462, 584)]])
    cover('M.2 heatsink B', [(275, 643), (619, 643), (619, 760), (275, 760)], 4, 12, [(2, 440, 'silver'), (11, 470, 'white'), (2.5, 512, 'white')], 'Cools the second and third SSD slots.', [(288, 729), (604, 669)], 'brush', [[(530, 645), (548, 645), (619, 706), (619, 722), (596, 712)]])
    cover('Chipset heatsink', [(622, 605), (764, 605), (817, 668), (817, 805), (622, 805)], 4, 13, [(2.4, 762, 'silver'), (2.4, 776, 'silver'), (1.2, 748, 'ridge')], 'Cools the chipset, the traffic controller for USB, SATA and extra PCIe lanes.', (), 'white', [])
    d = B(); f = F-13; d.prism(poly(T([(622, 706), (690, 722), (746, 754), (690, 738), (622, 727)])), f, f-.14, 'pad'); c.part('M.2 and chipset covers', 'Chipset accent', d, 0)
    cover('M.2 heatsink C', [(275, 808), (817, 808), (817, 868), (275, 868)], 4, 11, [(2.2, 402, 'silver'), (2.2, 420, 'silver'), (12, 690, 'white'), (2.4, 724, 'silver')], 'Cools the lower SSD slots.', [(288, 837), (799, 837)], 'brush', [[(652, 810), (690, 810), (742, 850), (736, 850)]])
    b = B(); q0 = poly(T([(740, 570), (786, 570), (786, 600), (819, 600), (819, 640), (806, 640), (764, 606), (740, 606)])); b.prism(q0, F-2, F-9, 'white2'); c.part('M.2 and chipset covers', 'Chipset corner cover', b, .6)
    b = B()
    for y in (551, 700, 838): pbox(b, 280, y-14, 292, y+14, 3.6, 'black'); pbox(b, 300, y-14, 420, y+14, .8, 'tpad')
    c.part('Memory and PCIe slots', 'M.2 sockets', b, .1, 'SSD sockets hidden under the heatsinks. Illustrative.')
    # ---- VRM heatsinks
    b = B(); z = lambda y: P(0, y)[1]
    top = poly(T([(338, 143), (668, 143), (668, 186), (650, 198), (404, 212), (390, 200)])); b.prism(top, F-4, F-27, 'brush')
    b.prism(poly(T([(400, 100), (596, 100), (640, 142), (400, 142)])), F-8, F-33, 'white')
    for k in range(4): b.prism(poly(T([(404, 200+k*3.2), (650-k*2, 188+k*3.2), (650-k*2, 189.4+k*3.2), (404, 201.4+k*3.2)])), F-5, F-24+k*4, 'grey')
    c.part('VRM heatsinks', 'Top VRM heatsink', b, .7, 'Cools the power stages along the top edge.')
    b = B(); b.prism(poly(T([(300, 160), (326, 148), (393, 213), (393, 530), (300, 530)])), F-4, F-31, 'brush')
    for k in range(3): b.prism(poly(T([(376+k*7, 200+k*7), (380+k*7, 204+k*7), (380+k*7, 528), (376+k*7, 528)])), F-31, F-31.3, 'ridge')
    c.part('VRM heatsinks', 'Left VRM heatsink', b, .7, 'Cools the power stages between the ports and the CPU.')
    b = B()
    for x in (545, 560, 584): b.prism(line(T([(x, 100), (x+72, 186)]), 1.5).intersection(poly(T([(400, 100), (596, 100), (640, 142), (400, 142)]))), F-33, F-33.1, 'grey'); b.prism(line(T([(x, 100), (x+72, 186)]), 1.5).intersection(poly(T([(338, 145), (666, 145), (666, 184), (650, 196), (404, 208)]))), F-27, F-27.1, 'grey')
    for y in (430, 446, 468): b.prism(line(T([(302, y), (362, y+72)]), 1.6), F-31, F-31.12, 'grey')
    c.part('VRM heatsinks', 'VRM accent lines', b, 0)
    b = B(); b.box(P(400, 0)[0], P(655, 0)[0], F-3.6, F, z(212), z(150), 'grey'); b.box(P(330, 0)[0], P(392, 0)[0], F-3.6, F, z(525), z(225), 'grey'); c.part('Printed circuit board', 'Power stages and chokes', b, .3, 'Converts 12 volts to the low voltage the CPU uses. Shown as one block because the heatsink hides the real layout.')
    # ---- IO cover and rear IO
    b = B(); cv = poly(T([(173, 90), (224, 90), (299, 178), (299, 530), (173, 530)])); b.prism(cv, F-42, F-46, 'white'); c.part('IO cover', 'IO cover', b, 1.4, 'Hides the port housings and carries the light strip.', seg=3)
    b = B(); x0 = P(173, 0)[0]; b.prism(outline(cv, 2).difference(rect(x0-3, z(530)+2, x0+4, z(90)-2)), F-6, F-43, 'white'); c.part('IO cover', 'IO cover walls', b, .3)
    b = B(); f = F-46; b.prism(poly(T([(176, 396), (196, 410), (290, 510), (290, 526), (176, 526)])), f, f-.12, 'brush'); b.prism(poly(T([(222, 280), (296, 200), (296, 340), (290, 430)])).intersection(cv.buffer(-1.5)), f, f-.1, 'pad'); b.prism(line(T([(178, 392), (294, 500)]), .7), f, f-.2, 'ridge'); c.part('IO cover', 'IO cover trim', b, 0)
    b = B(); st = line(T([(179, 146), (287, 492)]), 4, 1); b.prism(st, F-45.9, F-46.5, 'rgbstrip'); c.part('IO cover', 'RGB light strip', b, .15, 'Diffused RGB strip.'); UVF['rgbstrip'] = None
    me = c.objs[-1].data; o = c.objs[-1].location
    for lp in me.loops: me.uv_layers[0].data[lp.index].uv = (.5, ((me.vertices[lp.vertex_index].co.z+o.z)/U-z(494))/(z(144)-z(494)))
    PX = P(170, 0)[0]; ZT, ZB = z(85), z(546); L = 163.0
    IO = lambda x, y: ((y-598)*.3535-.0, ZT-(x-54)*(ZT-ZB)/(512-54))          # reference IO view: x runs down the board, y runs into it
    def YZ(x0, y0, x1, y1): a, q = IO(x0, y0), IO(x1, y1); return rect(min(a[0], q[0]), min(a[1], q[1]), max(a[0], q[0]), max(a[1], q[1]))
    usb = [(100, 481, 144, 500, 'black'), (100, 507, 144, 526, 'black'), (100, 533, 144, 552, 'black'), (100, 559, 144, 578, 'black'), (169, 530, 214, 551, 'black'), (239, 530, 283, 551, 'black'), (309, 533, 353, 552, 'black'), (309, 559, 353, 578, 'black')]
    tc = [(173, 562, 212, 580), (242, 562, 280, 580)]; lan = (307, 489, 356, 527); cyl = [(440, 494), (476, 494), (440, 528), (476, 528), (476, 562)]; ant = [(394, 493), (394, 561)]; opt = (424, 548, 455, 578)
    for k_, n_, c_, r_ in (('goldb', 'Gold plated thread', (255, 206, 116), .22),): mat(k_, n_, c_, 1, r_)
    mat('port', 'Bright port metal', (232, 232, 234), .45, .3); mat('leda', 'LAN lamp amber', (255, 176, 60), 0, .4, emit=.9); mat('ledg', 'LAN lamp green', (90, 230, 110), 0, .4, emit=.7); mat('ptfe', 'Antenna insulator', (240, 232, 214), 0, .45)
    hol = unary_union([YZ(*u[:4]) for u in usb]+[YZ(*t) for t in tc]+[YZ(*lan), YZ(*opt)]+[circ(*IO(*q), 4.3, 32) for q in cyl]+[circ(*IO(*q), 3.4, 32) for q in ant]); plate = YZ(56, 458, 512, 598)
    b = B(); b.prism(plate.difference(hol), PX-.8, PX, 'white', 'x'); b.prism(outline(plate.buffer(.8, join_style=2), 1), PX-1.1, PX+2, 'steel', 'x'); c.part('IO cover', 'Rear IO shield', b, 0, 'Pre-fitted shield around the rear ports.')
    def shell(b, g, t, x1): b.prism(outline(g, t), PX-1.3, x1, 'port', 'x')
    b = B()
    for u in usb:                                   # steel shell, dark lining, white tongue with four spring contacts under it
        g = YZ(*u[:4]); q = g.bounds; shell(b, g, .75, PX+14); b.prism(outline(g.buffer(-.75, join_style=2), .3), PX-.4, PX+12, 'black', 'x'); b.prism(g.buffer(-.7, join_style=2), PX+11, PX+14, 'black', 'x'); w = q[2]-q[0]
        b.box(PX-.5, PX+11, q[0]+w*.24, q[0]+w*.5, q[1]+2, q[3]-2, 'white2'); b.box(PX, PX+11, q[0]+w*.5, q[0]+w*.62, q[1]+2, q[3]-2, 'dark')
        for i in range(4): zc = q[1]+(q[3]-q[1])*(.2+.2*i); b.box(PX-.2, PX+10, q[0]+w*.6, q[0]+w*.7, zc-.55, zc+.55, 'nickel')
    c.part('Printed circuit board', 'USB-A ports', b, 0, 'Eight full-size USB ports.')
    b = B()
    for t in tc:
        g = YZ(*t); y0, z0, y1, z1 = g.bounds; o_ = rrect(y0+1.3, z0+2, y1-1.3, z1-2, 1.7); b.prism(g.difference(o_), PX-.9, PX, 'port', 'x'); b.prism(outline(o_, .5), PX-1.3, PX+9, 'port', 'x'); b.prism(o_, PX+6.5, PX+9, 'black', 'x'); b.box(PX-.2, PX+7, (y0+y1)/2-.4, (y0+y1)/2+.4, z0+3.6, z1-3.6, 'dark')
        for s_ in (-1, 1):
            for i in range(8): zc = (z0+z1)/2+(i-3.5)*.85; b.box(PX+.2, PX+6, (y0+y1)/2+s_*.45-.06, (y0+y1)/2+s_*.45+.06, zc-.2, zc+.2, 'goldb')
    c.part('Printed circuit board', 'USB-C ports', b, 0, 'Two small reversible ports for fast drives and phones.')
    b = B(); g = YZ(*lan); q = g.bounds; h_ = q[2]-q[0]; w = q[3]-q[1]; shell(b, g, .9, PX+18); zc = (q[1]+q[3])/2
    mouth = unary_union([rect(q[0]+h_*.3, q[1]+1.7, q[2]-1.1, q[3]-1.7), rect(q[0]+h_*.13, zc-w*.19, q[0]+h_*.32, zc+w*.19)]); b.prism(g.buffer(-.8, join_style=2).difference(mouth), PX-.7, PX+13, 'port', 'x'); b.prism(outline(mouth, .35), PX-.75, PX+13, 'black', 'x'); b.prism(mouth, PX+12, PX+18, 'black', 'x')
    for s_, m_ in ((-1, 'leda'), (1, 'ledg')): b.prism(rect(q[0]+1.3, zc+s_*w*.34-1.6, q[0]+3.3, zc+s_*w*.34+1.6), PX-.95, PX-.6, m_, 'x')
    for i in range(8): zz = zc+(i-3.5)*1.05; b.box(PX+1, PX+12, q[2]-h_*.42, q[2]-h_*.38, zz-.28, zz+.28, 'goldb'); b.box(PX+.6, PX+1, q[2]-h_*.42, q[2]-h_*.16, zz-.28, zz+.28, 'goldb')
    c.part('Printed circuit board', 'Network port', b, 0, 'Wired network. The two small lamps show the link and its activity.')
    b = B()
    for p in ant:
        y, zz = IO(*p); b.cyl((PX-.8, y, zz), 4.6, -1.6, 'goldb', 'x', 6)
        for i in range(8): b.cyl((PX-2.4-i*.8, y, zz), 3.25, -.4, 'goldb', 'x', 36, 3.0); b.cyl((PX-2.8-i*.8, y, zz), 3.0, -.4, 'goldb', 'x', 36, 3.25)
        b.cyl((PX+4, y, zz), 3., -12.6, 'goldb', 'x', 36); b.cyl((PX-8.6, y, zz), 2.3, -.35, 'ptfe', 'x', 28); b.cyl((PX-8.9, y, zz), .6, -.5, 'goldb', 'x', 16)
    c.part('Printed circuit board', 'Wi-Fi antenna posts', b, 0, 'Threaded gold posts for the Wi-Fi antennas.')
    b = B()
    for p in cyl: y, zz = IO(*p); b.prism(circ(y, zz, 4.25, 40).difference(circ(y, zz, 3.95, 40)), PX-.7, PX+2, 'black', 'x'); b.prism(circ(y, zz, 3.95, 40).difference(circ(y, zz, 2.1, 32)), PX-1.6, PX+12, 'port', 'x'); b.prism(circ(y, zz, 2.2, 32), PX+9, PX+12, 'black', 'x'); b.prism(circ(y, zz, 2.15, 32).difference(circ(y, zz, 1.8, 32)), PX-1.2, PX+9, 'black', 'x')
    g = YZ(*opt); q = g.bounds; b.prism(outline(g, 1.7), PX-1.2, PX+10, 'black', 'x'); b.prism(g.buffer(-1.6), PX+1, PX+10, 'black', 'x'); b.prism(cham(q[0]+2.6, q[1]+2.6, q[2]-2., q[3]-2.6, .9), PX-.4, PX+1, 'fin', 'x'); c.part('Printed circuit board', 'Audio jacks and optical out', b, 0, 'Five 3.5 mm jacks and an optical digital output behind a small flap.')
    b = B(); b.prism(poly(T([(192, 548), (272, 548), (200, 620), (192, 620)])).difference(circ(*P(217, 568), 3, 20)), F-6, F-9, 'white2'); c.part('IO cover', 'Corner brace', b, .5)
    # ---- rear
    K = lambda p: tr(p, 555, 528, S, -1); b = B()   # rear view pixels at 1024
    k2 = lambda p: [(-(x-1744.5)*244/457, (361.5-y)*305/572) for x, y in p]; g = poly(k2([(1685, 160), (1792, 160), (1800, 168), (1800, 345), (1792, 353), (1685, 353), (1677, 345), (1677, 168)])); a = k2([(1712, 230), (1764, 282)])
    slots = [line(k2(q), 3.6, 1) for q in ([(1747, 190), (1747, 208)], [(1729, 302), (1729, 322)], [(1777, 210), (1777, 222)], [(1699, 292), (1699, 304)])]+[circ(*k2([q])[0], 2, 16) for q in ((1726, 213), (1749, 298), (1775, 186), (1700, 326))]
    b.prism(g.difference(rrect(a[1][0], a[1][1], a[0][0], a[0][1], 3)).difference(unary_union(slots)), .8, 2.8, 'nickel')
    for p in k2([(1688, 172), (1789, 172), (1688, 341), (1789, 341)]): b.cyl((p[0], 2.8, p[1]), 3, .8, 'steel', n=24); b.cyl((p[0], 3.6, p[1]), 1.6, .05, 'dark', n=16)
    c.part('Socket backplate', 'Socket backplate', b, .4, 'Steel plate behind the CPU. It stops the board bending under cooler pressure.')
    return c

# ================================================================= case
TRAY_X = 39.0; FAN_X = 92.0           # motherboard tray, and the recessed side-fan bracket
def build_case():
    c = Comp('CASE', 'Panoramic white case'); W, D = 142.5, 210.0; Z0, Z1 = 16.0, 400.0; OZ = 200.0     # built on world axes, Z shifted so the origin is the centre
    z = lambda v: v-OZ
    c.group('Left glass', (-190, 0, 0), .0, .5); c.group('Front glass', (0, -170, 0), .1, .6); c.group('Top panel', (0, 0, 130), .2, .7); c.group('Right panel', (150, 0, 0), .3, .8); c.group('Chassis', (0, 0, 0)); c.group('Rear panel', (0, 110, 0), .45, .95); c.group('Motherboard tray', (0, 0, 0)); c.group('Base and feet', (0, 0, -80), .5, 1.)
    # glass
    pane = rect(-D, z(Z0+1), D-1, z(Z1-1)); clear = rect(-D+.0, z(41), D-25, z(375)); b = B(); b.prism(pane, -W, -W+3.6, 'glass', 'x'); c.part('Left glass', 'Side glass', b, .3, 'Tempered glass. With the front pane it forms the wrap-around view, with no corner pillar.')
    b = B(); b.prism(pane.difference(clear.union(rect(-D-1, z(41), -D+1, z(375)))), -W+3.65, -W+4.1, 'white', 'x'); c.part('Left glass', 'Side glass painted border', b, 0, 'Paint on the inside of the glass hides the frame.')
    pane = rect(-W+4.2, z(Z0+1), W, z(Z1-1)); clear = rect(-W+4.1, z(41), W-46, z(375)); b = B(); b.prism(pane, -D, -D+3.6, 'glass'); c.part('Front glass', 'Front glass', b, .3, 'Tempered glass front.')
    b = B(); b.prism(pane.difference(clear), -D+3.65, -D+4.1, 'white'); c.part('Front glass', 'Front glass painted border', b, 0)
    for g, nm, pl, a, ax in (('Left glass', 'Side', rect(-D+.3, z(Z0+1.3), D-1.3, z(Z1-1.3)), -W, 'x'), ('Front glass', 'Front', rect(-W+4.5, z(Z0+1.3), W-.3, z(Z1-1.3)), -D, 'y')): b = B(); b.prism(outline(pl.buffer(.4, join_style=2), .8), a+.4, a+3.2, 'glassedge', ax); c.part(g, nm+' glass polished edge', b, 0, 'Ground and polished edge. Tempered glass looks faintly green from the side.')
    # top panel (XY). Front of the case is -Y; the controls sit front right
    mo = rrect(-113, -190, 30, 178, 5); io = rrect(105, -190, 128, -72, 4); b = B(); b.prism(rect(-W, -D, W, D).difference(mo), z(Z1-2), z(Z1), 'white', 'z'); b.prism(outline(rect(-W, -D+4.2, W, D), 1.4).difference(rect(-W-1, -300, -W+4.3, 300)), z(Z1-14), z(Z1-2), 'white', 'z'); c.part('Top panel', 'Top panel', b, .5, 'Lifts off to reach the radiator.')
    b = B(); b.prism(mo.buffer(-.1), z(Z1-1), z(Z1-1)+.01, 'mesh', 'z'); b.f = b.f[1:2] if False else b.f; c.part('Top panel', 'Top dust filter', b, 0, 'Fine mesh. The holes are drawn with a transparent texture.')
    b = B(); b.prism(outline(mo.buffer(1.2), 1.2), z(Z1), z(Z1)+.4, 'ridge', 'z'); b.prism(outline(io, .7), z(Z1), z(Z1)+.3, 'ridge', 'z'); c.part('Top panel', 'Top trim lines', b, 0)
    b = B(); x = 116.5; t = z(Z1); b.cyl((x, -174, t), 7.6, 1.2, 'nickel', 'z', 48); b.cyl((x, -174, t+1.2), 5.8, .3, 'steel', 'z', 48); b.cyl((x, -154, t), 3, .7, 'white2', 'z', 28)
    for y in (-138, -127): b.prism(circ(x, y, 2.9, 28).difference(circ(x, y, 1.7, 24)), t, t+.35, 'nickel', 'z'); b.prism(circ(x, y, 1.7, 24), t, t+.05, 'black', 'z')
    for y, m in ((-114, 'black'), (-101, 'black'), (-84, 'usb')): b.prism(outline(rect(x-6.6, y-2.9, x+6.6, y+2.9), .5), t, t+.35, 'steel', 'z'); b.prism(rect(x-6.1, y-2.4, x+6.1, y+2.4), t, t+.05, 'black', 'z'); b.prism(rect(x-5, y-.4, x+5, y+1.6), t, t+.2, m, 'z')
    c.part('Top panel', 'Front IO: power, audio, USB', b, .1, 'Power, reset, two audio jacks, two USB-A ports and one faster blue USB port.')
    # right panel, YZ
    pn = rect(-D+.6, z(Z0+1), D-.6, z(Z1-2.4)); ms = [rect(-176, z(51), -52, z(369)), rect(52, z(51), 177, z(369))]; b = B(); b.prism(pn.difference(unary_union(ms)), W-1.6, W, 'white', 'x'); b.prism(outline(pn, 1.4), W-9, W-1.6, 'white', 'x'); c.part('Right panel', 'Right panel', b, .5, 'Steel panel over the cable chamber.')
    b = B(); [b.prism(q, W-1, W-.99, 'mesh', 'x') for q in ms]; c.part('Right panel', 'Side mesh', b, 0, 'Lets the hidden chamber breathe.')
    # rear panel, traced from the back view
    s = 285/658; R = lambda p: [(142.5-(x-177)*s, z(400-(y-57)*.4325)) for x, y in p]
    def rb(x0, y0, x1, y1, r=0): a, q = R([(x0, y1), (x1, y0)]); return rrect(q[0], a[1], a[0], q[1], r) if r else rect(q[0], a[1], a[0], q[1])
    full = rect(-W+5, z(Z0+2), W-2, z(Z1-3)); iox = rect(-13.5, z(182), 34, z(339.5)); psu = poly(R([(243, 582), (366, 582), (366, 598), (382, 598), (382, 858), (366, 858), (366, 877), (243, 877), (243, 860), (221, 860), (221, 600), (243, 600)])); q = 5.66
    g1 = R([(224.5, 526)])[0]; g2 = R([(433, 177)])[0]; per = [(13, 31, *R([(224.5, 526)])[0]), ]
    def grid(b, x0, y0, x1, y1, skip=None):
        a, e = R([(x1, y1)])[0], R([(x0, y0)])[0]; nx, nz = round((e[0]-a[0])/q), round((e[1]-a[1])/q); b.perf(a[0], a[1], nx, nz, q, 2.05, D-1.4, D-.4, 'white', skip=skip); return rect(a[0], a[1], a[0]+nx*q, a[1]+nz*q)
    b = B(); hs = [grid(b, 224, 118, 394, 524), grid(b, 434, 126, 782, 177)]; fx, fz = R([(684, 344)])[0]; n = 17; plus = lambda x, zz: abs(x-fx) > 6*q and abs(zz-fz) > 5*q
    b.perf(fx-n/2*q, fz-9*q, n, 18, q, 2.05, D-1.4, D-.4, 'white', skip=plus); fanh = unary_union([rect(fx-n/2*q, fz-5*q, fx+n/2*q, fz+5*q), rect(fx-6.5*q, fz-9*q, fx+6.5*q, fz+9*q)])
    sk = unary_union([rect(fx-n/2*q, fz-5*q, fx+n/2*q, fz+5*q), rect(fx-6.5*q, fz-9*q, fx+6.5*q, fz+9*q)])
    SZ = [z(31+305-(620+3.7*0-108)*.3631-0-20.32*(i-1)) for i in range(7)]            # slot centres, aligned with the motherboard PCIe slots
    sx0, sx1 = -76.0, 19.0; slot = unary_union([rect(sx0, v-8, sx1, v+8) for v in SZ])
    sl = unary_union([line([(sx*52.5+fx, fz+sz*52.5-6), (sx*52.5+fx, fz+sz*52.5+6)], 5, 1) for sx in (-1, 1) for sz in (-1, 1)])
    # keep only whole tiles in the fan grille
    b.v, b.f, b.m, b.k = [], [], [], []; hs = [grid(b, 224, 118, 394, 524), grid(b, 434, 126, 782, 177)]
    keepf = lambda x, zz: not sk.contains(Point(x, zz)); b.perf(fx-n/2*q, fz-9*q, n, 18, q, 2.05, D-1.4, D-.4, 'white', skip=keepf)
    tiles = unary_union([rect(fx-n/2*q+i*q, fz-9*q+j*q, fx-n/2*q+(i+1)*q, fz-9*q+(j+1)*q).buffer(1e-4) for i in range(n) for j in range(18) if not keepf(fx-n/2*q+(i+.5)*q, fz-9*q+(j+.5)*q)]).buffer(-1e-4, join_style=2)
    sl = sl.difference(tiles.buffer(.6)); b.prism(full.difference(unary_union(hs+[tiles, iox, psu, slot, sl])), D-1.4, D-.4, 'white'); c.part('Rear panel', 'Rear panel', b, 0, 'Steel back wall. Every round hole is real geometry.')
    b = B()
    for i, v in enumerate(SZ): 
        b.perf(sx0+6, v-5.66, 15, 2, 5.4, 1.8, D-.6, D+.2, 'white'); g = rect(sx0+2, v-8.8, sx1-1, v+8.8).difference(rect(sx0+6, v-5.66, sx0+6+81, v-5.66+10.8)); b.prism(g, D-.6, D+.2, 'white'); b.box(sx1-3, sx1+1, D-.4, D+1.2, v-6, v+6, 'white')
    c.part('Rear panel', 'Expansion slot covers', b, 0, 'Seven covers. The graphics card takes the place of two of them.'); cov = c.objs[-1]; cov['slots'] = 1
    b = B(); emb = [rb(422, 121, 798, 183, 3), sk.buffer(6, join_style=1), rb(210, 566, 396, 890, 4), rb(434, 570, 684, 892, 4), rb(746, 494, 800, 892, 5)]
    for g in emb: b.prism(outline(g, 1).difference(unary_union([sl.buffer(1), iox, slot.buffer(1)])), D-.4, D+.35, 'ridge')
    c.part('Rear panel', 'Pressed ridges', b, 0, 'Raised lines that stiffen thin steel.')
    b = B(); b.box(*sorted((R([(682, 0)])[0][0], R([(746, 0)])[0][0])), D-.4, D+1, R([(0, 884)])[0][1], R([(0, 548)])[0][1], 'white'); b.box(*sorted((R([(683, 0)])[0][0], R([(691, 0)])[0][0])), D, D+8, R([(0, 884)])[0][1], R([(0, 556)])[0][1], 'white'); b.box(*sorted((R([(694, 0)])[0][0], R([(722, 0)])[0][0])), D+1, D+2.2, R([(0, 878)])[0][1], R([(0, 564)])[0][1], 'white2')
    p = R([(735, 723)])[0]; b.cyl((p[0], D+1, p[1]), 4.6, 5, 'white', n=24); b.box(-28, 32, D-.4, D+7, z(393), z(397), 'white') if False else None
    c.part('Rear panel', 'Slot screw cover', b, .4, 'Slides away to reach the slot screws.')
    b = B()
    for p in R([(242, 73), (770, 73), (417, 211), (417, 555), (417, 861), (242, 929), (506, 929), (770, 929)]): screw(b, p[0], D-.4, p[1], 2.4, 'steel', 'y', 1)
    for p in R([(232, 591), (374, 590), (232, 868), (374, 868)]): screw(b, p[0], D-.4, p[1], 2.9, 'steel', 'y', 1)      # power supply screws
    for p in R([(197, 107), (197, 896)]): b.cyl((p[0], D-.4, p[1]), 4.6, 5, 'white', n=28); b.prism(unary_union([rect(p[0]-3, p[1]-.5, p[0]+3, p[1]+.5), rect(p[0]-.5, p[1]-3, p[0]+.5, p[1]+3)]), D+4.6, D+4.7, 'grey')
    a, e = R([(432, 84)])[0], R([(580, 68)])[0]; b.box(e[0], a[0], D-.4, D+5, a[1], e[1], 'white'); a, e = R([(190, 606)])[0], R([(208, 394)])[0]; b.box(e[0], a[0], D-.4, D+5, a[1], e[1], 'white'); c.part('Rear panel', 'Screws and pull tabs', b, .4, 'Thumbscrews and tabs for tool-free access.')
    # tray, traced from the left view: image x -> Y, image y -> Z
    Y = lambda p: [(206-(x-240)*.707, z(397-(y-240)*.681)) for x, y in p]
    def yb(x0, y0, x1, y1, r=3): a, e = Y([(x0, y1), (x1, y0)]); return rrect(e[0], a[1], a[0], e[1], r)
    tray = rect(-44, z(20), 208, z(396)); cut = [yb(279, 355, 497, 549, 5), yb(296, 268, 364, 298), yb(478, 268, 547, 298), yb(296, 315, 371, 342), yb(389, 315, 462, 342), yb(480, 315, 546, 342), yb(555, 351, 581, 548), yb(555, 575, 581, 726), yb(483, 664, 556, 690), yb(291, 664, 357, 690), yb(404, 664, 462, 690), yb(272, 758, 462, 785), yb(482, 758, 568, 785)]
    ties = [yb(x, y0, x+3, y0+24, 1) for y0 in (374, 506, 590, 708) for x in (514, 520, 535, 541)]+[yb(x, y, x+24, y+3, .9) for x, y in ((413, 270), (413, 276), (413, 297), (413, 303), (258, 297), (258, 303))]
    b = B(); b.prism(tray.difference(unary_union(cut+ties)), TRAY_X, TRAY_X+1.2, 'white', 'x')
    c.part('Motherboard tray', 'Motherboard tray', b, .25, 'The board bolts here. Cutouts lead cables to the hidden chamber on the other side.')
    b = B(); b.prism(outline(yb(266, 576, 512, 800, 5), .9), TRAY_X-.5, TRAY_X, 'ridge', 'x'); b.prism(outline(yb(510, 352, 548, 662, 4), .9), TRAY_X-.5, TRAY_X, 'ridge', 'x')
    c.part('Motherboard tray', 'Tray ridges', b, 0); b = B()
    for hx, hy in ((278, 128), (638, 128), (838, 128), (217, 568), (638, 568), (838, 568), (217, 900), (638, 900), (838, 900)): b.cyl((TRAY_X, 206-(hx-190)*.3653, z(336-(hy-108)*.3631)), 3, -5.4, 'gold', 'x', 6)
    c.part('Motherboard tray', 'Standoffs', b, .2, 'Brass posts that hold the board clear of the steel.')
    # fan bracket: three stepped openings, front of the tray
    br = rect(-204, z(20), -45, z(396)); op = []; sls = []
    for i in range(3):
        cz = z(83.5+120*i); w, h, k = 47, 55, 12; op.append(poly([(-115-w-9, cz-h+k+6), (-115-w-9, cz+h-k-6), (-115-w, cz+h-k), (-115-w, cz+h), (-115+w, cz+h), (-115+w, cz+h-k), (-115+w+9, cz+h-k-6), (-115+w+9, cz-h+k+6), (-115+w, cz-h+k), (-115+w, cz-h), (-115-w, cz-h), (-115-w, cz-h+k)]))
        for s2 in (-1, 1):
            for s3 in (-1, 1):
                for u in (52.5, 59): sls.append(line([(-115+s2*u, cz+s3*(52-7)), (-115+s2*u, cz+s3*(52+6))], 3.4, 1))
    b = B(); b.prism(br.difference(unary_union(op)).difference(unary_union(sls)), FAN_X, FAN_X+1.2, 'white', 'x'); c.part('Motherboard tray', 'Side fan bracket', b, .25, 'Holds three 120 mm fans in a column.')
    # chamber walls and frame
    fw = rect(TRAY_X, z(20), FAN_X+1.2, z(396)); cu = [rrect(53, z(a), 77, z(a+66), 5) for a in (76, 210)]+[rect(x, z(a), x+2.5, z(a+17)) for a in (40, 164, 296, 352) for x in (47, 51.5, 78, 82.5)]; b = B(); b.prism(fw.difference(unary_union(cu)), -45.2, -44, 'white'); c.part('Motherboard tray', 'Step wall', b, .25, 'Steps the fan column back towards the cable chamber. Cables pass through the two large openings.')
    b = B(); b.box(FAN_X, W-3, -D+6, -D+7.2, z(20), z(396), 'white'); c.part('Chassis', 'Chamber front wall', b, .25, 'Closes the cable chamber behind the painted part of the front glass.')
    b = B(); ts = rect(-W+4, -D+5, W-2, D-1.6); fr = rect(-118, -195, 34, 190); b.prism(ts.difference(fr), z(396), z(397), 'white', 'z')
    for y in (-195, -75, 45, 165): b.box(-118, 34, y, y+8, z(396), z(397), 'white') if False else None
    for y0 in (-176, -56, 64): b.prism(unary_union([line([(xx, y0+6), (xx, y0+44)], 4, 1) for xx in (-108, 24)]), z(395.9), z(397.1), 'dark', 'z')
    c.part('Chassis', 'Top frame', b, .2, 'Radiator mounting frame.')
    b = B(); b.box(-W+5, W-3, -D+5, -D+13, z(18), z(26), 'white'); b.box(-W+5, W-3, -D+5, -D+13, z(389), z(396), 'white') if False else None; b.box(-W+5.2, -W+12, -D+13, D-2, z(18.2), z(25.8), 'white'); b.box(W-10, W-2, -D+18, D-2, z(18), z(26), 'white'); b.box(W-10, W-2, -D+18, D-2, z(388), z(396), 'white'); b.box(W-10, W-2, -D+18, -D+26, z(26), z(388), 'white'); b.box(W-10, W-2, D-10, D-2, z(26), z(388), 'white'); c.part('Chassis', 'Frame rails', b, .8, 'The skeleton that the panels clip to.')
    b = B(); q = 6.4; nx, ny = 20, 58; x0, y0 = -116, -186; b.perf(x0, y0, nx, ny, q, 2.1, z(18), z(19.2), 'white', 'z', skip=None); fl = rect(-W+4, -D+5, W-2, D-1.6); vs = unary_union([line([(xx, y-2), (xx, y+18)], 3.6, 1) for xx in (-124, -131, 18, 25) for y in range(-180, 180, 26)]); b.prism(fl.difference(rect(x0, y0, x0+nx*q, y0+ny*q)).difference(vs), z(18), z(19.2), 'white', 'z'); c.part('Base and feet', 'Floor', b, 0, 'Three fans sit on this grille and draw in cool air. The holes are real geometry.')
    b = B(); fs = rect(-W+3, -D+3, W, D-1).difference(rect(-W+16, -D+16, W-14, D-14)); b.prism(fs, z(15.5), z(17.8), 'white', 'z')
    for sx in (-1, 1):
        for sy in (-1, 1):
            xo, xi, yo, yi = sx*W, sx*(W-33), sy*D, sy*(D-50); V = [(xo, yo, 15.5), (xi, yo, 15.5), (xi, yi, 15.5), (xo, yi, 15.5), (xo-sx*3, yo-sy*4, 1), (xi+sx*7, yo-sy*4, 1), (xi+sx*7, yi+sy*16, 1), (xo-sx*3, yi+sy*16, 1)]
            Fc = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]; Fc = Fc if sx*sy < 0 else [f[::-1] for f in Fc]; b.add([(x, y, z(v)) for x, y, v in V], Fc, 'white2'); b.box(min(xo-sx*8, xi+sx*10), max(xo-sx*8, xi+sx*10), min(yo-sy*10, yi+sy*20), max(yo-sy*10, yi+sy*20), z(0), z(1), 'dark')
    c.part('Base and feet', 'Base frame and feet', b, .7, 'Lift the case so the bottom fans can breathe.', recalc=False)
    return c
