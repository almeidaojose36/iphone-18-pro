"""Added from the second set of photos: opening hood and engine bay, underbody, charge port and the cut-away side panel."""
from body import *
HH = (0, -1010, 872); HANG = -64.                                # hood hinge line and opening angle
HX, HP_, HL_ = 675., (-1480., 0.), (-1130., 838.)                # hood strut: side position, hood end (y, z), body end (y, z)
HP_ = (HP_[0], float(HOOD.at(HP_[0], HOOD.top([(HX, HP_[0])])[0, 1])[0][0, 2])-40)
cs = lambda pts, step=12: Polygon(CABIN.side(dense(pts, step))).buffer(0)
rside = lambda y0, z0, y1, z1, r: cs(rrect(y0, z0, y1, z1, r, 6).exterior.coords)
FLAP = rside(1856, 648, 1992, 812, 22)
PORT = cs([(1872, 796), (1956, 796), (1978, 766), (1978, 694), (1946, 664), (1886, 664), (1870, 690), (1872, 796)])
KUT = cs([(444, 440), (478, 580), (522, 720), (574, 905), (620, 928), (1130, 922), (1132, 905), (1062, 850)]+arc(1328, 385, 492, 121, 179, 30)+[(836, 400), (800, 396), (444, 440)]).buffer(-6).buffer(6)
cp = lambda y, z, d=0.: Vector(CABIN.at(y, CABIN.b_of(y, z, 2)[0], -d)[0][0])
FP = tuple(cp(1856, 730, -2)); FANG = -146.
def hood_z(x, y): return float(HOOD.at(y, HOOD.top([(abs(x), y)])[0, 1])[0][0, 2])

def bonnet():
    c = Comp('BONNET', 'Hood'); G = c.group; o = tuple(-v for v in HH); G('Hood skin', (0, -60, 420), 0, .6)['shell'] = 1; G('Hood inner frame'); G('Latch, stops and labels', (0, -40, -300), .2, .9); put = lambda g, n, s, note='': place_sheet(c, g, n, s.shift(o), note)
    s = Sheet(); panel(s, HOOD, S['hood'], 'gold', 12, 'goldin', gap=2.2, cell=(25, 25)); put('Hood skin', 'Hood', s, 'One wide pressing. Two soft ridges run from the light bar to the windscreen.')
    inn = S['hood'].buffer(-26); core = inn.buffer(-92); rib = [[(-1130, 0), (-2000, 0)]]+[q for k in (-1, 1) for q in ([(-1150, 60*k), (-1960, 330*k)], [(-1130, 420*k), (-1960, 330*k)], [(-1130, 420*k), (-1560, 760*k)])]
    holes = core.difference(unary_union([LineString(q).buffer(27) for q in rib])).buffer(-20).buffer(20); s = Sheet(); panel(s, HOOD, inn.difference(holes), 'goldin', 13, off=-13, cell=(28, 28), roll=4); put('Hood inner frame', 'Inner frame', s, 'Pressed ribs stiffen the thin skin and fold in a crash.')
    s = Sheet(); panel(s, HOOD, core.buffer(26).difference(core.buffer(14)), 'goldin', 7, off=-25, cell=(28, 28), roll=3); put('Hood inner frame', 'Stiffening bead', s)
    b = B(); at_ = lambda x, y, d: Vector(HOOD.at(y, HOOD.top([(abs(x), y)])[0, 1]*(1 if x >= 0 else -1), -d)[0][0])
    for x, y in ((-560, -1700), (560, -1700), (-330, -1890), (330, -1890), (-690, -1330), (690, -1330)): p = at_(x, y, 24); rod(b, p, p+Vector((0, 0, -24)), 11, 'rubber', 20, 14)
    p = at_(0, -1900, 26); b.box(-46, 46, p.y-20, p.y+20, p.z-6, p.z+4, 'trimdk'); sweep(b, [(-22, p.y, p.z), (-22, p.y, p.z-34), (22, p.y, p.z-34), (22, p.y, p.z)], [(4*cos(a), 4*sin(a)) for a in np.arange(8)*pi/4], 'steel', up=(0, 1, 0))
    for s_ in (-1, 1): p = Vector((s_*HX, *HP_)); b.cyl((p.x-9, p.y, p.z), 9, 18, 'steel', 'x', 20); b.box(p.x-12, p.x+12, p.y-16, p.y+16, p.z+4, p.z+16, 'trimdk')
    b.v = [(x, y+o[1], z+o[2]) for x, y, z in b.v]; c.part('Latch, stops and labels', 'Latch loop and rubber stops', b, .5, 'The loop drops into the latch. The stops keep the hood from rattling.')
    s = Sheet(); lab = lambda y0, b0, y1, b1, m, d: panel(s, HOOD, rrect(y0, b0, y1, b1, 4, 3), m, 1.2, off=-d, cell=(40, 40), roll=.2); lab(-1950, -250, -1912, -130, 'labelr', 26.5); lab(-1950, 60, -1912, 200, 'labelw', 26.5); lab(-1945, 66, -1934, 90, 'labely', 27.8); [lab(y, 100, y+2.6, 190, 'letter', 27.8) for y in (-1942, -1935, -1928, -1921)]; put('Latch, stops and labels', 'Labels', s, 'Red and white service stickers, as in the photo. The print is not readable there.')
    b = B()
    for s_ in (-1, 1): x = s_*700; beam(b, (x, -1000, 846), (x, -1130, 862), 26, 12, 'goldin', 3); b.cyl((x-20, -1010, 846), 9, 40, 'steel', 'x', 20)
    b.v = [(x, y+o[1], z+o[2]) for x, y, z in b.v]; c.part('Hood inner frame', 'Hinge arms', b, .8, 'The hood turns about this line, just ahead of the windscreen.'); return c

