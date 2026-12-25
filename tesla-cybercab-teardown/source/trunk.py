"""The trunk, rebuilt after the open-hatch photo: moulded surround with a rounded opening, cargo tub, hatch lining that nests into it, struts and cable conduits."""
from body import *
HATCH_ANG = 55                                                   # opening angle that puts the tail panel where the photo shows it
BN_ = 750.                                                       # half width of the working domain (t along the car, b across)
ss = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
_I = spline([(893, 1165), (960, 1150), (1060, 1122), (1200, 1066), (1400, 972), (1600, 862), (1780, 742), (1920, 628), (2005, 548), (2036, 530), (2062, 527)], 5.)
LT = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_I, axis=0), axis=1))]; TT = np.arange(0, LT[-1], 5.); FT = TT/TT[-1]
Iy, Iz = [np.interp(TT, LT, _I[:, k]) for k in (0, 1)]           # centre curve of the surround (y, z)
seamz, seamx = lambda y: np.interp(y, AY, P4z), lambda y: np.interp(y, AY, P4x)
tail_y = lambda x: np.interp(np.abs(x), *zip(*TAILP))
_o = [(0, 893, None), (.2, 1190, None), (.42, 1480, None), (.6, 1740, None), (.72, 1900, None), (.765, 1935, None), (.79, 1946, 862), (.835, 1950, 792), (.848, 2034, 772), (.90, 2036, 660), (.955, 2038, 545), (.975, 2039, 529), (1, 2041, 527)]
Oy = np.interp(FT, [q[0] for q in _o], [q[1] for q in _o]); Oz = np.interp(FT, [q[0] for q in _o], [q[2] if q[2] else float(seamz(q[1]))-46 for q in _o])
k_ = np.exp(-.5*(np.arange(-6, 7)/1.)**2); k_ /= k_.sum(); _sm = lambda v: np.convolve(np.pad(v, 6, 'edge'), k_, 'valid'); Oy, Oz = _sm(Oy), _sm(Oz)
_side = np.array([float(CABIN.at(y, CABIN.b_of(y, max(z, 535.), 2)[0])[0][0, 0]) for y, z in zip(Oy, Oz)])-20      # inner face of the painted quarter
XS = _sm(np.where(FT < .765, seamx(Oy)-9, np.where(FT < .842, np.interp(FT, [.765, .79, .842], [672, 664, 660]), _side)))
t_of = lambda y: float(np.interp(y, Iy, TT)); f_of = lambda t: np.interp(t, TT, FT)
BI = 540.                                                        # inside this half width b is simply x; the rest stretches to the painted edge
def bx(t, x): X_ = float(np.interp(t, TT, XS)); a = abs(x); return math.copysign(a if a <= BI else BI+(a-BI)*(BN_-BI)/(X_-BI), x)
dom = lambda pts: np.array([(t, bx(t, x)) for t, x in pts])       # (t, x) -> (t, b)
b_ax = np.arange(-BN_, BN_+.1, 5.)
def _grid(z_up=0., disp=None, blend=True, ref=(0, 900, -4000)):
    f = FT[:, None]; ab = np.abs(b_ax)[None, :]; ax = np.where(ab <= BI, ab, BI+(ab-BI)*(XS[:, None]-BI)/(BN_-BI)); X = ax*np.sign(b_ax)[None, :]; u = np.clip((ax-515)/(XS[:, None]-515), 0, 1); lo = ss(f, .5, .6); w_ = ss(u, .45+.17*lo, .80-.07*lo)*(1 if blend else 0)
    Y = Iy[:, None]*(1-w_)+Oy[:, None]*w_; Z = Iz[:, None]*(1-w_)+Oz[:, None]*w_; sh = ss(f, .955, .985); Y = Y*(1-sh)+np.minimum(Y+45, tail_y(X)-32)*sh
    dy, dz = np.gradient(Iy), np.gradient(Iz); l = np.hypot(dy, dz); ny, nz = (-dz/l)[:, None], (dy/l)[:, None]                                   # outward (up and back) in the side view
    if disp: d = disp(np.broadcast_to(f, X.shape), ax, u); Y, Z = Y+ny*d, Z+nz*d
    return Grid(TT, b_ax, np.stack([X, Y, Z+z_up], 2), ref)
