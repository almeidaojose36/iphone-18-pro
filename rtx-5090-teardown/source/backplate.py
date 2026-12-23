from common import *
def etching():
    """line art on the backplate, drawn in rear-photo pixels"""
    A = []; ln = lambda p, w=.6: A.append(stroke(p, w)); l1 = lambda p, w=.6: ln(crop(40,325,3,p), w); l2 = lambda p, w=.6: ln(crop(500,325,3,p), w); poly_ = lambda p: A.append(Polygon(p))
    def hatch(x0, x1, y0, y1, n, sl, w=1.4): [ln([(x0+(x1-x0)*i/(n-1), y1), (x0+(x1-x0)*i/(n-1)+sl, y0)], w) for i in range(n)]
    l1([(862,125),(1098,348),(1098,393)]); l1([(835,130),(1233,527),(1380,527)]); l1([(910,205),(1380,205)]); l1([(1000,137),(1345,137),(1380,170)]); l1([(1000,137),(1070,205)]); l1([(1103,207),(1133,238),(1380,238)]); ln(crop(40,325,3,[(1140,221),(1380,221)]), 2.4)
    poly_(crop(40,325,3,[(848,128),(866,128),(910,180),(908,204)])); l1([(970,720),(1060,720),(1150,630),(1188,630),(1220,600),(1380,600)]); l1([(890,805),(1150,1015)], .8); l1([(915,790),(1175,1015)], .5); l1([(930,935),(1380,935)], .5)
    l2([(0,238),(40,238),(218,413),(330,413)]); l2([(0,172),(268,432),(330,432)]); l2([(0,120),(38,158),(360,158),(375,145)]); l2([(20,118),(290,118),(268,143),(40,143)]); poly_(crop(500,325,3,[(320,117),(450,117),(425,143),(293,143)])); hatch(515, 560, 366, 371, 6, -3, .8)
    [ln(crop(500,325,3,[(92+i*17,222+i*17),(92+i*17,252+i*17)]), 1.8) for i in range(6)]; l2([(0,527),(325,527)]); l2([(0,598),(300,598)]); l2([(745,415),(845,415),(1040,216),(1247,216),(1247,397),(1200,397),(1105,493),(1030,493),(1000,525),(750,525)]); l2([(745,432),(800,432),(1085,137),(1165,137),(1247,200)]); l2([(750,515),(950,515)])
    poly_(crop(500,325,3,[(1190,135),(1225,135),(1247,155),(1247,194)])); poly_(crop(500,325,3,[(945,244),(965,244),(872,343),(860,343),(862,330)])); [ln(crop(500,325,3,[(1230,235+i*11),(1247,235+i*11)]), .5) for i in range(13)]; hatch(818, 832, 490, 496.5, 4, 5, 1)
    l2([(750,645),(910,645),(1085,817),(1240,817),(1240,935),(1195,987),(1090,987),(985,880),(925,880)]); l2([(1038,758),(1065,758),(1110,808),(1085,808),(1038,758)]); hatch(829, 900, 541, 550, 22, -4, .7); poly_(crop(500,325,3,[(805,770),(828,770),(935,872),(915,872)])); l2([(780,770),(805,770),(1015,980)])
    l2([(370,1008),(420,957),(960,957),(990,993),(790,993),(760,966)]); hatch(702, 744, 648.5, 655, 11, 5, 1.2); poly_(crop(500,325,3,[(760,966),(945,966),(950,980),(775,980)])); hatch(436, 505, 649, 655, 15, 4, 1.3); l2([(0,963),(65,963),(255,772),(330,772)]); l2([(0,938),(55,938),(190,806),(220,806)])
    for x, y, r in ((867.5, 444, 3), (783, 472, 1), (839, 475, 1.2), (862, 475.6, 1), (471, 565, 3), (491, 567, 2.2), (451, 554, 1)): A.append(Polygon([(x+r*(1 if i % 2 == 0 else .28)*cos(i*pi/4), y+r*(1 if i % 2 == 0 else .28)*sin(i*pi/4)) for i in range(8)]))
    R = random.Random(9); x = 458; sky = []                # skyline and its broken reflection
    env = lambda x: 6+30*math.exp(-((x-516)/9)**2)+15*math.exp(-((x-540)/16)**2)+13*math.exp(-((x-484)/14)**2)
    while x < 596: w = R.uniform(2.6, 6); h = env(x+w/2)*R.uniform(.7, 1); sky.append((x, w, h)); x += w+R.uniform(0, 1.4)
    for x, w, h in sky:
        t = R.choice((0, 1, 2)); top = [(x, 500-h*.86), (x+w/2, 500-h), (x+w, 500-h*.86)] if t == 0 else [(x, 500-h), (x+w, 500-h)] if t == 1 else [(x, 500-h), (x+w, 500-h*.8)]; ln([(x, 500)]+top+[(x+w, 500)], .45)
        if w > 4: ln([(x+w*.5, 500), (x+w*.5, 500-h*.8)], .3)
    ln([(515.5, 464), (515.5, 456)], .5); z = [(456, 525)]; [z.append((458+i*2.3, 525+R.uniform(.5, 1)*(3+env(458+i*2.3)*.42)*(1 if i % 2 else .35))) for i in range(62)]; ln(z+[(601, 525)], .4)
    def dune(P, n, dx, dy, w=.5):                          # crest line with wind ripples falling away from it
        g = LineString(P); ln(P, w); [ln([g.interpolate(i/n, True).coords[0], (g.interpolate(i/n, True).x+dx*(.6+.4*sin(i)), g.interpolate(i/n, True).y+dy*(.5+.5*i/n))], .28) for i in range(1, n)]
    cu = curve
    dune(cu([(364,599),(380,590),(400,586),(414,580),(428,592),(450,600),(470,611)]), 20, 12, 15); dune(cu([(386,620),(402,611),(420,608),(439,605),(452,611),(470,612)]), 14, 9, 14); dune(cu([(439,605),(437,615),(440,622),(432,628),(446,632),(470,637)]), 8, 14, 3); dune(cu([(455,601),(480,594),(505,590),(531,578),(546,588),(563,594)]), 22, 8, 15); dune(cu([(468,611),(492,600),(515,602),(534,606),(552,602)]), 16, -8, 9); ln([(414,580),(411,590),(398,597),(410,606),(411,613)], .5); ln([(531,578),(527,588),(536,594),(520,599),(533,604),(530,612)], .5)
    T = [logo(389.5, 512.5, 23), wide('ROG', 411, 512.5, 9.5, 11, 7), wide('ASTRAL', 468, 512.5, 9.5, 10, 6), text('GEFORCE RTX 5090', 763.5, 513.5, 11.6, 'Inter-SemiBold', 146), text('DHAHAB OC EDITION', 763.5, 528, 7, 'Inter-Medium', 119)]
    return [Bg(q) for q in A], [Bg(q) for q in T]