def strut_parts():
    """gas strut in two pieces, built at its closed angle: the tube turns about the body end, the rod about the hood end"""
    L, P = Vector((0, *HL_)), Vector((0, *HP_)); d = (P-L).normalized(); a = Comp('STRUTA', 'Hood strut, cylinder'); a.group('Cylinder', (0, 0, 120)); b = B(); rod(b, d*8, d*240, 9, 'arm', 28); rod(b, d*240, d*246, 9, 'rubber', 28, 7); b.cyl((-9, 0, 0), 11, 18, 'trimdk', 'x', 24); a.part('Cylinder', 'Gas cylinder', b, .4, 'Compressed gas holds the hood up.')
    r = Comp('STRUTB', 'Hood strut, rod'); r.group('Rod', (0, 0, 120)); b = B(); rod(b, -d*8, -d*262, 4.5, 'nickel', 24); b.cyl((-9, 0, 0), 10, 18, 'trimdk', 'x', 24); r.part('Rod', 'Polished rod', b, 0, 'Slides out of the cylinder as the hood opens.'); return a, r
def strut_drive(a, hood, rodpart, up, win, ctrl):
    """follows the hood: aim angle for both halves, plus the moving end for the rod"""
    py, pz = HP_[0]-HH[1], HP_[1]-HH[2]; ly, lz = HL_[0]-HH[1], HL_[1]-HH[2]; c0 = math.atan2(lz-pz, ly-py); a.rotation_mode = 'XYZ'; a['strut'] = [py, pz, ly, lz, radians(HANG), float(rodpart)]; a['open'] = 'hood'; a['hwin'] = [2., 3.]
    def dv(path, i, ex):
        a.driver_remove(path, i); d = a.driver_add(path, i).driver; d.type = 'SCRIPTED'
        for n, o, p in (('t', hood, 'rotation_axis_angle[0]'), ('e', ctrl, '["explode"]')): v = d.variables.new(); v.name = n; v.targets[0].id = o; v.targets[0].data_path = p
        d.expression = ex
    dv('rotation_euler', 0, f'atan2({lz:.2f}-({py:.2f}*sin(t)+{pz:.2f}*cos(t)),{ly:.2f}-({py:.2f}*cos(t)-{pz:.2f}*sin(t)))-({c0:.5f})')
    if rodpart: dv('location', 1, f'({HH[1]}+{py:.2f}*cos(t)-{pz:.2f}*sin(t))*{U}'); dv('location', 2, f'({HH[2]}+{py:.2f}*sin(t)+{pz:.2f}*cos(t)+{up}*smoothstep({win[0]},{win[1]},e))*{U}')