def _relief(f, ax, u):
    """height of the moulding: band round the seal, valley with a step at its head, pocket with a sloping floor"""
    band = 16*(1-ss(ax, 552, 562))*(1-ss(f, .93, .96)); low = ss(f, .52, .528)*(1-ss(f, .93, .942)); val = -30*ss(u, .2, .24)*(1-ss(u, .6, .64))*low
    pk = ss(u, .27, .29)*(1-ss(u, .55, .57)); pocket = -62*pk*ss(f, .765, .772)*(1-ss(f, .81, .90)); crease = 10*ss(u, .80, .84)*(1-ss(u, .93, .97))*ss(f, .3, .4)*(1-ss(f, .77, .8))
    return band+val+pocket+crease
SG_ = _grid(disp=_relief, ref=(0, 900, -4000))
def opening(grow=0.):
    """rounded D: small corners at the roof, big ones at the bumper"""
    t0, t1 = t_of(1052), t_of(1962); half = [(t0, 0), (t0, 385), (t0+18, 440), (t0+70, 474), (t0+190, 492), (t0+480, 505), (t1-330, 503), (t1-215, 487), (t1-115, 440), (t1-45, 365), (t1-8, 270), (t1, 180), (t1, 0)]
    q = spline(half[1:-1], 14); p = np.vstack([[half[0]], q, [half[-1]]]); g = Polygon(np.vstack([dom(p), dom(p)[::-1]*[1, -1]])).buffer(0); return g.buffer(grow) if grow else g
OPN = opening()
def sp(t, x, d=0.): return Vector(SG_.at(t, bx(t, x), d)[0][0])

