"""Butterfly door: painted skin, frameless-look window, inner frame, mechanism and trim. Built on the car's left (+X), mirrored for the right."""
from body import *
DP = (844, -1181, 835)                                           # hinge point, just ahead of the front edge
_ax = Vector((.278, -.948, -.503)); DANG = _ax.length; DAX = tuple(_ax.normalized())          # out, up and forward: fitted to the open-trunk photo, kept clear of the roof and front wing
def door(left=True):
    c = Comp('DOOR' if left else 'DOORR', 'Butterfly door' if left else 'Right-hand door'); sg = 1 if left else -1; o = (-DP[0]*sg, -DP[1], -DP[2]); C = CABIN
    c.group('Outer skin', (520*sg, 0, 0), 0, .6)['shell'] = 1; c.group('Window', (260*sg, 0, 130), .1, .7); c.group('Inner frame'); c.group('Mechanism', (-300*sg, 0, 0), .2, .8); c.group('Trim panel', (-640*sg, 0, 0), .3, 1.)
    fin = lambda q: (q if left else mirrored(q)).shift(o); put = lambda g, n, s, note='': place_sheet(c, g, n, fin(s), note)
    def putb(g, n, b, bev=0, note='', **k):
        b = b if left else mirrored(b); b.v = [(x+o[0], y+o[1], z+o[2]) for x, y, z in b.v]; return c.part(g, n, b, bev, note, **k)
    s = Sheet(); panel(s, C, S['door'], 'gold', 16, 'goldin', gap=2.2, cell=(24, 20)); put('Outer skin', 'Door skin', s, 'One large panel. There is no outside handle: the door opens itself.')
    g = logo(690); g = shapely.transform(g, lambda q: C.side(np.c_[-494+(q[:, 0] if left else -q[:, 0]), 480+q[:, 1]*1.02])).buffer(0); s = Sheet(); decal(s, C, g, 'letter'); put('Outer skin', 'Door lettering', s, 'Traced from the photos.')
    # window, black surround, front sail and rear pillar cover
    W_ = S['window'].buffer(-3, join_style=1); inn = W_.buffer(-24, join_style=1); sail = ring(C.side([(-900, 800), (-628, 800), (-560, 1250), (-900, 1250)])); pil = ring(C.side([(462, 900), (720, 900), (720, 1390), (520, 1390)])); black = unary_union([W_.difference(inn), W_.intersection(sail), W_.intersection(pil)]).buffer(.05)
    s = Sheet(); panel(s, C, black, 'gloss', 26, 'trimdk', off=-1, cell=(20, 18)); put('Window', 'Black window surround', s, 'Gloss black frame that hides the pillar behind it.')
    s = Sheet(); panel(s, C, W_.difference(black).buffer(1), 'glass', 5, back=False, off=-6, cell=(20, 18), roll=.2); put('Window', 'Side glass', s, 'Laminated side window.')
    s = Sheet(); panel(s, C, S['door'].buffer(-1).intersection(ring(C.side(np.vstack([BELT-[0, 24], (BELT+[0, 6])[::-1]])))), 'rubber', 10, off=1.2, cell=(20, 9)); put('Window', 'Belt seal', s, 'Wipes the glass as it drops.')
    # inner frame
    full = unary_union([S['door'], S['window']]).buffer(3).buffer(-16, join_style=1); low = S['door'].buffer(-62, join_style=1); hole = lambda y0, z0, y1, z1, r=50: Polygon(C.side(densify(rrect(y0, z0, y1, z1, r, 6)).exterior.coords)).buffer(0); H_ = unary_union([hole(-640, 400, -330, 760), hole(-250, 400, 40, 790), hole(110, 430, 300, 800, 40)])
    s = Sheet(); panel(s, C, full.difference(inn.buffer(-6)).difference(H_), 'body', 34, off=-20, cell=(26, 22), roll=3); put('Inner frame', 'Inner door frame', s, 'Cast and pressed frame that carries glass, hinge and latch.')
    b = B(); P = lambda y, z, d: tuple(C.at(y, C.b_of(y, z, 2)[0], -d)[0][0]); rod(b, P(-860, 520, 46), P(330, 640, 46), 17, 'steel', 20); rod(b, P(-880, 430, 46), P(300, 430, 46), 14, 'steel', 20); putb('Inner frame', 'Side-impact beams', b, 0, 'High-strength steel tubes behind the skin.')
    e = np.array(densify(S["door"].union(S['window']).buffer(3).buffer(-130).buffer(96)).exterior.coords)[::2]; V = C.at(e[:, 0], e[:, 1], -60)[0]; b = B(); sweep(b, V[:-1], [(-7, -6), (7, -6), (7, 4), (0, 8), (-7, 4)], 'rubber', True, (1, 0, 0)); putb('Inner frame', 'Door seal', b, 0, 'Hollow rubber that presses on the body.', recalc=True)
    # mechanism
    b = B(); p0 = Vector(P(-985, 672, 40)); beam(b, p0, P(-700, 640, 62), 34, 60, 'alu', 8); beam(b, p0+Vector((-14, 0, 10)), P(-720, 780, 70), 26, 34, 'alu', 6); b.cyl((p0.x-44, p0.y, p0.z), 26, 40, 'steel', 'x', 40); b.cyl((p0.x-50, p0.y, p0.z), 12, 48, 'nickel', 'x', 28); [screw(b, p0.x-4, p0.y+19*cos(a), p0.z+19*sin(a), 4, 'grey', 'x', 1) for a in np.arange(0, 6.2, pi/3)]; putb('Mechanism', 'Butterfly hinge', b, 1.2, 'One hinge at the lower front corner swings the door out and up. '+ILL)
    b = B(); rod(b, P(-900, 610, 78), P(-560, 560, 84), 21, 'arm', 28); rod(b, P(-560, 560, 84), P(-380, 535, 84), 10, 'nickel', 20); q = P(-930, 615, 78); b.cyl((q[0]-30, q[1], q[2]), 30, 60, 'body2', 'x', 32); putb('Mechanism', 'Door actuator', b, 0, 'Electric strut that opens and closes the door. '+ILL)
    b = B(); [beam(b, P(y, 420, 70), P(y+60, 930, 70), 26, 10, 'grey', 2) for y in (-420, 60)]; q = P(-160, 640, 74); b.cyl((q[0]-34, q[1], q[2]), 40, 34, 'body2', 'x', 36); b.cyl((q[0]-50, q[1], q[2]), 24, 18, 'can', 'x', 32); beam(b, P(-160, 640, 66), P(-395, 640, 66), 20, 8, 'grey', 2); beam(b, P(-160, 640, 66), P(90, 700, 66), 20, 8, 'grey', 2); putb('Mechanism', 'Window regulator', b, .8, 'Motor and rails that move the glass. '+ILL)
    b = B(); q = P(405, 640, 66); b.box(q[0]-34, q[0]+16, 372, 425, 590, 690, 'grey'); b.box(q[0]-22, q[0]+4, 420, 436, 622, 640, 'dark'); b.cyl((q[0]-9, 418, 660), 6, 20, 'nickel', 'y', 20); [screw(b, q[0]-34, 398, z, 5, 'steel', 'x', -1) for z in (604, 676)]; putb('Mechanism', 'Latch', b, 1.2, 'Grips the pin on the body.')
    # trim: dark carrier, soft upper, metal arm-rest insert
    s = Sheet(); panel(s, C, full.buffer(-64).buffer(-20).buffer(20).difference(inn.buffer(4)), 'dash2', 7, off=-112, cell=(26, 22), roll=4); put('Trim panel', 'Door lining', s, 'Moulded lining.')
    T = lambda pts: Polygon(C.side(dense(pts, 14))).buffer(0); soft = T([(-600, 850), (270, 905), (330, 760), (120, 470), (-230, 420), (-560, 640), (-600, 850)]).buffer(-20).buffer(20); arm = T([(-330, 742), (225, 800), (262, 700), (40, 560), (-150, 560), (-330, 742)]).buffer(-14).buffer(14)
    s = Sheet(); panel(s, C, soft.difference(arm.buffer(3)), 'dash', 14, off=-120, cell=(24, 20), roll=5); s.f = [q[::-1] for q in s.f]; s.n = [(-a, -b_, -c_) for a, b_, c_ in s.n]; put('Trim panel', 'Soft panel', s, 'Padded panel around the arm rest.')
    s = Sheet(); G2 = Grid(C.a, C.b, C.P-C.N*134, None); G2.N, G2.sg = -C.N, -C.sg; panel(s, G2, arm, 'satin', 20, off=14, cell=(22, 18), roll=6); slot = T([(-250, 752), (205, 797), (215, 780), (-240, 735), (-250, 752)]); panel(s, G2, slot, 'dark', 3, off=15, cell=(22, 9)); put('Trim panel', 'Arm-rest insert', s, 'Metal-look pull with the open button.')
    b = B(); q = P(-440, 700, 134); ringlathe(b, [(46, 0), (46, 5), (42, 6), (40, 3), (.01, 3)], 'dark', q, -1, 48, 'x'); [b.cyl((q[0]-4, q[1]+r*cos(a), q[2]+r*sin(a)), 1.7, -1.2, 'dash', 'x', 8) for r in (8, 16, 24, 32) for a in np.arange(0, 6.28, 5/r)]; putb('Trim panel', 'Speaker', b, 0, 'Cabin speaker. '+ILL, recalc=True)
    return c
def densify(p, step=14.): return Polygon(dense(p.exterior.coords, step)) if p.geom_type == 'Polygon' else densify(max(p.geoms, key=lambda q: q.area), step)
def doorr(): return door(False)
PLACE = {'DOOR': DP, 'DOORR': (-DP[0], DP[1], DP[2])}