def flap():
    c = Comp('FLAP', 'Charge port flap'); c.group('Flap', (160, 0, 0)); c.group('Flap arm'); o = tuple(-v for v in FP)
    s = Sheet(); panel(s, CABIN, FLAP, 'gold', 5, 'goldin', gap=1.8, cell=(16, 16)); place_sheet(c, 'Flap', 'Charge flap', s.shift(o), 'Painted door over the charging socket.')
    b = B(); p, q = cp(1862, 730, 12), cp(1925, 730, 10); beam(b, p, q, 34, 5, 'trimdk', 2, up=tuple((q-p).cross(Vector((0, 0, 1))))); b.cyl((p.x, p.y, 706), 7, 48, 'trimdk', 'z', 20); b.v = [(x+o[0], y+o[1], z+o[2]) for x, y, z in b.v]; c.part('Flap arm', 'Flap arm', b, .8, 'Hinge arm.'); return c
def cutpanel():
    c = Comp('CUTP', 'Side panel section'); c.group('Section', (300, 0, 0)); s = Sheet(); ctr = tuple(-v for v in cp(780, 700)); panel(s, CABIN, KUT, 'gold', 16, 'goldin', gap=.7, cell=(22, 20)); place_sheet(c, 'Section', 'Side panel section', s.shift(ctr), 'Lifts away to show the charging cables. Only the photo car is cut here.'); return c

