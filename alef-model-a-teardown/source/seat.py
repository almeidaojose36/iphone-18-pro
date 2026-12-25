"""Racing bucket seat: carbon shell, navy leather, blue stitching, four-point belts, swivel ring. Origin = centre of the ring on the cabin floor; front = -Y."""
from shape import *
from mech import lz, lx, box_, rod
_c = np.array([(-262, 196), (-240, 226), (-190, 232), (-80, 214), (30, 196), (110, 190), (160, 212), (192, 270), (212, 360), (236, 500), (262, 640), (284, 760), (300, 850), (312, 930), (316, 985), (306, 1008)], float)
CLN = spline(_c, 9); LS = np.r_[0, np.cumsum(np.linalg.norm(np.diff(CLN, axis=0), axis=1))]
def _seatgrid(off=0., pad=0.):
    U_ = np.linspace(-1, 1, 65); t = np.gradient(CLN, axis=0); n = np.c_[-t[:, 1], t[:, 0]]; n /= np.linalg.norm(n, axis=1, keepdims=True); s = LS/LS[-1]; T_ = lambda v: np.interp(s, [0, .1, .24, .36, .44, .56, .7, .78, .86, .95, 1], v); sm = lambda v: np.convolve(np.pad(v, 9, 'edge'), np.ones(19)/19, 'valid'); W = sm(T_([176, 196, 206, 212, 218, 222, 226, 178, 122, 112, 92])); H = sm(T_([14, 46, 70, 82, 92, 96, 66, 34, 18, 16, 10])); P = []
    for u in U_: a = abs(u); lift = H*(np.clip((a-.42)/.58, 0, 1)**2*(3-2*np.clip((a-.42)/.58, 0, 1)))+off+pad*(1-a**8); w = W*(np.sin(min(a, 1)*pi/2*.96)/np.sin(pi/2*.96)); P.append(np.c_[np.sign(u)*w, CLN[:, 0]+n[:, 0]*lift, CLN[:, 1]+n[:, 1]*lift])
    return Grid(U_*220, LS, np.stack(P), None)
SG = _seatgrid(0, 0); SB = _seatgrid(-34); 
_ref = lambda G: (setattr(G, 'sg', 1 if G.N[32, 20, 2]*G.sg > 0 else -1), setattr(G, 'N', G.N if G.N[32, 20, 2] > 0 else -G.N))
def _orient(G):
    raw = np.cross(np.gradient(G.P, G.a, axis=0), np.gradient(G.P, G.b, axis=1))[32, 20, 2]; N = G.N if G.N[32, 20, 2] > 0 else -G.N; G.N = N; G.sg = 1 if raw > 0 else -1