def surround(c):
    G = c.group; G('Trunk surround', (0, 760, 520), .05, .8); g = 'Trunk surround'; full = rect(4, -BN_+2, TT[-1]-4, BN_-2); C1 = (10, 10)
    s = Sheet(); pk = []
    for k in (-1, 1): ts = np.linspace(.768, .885, 14)*TT[-1]; xo = lambda t, u: 515+u*(float(np.interp(t, TT, XS))-515); pk.append(Polygon(dom([(t, k*xo(t, .285)) for t in ts]+[(t, k*xo(t, .555)) for t in ts[::-1]])).buffer(0))
    pk = unary_union(pk); panel(s, SG_, full.difference(OPN.buffer(4)).difference(pk), 'mould', 12, 'trimdk', cell=C1, roll=1.2); panel(s, SG_, pk.buffer(1), 'trimdk', 8, cell=C1, roll=.4); place_sheet(c, g, 'Moulded surround', s, 'One dark moulding from the roof edge to the tail lamps. The steps and pockets stiffen it.')
    s = Sheet(); panel(s, SG_, OPN.buffer(5).difference(OPN.buffer(-2)), 'trimdk', 86, off=2, cell=(16, 16), roll=1.5); place_sheet(c, g, 'Opening collar', s, 'Leads into the cargo tub.')
    s = Sheet(); panel(s, SG_, OPN.buffer(30).difference(OPN.buffer(3)), 'rubber', 9, off=8, cell=(14, 14), roll=4); panel(s, SG_, OPN.buffer(24).difference(OPN.buffer(10)), 'rubber', 11, off=17, cell=(14, 14), roll=5); place_sheet(c, g, 'Hatch seal', s, 'Double rubber lip all round. The hatch lining presses on it.')
    b = B(); ys = np.arange(930, 2052, 22.)
    for k in (-1, 1): sweep(b, [(k*(float(seamx(y))-12), y, float(seamz(y))-31) for y in ys], [(-5, -13), (5, -13), (5, 13), (-5, 13)], 'rubber')
    c.part(g, 'Side weatherstrips', b, 0, 'Rubber under the painted edge.', recalc=True)
    b = B()
    for k in (-1, 1): b.prism(Polygon([(k*735, 2058), (k*661, 1950), (k*661, 1943), (k*735, 2050)]).buffer(0), 758, 902, 'gold', 'z')
    c.part(g, 'Painted returns', b, .5, 'Painted edge of the rear quarters, folded inwards.')
    # joints beside the centre section, striker, clips
    b = B(); t0 = t_of(1985)
    for k in (-1, 1): sweep(b, [sp(t, k*283, .3) for t in np.linspace(t0, TT[-1]-6, 16)], [(-1.3, -1), (1.3, -1), (1.3, 1), (-1.3, 1)], 'rubber', up=(0, .5, 1))
    p = sp(t_of(2004), 0); b.prism(rrect(-34, p.y-18, 34, p.y+18, 5, 4), p.z-3, p.z+4, 'steel', 'z'); sweep(b, [(-15, p.y, p.z), (-15, p.y+6, p.z+26), (15, p.y+6, p.z+26), (15, p.y, p.z)], [(4*cos(a), 4*sin(a)) for a in np.arange(8)*pi/4], 'steel', up=(0, 1, 0)); c.part(g, 'Latch striker', b, .5, 'Steel loop the latch grips.', recalc=True)
    # brackets under the roof edge, strut ball mounts
    b = B()
    for k in (-1, 1):
        q = affinity.scale(Polygon([(232, 1236), (392, 1236), (372, 1160), (352, 1150), (268, 1150), (250, 1166)]).buffer(-6).buffer(6), k, 1, origin=(0, 0)); w = affinity.scale(rrect(272, 1158, 348, 1206, 20, 6), k, 1, origin=(0, 0)); b.prism(q.difference(w), 892, 900, 'gold'); b.prism(w.buffer(2), 890, 894, 'rubber')
        q = affinity.scale(rrect(462, 1166, 548, 1228, 10, 4), k, 1, origin=(0, 0)); b.prism(q, 892, 899, 'gold'); b.cyl((k*500, 899, 1192), 13, 6, 'rubber', 'y', 24)
    sec = [(x, float(CABIN.at(880, CABIN.top([(x, 880)])[0, 1])[0][0, 2])) for x in np.linspace(0, 575, 40)]; sec = [(-x, z) for x, z in sec[:0:-1]]+sec; hi = Polygon([(x, z-18) for x, z in sec]+[(575, 1090), (-575, 1090)]).buffer(0); b.prism(hi, 868, 872, 'trimdk'); b.prism(Polygon([(x, z-17) for x, z in sec]+[(x, z-46) for x, z in sec[::-1]]).buffer(0), 884, 890, 'gold')
    c.part(g, 'Hinge brackets', b, .8, 'Painted brackets under the roof edge, where the cables pass.')
    b = B(); L = Vector((0, *BL))
    for k in (-1, 1): b.prism(rrect(BL[0]-30, BL[1]-54, BL[0]+30, BL[1]-6, 8, 4), k*553-4, k*553+4, 'trimdk', 'x'); b.cyl((k*553-14, *BL), 10, 28, 'steel', 'x', 20)
    c.part(g, 'Strut mounts', b, .6)
cs_ = lambda pts: Polygon(CABIN.side(dense(pts, 12))).buffer(0)