def body_extras(c):
    """engine-bay cover, underbody covers and charge port: they ride with the painted body"""
    G = c.group; G('Engine bay cover', (0, -120, 380), .05, .7); G('Underbody covers', (0, 0, -560), 0, .7); G('Charge port', (420, 260, 0), .15, .85)
    op = [(0, -1900), (250, -1884), (430, -1832), (560, -1744), (640, -1640), (676, -1560), (694, -1460), (706, -1330), (706, -1130), (690, -1108), (0, -1150)]; hole = sym(Polygon(HOOD.top(dense(op, 14))).buffer(0)).buffer(-24).buffer(24)
    s = Sheet(); cov = S['hood'].buffer(-7).difference(hole).intersection(rect(-2100, -900, -1128, 900)); panel(s, HOOD, cov, 'trimdk', 26, off=-36, cell=(22, 22), roll=5); place_sheet(c, 'Engine bay cover', 'Bay surround', s, 'Black moulding between the hood seal and the working parts.')
    b = B()
    for x, y in [(k*x, y) for k in (-1, 1) for x, y in ((120, -1952), (330, -1926), (480, -1862), (596, -1758))]: z = hood_z(x, y)-37; b.cyl((x, y, z), 11, 5, 'dark', 'z', 24); b.cyl((x, y, z+5), 5, 2, 'grey', 'z', 6)
    for k in (-1, 1): z = hood_z(410, -1890)-38; b.cyl((k*410, -1890, z), 24, 4, 'rubber', 'z', 32); b.cyl((k*410, -1890, z+4), 17, 5, 'rubber', 'z', 32, 12)
    c.part('Engine bay cover', 'Clips and bump stops', b, .4); s = Sheet(); e = S['hood'].buffer(-16); panel(s, HOOD, e.difference(e.buffer(-9)).intersection(rect(-2100, -900, -1140, 900)), 'rubber', 10, off=-27, cell=(22, 22), roll=3); place_sheet(c, 'Engine bay cover', 'Hood seal', s, 'Rubber strip that keeps water and noise out.')
    # ---- underbody
    yp = lambda x: float(np.interp(abs(x), *zip(*NOSE))); X = np.linspace(-630, 630, 60); fr = [(x, yp(x)+np.interp(abs(x), [0, 400, 680], [160, 135, 100])) for x in X]; tray = Polygon(fr+[(632, -1752), (604, -1742), (584, -1652), (-584, -1652), (-604, -1742), (-632, -1752)]).buffer(-6).buffer(6); slots = unary_union([rrect(k*330-46, -1830, k*330+46, -1800, 10, 4) for k in (-1, 1)])
    b = B(); b.prism(tray.difference(slots), 158, 165, 'trimdk', 'z'); b.prism(outline(tray.buffer(-12), 7), 155, 158, 'trimdk', 'z'); b.box(-3, 3, -1850, -1660, 155, 158, 'trimdk')
    for k in (-1, 1): b.prism(Polygon([(-1834, 158), (-1796, 158), (-1796, 146)]), k*330-50, k*330+50, 'trimdk', 'x'); b.prism(rrect(k*250-34, -1716, k*250+34, -1668, 6, 3), 146, 158, 'trimdk', 'z'); b.cyl((k*250, -1692, 142), 9, 5, 'grey', 'z', 24)
    ln = tray.buffer(-24).exterior; [b.cyl((*ln.interpolate(t, True).coords[0], 153), 9, 5, 'dark', 'z', 20) or b.cyl((*ln.interpolate(t, True).coords[0], 151), 4, 3, 'grey', 'z', 6) for t in np.arange(26)/26]; c.part('Underbody covers', 'Front undertray', b, 1, 'Smooth plastic floor that cuts drag under the nose.')
    b = B(); b.prism(Polygon([(-270, -1062), (270, -1062), (560, -806), (-560, -806)]).buffer(-8).buffer(8), 238, 243, 'trimdk', 'z'); [b.prism(affinity.rotate(rrect(-4, -100, 4, 100, 3, 2), a, origin=(0, 0)).buffer(0) if 0 else rrect(x-4, -1040, x+4, -830, 3, 2), 234, 238, 'trimdk', 'z') for a, x in ((0, -160), (0, 0), (0, 160))]; c.part('Underbody covers', 'Centre shield', b, .8, 'Closes the gap between the front subframe and the battery.')
    b = B(); b.prism(Polygon([(1738, 184), (2064, 226), (2064, 232), (1738, 191)]), -596, 596, 'trimdk', 'x'); b.prism(Polygon([(1738, 184), (1752, 184), (1752, 206), (1738, 206)]), -596, 596, 'trimdk', 'x')
    for x in (-520, -312, -104, 104, 312, 520): b.prism(Polygon([(1770, 189), (2060, 226), (2060, 196), (1880, 176)]), x-5, x+5, 'trimdk', 'x')
    [b.cyl((x, 1764, 182), 8, 6, 'dark', 'z', 20) for x in range(-560, 561, 112)]; c.part('Underbody covers', 'Rear diffuser', b, 1.2, 'Finned ramp that smooths the air leaving the car.')
    # ---- charge port
    s = Sheet(); panel(s, CABIN, FLAP.buffer(3).difference(PORT), 'goldin', 4, off=-13, cell=(14, 14), roll=1); place_sheet(c, 'Charge port', 'Port surround', s); s = Sheet(); panel(s, CABIN, PORT.buffer(3).difference(PORT.buffer(-3)), 'trimdk', 34, off=-10, cell=(14, 14), roll=1); panel(s, CABIN, PORT, 'trimdk', 4, off=-36, cell=(14, 14)); place_sheet(c, 'Charge port', 'Port housing', s, 'Sealed black well behind the flap.')
    y0, z0 = 1926, 730; n = Vector(CABIN.at(y0, CABIN.b_of(y0, z0, 2)[0])[1][0]); up = Vector((0, 0, 1)); up = (up-n*n.z).normalized(); mx = Matrix.Translation(cp(y0, z0, 36)) @ Matrix((n.cross(up), n, up)).transposed().to_4x4(); b = B(); e = B(); e.prism(rrect(-40, 6, 40, 52, 21, 8), 0, 16, 'gloss'); e.prism(rrect(-44, -50, 44, -2, 23, 8), 0, 16, 'gloss')
    for x, z, r in ((-19, 29, 13), (19, 29, 13), (-21, -26, 16), (21, -26, 16)): ringlathe(e, [(r, 16), (r, 25), (r-3, 25), (r-3, 4), (.01, 4)], 'trimdk', (x, 0, z), 1, 32); e.cyl((x, 4, z), r*.42, 15, 'cuacc', 'y', 20)
    e.cyl((37, 0, 4), 5, 14, 'nickel', 'y', 16); b.join(e, mx); c.part('Charge port', 'Charging socket', b, .5, 'Four large contacts. The wireless pad under the tail is the other way to charge.', recalc=True)

