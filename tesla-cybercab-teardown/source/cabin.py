"""Black body structure with the cabin, screen, seats and cargo tub. Structure follows the outer surface from the inside; its details are illustrative."""
from body import *; import extras as X_
C_ = CABIN
def pt(G, y, z, d): return tuple(G.at(y, G.b_of(y, z, 2)[0], -d)[0][0])
def struct(s, G, poly, depth=30, off=-30, m='body', cell=(28, 26), roll=3): return panel(s, G, poly, m, depth, off=off, cell=cell, roll=roll)
def seat(x):
    b, t, p = B(), B(), B(); hw = 232; M_ = Matrix.Translation((x, 128, 470)) @ Matrix.Rotation(radians(-19), 4, 'X')
    for i, (y0, y1) in enumerate(((-420, -258), (-262, -78), (-82, 96))): cushion(b, x-150, x+150, y0, y1, 398, 506-i*5, 'leather', n=5.5)
    for s_ in (-1, 1): cushion(b, *sorted((x+s_*146, x+s_*hw)), -410, 100, 392, 526, 'leather2', n=5)
    cushion(b, x-hw+6, x+hw-6, -440, -385, 380, 494, 'leather2', n=5)
    e, f = B(), B()
    for z0, z1 in ((40, 188), (184, 330), (326, 472)): cushion(e, -148, 148, -2, 92, z0, z1, 'leather', n=5.5)
    cushion(e, -196, 196, 6, 110, 462, 606, 'leather', n=4.6)
    for s_ in (-1, 1): cushion(e, *sorted((s_*144, s_*hw)), -42, 100, 30, 520, 'leather2', n=5)
    cushion(e, -140, 140, -6, 84, 640, 802, 'leather', n=4.6); f.prism(rrect(-hw+14, 20, hw-14, 596, 60, 8), 88, 128, 'trimdk')
    for s_ in (-1, 1): f.cyl((s_*62, 48, 580), 7, 80, 'nickel', 'z', 16)
    for z in (186, 328, 468): sweep(f, [(q, 4+(q/148)**4*3, z) for q in np.linspace(-146, 146, 16)], [(-1.6, -1.6), (1.6, -1.6), (1.6, 1.6), (-1.6, 1.6)], 'seam')
    b.join(e, M_); t.join(f, M_)
    for y in (-260, -80): sweep(t, [(x+q, y, 500-(q/148)**4*8) for q in np.linspace(-146, 146, 16)], [(-1.6, -1.6), (1.6, -1.6), (1.6, 1.6), (-1.6, 1.6)], 'seam')
    p.prism(rrect(x-hw+4, -400, x+hw-4, 160, 40, 6), 366, 404, 'trimdk', 'z'); [p.box(x+q-16, x+q+16, -420, 150, 318, 340, 'grey') for q in (-170, 170)]; [p.box(x+q-11, x+q+11, -380, 110, 338, 370, 'arm') for q in (-170, 170)]
    return b, t, p