def tub(c):
    g = 'Cargo tub'; zf, y0, y1 = 486, 680, 1950; W0, W1 = 462, 508; wx = lambda y: np.interp(y, [y0, 1500, y1], [W0, W1, W1]); top = lambda y: float(np.interp(y, Iy, Iz))-14 if y > 1000 else 1122
    b = B(); bulk = rrect(-W0-6, zf-4, W0+6, 1120, 40, 8); X = np.arange(8)*108.-378; ch = [rrect(x-19, zf+44, x+19, 1048, 17, 6) for x in X]; b.prism(bulk, 656, 664, 'trimdk'); b.prism(bulk.difference(unary_union(ch)), 662, 684, 'tub')
    for x in X: b.prism(Polygon([(662, zf+40), (690, zf+40), (690, zf+50), (662, zf+74)]), x-22, x+22, 'tub', 'x')
    for i in (0, 1, 3, 5, 6): x = X[i]+54; b.prism(rrect(x-23, 752, x+23, 1036, 5, 3), 684, 686, 'dark'); [b.box(x-21, x+21, 685, 690, z, z+11, 'tub') for z in range(756, 1030, 19)]
    b.prism(outline(bulk.buffer(-12), 10), 684, 694, 'tub'); c.part(g, 'Ribbed bulkhead', b, 1.5, 'Wall between seats and luggage: eight pressed channels and five columns of air slots.')
    b = B(); b.prism(Polygon([(-W0, y0), (W0, y0), (W1, 1500), (W1, y1), (-W1, y1), (-W1, 1500), (-W0, y0)]), zf-8, zf, 'trimdk', 'z'); [b.box(x-29, x+29, 700, 1850, zf, zf+6, 'tub') for x in np.arange(13)*68.-408]; c.part(g, 'Load floor', b, 1.5, 'Flat slatted floor.')
    ys = np.r_[np.arange(y0, y1, 40.), y1]; b = B(); n = len(ys); V = [(wx(y)-d, y, z) for d in (0, 9) for y in ys for z in (zf, top(y))]; F = [[i*2, i*2+2, i*2+3, i*2+1] for i in range(n-1)]+[[2*n+i*2, 2*n+i*2+1, 2*n+i*2+3, 2*n+i*2+2] for i in range(n-1)]+[[i*2+1, i*2+3, 2*n+i*2+3, 2*n+i*2+1] for i in range(n-1)]+[[0, 1, 2*n+1, 2*n], [2*n-2, 4*n-2, 4*n-1, 2*n-1]]
    b.add(V, F, 'tubcar'); both(b); c.part(g, 'Carpeted side walls', b, 0, 'Black carpet on both sides.', recalc=True)
    b = B(); b.prism(rrect(-W0-20, y0-20, W0+20, 1056, 20, 5), 1108, 1116, 'trimdk', 'z'); b.prism(rrect(-430, y0+10, 430, 1040, 40, 6), 1101, 1109, 'tub', 'z'); c.part(g, 'Tub roof', b, 1.5, 'Closes the tub under the roof edge.')
    b = B(); zs = float(np.interp(1962, Iy, Iz)); b.prism(Polygon([(1790, zf), (1846, zs-32), (1952, zs-30), (1952, zf-8), (1790, zf-8)]), -470, 470, 'trimdk', 'x')
    for k in (-1, 1):
        b.prism(rrect(k*232-160, 1862, k*232+160, 1944, 10, 4), zs-34, zs-22, 'mould', 'z')
        for i in range(4): x = k*232-120+i*80; b.prism(Polygon([(1862, zs-23), (1880, zs-10), (1930, zs-10), (1944, zs-23)]), x-24, x+24, 'mould', 'x')
    c.part(g, 'Sill plates', b, 1.2, 'Take the knocks when luggage slides in.')

# ---- struts: body end (y, z) beside the opening, hatch end near the latch
BL, BP = (1176., 1112.), (1950., 926.)
def struts():
    L, P = Vector((0, *BL)), Vector((0, *BP)); d = (P-L).normalized(); n = (P-L).length; a = Comp('HSTRA', 'Hatch strut, rod'); a.group('Rod', (0, 0, 120)); b = B(); rod(b, d*8, d*(n*.52), 6, 'nickel', 20); b.cyl((-9, 0, 0), 12, 18, 'trimdk', 'x', 20); a.part('Rod', 'Strut rod', b, .3, 'Slides out as the hatch opens.')
    r = Comp('HSTRB', 'Hatch strut, cylinder'); r.group('Cylinder', (0, 0, 120)); b = B(); rod(b, -d*10, -d*(n-60), 11, 'arm', 28); rod(b, -d*(n-60), -d*(n-52), 11.5, 'rubber', 24, 8); b.cyl((-9, 0, 0), 12, 18, 'trimdk', 'x', 20); r.part('Cylinder', 'Strut cylinder', b, .4, 'Powered strut that lifts and holds the hatch.'); return a, r