def cable_bay(c):
    """steel pocket and orange cables behind the cut-away section, left side only"""
    c.group('Charging cables', (460, 200, 0), .2, .85); big = cs([(640, 500), (850, 520), (870, 640), (960, 800), (700, 850), (610, 700), (640, 500)]).buffer(-24).buffer(24); sm = [cs(arc(y, z, r, 0, 360, 30)) for y, z, r in ((560, 520, 22), (585, 800, 20), (1030, 870, 14), (520, 610, 13))]
    s = Sheet(); panel(s, CABIN, KUT.buffer(34).difference(unary_union([big]+sm)), 'body2', 5, off=-118, cell=(24, 22)); panel(s, CABIN, big.buffer(12).difference(big), 'body2', 14, off=-112, cell=(24, 22), roll=3); panel(s, CABIN, big.buffer(30), 'foam', 4, off=-176, cell=(40, 40)); place_sheet(c, 'Charging cables', 'Cable pocket', s, 'Steel inner wall. '+ILL)
    s = Sheet(); panel(s, CABIN, KUT.buffer(10).difference(KUT.buffer(-7)), 'alum', 18, off=-3, cell=(22, 20), roll=.8); place_sheet(c, 'Charging cables', 'Cut edge', s, 'Bright edge of the cut, as in the photo.')
    b = B(); [rod(b, cp(y, z, 118), cp(y, z, 111), 8, 'steel', 6) for y, z in ((500, 480), (545, 660), (610, 880), (720, 890), (860, 890), (990, 895), (760, 450), (640, 440))]; pil = [cp(880, z, 108) for z in (520, 640, 780, 900)]; sweep(b, [cp(1000, 800, 104), cp(985, 860, 104), cp(965, 915, 104)], [(-34, -5), (34, -5), (26, 9), (-26, 9)], 'body2', up=(1, 0, 0))
    path = [(474, 672, 92), (560, 650, 82), (680, 592, 72), (790, 618, 66), (868, 742, 64), (968, 838, 64), (1110, 878, 70), (1320, 912, 84), (1560, 888, 88), (1780, 790, 74), (1880, 740, 50)]
    for i, dz in enumerate((0, -36)): c.tube('Charging cables', f'Charging cable {i+1}', [tuple(cp(y, z+dz*(1 if y < 1100 else .7), d)) for y, z, d in path], 13, 'hv', 'Runs from the charging socket to the battery. Orange marks high voltage.')
    for y, z, d in ((620, 622, 78), (846, 700, 65), (1010, 856, 65)): p, q = cp(y, z+20, d-15), cp(y, z-56, d-15); r = cp(y, z-18, 118); beam(b, p, q, 20, 5, 'trimdk', 2, up=(1, 0, 0)); beam(b, p+Vector((-32, 0, 0)), q+Vector((-32, 0, 0)), 20, 5, 'trimdk', 2, up=(1, 0, 0)); rod(b, r, cp(y, z-18, d+14), 6, 'trimdk', 16)
    for dz in (0, -36): p = cp(474, 672+dz, 92); b.cyl((p.x, p.y-16, p.z), 20, 34, 'trimdk', 'y', 28); b.cyl((p.x, p.y+18, p.z), 16, 8, 'hv', 'y', 28)
    c.part('Charging cables', 'Clips, bolts and grommets', b, .6)

