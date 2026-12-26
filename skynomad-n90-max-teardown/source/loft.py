"""Pop-up roof: hinged lid, canvas tent and folding arms, drawn raised as in the photos. Lines traced from the side photo."""
from skin import *
RAISED = [(2145., 1980.), (69., 2786.)]; ZB, ZT = 1797., 1826.               # underside of the raised lid: rear end, front end
LID_L = math.hypot(RAISED[1][0]-RAISED[0][0], RAISED[1][1]-RAISED[0][1]); LA = math.atan2(RAISED[1][1]-RAISED[0][1], RAISED[0][0]-RAISED[1][0]); Y1_, Y0_ = 2094., 2094.-LID_L
def _pivot():
    c, s = cos(-LA), sin(-LA); R = np.array([[c, -s], [s, c]]); return np.linalg.solve(np.eye(2)-R, np.array(RAISED[0])-R @ np.array([Y1_, ZB]))
PV = _pivot(); LPOS = (0, float(PV[0]), float(PV[1])); RAISE = Matrix.Rotation(-LA, 4, 'X'); LDEG = math.degrees(LA)     # turning by +LDEG lowers the lid
def up_(b):
    """closed position -> raised, relative to the pivot"""
    T = RAISE @ Matrix.Translation((0, -LPOS[1], -LPOS[2])); b.v = [tuple(T @ Vector(p)) for p in b.v]
    if hasattr(b, 'n'): R3 = RAISE.to_3x3(); b.n = [tuple(R3 @ Vector(p)) for p in b.n]
    return b
HWX = 662.
def lid():
    c = Comp('LID', 'Pop-up roof lid'); G = c.group; G('Roof shell', (0, 0, 420), 0, .7); G('Seal and edge'); G('Lining', (0, 0, -420), .1, .8); a = np.arange(Y0_-20, Y1_+20.1, 5.); bx = np.arange(-HWX-15, HWX+15.1, 5.); yy, xx = np.meshgrid(a, bx, indexing='ij'); d0 = np.minimum(np.minimum(yy-Y0_, Y1_-yy), HWX-np.abs(xx)); q = 130.
    dx, dy = np.clip(np.abs(xx)-(HWX-q), 0, None), np.clip(np.maximum(Y0_+q-yy, yy-(Y1_-q)), 0, None); d = np.where((dx > 0) & (dy > 0), q-np.hypot(dx, dy), d0); t = np.clip(d/130, -.2, 1); z = ZB+22+54*(1-(1-t)**2.2*np.sign(1-t))+14*(1-(xx/HWX)**2)
    dip = lambda x0, w, y0, y1, dep: dep*(1-sm_((np.abs(xx-x0)-w)/14))*sm_((yy-y0)/50)*sm_((y1-yy)/50); z = z-dip(235, 34, Y0_+330, Y1_-260, 8)-dip(-235, 34, Y0_+330, Y1_-260, 8)-dip(0, 92, Y0_+400, Y1_-330, 6); L = Grid(a, bx, np.stack([xx, yy, z], 2), None)
    if L.N[200, 100, 2] < 0: L.N, L.sg = -L.N, -L.sg
    o = rrect(Y0_, -HWX, Y1_, HWX, 130, 16); s = Sheet(); panel(s, L, o.buffer(-2), 'paint', 34, 'trimdk', cell=(20, 20), roll=6); place_sheet(c, 'Roof shell', 'Painted roof shell', up_(s), 'Stiff shell in body colour. Two long grooves stop it from flexing.')
    ym = (Y0_+400+Y1_-330)/2; tx = affinity.affine_transform(letters('SKYNOMAD', 1190, True, 1.12, .92), [1, 0, 0, -1, ym, 0]); s = Sheet(); panel(s, L, tx, 'paint', 3, off=3.4, cell=(20, 20), roll=1.6, back=False); fr_ = rrect(Y0_+396, -98, Y1_-326, 98, 22, 6); panel(s, L, outline(fr_, 7), 'paint', 3, off=2.4, cell=(24, 24), roll=2, back=False); place_sheet(c, 'Roof shell', 'Embossed SKYNOMAD', up_(s), 'The name pressed into the lid, as in the rear and top photos.')
    b = B(); r = affinity.affine_transform(o, [0, 1, 1, 0, 0, 0]); b.prism(outline(r.buffer(-3), 26), ZB-2, ZB+30, 'trim', 'z'); b.prism(outline(r.buffer(-10), 14), ZB-14, ZB-1, 'rubber', 'z'); c.part('Seal and edge', 'Edge frame and seal', up_(b), 2, 'Presses on the roof and keeps rain out when the lid is down.'); b = B(); b.prism(rrect(-560, Y0_+20, 560, Y0_+110, 30, 6), ZB-16, ZB+10, 'gloss', 'z'); b.prism(rrect(-420, Y0_+50, 420, Y0_+64, 6, 4), ZB-19, ZB-15, 'ledw', 'z'); b.prism(rrect(-560, Y1_-110, 560, Y1_-20, 30, 6), ZB-16, ZB+10, 'gloss', 'z'); [b.box(x-40, x+40, Y0_+76, Y0_+100, ZB-26, ZB-12, 'arm') for x in (-480, 480)]; c.part('Seal and edge', 'Front light bar and latches', up_(b), 1.5, 'Light above the tent and the catches that hold the lid down.'+ILL_)
    b = B()                                                  # four round parking sensors let into the lid
    for x in (-540, 540):
        for y in (Y0_+190, Y1_-190): z_ = ZB+22+54+14*(1-(x/HWX)**2); turn(b, solid(17, 9, 2), 'trimdk', (x, y, z_-5), 'z', n=36); turn(b, ring_(11, 13, 1.2, .3), 'satdk', (x, y, z_+4), 'z', n=36)
    c.part('Roof shell', 'Ultrasonic roof sensors', up_(b), 0, 'Feel for low ceilings and branches while the car is parked. The photos do not show them, so their places are a guess.'+ILL_)
    b = B(); hole = rrect(-300, Y0_+330, 300, Y0_+760, 40, 6); b.prism(r.buffer(-34).difference(hole), ZB+28, ZB+36, 'fabric', 'z'); b.prism(outline(hole.buffer(14), 14), ZB+18, ZB+30, 'satin', 'z'); c.part('Lining', 'Beige lid lining', up_(b), 1.5, 'Soft ceiling above the bed.'); b = B(); b.prism(hole.buffer(-1), ZB+26, ZB+31, 'ledw', 'z'); c.part('Lining', 'Ceiling light panel', up_(b), 0, 'The cutaway photo shows a bright panel here.')
    b = B()
    for s_ in (-1, 1):
        for y in (Y0_+640, Y1_-420): b.box(s_*612-20, s_*612+20, y-60, y+60, ZB-16, ZB+12, 'strut'); rod(b, (s_*612-14, y, ZB-20), (s_*612+14, y, ZB-20), 9, 'steel', 20)
    c.part('Seal and edge', 'Arm brackets', up_(b), 1.2, 'The folding arms bolt on here.'); return c