def cabin():
    c = Comp('CABIN', 'Cabin and body structure'); G = c.group
    G('Body structure'); G('Front crash structure', (0, -560, 0), 0, .7); G('Cooling pack', (0, -1050, 0), .1, .8); G('Roof frame and headlining', (0, 0, 760), .0, .7); G('Dashboard', (0, -380, 520), .1, .8); G('Centre screen', (0, -330, 920), .1, .8); G('Seats', (0, 60, 620), .15, .85); G('Centre console', (0, -60, 330), .2, .9); G('Floor and carpet', (0, 0, -260), .1, .8); G('Cargo tub', (0, 620, 420), .1, .8)
    # ---- side rings, inner quarters
    dr = unary_union([S['door'], S['window']]).buffer(4); archs = unary_union([Polygon(C_.side(arc(*q[:2], q[2]+22, -30, 212, 80))).buffer(0) for q in (ARF, ARR)]); zone = Polygon(C_.side(dense([(-1000, 185), (930, 185), (930, 330), (1000, 1105), (640, 1290), (300, 1322), (0, 1318), (-300, 1240), (-600, 1068), (-840, 905), (-1000, 800), (-1000, 185)]))).buffer(0)
    ring_ = zone.buffer(10).difference(dr.buffer(-58, join_style=1).buffer(-30).buffer(30)).difference(archs); slots = unary_union([Polygon(C_.side(dense(rrect(y, 205, y+110, 262, 24, 4).exterior.coords, 10))) for y in range(-800, 800, 200)])
    left_cut = lambda n, p, d, off, note: [place_sheet(c, 'Body structure', n+w_, s_, note) for w_, s_ in ((', left', struct(Sheet(), C_, p.difference(X_.KUT.buffer(8)), d, off)), (', right', mirrored(struct(Sheet(), C_, p, d, off))))]
    left_cut('Door opening ring', ring_.difference(slots), 46, -54, 'One closed ring of steel around each door: sill, pillars and roof rail.')
    qh = [Polygon(C_.side(dense(rrect(y0, z0, y1, z1, 36, 5).exterior.coords, 10))) for y0, z0, y1, z1 in ((700, 890, 960, 1010), (1010, 900, 1250, 1010), (1840, 620, 1990, 860), (640, 500, 830, 800))]
    left_cut('Rear inner quarter', S['quarter'].buffer(-24).intersection(rect(300, 0, 2022, 3000)).difference(unary_union(qh)).difference(archs), 24, -28, 'Ties the rear wheel arch to the roof. '+ILL)
    b = B(); [b.prism(circ(0, 0, 1), 0, 0.01, 'body')] if 0 else None
    for y0, r, x0, x1, yc, zc, a0, a1 in ((0, 446, 545, 800, ARR[0], ARR[1], -14, 188),):
        T = np.linspace(a0, a1, 44); sec = [(yc+r*cos(radians(t)), zc+r*sin(radians(t))) for t in T]; sh = Polygon(sec+[(yc+(r+14)*cos(radians(t)), zc+(r+14)*sin(radians(t))) for t in T[::-1]]); b.prism(sh, x0, x1, 'body', 'x')
        dk = Polygon(sec).difference(rect(yc-170, 0, yc+170, zc+150).buffer(30)); b.prism(dk, x0-8, x0+4, 'body', 'x'); [b.prism(rrect(yc+q-14, zc+190, yc+q+14, zc+r-40, 12, 4), x0-20, x0-6, 'body', 'x') for q in (-220, -110, 0, 110, 220)]
    both(b); c.part('Body structure', 'Rear wheel houses', b, 1.5, 'Inner halves of the rear arches, with the damper towers. '+ILL)
    b = B(); beam(b, (0, 700, 392), (0, 720, 392), 1, 1, 'body') if 0 else None
    for s_ in (-1, 1):
        beam(b, (s_*742, -905, 250), (s_*742, 905, 262), 92, 120, 'body', 14); beam(b, (s_*500, 720, 400), (s_*500, 1960, 430), 74, 104, 'body', 12); beam(b, (s_*742, 880, 262), (s_*500, 1010, 400), 80, 90, 'body', 12); b.cyl((s_*560, 1325, 720), 82, 70, 'body2', 'z', 48, 62); beam(b, (s_*500, 1960, 430), (s_*700, 2010, 470), 60, 90, 'body', 10)
        for y in (-600, -200, 200, 600): beam(b, (s_*692, y, 318), (s_*742, y, 318), 90, 14, 'body', 3)
    beam(b, (-520, 720, 420), (520, 720, 420), 70, 90, 'body', 12); beam(b, (-520, 1960, 440), (520, 1960, 440), 70, 90, 'body', 12); c.part('Body structure', 'Sills and rear rails', b, 2, 'Main load paths. The sills also guard the battery from the side. '+ILL)
    s = Sheet(); BW = Wall(BUMP, lambda s_, z: np.interp(s_, [0, 640, 860], [-74, -64, -52]), 200, 600, (0, 0, 400)); ye = float(BW.s_of_y(1850)); panel(s, BW.G, rrect(-ye, 310, ye, 470, 20, 4).difference(unary_union([rrect(q-50, 345, q+50, 435, 18, 4) for q in range(-800, 801, 160)])), 'body2', 34, cell=(26, 26), roll=3); place_sheet(c, 'Body structure', 'Rear bumper beam', s, 'Extruded aluminium beam. '+ILL); s = Sheet(); yq = float(BW.s_of_y(2030)); panel(s, BW.G, rrect(-yq, 476, yq, 560, 12, 4), 'body', 26, off=-6, cell=(26, 26), roll=4); place_sheet(c, 'Body structure', 'Rear end panel', s, 'Carries the hatch latch.')
    s = Sheet(); jam = S['hatch'].buffer(-6).difference(S['hatch'].buffer(-92)).intersection(rect(980, -900, 2036, 900)); panel(s, C_, jam, 'body', 30, off=-24, cell=(26, 22), roll=3); place_sheet(c, 'Body structure', 'Hatch opening frame', s, 'The hatch seal presses on this frame.')
    lp = np.array(S['hatch'].buffer(-98).intersection(rect(1010, -900, 2040, 900)).buffer(-60).buffer(60).exterior.coords)[::3]; V = C_.at(lp[:-1, 0], lp[:-1, 1], -20)[0]; b = B(); sweep(b, V, [(-9, -6), (9, -6), (9, 6), (0, 12), (-9, 6)], 'rubber', True); c.part('Body structure', 'Hatch seal', b, 0, 'Hollow rubber all round the cargo opening.', recalc=True)
    # ---- nose
    b = B(); g = Polygon([(-690, 300), (690, 300), (690, 640), (610, 830), (-610, 830), (-690, 640)]).buffer(-20).buffer(20); g = g.difference(unary_union([circ(x, z, r) for x, z, r in ((-420, 640, 46), (420, 640, 46), (0, 700, 60), (250, 520, 36))])); b.prism(g, -945, -957, 'body'); [b.prism(rrect(x-16, 340, x+16, 800, 14, 4), -945, -972, 'body') for x in (-560, -330, -140, 140, 330, 560)]; c.part('Front crash structure', 'Firewall', b, 1.5, 'Separates the cabin from the drive unit. '+ILL)
    b = B(); bm = [(x, float(np.interp(abs(x), *zip(*BAR)))+84, 440) for x in np.linspace(-610, 610, 41)]; sweep(b, bm, [(-24, -52), (24, -52), (24, -8), (18, 0), (24, 8), (24, 52), (-24, 52)], 'body2')
    for s_ in (-1, 1):
        beam(b, (s_*455, -940, 440), (s_*455, -1730, 440), 74, 112, 'body', 12); beam(b, (s_*455, -1726, 440), (s_*462, -1852, 440), 92, 92, 'body2', 10); [beam(b, (s_*455, y, 440), (s_*455, y-12, 440), 104, 104, 'body2', 10) for y in (-1740, -1780, -1820)]
        up_ = [(s_*730, -930, 800), (s_*722, -1130, 800), (s_*706, -1380, 772), (s_*672, -1600, 700), (s_*610, -1760, 590), (s_*540, -1815, 500)]; sweep(b, [tuple(q) for q in spline(up_, 40)], [(-24, -30), (24, -30), (24, 30), (-24, 30)], 'body')
        b.cyl((s_*585, -1325, 690), 104, 112, 'body', 'z', 56, 78); b.cyl((s_*585, -1325, 802), 64, 10, 'body2', 'z', 48); [b.cyl((s_*585+46*cos(a), -1325+46*sin(a), 812), 6, 8, 'steel', 'z', 6) for a in (.5, 2.6, 4.7)]; beam(b, (s_*455, -1325, 470), (s_*560, -1325, 740), 190, 16, 'body', 4); beam(b, (s_*640, -1325, 760), (s_*706, -1380, 772), 120, 14, 'body', 4)
    c.part('Front crash structure', 'Front rails, towers and bumper beam', b, 2, 'Crush boxes behind the beam fold up in a crash. '+ILL)
    b = B(); b.prism(rrect(-420, 236, 420, 634, 8, 3), -1700, -1746, 'dark'); [b.box(-405, 405, -1698, -1748, z, z+3.2, 'alu') for z in np.arange(246, 626, 7.4)]; [b.box(*sorted((s_*404, s_*440)), -1694, -1752, 236, 636, 'trimdk') for s_ in (-1, 1)]; [rod(b, (s_*422, -1752, z), (s_*422, -1790, z), 17, 'trimdk', 24) for s_, z in ((-1, 520), (1, 280))]; b.prism(rrect(-420, 634, 420, 648, 5, 3), -1698, -1748, 'alum'); [b.box(x, x+2.4, -1746, -1700, 648, 654, 'alu') for x in np.arange(-410, 411, 10)]; c.part('Cooling pack', 'Radiator', b, .8, 'Sheds heat from motor, battery and cabin. '+ILL)
    b = B(); f = rrect(-420, 236, 420, 560, 18, 4).difference(circ(-205, 398, 146, 72)).difference(circ(205, 398, 146, 72)); b.prism(f, -1640, -1692, 'trimdk'); c.part('Cooling pack', 'Fan shroud', b, 1.5, 'Funnels air through two fans.')
    for i, x in enumerate((-205, 205)):
        b = blades(7, 44, 140, 34, 40, 30, -14, 14, 3, 'trimdk'); b.cyl((0, -18, 0), 46, 36, 'trimdk', 'y', 40); b.v = [(x_+x, y_-1666, z_+398) for x_, y_, z_ in b.v]; ob = c.part('Cooling pack', f'Cooling fan {i+1}', b, 0, 'Pulls air through the radiator.', origin=(x, -1666, 398), recalc=True, smooth=60)
    X_.tower_caps(c); X_.cable_bay(c)
    # ---- roof frame and headlining
    s = Sheet(); yb = lambda y0, y1, k=8: rect(y0, -float(C_.top([(rex((y0+y1)/2)+k, (y0+y1)/2)])[0, 1]), y1, float(C_.top([(rex((y0+y1)/2)+k, (y0+y1)/2)])[0, 1])); bows = unary_union([yb(-168, -88), yb(340, 410), yb(800, 878)]); struct(s, C_, bows, 22, -20); place_sheet(c, 'Roof frame and headlining', 'Roof bows', s, 'Three cross-members hold the roof up in a roll-over.')
    rl = ring(C_.top(np.c_[rex(np.arange(-930, 880, 12.))-14, np.arange(-930, 880, 12.)]), C_.side(np.c_[cut(TOPG, -820, 880)[:, 0], cut(TOPG, -820, 880)[:, 1]+16][::-1])); pair(c, 'Roof frame and headlining', 'Roof side rail', lambda a: struct(a, C_, rl.buffer(0), 26, -20, cell=(26, 20)), 'High-strength pillar and rail in one piece.')
    hl = sym(ring([(-96, 0)], C_.top(np.c_[rex(np.arange(-96, 720, 12.))+34, np.arange(-96, 720, 12.)]), [(720, 0)])); s = Sheet(); panel(s, C_, hl, 'fabric', 12, off=-46, cell=(30, 30), roll=5); s.f = s.f; place_sheet(c, 'Roof frame and headlining', 'Headlining', s, 'Soft grey fabric lining.')
    pil = ring(C_.top(np.c_[rex(np.arange(-900, -96, 12.))-24, np.arange(-900, -96, 12.)]), C_.side(np.c_[cut(TOPG, -800, -96)[:, 0], cut(TOPG, -800, -96)[:, 1]-4][::-1])).buffer(0); pair(c, 'Roof frame and headlining', 'Windscreen pillar trim', lambda a: panel(a, C_, pil, 'fabric', 5, off=-48, cell=(26, 20)), 'Fabric pillar cover.')
    b = B(); z0 = 1338
    for s_ in (-1, 1): cushion(b, *sorted((s_*130, s_*470)), -120, 50, 1308, 1332, 'fabric', n=6)
    c.part('Roof frame and headlining', 'Sun visors', b, 0, 'Folded against the headlining.')
    b = B(); pod = [(-300, 1284), (-120, 1340), (-60, 1340), (-80, 1282), (-240, 1238), (-300, 1262)]; b.prism(Polygon(pod), -92, 92, 'trimdk', 'x'); b.prism(rrect(-60, 1246, 60, 1272, 8, 4), -296, -302, 'gloss'); [ringlathe(b, [(9, 0), (9, 4), (6, 5), (.01, 3)], 'proj', (x, -301, 1260), -1, 24) for x in (-34, 0, 34)]; c.part('Roof frame and headlining', 'Overhead camera pod', b, 3, 'Forward cameras behind the windscreen, seen in the front and cabin photos.')
    # ---- dashboard
    Pd = [(-930, 846), (-820, 872), (-720, 866), (-676, 846), (-668, 826), (-676, 812), (-700, 806), (-700, 782), (-672, 776), (-656, 752), (-668, 690), (-720, 640), (-800, 620), (-930, 640)]
    b = B(); top = Polygon(Pd[:7]+[(-930, 806)]).buffer(-7).buffer(7); low = Polygon([(-930, 784), (-700, 784)]+Pd[8:]).buffer(-9).buffer(9); b.prism(top, -716, 716, 'dash', 'x'); c.part('Dashboard', 'Dashboard top', b, 4, 'Plain soft shelf. There is no steering wheel and no instrument cluster.')
    b = B(); b.prism(low, -712, 712, 'dash2', 'x'); c.part('Dashboard', 'Dashboard lower', b, 4, 'Knee panel and storage.')
    b = B(); b.box(-706, 706, -900, -694, 786, 805, 'dark'); [b.box(*sorted((s_*150, s_*690)), -695, -684, 797, 804, 'cuacc') for s_ in (-1, 1)]; [b.box(*sorted((s_*150, s_*690)), -693, -680, 786, 790, 'nickel') for s_ in (-1, 1)]; c.part('Dashboard', 'Copper strip and air slot', b, .5, 'The slim vent hides behind a copper-coloured strip.')
    b = B(); beam(b, (-690, -800, 720), (690, -800, 720), 60, 60, 'body2', 14); b.prism(rrect(-250, 560, 250, 780, 30, 5), -915, -720, 'trimdk'); [rod(b, (x, -900, 700), (x, -944, 700), 30, 'hose', 24) for x in (-90, 90)]; c.part('Dashboard', 'Cross-car beam and climate unit', b, 2, 'Holds the dashboard, screen and heating box. '+ILL)
    mx = Matrix.Translation((0, -640, 868)) @ Matrix.Rotation(radians(-9), 4, 'X'); b, e = B(), B(); e.prism(rrect(-236, -152, 236, 152, 12, 6), 0, -11, 'trimdk'); e.prism(outline(rrect(-237, -153, 237, 153, 13, 6), 2), -13, 0, 'satin'); b.join(e, mx @ Matrix.Rotation(pi, 4, 'Z')); beam(b, (0, -650, 850), (0, -740, 800), 90, 26, 'trimdk', 8); c.part('Centre screen', 'Screen housing', b, .8, 'Slim metal-edged case.')
    b, e = B(), B(); V = [(-233, 14, -149), (233, 14, -149), (233, 14, 149), (-233, 14, 149)]; e.add(V, [(0, 1, 2, 3)][::1], 'screen'); e.f = [q[::-1] for q in e.f]; b.join(e, mx); ob = c.part('Centre screen', 'Display', b, 0, 'The only control panel in the cabin. It shows the name, as in the cabin photo.'); uv = ob.data.uv_layers[0].data
    for l, q in zip(ob.data.polygons[0].loop_indices, [(0, 1), (1, 1), (1, 0), (0, 0)]): uv[l].uv = q
    # ---- seats, console, floor
    for s_, n in ((1, 'left'), (-1, 'right')):
        q, t, p = seat(s_*330); c.part('Seats', f'Seat cushions, {n}', q, 0, 'Two seats only, in dark synthetic leather.', recalc=True, smooth=60); c.part('Seats', f'Seat back shell and stitching, {n}', t, 0, 'Hard rear shell.'); c.part('Seats', f'Seat base and rails, {n}', p, 1.2, 'Rails let the seat slide. '+ILL)
        b = B(); sweep(b, [(s_*q0, y, z) for q0, y, z in ((612, 470, 1150), (560, 330, 1010), (470, 238, 800), (330, 120, 560), (180, 60, 520), (110, 40, 500))], [(-1, -23), (1, -23), (1, 23), (-1, 23)], 'leather2', up=(0, 1, .3)); b.box(*sorted((s_*96, s_*122)), 10, 60, 430, 512, 'trimdk'); b.box(*sorted((s_*99, s_*119)), 14, 56, 510, 524, 'buckle'); c.part('Seats', f'Seat belt, {n}', b, .6, 'Belt with a red release button.', recalc=True)
    b = B(); cushion(b, -84, 84, -60, 330, 560, 622, 'leather', n=5.5); b.prism(rrect(-86, -380, 86, 340, 22, 5), 330, 470, 'dash2', 'z'); b.box(-60, 60, 60, 300, 470, 566, 'trimdk'); c.part('Centre console', 'Arm rest and console', b, 3, 'Fixed console between the seats.')
    b = B(); pl = rrect(-78, -360, 78, -110, 30, 6); cups = [(-2-34*0, -290), (0, -180)]; b.prism(pl.difference(unary_union([circ(x, y, 42) for x, y in cups])), 470, 478, 'satin', 'z')
    for x, y in cups: ringlathe(b, [(42, 8), (42, -62), (.01, -62), (.01, -66), (45, -66), (45, 8)], 'dark', (x, y, 470), 1, 48, 'z')
    c.part('Centre console', 'Cup holders', b, 1, 'Two cup holders, as in the cabin photo.', recalc=True)
    b = B(); fl = rrect(-690, -930, 690, 690, 40, 5); b.prism(fl, 300, 308, 'body', 'z'); [beam(b, (-690, y, 322), (690, y, 322), 70, 30, 'body', 5) for y in (-440, 150, 600)]; c.part('Floor and carpet', 'Floor pan', b, 1, 'Sits directly on the battery case. '+ILL)
    b = B(); b.prism(rrect(-684, -800, 684, 640, 40, 6), 309, 318, 'carpet', 'z'); b.prism(Polygon([(-806, 312), (-806, 324), (-926, 560), (-938, 560), (-938, 548), (-820, 312)]), -680, 680, 'carpet', 'x'); [b.prism(rrect(-780, 316, 600, 372, 16, 4), *sorted((s_*672, s_*690)), 'carpet', 'x') for s_ in (-1, 1)]; c.part('Floor and carpet', 'Carpet', b, 3, 'One open, flat foot well across the whole car: there are no pedals.')
    # ---- cargo tub
    b = B(); Zt = lambda y: float(np.interp(y, AY, sil))-125; zf = 486; hw = 512
    bulk = rrect(-hw, zf, hw, 1110, 60, 8); b.prism(bulk, 668, 680, 'trimdk'); [b.prism(rrect(x-22, zf+50, x+22, 1040, 18, 5), 678, 694, 'trimdk') for x in np.linspace(-420, 420, 9)]; [b.box(x-9, x+9, 692, 697, z, z+7, 'dark') for x in np.linspace(-420, 420, 9)[[1, 2, 4, 6, 7]] for z in range(760, 1000, 18)]
    c.part('Cargo tub', 'Ribbed bulkhead', b, 2, 'Wall between seats and luggage, with air slots.')
    b = B(); b.prism(rrect(-hw, 680, hw, 2030, 30, 5), zf-8, zf, 'trimdk', 'z'); [b.box(x-26, x+26, 720, 1990, zf, zf+5, 'trimdk') for x in np.linspace(-450, 450, 14)]; [b.prism(rrect(s_*250-130, 1985, s_*250+130, 2022, 8, 3), zf, zf+9, 'satin', 'z') for s_ in (-1, 1)]; c.part('Cargo tub', 'Load floor', b, 1.2, 'Flat slatted floor.')
    b = B(); side = Polygon([(680, zf)]+[(y, Zt(y)) for y in np.arange(680, 2031, 30)]+[(2030, zf)]).buffer(-14).buffer(14); b.prism(side, hw-10, hw, 'carpet', 'x'); b.prism(outline(side, 26), hw-22, hw-8, 'trimdk', 'x'); b.prism(rrect(1500, 640, 1780, 820, 30, 5), hw-16, hw-8, 'trimdk', 'x'); both(b); c.part('Cargo tub', 'Lined side walls', b, 1.5, 'Carpeted sides with a storage pocket.')
    b = B(); [rod(b, (s_*548, 1960, 830), (s_*536, 1330, 1080), 11, 'arm', 24) for s_ in (-1, 1)]; [rod(b, (s_*548, 1960, 830), (s_*541, 1600, 973), 15, 'trimdk', 24) for s_ in (-1, 1)]; c.part('Cargo tub', 'Hatch struts', b, 0, 'Powered struts lift the hatch.')
    return c