def strut_drive(a, hat, moving, up, win, ctrl):
    """each half turns about its own end; the moving end follows the hatch"""
    py, pz = BP[0]-HP[1], BP[1]-HP[2]; ly, lz = BL[0]-HP[1], BL[1]-HP[2]; c0 = math.atan2(lz-pz, ly-py); a.rotation_mode = 'XYZ'; a['strut'] = [py, pz, ly, lz, radians(HATCH_ANG), float(moving)]; a['open'] = 'hatch'; a['hwin'] = [.35, .9]
    def dv(path, i, ex):
        d = (a.driver_remove(path, i), a.driver_add(path, i))[1].driver; d.type = 'SCRIPTED'
        for n, o, p in (('t', hat, 'rotation_axis_angle[0]'), ('e', ctrl, '["explode"]')): v = d.variables.new(); v.name = n; v.targets[0].id = o; v.targets[0].data_path = p
        d.expression = ex
    off = 0. if c0 < 1.5 else 2*pi; dv('rotation_euler', 0, f'(atan2({lz:.2f}-({py:.2f}*sin(t)+{pz:.2f}*cos(t)),{ly:.2f}-({py:.2f}*cos(t)-{pz:.2f}*sin(t)))-({c0:.5f})+9.424778)%6.283185-3.141593')
    if moving: dv('location', 1, f'({HP[1]}+{py:.2f}*cos(t)-{pz:.2f}*sin(t))*{U}'); dv('location', 2, f'({HP[2]}+{py:.2f}*sin(t)+{pz:.2f}*cos(t)+{up}*smoothstep({win[0]},{win[1]},e))*{U}')

# ---- hatch lining: same section as the surround, lifted clear of the seal, then pressed up into the hatch
def _line(f, ax, u):
    y = np.interp(f, FT, Iy); room = np.clip(np.interp(y, AY, sil)-np.interp(f, FT, Iz)-46-62, 0, 125)*.86; ed = lambda a, b, r, v: ss(v, a, a+r)*(1-ss(v, b-r, b))
    tray = ed(.13, .755, .035, f)*(1-ss(ax, 428, 462)); box_ = (1-ss(ax, 218, 232))*ss(f, .2+.05*(1-ss(ax, 80, 130)), .225+.05*(1-ss(ax, 80, 130)))*.85; win = ed(.27, .70, .018, f)*ss(ax, 252, 266)*(1-ss(ax, 392, 408))
    return 46+room*(tray*.7*(1-box_)+win*.3)+6*ed(.80, .945, .02, f)*(1-ss(ax, 330, 350))