# ---------------------------------------------------------------- tent
Y0B, Y1B, XB_, Y0T, Y1T, XT_ = -98., 1915., 590., 92., 1948., 575.; ztop = lambda y: RAISED[0][1]+(RAISED[0][0]-y)*math.tan(LA)-6
_rs = np.random.default_rng(11)
def wrinkle(n, m, amp, sl):
    """cloth folds: smoothed noise, stretched along the pull of the fabric"""
    from numpy.fft import fft2, ifft2, fftfreq
    r = _rs.normal(size=(n, m)); fx, fy = np.meshgrid(fftfreq(n, 5.), fftfreq(m, 5.), indexing='ij'); u, v = fx*cos(sl)+fy*sin(sl), -fx*sin(sl)+fy*cos(sl); H = np.exp(-(u*48)**2*2)*np.exp(-(v*260)**2*2)*(np.hypot(fx, fy) > 1/900.); w = np.real(ifft2(fft2(r)*H)); return w/np.abs(w).max()*amp
def wall(P00, P10, P01, P11, out, amp=6.):
    """four corners -> cloth grid, domain u, v in mm"""
    P00, P10, P01, P11 = [np.array(p, float) for p in (P00, P10, P01, P11)]; W, H_ = np.linalg.norm(P10-P00), 1000.; a = np.arange(0, W+5, 5.); b = np.arange(0, H_+5, 5.); u, v = np.meshgrid(a/W, b/H_, indexing='ij'); u, v = np.clip(u, 0, 1), np.clip(v, 0, 1); P = ((1-u)*(1-v))[..., None]*P00+(u*(1-v))[..., None]*P10+((1-u)*v)[..., None]*P01+(u*v)[..., None]*P11
    o = np.array(out, float); e = np.minimum(np.minimum(u*W, (1-u)*W), np.minimum(v, 1-v)*H_)/90; e = np.clip(e, 0, 1); dsp = (wrinkle(len(a), len(b), amp, .5)+wrinkle(len(a), len(b), amp*.8, -.4))*e+16*np.sin(pi*u)*np.sin(pi*v)*0-14*np.sin(pi*u)*np.sin(pi*v); G = Grid(a, b, P+dsp[..., None]*o, None)
    if np.sum(G.N[len(a)//2, 60]*o) < 0: G.N, G.sg = -G.N, -G.sg
    return G, W
def tent():
    c = Comp('TENT', 'Roof tent'); G = c.group; G('Tent fabric', (0, 0, 200), 0, .6); G('Tent windows', (0, 0, 200), 0, .6); G('Support arms', (0, 0, 760), .1, .8); G('Sleeping mat', (0, 0, -260), .1, .8); G('Base frame', (0, 0, -560), 0, .7); zb = ZT+4
    L, LW = wall((XB_, Y0B, zb), (XB_, Y1B, zb), (XT_, Y0T, ztop(Y0T)), (XT_, Y1T, ztop(Y1T)), (1, 0, 0)); F, FW = wall((-XB_, Y0B, zb), (XB_, Y0B, zb), (-XT_, Y0T, ztop(Y0T)), (XT_, Y0T, ztop(Y0T)), (0, -1, 0)); K, KW = wall((-XB_, Y1B, zb), (XB_, Y1B, zb), (-XT_, Y1T, ztop(Y1T)), (XT_, Y1T, ztop(Y1T)), (0, 1, 0))
    def sv(pts):
        out = []
        for y, z in pts:
            u = (y-Y0B)/(Y1B-Y0B)
            for _ in range(12): yt = Y0T+u*(Y1T-Y0T); v = (z-zb)/(ztop(yt)-zb); yb = Y0B+u*(Y1B-Y0B); u += (y-(yb+(yt-yb)*v))/(Y1B-Y0B)
            out.append((u*LW, v*1000))
        return out
    wa = rnd(zone(sv, sp_([(425, 412), (444, 306), (460, 291), (488, 288), (502, 297), (525, 398), (521, 414), (430, 415)])), 40); wb = rnd(zone(sv, sp_([(258, 392), (262, 376), (292, 362), (382, 323), (404, 328), (406, 348), (390, 402), (372, 415), (278, 418), (264, 410)])), 40); wf = rnd(rect(FW/2-424, 112, FW/2+424, 850), 62); wk = rnd(rect(KW/2-380, 200, KW/2+380, 800), 60); full = rect(0, 0, LW, 1000)
    pv = lambda G_: panel; s = Sheet(); cloth = lambda a, G_, W_, ws: panel(a, G_, rect(0, 0, W_, 1000).difference(ws.buffer(-2)), 'canvas', 5, cell=(20, 20), roll=1); sd_ = Sheet(); cloth(sd_, L, LW, unary_union([wa, wb])); place_sheet(c, 'Tent fabric', 'Canvas side, left', sd_, 'Weatherproof canvas. It folds itself flat when the lid comes down.'); place_sheet(c, 'Tent fabric', 'Canvas side, right', mirrored(sd_), 'Weatherproof canvas. It folds itself flat when the lid comes down.')
    s = Sheet(); cloth(s, F, FW, wf); place_sheet(c, 'Tent fabric', 'Canvas front', s, 'Leans back, as in the side photo.'); s = Sheet(); cloth(s, K, KW, wk.buffer(-900)); place_sheet(c, 'Tent fabric', 'Canvas rear', s, 'Low rear wall behind the bed.')
    def win(a, G_, w): panel(a, G_, w.buffer(1), 'mesh', 3, off=-3, cell=(20, 20), roll=.6); panel(a, G_, w.buffer(5).difference(w.buffer(-8)), 'piping', 5, off=4, cell=(16, 16), roll=2.5); panel(a, G_, outline(w.buffer(-34), 2), 'piping', 1, off=-1.6, cell=(24, 24), roll=.4, back=False)
    a = Sheet(); win(a, L, wa); win(a, L, wb); place_sheet(c, 'Tent windows', 'Side windows, left', a, 'Roll-up windows with brown edging.'); place_sheet(c, 'Tent windows', 'Side windows, right', mirrored(a), 'Roll-up windows with brown edging.'); s = Sheet(); win(s, F, wf); tx = letters('SKYNOMAD', 610, True, 1.22, 1.42); panel(s, F, affinity.scale(affinity.translate(tx, FW/2, 0), 1, 1000/965, origin=(FW/2, 0)).buffer(0) if 0 else affinity.translate(tx, FW/2, 726), 'letterg', 0, off=-1.6, cell=(24, 24)); place_sheet(c, 'Tent windows', 'Front window', s, 'Large front window with the printed name.')
    b = B(); tb = [(5*cos(q), 5*sin(q)) for q in np.arange(8)*pi/4]
    for s_ in (-1, 1): [sweep(b, [Vector((s_*XB_, y0, zb)).lerp(Vector((s_*XT_, y1, ztop(y1))), t) for t in np.linspace(0, 1, 12)], tb, 'canvas') for y0, y1 in ((Y0B, Y0T), (Y1B, Y1T))]
    sweep(b, [(-XB_, Y0B, zb+16), (XB_, Y0B, zb+16), (XB_, Y1B, zb+16), (-XB_, Y1B, zb+16)], [(-5, -12), (5, -12), (5, 12), (-5, 12)], 'mesh', True); c.part('Tent fabric', 'Seams and hem', b, 0, 'Doubled cloth where the load is highest.', recalc=True)
    # folding arms, both sides
    b = B(); X = 614; q = lambda px: sp_([px])[0]
    def arm(p0, p1, w=26, x=X): (y0, z0), (y1, z1) = q(p0), q(p1); beam(b, (x, y0, z0), (x, y1, z1), 9, w, 'strut', 3, up=(0, 1, 0) if abs(z1-z0) > abs(y1-y0) else (0, 0, 1)); [rod(b, (x-12, y, z), (x+12, y, z), 11, 'steel', 20) for y, z in ((y0, z0), (y1, z1))]
    arm((403, 437), (447, 283)); arm((489, 438), (404, 403), 24, X-13); arm((180, 440), (237, 377), 22); arm((203, 396), (250, 416), 20, X-12); arm((249, 440), (249, 415), 22, X-12); y0, z0 = q((412, 400)); y1, z1 = q((437, 310)); rod(b, (X+16, y0, z0), (X+16, (y0+y1)/2, (z0+z1)/2), 11, 'arm', 24); rod(b, (X+16, (y0+y1)/2, (z0+z1)/2), (X+16, y1, z1), 5.5, 'nickel', 20); [rod(b, (X, y, z), (X+24, y, z), 7, 'steel', 16) for y, z in ((y0, z0), (y1, z1))]; pairb(c, 'Support arms', 'Folding arms', b, 1., 'Grey arms carry the lid. Gas springs help it up. In the car a motor drives them.')
    b = B(); m0, m1 = q((262, 436)), q((282, 440))
    for s_ in (-1, 1): beam(b, (s_*608, -96, 1800), (s_*608, 1950, 1792), 36, 30, 'trimdk', 6); [beam(b, (s_*610, y, 1822), (s_*610, y+70, 1822), 32, 24, 'arm', 5) for y in (q((403, 437))[0]-35, q((489, 438))[0]-35, q((180, 440))[0]-35, q((249, 440))[0]-35)]; b.prism(rrect(*sorted((s_*588, s_*630))[:1], m1[0]-40, max(s_*588, s_*630), m0[0]+60, 14, 5), 1812, 1840, 'trimdk', 'z')
    beam(b, (-606, -96, 1806), (606, -96, 1806), 36, 24, 'trimdk', 6); beam(b, (-606, 1950, 1792), (606, 1950, 1792), 36, 30, 'trimdk', 6); [beam(b, (-610, y, 1818), (610, y, 1818), 60, 14, 'body', 4) for y in (170, 1400)]; c.part('Base frame', 'Black base frame', b, 1.5, 'Rails and motor units that bolt the roof to the car.')
    b = B(); o = rrect(Y0_, -HWX, Y1_, HWX, 130, 16).buffer(-9).exterior; q = []                       # closes the joint between the flat lid and the curved roof
    for t in np.arange(200)/200:
        y, x = o.interpolate(t, True).coords[0]; x = math.copysign(min(abs(x), float(edge_x(y))+3), x); q.append((x, y, float(hz(ROOFG, x, y)[0])))
    top = ZB-13; V = []; c_ = (0, 990)
    for x, y, z in q: k = 1-22/math.hypot(x, y-c_[1]); V += [(x, y, z-6), (x, y, max(top, z+3)), (x*k, c_[1]+(y-c_[1])*k, max(top, z+3)), (x*k, c_[1]+(y-c_[1])*k, z-6)]
    n = len(q); b.add(V, [[i*4+j, i*4+(j+1) % 4, ((i+1) % n)*4+(j+1) % 4, ((i+1) % n)*4+j] for i in range(n) for j in range(4)], 'gloss'); c.part('Base frame', 'Roof surround', b, 0, 'Shaped to the curved roof. The lid closes on it, so no gap is left.'+ILL_, recalc=True, smooth=50)
    b = B(); [cushion(b, -556, 556, y0, y1, 1834, 1896, 'fabric', n=9) for y0, y1 in ((1352, 1880), (840, 1346))]; b.prism(rrect(-560, 840, 560, 1884, 30, 5), 1824, 1836, 'trimdk', 'z'); c.part('Sleeping mat', 'Sleeping mat', b, 0, 'Two-part mattress for the roof bed.'+ILL_, recalc=True, smooth=60); return c