def bay_parts(c):
    """reservoirs, fuse box and their cables around the drive unit"""
    c.group('Fluids and fuse box', (0, -160, 900), .15, .85); g = 'Fluids and fuse box'; b = B()
    cushion(b, -556, -392, -1634, -1494, 596, 690, 'coolant', n=4.5); cushion(b, -554, -394, -1632, -1496, 664, 742, 'tankw', n=4.5); b.box(-558, -390, -1566, -1560, 610, 728, 'tankw'); b.cyl((-474, -1564, 738), 34, 10, 'tankw', 'z', 40); b.cyl((-474, -1564, 748), 31, 18, 'dark', 'z', 24); b.cyl((-474, -1564, 766), 14, 5, 'dark', 'z', 20); c.part(g, 'Coolant tank', b, 0, 'See-through tank, so the level is easy to read.', recalc=True)
    c.tube(g, 'Tank hose', bent([(-400, -1530, 700), (-340, -1530, 712), (-330, -1600, 560), (-240, -1640, 500), (-190, -1500, 470)], 50), 13, 'hose', 'Rubber coolant hose.'); c.tube(g, 'Overflow hose', bent([(-474, -1500, 700), (-474, -1420, 740), (-360, -1240, 720), (-330, -1130, 600)], 50), 8, 'hose')
    b = B(); P = spline([(-590, -1610, 470), (-592, -1650, 560), (-566, -1690, 630), (-548, -1690, 700)], 14); sweep(b, P, [(17*cos(a), 17*sin(a)) for a in np.arange(20)*pi/10], 'tankw'); b.cyl((-548, -1690, 696), 25, 8, 'tankw', 'z', 32); b.cyl((-548, -1690, 704), 27, 13, 'capblue', 'z', 32); b.box(-554, -542, -1718, -1712, 704, 717, 'capblue'); c.part(g, 'Washer filler', b, .5, 'Blue cap: windscreen washer fluid.', recalc=True)
    b = B(); cushion(b, 268, 392, -1152, -1070, 716, 776, 'tankw', n=5); b.cyl((330, -1111, 774), 34, 6, 'tankw', 'z', 36); b.cyl((330, -1111, 780), 32, 14, 'dark', 'z', 24); b.cyl((330, -1111, 794), 20, 1.4, 'labely', 'z', 32); b.prism(rrect(286, -1146, 374, -1066, 10, 4), 600, 720, 'alu', 'z'); rod(b, (330, -1066, 650), (330, -960, 650), 58, 'trimdk', 48); c.part(g, 'Brake fluid tank', b, .8, 'Sits on the electric brake unit. '+ILL, recalc=True)
    b = B(); b.prism(rrect(398, -1580, 556, -1432, 12, 5), 580, 690, 'trimdk', 'z'); b.prism(rrect(392, -1586, 562, -1426, 14, 5), 690, 716, 'trimdk', 'z'); [b.box(410, 544, y, y+5, 716, 719, 'trimdk') for y in range(-1566, -1440, 20)]; [b.box(*q, 676, 704, 'dark') for q in ((386, 392, -1520, -1490), (562, 568, -1520, -1490))]; b.prism(rrect(430, -1540, 500, -1500, 4, 3), 719, 720, 'labelw', 'z'); b.box(404, 420, -1430, -1418, 640, 672, 'hv'); c.part(g, 'Fuse box', b, 1.4, 'Low-voltage battery and fuses. '+ILL)
    for i, (y, z) in enumerate(((-1376, 652), (-1342, 652), (-1308, 652))): c.tube(g, f'Orange cable {i+1}', bent([(188, y, z-20), (236, y, z-18), (300+i*18, y-20, z+44), (372+i*16, -1404+i*6, z+20), (404+i*18, -1424+i*4, 610)], 44), 11, 'hv', 'High-voltage cable from the inverter.')
    b = B(); [b.cyl((186, y, 632), 16, 20, 'hv', 'x', 28) for y in (-1376, -1342, -1308)]; b.prism(rrect(-214, -1432, -150, -1398, 4, 3), 670.5, 671.5, 'labely', 'z'); c.part(g, 'Cable plugs and label', b, .5)
def tower_caps(c):
    b = B()
    for k in (-1, 1):
        o = (k*585, -1325, 808); ringlathe(b, [(80, 0), (78, 12), (66, 22), (40, 27), (34, 20), (.01, 20)], 'goldin', o, 1, 56, 'z'); b.cyl((o[0], o[1], 826), 17, 7, 'steel', 'z', 6)
        for a in np.arange(9)*2*pi/9: e = B(); e.box(38, 72, -3, 3, 16, 29, 'goldin'); b.join(e, Matrix.Translation(o) @ Matrix.Rotation(a, 4, 'Z'))
    c.part('Front crash structure', 'Strut tower caps', b, 1, 'Gold-painted tops of the suspension towers.', recalc=True)