def lining(c, put):
    s = Sheet(); e_ = S['hatch'].buffer(-12); panel(s, CABIN, e_.difference(S['hatch'].buffer(-60)), 'trimdk', 3, off=-14.6, cell=(26, 26)); put('Inner frame', 'Black edge trim', s, 'Hides the painted flange.')
    LG_ = _grid(disp=_line, blend=False, ref=(0, 900, 9000)); p = Polygon(np.vstack([dom([(t, 508) for t in np.linspace(t_of(985), t_of(2010), 40)]), dom([(t, -508) for t in np.linspace(t_of(2010), t_of(985), 40)])])).buffer(-50).buffer(50)
    s = Sheet(); panel(s, LG_, p, 'tub', 34, 'trimdk', cell=(13, 13), roll=4); put('Inner trim', 'Hatch lining', s, 'Deep moulded lining with a raised centre and a rounded pocket on each side.')
    o = tuple(-v for v in HP); q = lambda t, x, d=0.: Vector(LG_.at(t, bx(t, x), d)[0][0]); mv = lambda b: b.v.__setitem__(slice(None), [(x, y+o[1], z+o[2]) for x, y, z in b.v])
    def frame_at(t, x): n = Vector(LG_.at(t, bx(t, x))[1][0]); u_ = (q(t+12, x)-q(t-12, x)).normalized(); return Matrix.Translation(q(t, x)) @ Matrix((u_.cross(n), -n, u_)).transposed().to_4x4()   # local -y points out of the lining
    b = B(); e = B(); e.prism(cham(-46, -30, 46, 34, 9), 2, -30, 'satin'); e.prism(rrect(-13, -32, 13, 12, 9, 5), -30, -33, 'dark'); e.box(-5, 5, -38, -30, -26, 2, 'steel'); b.join(e, frame_at(t_of(1955), 0)); mv(b); c.part('Inner trim', 'Power latch', b, 1.2, 'Pulls the hatch shut. '+ILL, recalc=True)
    b = B(); e = B(); e.prism(rrect(-38, -15, 38, 15, 14, 6), 1, -5, 'gloss'); [e.prism(rrect(k*17-12, -7, k*17+12, 7, 5, 4), -5, -7.5, 'satin') for k in (-1, 1)]; b.join(e, frame_at(t_of(1955), -225))
    for x, t in ((455, t_of(1040)), (-455, t_of(1040)), (470, t_of(1985)), (-470, t_of(1985))): e = B(); ringlathe(e, [(17, 0), (17, 9), (13, 13), (.01, 13)], 'rubber', (0, 0, 0), -1, 24); b.join(e, frame_at(t, x))
    e = B(); ringlathe(e, [(20, 0), (20, 2.5), (16, 3), (15, 1), (.01, 1)], 'trimdk', (0, 0, 0), -1, 28); b.join(e, frame_at(t_of(1420), 0)); mv(b); c.part('Inner trim', 'Close button and rubber stops', b, .5, 'Buttons that close the hatch, and stops that keep it quiet.', recalc=True)
    # strut brackets and the loom crossing the hinge. Points are given in the open pose and turned back
    b = B(); 
    for k in (-1, 1): b.prism(rrect(BP[0]-28, BP[1]-8, BP[0]+28, BP[1]+34, 8, 4), k*545+10*k-4, k*545+10*k+4, 'trimdk', 'x'); b.cyl((k*545-12, *BP), 8, 24, 'steel', 'x', 20)
    mv(b); c.part('Inner frame', 'Strut brackets', b, .6)
    R = Matrix.Rotation(radians(-HATCH_ANG), 4, 'X'); cl = lambda P: [tuple(R @ Vector(p)) for p in P]; b = B()
    for k in (-1, 1):
        P = cl([(k*x, y, z) for x, y, z in spline3([(96, 34, 10), (150, 40, 8), (205, 58, -14), (262, 66, -48), (318, 40, -76)], 40)]); n = len(P)
        for i in range(n-1): p_, q_ = Vector(P[i]), Vector(P[i+1]); rod(b, p_, p_.lerp(q_, .55), 12, 'rubber', 14); rod(b, p_.lerp(q_, .5), q_, 9.5, 'rubber', 14)
        rod(b, *[Vector(v) for v in cl([(k*60, 32, 12), (k*112, 36, 9)])], 16, 'trimdk', 16)
        W = cl([(k*x, y, z) for x, y, z in spline3([(545, 70, 60), (520, 62, 20), (478, 60, -10), (472, 44, -44), (496, 14, -66)], 16)]); [rod(b, Vector(W[i]), Vector(W[i+1]), 5, 'rubber', 10) for i in range(len(W)-1)]
    c.part('Inner frame', 'Cable conduits', b, 0, 'Ribbed hoses that carry the wiring across the hinge.')
def spline3(P, n):
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; import numpy.polynomial.polynomial as pp; t = np.linspace(0, d[-1], n); return np.stack([pp.polyval(t/d[-1], pp.polyfit(d/d[-1], P[:, k], 4)) for k in range(3)], 1)