def curve(P, k=6):
    """open Catmull-Rom curve through the points"""
    A = np.array([P[0]]+P+[P[-1]], float); o = []
    for i in range(1, len(A)-2):
        for j in range(k): t = j/k; a, b, c, d = A[i-1:i+3]; o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[P[-1]]

def backplate():
    c = Comp('BACKPLATE', 'Backplate and rear fan'); c.group('Backplate', (0, 45, 0), .2, 1); c.group('Rear fan frame', (0, 82, 0), .1, 1); c.group('Rear fan'); c.group('Rear fan motor', (0, -28, 0), .1, .8); c.group('Rear fan support', (0, -55, 0), .0, .8)
    for q in ('Backplate', 'Rear fan frame'): c.groups[q]['shell'] = 1
    R3 = FANS[2]; ringc = circ(R3, 0, 61.3, 120); Y0, Y1 = 35.3, 37.1
    base = Bg([(327,340),(935,340),(948,353),(948,682),(330,682),(294,652),(282,620),(282,400),(300,378)]).difference(ringc); g = base.difference(Bg(shapely.box(370, 330, 424.5, 362.5)))
    xh = unary_union([cham(GX-27.4, GZ-27.4, GX+27.4, GZ+27.4, 5)]+[line([(GX+sx*20, GZ+sz*20), (GX+sx*31.5, GZ+sz*35)], 13.2) for sx in (-1, 1) for sz in (-1, 1)]+[circ(GX+sx*31.5, GZ+sz*35, 6.8, 40) for sx in (-1, 1) for sz in (-1, 1)])
    g = g.difference(xh); tri = Bg([(322,651),(350,612),(388,651)]); b = B(); b.prism(g.difference(tri), Y0, Y1, 'aub'); c.part('Backplate', 'Brushed gold backplate', b, .3, 'Stiffens the card and frames the engraving. The X-shaped opening leaves the GPU spring bracket in view.')
    SC = [(463,354),(845,354),(932,358),(364,437),(364,583),(543,666),(845,666)]; boss = unary_union([Bg(circ(x, y, 10.5, 32)) for x, y in SC if y in (354, 666)]+[Bg(shapely.box(x-13, 340 if y < 500 else y, x+13, y if y < 500 else 682)) for x, y in SC if y in (354, 666)])
    inner = Bg([(327,358),(905,358),(931,384),(931,640),(908,664),(326,664),(290,628),(290,400)]).buffer(0).difference(boss); b = B(); b.prism(g.difference(inner).difference(circ(R3, 0, 66, 90)), Y1, 38., 'au'); b.prism(outline(xh.buffer(.8), .8).intersection(g), Y1, 37.6, 'aup'); b.prism(outline(tri.buffer(.6, join_style=2), 1.6), Y1, 37.7, 'aup'); c.part('Backplate', 'Raised border', b, .22, 'Thicker rim with the screw positions.')
    b = B(); b.prism(tri, 35.6, 36.2, 'aud'); [b.prism(tri.intersection(affinity.translate(rect(-.35, -90, .35, 90), (499-318)*S-i*2.1, 0)), 36.2, 36.9, 'aup') for i in range(14)]; c.part('Backplate', 'Triangle vent', b, 0, 'Small ribbed ornament beside the rear fan.')
    A, T = etching(); lim = inner.intersection(g).buffer(-.3).difference(tri.buffer(1)).difference(xh.buffer(1)).difference(circ(R3, 0, 63, 90)); txt = unary_union(T).buffer(1.1); b = B(); b.prism(unary_union(A).intersection(lim).difference(txt), Y1-.02, Y1+.07, 'etch'); c.part('Backplate', 'Skyline and dune engraving', b, 0, 'A city skyline over desert dunes. Dhahab is Arabic for gold.'); b = B(); b.prism(unary_union(T), Y1-.02, Y1+.09, 'etch'); c.part('Backplate', 'Backplate lettering', b, 0, 'Model name engraved beside the opening.')
    b = B(); ins = [affinity.scale(q, -1, 1, origin=(0, 0)) for q in (affinity.translate(affinity.scale(wide('ROG', 0, 0, 10, 13, 13, .12), 1, -1, origin=(0, 0)), -48, 22),)]; ins = [affinity.translate(affinity.scale(wide('ROG', 0, 0, 10, 13, 13, .12), 1, -1, origin=(0, 0)), -20, 26), outline(rrect(-165, -56, -118, -44, .5), .4), affinity.translate(affinity.scale(logo(0, 0, 15), 1, -1, origin=(0, 0)), -154, -50), affinity.translate(affinity.scale(wide('ASUS', 0, 0, 5, 5, 2.6, .14), 1, -1, origin=(0, 0)), -143, -50)]+[line(p, .4) for p in ([(-170, 40), (-150, 60), (-60, 60)], [(-25, -20), (0, -45), (40, -45)], [(-170, -20), (-120, -20), (-105, -35)], [(20, 5), (40, 5), (48, 14)])]; b.prism(unary_union(ins).intersection(g), Y0, Y0-.09, 'etch'); c.part('Backplate', 'Inside engraving', b, 0, 'Only visible once the card is open.')
    b = B(); [(b.lathe([(4.1, 37.2), (4.1, 38.15), (3.2, 38.15), (3.2, 37.2), (4.1, 37.2)], 'aup', (x, 0, z), 32), screw(b, x, 37.2, z, 2.6, 'titan', 'y', 1), b.cyl((x, 31.5, z), 2.4, 3.8, 'brass', 'y', 24)) for x, z in [((499-x)*S, (510-y)*S) for x, y in SC]]; c.part('Backplate', 'Screws and standoffs', b, 0, 'Brass standoffs keep the plate clear of the rear of the board.')
    # frame that carries the rear fan and the turquoise
    fo = Bg([(66,340),(323,340),(296,381),(284,400),(284,628),(294,650),(328,682),(68,682),(50,661),(50,358)]); hole = Bg([(72,373),(85,360),(150,360),(150,656),(85,656),(72,644)]); fg = fo.difference(ringc.buffer(-1.8)).difference(hole); b = B(); b.prism(fg, 34, 37.6, 'au'); x1 = 178.6
    b.prism(OUT.intersection(rect(62, 63.4, 200, 90)), 26, 34, 'au'); b.prism(OUT.intersection(rect(169, -90, 200, 90)), 16.8, 34, 'au'); b.prism(OUT.intersection(rect(62, -90, 200, -63.4)), 26, 34, 'au'); c.part('Rear fan frame', 'Rear frame', b, .8, 'Wraps round the end of the card and holds the fourth fan.')
    b = B(); br = unary_union([Rg(shapely.box(508, y, 690, y+44)).buffer(-1.8).buffer(1.8) for y in (355, 629)]); b.prism(br, 178.4, 180, 'au', 'x'); c.part('Rear fan frame', 'End brackets', b, .4, 'Join the two halves of the shroud. Threaded holes accept a support bracket.')
    b = B(); P_ = [(531,375),(651,375),(531,650),(651,650),(651,827)]
    for x, y in P_:
        yy, zz = -38+(x-322)*.1877, (506-y)*.1664; x0 = 180 if y < 700 else 178.7; b.prism(circ(yy, zz, 3.1, 36), x0, x0+.25, 'aud', 'x'); b.prism(circ(yy, zz, 1.9, 28).difference(circ(yy, zz, 1.15, 24)), x0+.25, x0+.9, 'aup', 'x'); b.prism(circ(yy, zz, 1.15, 24), x0+.25, x0+.3, 'black', 'x')
    b.prism(unary_union([Rg(stroke(p, 1.5)) for p in ([(622,402),(664,446),(664,570),(620,615)], [(632,730),(670,688),(670,740),(632,782),(632,730)], [(640,570),(658,545)], [(632,585),(658,560)])]), 178.75, 178.95, 'etch', 'x'); c.part('Rear fan frame', 'Threaded inserts', b, 0)
    t = Bg(crop(40,325,3,[(830,57),(95,57),(45,110),(45,985),(75,990),(97,955),(97,145),(135,105),(360,105),(640,105),(752,140)])).difference(circ(R3, 0, 61.5, 120)); b = B(); b.prism(t.buffer(-.8, join_style=2), 37.5, 38., 'tq'); c.part('Rear fan frame', 'Rear turquoise inlay', b, .1, 'Matches the panels on the fan side.'); b = B(); b.prism(outline(t, .8), 37.5, 38.35, 'aup'); b.lathe([(4.6, 37.6), (4.6, 38.3), (3.4, 38.3), (3.4, 37.6), (4.6, 37.6)], 'aup', ((499-70)*S, 0, (510-661)*S), 32); screw(b, (499-70)*S, 37.6, (510-661)*S, 2.8, 'titan', 'y', 1); c.part('Rear fan frame', 'Rear gold borders', b, .08)
    b = B(); ring(b, R3, 35.2, 1); c.part('Rear fan frame', 'Rear fan ring', b, 0, 'Graduated like the ring on the front.', recalc=True)
    fan(c, ('Rear fan', 'Rear fan motor', 'Rear fan support'), R3, 36.2, 1, 'au'); return c