_orient(SG); _orient(SB)
def seat():
    c = Comp('SEAT', 'Bucket seat'); G = c.group; G('Upholstery', (0, -130, 190), 0, .8); G('Carbon shell'); G('Harness', (0, -300, 330), .1, .9); G('Swivel base', (0, 0, -230), .1, .9); L = LS[-1]; V = lambda z: float(LS[np.argmin(abs(CLN[:, 1]-z)+(CLN[:, 0] < 150)*9999)])
    full = rect(-218, 3, 218, L-3).buffer(-24).buffer(24); hol = unary_union([Polygon([(k*34, V(735)), (k*92, V(742)), (k*84, V(802)), (k*36, V(796))]).buffer(-9).buffer(9) for k in (1, -1)]); s = Sheet(); SN = Grid(SB.a, SB.b, SB.P, None); SN.N = -SB.N; SN.sg = -SB.sg; panel(s, SN, full.difference(hol), 'carbong', 8, 'carbon', cell=(16, 16), roll=2); place_sheet(c, 'Carbon shell', 'Carbon seat shell', s, 'One-piece carbon back and base: light, and strong in a crash.')
    s = Sheet(); r = outline(full.buffer(1), 7); panel(s, SG, r, 'carbong', 37, 'carbong', off=0, cell=(16, 12), roll=3, back=False); place_sheet(c, 'Carbon shell', 'Shell edge', s, 'Rolled edge of the shell.')
    ins = full.buffer(-9).difference(hol.buffer(3)); mid = Polygon(spline([(-108, 40), (-118, V(230) if 0 else 200), (-104, 400), (-92, 560), (-104, V(500)), (-120, V(650)), (-84, V(715)), (0, V(728)), (84, V(715)), (120, V(650)), (104, V(500)), (92, 560), (104, 400), (118, 200), (108, 40), (0, 26), (-108, 40)], 10)).buffer(0); SP = _seatgrid(0, 0); _orient(SP); f = mid.buffer(-3); 
    dv = lambda g, cuts: [q for q in polys(g.difference(unary_union([LineString([(-250, v), (250, v)]).buffer(2.4) for v in cuts])).buffer(-6).buffer(6))]
    s = Sheet(); [panel(s, SG, q, 'leatherc', 20, off=9, cell=(12, 12), roll=9, back=False) for q in dv(f, [165, 300, 440, 560, V(400), V(520), V(630)])]; place_sheet(c, 'Upholstery', 'Centre pads', s, 'Softer padded panels where the body rests.')
    s = Sheet(); [panel(s, SG, q, 'leatherb', 20, off=7, cell=(12, 12), roll=8, back=False) for q in dv(ins.difference(mid.buffer(3)), [L*.445, V(826)])]; place_sheet(c, 'Upholstery', 'Side bolsters and headrest', s, 'Raised sides hold you in place when the car tilts.')
    s = Sheet(); o = mid.buffer(9); st = LineString(list(o.exterior.coords)); st = st.buffer(1.5).difference(hol.buffer(8)); panel(s, SG, st, 'stitch', 4, off=8.6, cell=(12, 6), roll=.5, back=False); e = LineString(list(full.buffer(-19).exterior.coords)).buffer(1.5); panel(s, SG, e, 'stitch', 4, off=8.2, cell=(12, 6), roll=.5, back=False); place_sheet(c, 'Upholstery', 'Blue stitching', s, 'Thin blue lines, as in the interior and exploded photos.')
    # belts follow the seat surface
    s = Sheet(); hv = V(765); bx, by = 0, 330.
    def belt(P): q = LineString(spline(P, 8)).buffer(23, cap_style=2); panel(s, SG, q, 'black', 3, off=22, cell=(10, 10), roll=.8)
    for k in (1, -1): belt([(k*62, hv-6), (k*66, V(620)), (k*58, V(450)), (k*34, V(330)), (k*8, 545)]); belt([(k*188, 575), (k*120, 560), (k*24, 548)])
    belt([(0, 330), (0, 420), (0, 520)]); place_sheet(c, 'Harness', 'Harness belts', s, 'Straps over both shoulders, both hips and between the legs. The interior photo shows the straps on the back of the seat.')
    p, nn = SG.at([0.], [546.], 32.); b = B(); M_ = onto(tuple(p[0]), tuple(nn[0])); e = B(); e.cyl((0, 6, 0), 29, -14, 'nickel', 'y', 40); e.cyl((0, -8, 0), 24, -5, 'black_metal', 'y', 40); e.prism(rrect(-7, -20, 7, 20, 3, 2), -13, -17, 'warnred'); b.join(e, M_)
    for k in (1, -1): q, n2 = SG.at([k*62.], [V(560)], 25.); e = B(); e.prism(outline(rrect(-28, -16, 28, 16, 4, 3), 6), -4, 1, 'nickel'); e.box(-24, 24, -3, 0, -3, 3, 'nickel'); b.join(e, onto(tuple(q[0]), tuple(n2[0])))
    c.part('Harness', 'Buckles', b, .6, 'One turn of the round buckle frees all the belts.')
    b, m = B(), B(); lz(b, [(168, 0), (196, 0), (198, 2), (198, 12), (194, 15), (172, 15), (168, 12), (168, 0)], 'black_metal', 120); [b.join(B().cyl((188, 0, 14.4), 4, 2.4, 'nickel', 'z', 6), Matrix.Rotation(2*pi*i/28, 4, 'Z')) for i in range(28)]; lz(b, [(150, 6), (166, 6), (166, 24), (150, 24), (150, 6)], 'alum', 120); [b.box(-152, 152, y-14, y+14, 12, 26, 'black_metal') for y in (-80, 80)]; [b.box(x-14, x+14, -120, 120, 24, 34, 'black_metal') for x in (-110, 110)]; c.part('Swivel base', 'Swivel ring', b, .8, 'Round bolted ring under each seat, as in the interior photo.', recalc=True)
    for k in (1, -1): m.box(*sorted((k*96, k*124)), -200, 150, 34, 50, 'nodea'); m.prism(Polygon([(-190, 46), (-120, 46), (-150, 178), (-180, 184)]).buffer(-6).buffer(6), *sorted((k*126, k*134)), 'black_metal', 'x'); m.prism(Polygon([(60, 46), (150, 46), (170, 170), (120, 160)]).buffer(-6).buffer(6), *sorted((k*126, k*134)), 'black_metal', 'x')
    rod(m, (-130, -160, 120), (130, -160, 120), 9, 'nickel', 20); rod(m, (-130, 120, 110), (130, 120, 110), 9, 'nickel', 20); box_(m, -40, 40, -60, 60, 34, 84, 'black_metal', 8); m.cyl((0, 60, 60), 24, 60, 'nodea', 'y', 32); c.part('Swivel base', 'Seat rails and motor', m, 1, 'Slides and turns the seat. '+ILL, recalc=True); return c
