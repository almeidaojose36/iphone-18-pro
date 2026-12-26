"""Premium cabin kit shared by both SkyNomad cars: sculpted seats with real seam lines, stitching and piping, door trim, wood, metal and ambient light."""
from common import *
from common import _font as _f
def _cells(n=512, k=34, seed=5):
    """tiling leather pebble: rounded cells with creases between them"""
    r = np.random.default_rng(seed); g = (np.stack(np.meshgrid(np.arange(k), np.arange(k)), -1).reshape(-1, 2)+r.random((k*k, 2)))*n/k; y, x = np.mgrid[0:n, 0:n]; a = np.full((n, n), 1e9); b = a.copy()
    for px, py in g: dx, dy = np.abs(x-px), np.abs(y-py); d = np.hypot(np.minimum(dx, n-dx), np.minimum(dy, n-dy)); m = d < a; b = np.where(m, a, np.minimum(b, d)); a = np.where(m, d, a)
    h = np.clip((b-a)/(n/k)*2.2, 0, 1)**.6; return (h-h.mean())/h.std()
def lux_materials():
    def new(k, *a, **q):
        if k in M: bpy.data.materials.remove(M[k])
        return mat(k, *a, **q)
    peb = _cells(); sm = grain('smudge', 9); N1 = normal_img('leather_pebble', peb, .42)
    def hide(k, name, c, rough=.44): new(k, name, c, 0, rough, coat=.12, tex=img(k+'_hide', np.clip((1+sm*.004+peb*.010)[..., None]*np.array(c, float), 0, 255)), ntex=N1, nstr=.55, rtex=rough_img(k+'_sheen', rough, 0, peb*-.5+sm*.06, .1), uv=boxuv(70))
    hide('leather', 'Cream Nappa leather', (205, 190, 168)); hide('leather2', 'Cream Nappa leather, sides', (188, 172, 150)); hide('hideb', 'Espresso leather', (62, 47, 39), .4); hide('dash', 'Cream stitched dashboard leather', (196, 181, 159), .5)
    n = 256; y, x = np.mgrid[0:n, 0:n]; h = np.zeros((n, n)); k = 8                                             # punched holes, staggered
    for i in range(k):
        for j in range(k):
            for d in (0, .5): cx, cy = (i+d)*n/k, (j+d)*n/k; dx, dy = np.abs(x-cx), np.abs(y-cy); h = np.maximum(h, np.clip(1.25-np.hypot(np.minimum(dx, n-dx), np.minimum(dy, n-dy))/3.4, 0, 1))
    c = np.array((205, 190, 168.)); new('leatherp', 'Perforated Nappa leather', tuple(c), 0, .5, tex=img('perforated', c*(1-.62*h[..., None])), ntex=normal_img('perforated_n', -h*2.2, .5), nstr=.9, uv=boxuv(44))
    y, x = np.mgrid[0:512, 0:512]; w = grain('brush', 12); q = np.sin((y/512*2*pi*7)+2.2*np.sin(x/512*2*pi)+.9*np.sin(x/512*4*pi+1)+w*.35); t = 1+q*.16+w*.09; cw = np.array((74, 47, 32.)); new('walnut', 'Open-pore walnut', tuple(cw), 0, .34, coat=.35, tex=img('walnut_grain', np.clip(t[..., None]*cw, 0, 255)), ntex=normal_img('walnut_pores', w, .05), nstr=.5, uv=lambda p, n_: (p[1]/420, p[2]/150) if abs(n_[0]) > .6 else (p[0]/420, (p[1]+p[2])/150))
    new('cuacc', 'Brushed copper accent', (158, 112, 86), .9, .34); new('ambient', 'Ambient light line', (255, 150, 92), 0, .4, emit=1.7); new('stitch', 'Contrast stitching', (238, 226, 204), 0, .7); new('stitchd', 'Copper stitching', (176, 112, 74), 0, .6); new('pipe2', 'Espresso piping', (74, 56, 45), 0, .45)
    y, x = np.mgrid[0:128, 0:128]; g = np.zeros((128, 128))
    for i in range(4):
        for d in (0, .5):
            for j in range(4): g = np.maximum(g, (np.hypot((x-(i+d)*32+16) % 32-16, (y-(j+d)*32+16) % 32-16) < 8.5)*1.)
    c = np.array((170, 164, 156.)); new('spk', 'Perforated metal grille', tuple(c), .85, .34, tex=img('speaker_holes', c*(1-.9*g[..., None])), uv=boxuv(18)); new('crystal', 'Crystal control', (206, 214, 222), .1, .03, coat=1., alpha=.6); new('mat2', 'Woven floor mat', (74, 67, 60), 0, .95, tex=img('mat_weave', np.clip((1+np.random.default_rng(8).normal(size=(256, 256))*.2)[..., None]*np.array((74, 67, 60.)), 0, 255)), uv=boxuv(90))
S5 = lambda t: (lambda t: t*t*(3-2*t))(np.clip(t, 0, 1))
class Pad:
    """upholstered cushion. Local x = across, v = along, d = out of the seat. ins(v) = half width of the middle panel, w(v) = half width"""
    def __init__(s, L, w, T, ins, bol, rows=(), R=44, Rb=20, crown=9, end=(40, 40), solid=False):
        s.L, s.w, s.T, s.ins, s.bol, s.rows, s.R, s.Rb, s.cr, s.end, s.solid = L, w if callable(w) else (lambda v: w), T, ins if callable(ins) else (lambda v: ins), bol if callable(bol) else (lambda v: bol), rows, R, Rb, crown, end, solid
    def depth(s, x, v):
        a, i, w = abs(x), s.ins(v), s.w(v); z = s.T+s.cr*(1-min(1, a/w)**2)*max(0., sin(pi*min(max(v/s.L, 0), 1)))**.5
        if not s.solid: z += s.bol(v)*S5((a-i-4)/max(w-i-s.R*.75, 12))-7.5*math.exp(-((a-i)/5.)**2)
        for r in s.rows:
            if a < i+2 or s.solid: z -= 7*math.exp(-((v-r)/5.)**2)
        return z
    def inset(s, v):
        """how much the cross-section shrinks near both ends"""
        q = 0.
        for d, R in ((v, s.end[0]), (s.L-v, s.end[1])):
            if d < R: q = max(q, R-math.sqrt(max(0, R*R-(R-d)**2)))
        return q
    def ring(s, v):
        """half section from the middle of the front round to the middle of the back: (x, d, panel)"""
        i, w, R, Rb, k = s.ins(v), s.w(v), s.R, s.Rb, s.inset(v); out = [(i*t, s.depth(i*t, v)-k, 'p') for t in (0, .3, .55, .78, .9)]+[(i+q, s.depth(i+q, v)-k, 'p' if q < 0 else 's') for q in (-7, -3.5, 0, 3.5, 7)]
        xa = w-R*.8; out += [(i+7+(xa-i-7)*t, s.depth(i+7+(xa-i-7)*t, v)-k, 's') for t in (.35, .7, 1)] if xa > i+10 else []; x0, d0 = max(xa, i+8), out[-1][1]; rx = w-k-x0; h = min(R*1.25, d0-Rb-4)
        out += [(x0+rx*sin(a), d0-h*(1-cos(a)), 's') for a in np.linspace(0, pi/2, 9)[1:]]; x1 = x0+rx; out += [(x1-Rb*(1-cos(a)), k+Rb-Rb*sin(a), 'b') for a in np.linspace(0, pi/2, 5)[0:]]; out += [((x1-Rb)*t, k, 'b') for t in (.5, 0)]; return out
    def stations(s):
        v = set(np.linspace(0, s.L, max(8, int(s.L/26))))
        for r in s.rows: v = {q for q in v if abs(q-r) > 14} | {r+q for q in (-10, -5, 0, 5, 10)}
        e0, e1 = s.end; v = {q for q in v if e0 < q < s.L-e1} | {e0*(1-cos(a)) for a in np.linspace(0, pi/2, 7)} | {s.L-e1*(1-cos(a)) for a in np.linspace(0, pi/2, 7)}; return sorted(v)
    def build(s, b, M_, front='leatherp', side='leather', back='leather2'):
        V, F = [], {'p': [], 's': [], 'b': []}; vs = s.stations(); n = None
        for v in vs:
            r = s.ring(v); n = len(r); V += [tuple(M_ @ Vector((x, v, d))) for x, d, _ in r]+[tuple(M_ @ Vector((-x, v, d))) for x, d, _ in r[1:-1][::-1]]; tag = [q[2] for q in r]
        m = 2*n-2
        for i in range(len(vs)-1):
            for j in range(m): q = tag[j] if j < n-1 else tag[m-j-1]; F[q].append([i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j])
        F['b'] += [list(range(m))[::-1], [(len(vs)-1)*m+j for j in range(m)]]; o = len(b.v); b.v += V
        for k, mt in (('p', front), ('s', side), ('b', back)):
            for f in F[k]: b.f.append([o+q for q in f]); b.m.append(s._k(b, mt))
        return s
    @staticmethod
    def _k(b, mt):
        if mt not in b.k: b.k.append(mt)
        return b.k.index(mt)
    def stitch(s, b, M_, m='stitch', v0=24, v1=24, rows=True):
        """two lines of thread beside every seam"""
        def dash(p, q):
            a, c = Vector(p), Vector(q); d = (c-a).normalized(); nrm = Vector((0, 0, 1)); t = d.cross(nrm)*.75; b.add([tuple(M_ @ x) for x in (a+t, a-t, c-t, c+t, (a+c)/2+nrm*1.1)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], m)
        for sg in (-1, 1):
            for o in (-10, 10):
                v = v0
                while v < s.L-v1-6: P = [(sg*(s.ins(q)+o), q, s.depth(s.ins(q)+o, q)-s.inset(q)+.5) for q in (v, v+6)]; dash(*P); v += 9.5
        for r in s.rows if rows else ():
            for o in (-10, 10):
                w = s.ins(r)-14; x = -w
                while x < w-6: dash((x, r+o, s.depth(x, r+o)-s.inset(r)+.5), (x+6, r+o, s.depth(x+6, r+o)-s.inset(r)+.5)); x += 9.5
        return s
    def piping(s, b, M_, m='pipe2', r=2.7):
        """bead along the outer edge, up one side, over the top and down the other"""
        P = []
        for v in [q for q in s.stations() if q > 30]: g = [q for q in s.ring(v) if q[2] == 's']; x, d, _ = g[-5]; P.append((x+1.2, v, d+1.2))
        t = P[-1]; top = [(t[0]*k, s.L-1-3*k*k, t[2]) for k in (.8, .4, 0, -.4, -.8)]; Q = [Vector(p) for p in P+top+[(-x, v, d) for x, v, d in P[::-1]]]; Q = [M_ @ q for q in Q]; sweep(b, Q, [(r*cos(a), r*sin(a)) for a in np.arange(6)*pi/3], m, up=tuple((M_.to_3x3() @ Vector((0, .35, 1))).normalized())); return s
BACK = lambda x, y, z, deg: Matrix.Translation((x, y, z)) @ Matrix.Rotation(radians(-deg), 4, 'X') @ Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))           # v up, d forwards
BASE = lambda x, y, z, deg=3: Matrix.Translation((x, y, z)) @ Matrix.Rotation(radians(-deg), 4, 'X') @ Matrix(((-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))        # v towards the front, d up
def lux_seat(x, fy, zs=700, kind='front', tilt=20, zf=520):
    """one sculpted seat, foot of the backrest at fy, underside of the cushion at zs. Returns cushions, headrest, back shell with trim, base"""
    b, h, t, p = B(), B(), B(), B(); hw = 262; sg = 1 if x > 0 else -1; arm = kind != 'front'; up = lambda v: v/620.
    w = lambda v: hw*(.90+.10*S5(up(v)*3))*(1-.24*S5((up(v)-.66)/.36)); ins = lambda v: 118+34*S5(up(v)*1.7)-30*S5((up(v)-.62)/.4); bol = lambda v: 50*(1-S5((up(v)-.5)/.42))+4
    bk = Pad(620, w, 118, ins, bol, (505,) if not arm else (150, 230, 310, 390, 470), end=(30, 56)); MB = BACK(x, fy+112, zs+66, tilt); bk.build(b, MB).stitch(t, MB).piping(t, MB)
    cw = lambda v: hw*(.94+.06*S5(v/300))-10*S5((v-500)/80); ci = lambda v: 140+10*S5(v/300); cb = lambda v: 40*(1-.55*S5((v-330)/220)); cu = Pad(585, cw, 118, ci, cb, (400,) if not arm else (110, 200, 290, 380, 470), end=(26, 62)); MC = BASE(x, fy+4, zs, 4); cu.build(b, MC).stitch(t, MC).piping(t, MC)
    hd = Pad(196, lambda v: 134-10*S5((v-110)/80), 92, 92, 9, (), R=40, Rb=26, crown=12, end=(44, 50)); MH = BACK(x, fy+112, zs+66, tilt) @ Matrix.Translation((0, 636, 14)); hd.build(h, MH, 'leather', 'leather', 'leather2').stitch(h, MH, v0=36, v1=40).piping(h, MH); [h.join(B().cyl((s_*58, 40, 600), 6.5, 70, 'nickel', 'z', 18), Matrix.Translation((x, fy+112, zs+66)) @ Matrix.Rotation(radians(-tilt), 4, 'X') @ Matrix.Translation((0, -90, 0))) for s_ in (-1, 1)]
    f = B(); MF = Matrix.Translation((x, fy+112, zs+66)) @ Matrix.Rotation(radians(-tilt), 4, 'X'); sh = rnd(Polygon([(-214, 40), (214, 40), (222, 330), (186, 540), (-186, 540), (-222, 330)]), 46); f.prism(sh, -4, 13, 'hideb', 'y'); f.prism(outline(sh.buffer(-3), 3.4), 11, 15, 'cuacc', 'y'); pk = rnd(Polygon([(-158, 80), (158, 80), (150, 270), (-150, 270)]), 22); f.prism(pk, 12, 21, 'leather2', 'y'); f.prism(rrect(-150, 262, 150, 270, 3, 3), 20, 24, 'satin', 'y')
    if not arm: f.prism(rrect(-128, 330, 128, 490, 12, 6), 12, 20, 'gloss', 'y'); f.prism(rrect(-118, 340, 118, 480, 8, 6), 19.4, 20.6, 'piano', 'y')
    t.join(f, MF); fq = lambda y: fy+y; skirt = rnd(Polygon([(fq(-566), zs-52), (fq(-540), zs+52), (fq(-160), zs+66), (fq(30), zs+92), (fq(74), zs+50), (fq(60), zs-52)]), 34)
    if arm:
        for k in (-1, 1):
            X = x+k*(hw+33); s2 = rnd(Polygon([(fq(-520), zs-90), (fq(-560), zs+150), (fq(-500), zs+226), (fq(40), zs+262), (fq(110), zs+170), (fq(100), zs-90)]), 56); p.prism(s2, X-34, X+34, 'leather2', 'x'); p.prism(outline(s2.buffer(-26), 3), *sorted((X+k*33, X+k*36)), 'cuacc', 'x'); a = Pad(560, 42, 52, 26, 0, (), R=20, Rb=12, crown=5, end=(26, 30)); MA = BASE(X, fq(66), zs+212, -3.6); a.build(b, MA, 'leather', 'leather', 'leather2').stitch(t, MA)
            p.prism(rrect(X-26, fq(-500), X+26, fq(-360), 12, 5), zs+268, zs+273, 'walnut', 'z') if k == sg else None
        lg = Pad(210, 232, 78, 128, 10, (70, 140), R=30, Rb=16, end=(24, 34)); ML = Matrix.Translation((x, fq(-606), zs+74)) @ Matrix.Rotation(radians(64), 4, 'X') @ Matrix(((-1, 0, 0, 0), (0, -1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))); lg.build(b, ML).stitch(t, ML); p.prism(rrect(x-hw, fq(-500), x+hw, fq(96), 50, 6), zs-120, zs+8, 'leather2', 'z')
    else:
        p.prism(rrect(x-hw+8, fq(-520), x+hw-8, fq(40), 40, 6), zs-52, zs+12, 'hideb', 'z'); [p.prism(skirt, *sorted((x+k*(hw-8), x+k*(hw+12))), 'leather2', 'x') for k in (-1, 1)]; [p.prism(outline(skirt.buffer(-5), 2.6), *sorted((x+k*(hw+11), x+k*(hw+13.6))), 'cuacc', 'x') for k in (-1, 1)]
        X = x+sg*(hw+12); p.prism(rrect(fq(-440), zs-26, fq(-190), zs+24, 23, 6), *sorted((X-sg, X+sg*6)), 'walnut', 'x'); [p.prism(q, *sorted((X+sg*5, X+sg*13)), 'nickel', 'x') for q in (rrect(fq(-414), zs-8, fq(-322), zs+7, 7, 5), rrect(fq(-300), zs-18, fq(-284), zs+18, 7, 5))]; ringlathe(p, [(17, 0), (17, 7), (14, 9), (.01, 9)], 'nickel', (X+sg*5, fq(-236), zs), sg, 32, 'x')
        p.prism(rrect(x-196, fq(-490), x+196, fq(-20), 30, 6), zf+34, zs-50, 'trimdk', 'z'); [p.box(x+q-20, x+q+20, fq(-540), fq(70), zf+8, zf+34, 'satdk') for q in (-190, 190)]
    return b, h, t, p
def bench(c, grp, fy, zs=700, tilt=22, hw=(196, 96), nm='Rear bench'):
    """three-seat rear bench with a folding middle arm rest"""
    b, h, t, p = B(), B(), B(), B(); X = hw[0]+2*hw[1]-hw[1]+4; up = lambda v: v/620.
    for x, w_ in ((-(hw[1]+hw[0]+3), hw[0]), ((hw[1]+hw[0]+3), hw[0]), (0, hw[1])):
        mid = x == 0; side = 0 if mid else (1 if x > 0 else -1); w = lambda v, w_=w_: w_*(1-.1*S5((up(v)-.72)/.3)); ins = lambda v, w_=w_: w_*(.62+.07*S5(up(v)*1.6)-.1*S5((up(v)-.62)/.4)); bol = lambda v, mid=mid: (0 if mid else 26*(1-S5((up(v)-.5)/.42)))+3
        MB = BACK(x, fy+112, zs+66, tilt); bk = Pad(610, w, 116 if not mid else 74, ins, bol, (490,), R=34, end=(28, 46)); bk.build(b, MB, 'leatherp' if not mid else 'leather').stitch(t, MB); (not mid) and bk.piping(t, MB)
        MC = BASE(x, fy+4, zs, 6); cu = Pad(560, w_, 122, lambda v, w_=w_: w_*.68, 0 if mid else 16, (380,), R=34, end=(24, 60)); cu.build(b, MC, 'leatherp' if not mid else 'leather').stitch(t, MC); (not mid) and cu.piping(t, MC)
        hd = Pad(150 if not mid else 110, 128 if not mid else 92, 84, 84 if not mid else 56, 7, (), R=36, Rb=24, crown=10, end=(40, 44)); MH = BACK(x, fy+112, zs+66, tilt) @ Matrix.Translation((0, 622, 14)); hd.build(h, MH, 'leather', 'leather', 'leather2').stitch(h, MH, v0=34, v1=36).piping(h, MH); [h.join(B().cyl((s_*46, 40, 590), 6, 60, 'nickel', 'z', 16), Matrix.Translation((x, fy+112, zs+66)) @ Matrix.Rotation(radians(-tilt), 4, 'X') @ Matrix.Translation((0, -86, 0))) for s_ in (-1, 1)]
    ar = Pad(430, hw[1]-10, 74, hw[1]-34, 2, (), R=22, Rb=14, crown=4, end=(20, 34)); MA = BASE(0, fy-34, zs+222, 2); ar.build(b, MA, 'leather', 'leather', 'leather2').stitch(t, MA); e = B(); e.prism(rrect(-62, 226, 62, 396, 14, 5), 77, 83, 'walnut', 'z'); [ringlathe(e, [(33, 5), (33, 0), (29, 0), (29, -1), (.01, -1)], 'satin', (q*30-0, 268+0*q, 83), 1, 40, 'z') for q in (-1, 1)] if 0 else None; e.prism(outline(rrect(-62, 226, 62, 396, 14, 5), 3), 82, 85, 'satin', 'z'); e.v = [(a, q, d) for a, q, d in e.v]; t.join(e, MA)
    W = 2*hw[0]+hw[1]+2; p.prism(rrect(-W, fy-520, W, fy+60, 40, 6), zs-60, zs+10, 'hideb', 'z'); p.prism(rrect(-W+20, fy-480, W-20, fy+30, 30, 6), 526, zs-58, 'carpet', 'z'); e = B(); sh = rnd(Polygon([(-W+14, 20), (W-14, 20), (W-34, 570), (-W+34, 570)]), 30); e.prism(sh, -4, 12, 'carpet', 'y'); [e.box(q-2, q+2, 11.5, 14, 30, 560, 'satdk') for q in (hw[1]+3,)]; p.join(e, Matrix.Translation((0, fy+112, zs+66)) @ Matrix.Rotation(radians(-tilt), 4, 'X'))
    [p.box(q-14, q+14, fy-14, fy+6, zs+108, zs+136, 'trimdk') or p.box(q-9, q+9, fy-17, fy-10, zs+114, zs+130, 'buckle') for q in (-hw[1]-60, -hw[1]+30, hw[1]+60)]
    c.part(grp, nm+' cushions', b, 0, 'Sculpted cushions in cream leather. Tiny holes let air through.', recalc=True, smooth=50); c.part(grp, nm+' headrests', h, 0, 'Three headrests on steel posts.', recalc=True, smooth=50); c.part(grp, nm+' stitching and piping', t, 0, 'Double stitching, dark piping and a walnut tray in the arm rest.', smooth=50); c.part(grp, nm+' frame and backing', p, 1.6, 'Dark leather base and carpeted back.')
def seam(b, pts, m='stitchd', step=10., l=6.5, w=1.6, up=(0, 0, 1)):
    """visible stitching along a 3D path"""
    P, s = roundpath(pts, 8, 2.); u = Vector(up).normalized()
    for q in np.arange(0, s[-1]-l, step):
        a, c = [Vector([np.interp(z, s, P[:, k]) for k in range(3)]) for z in (q, q+l)]; t = (c-a).normalized().cross(u)*w/2; b.add([tuple(z) for z in (a+t, a-t, c-t, c+t, (a+c)/2+u*1.1)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], m)
    return b
def door_trim(put, pb, skin_, W, G2, zone_, lin_, panel_, k_, front, P):
    """premium inner door: leather panel, walnut band, ambient light, metal handle, padded arm rest, speaker grille. zone_ maps (y, z) outlines to the skin"""
    T_ = lambda p, r=16, k=12: rnd(zone_(p), r).intersection(lin_.buffer(-k)); s = Sheet(); band = T_([(k_(-820), 1004), (k_(-300), 1016), (k_(90), 1034), (k_(90), 968), (k_(-260), 948), (k_(-820), 946)], 14, 10); pk = T_([(k_(-700), 690), (k_(40), 690), (k_(20), 590), (k_(-250), 560), (k_(-690), 570)], 34)
    panel_(s, W, lin_.difference(pk), 'dash', 8, off=-104, cell=(24, 20), roll=5); up_ = lin_.intersection(zone_([(-1100, 1052), (1500, 1052), (1500, 1400), (-1100, 1400)])).buffer(-5); panel_(s, G2, up_, 'hideb', 7, off=9, cell=(24, 18), roll=3); put('Lining', 'Leather door lining', s, 'Cream leather below, dark leather along the window.')
    s = Sheet(); panel_(s, G2, band, 'walnut', 7, off=9, cell=(20, 14), roll=2.5); put('Lining', 'Walnut band', s, 'Real-wood style trim.'+' Illustrative.'); s = Sheet(); panel_(s, G2, band.buffer(5).difference(band.buffer(1)), 'cuacc', 5, off=10, cell=(20, 12), roll=1.4); ln = zone_([(k_(-820), 938), (k_(-260), 940), (k_(90), 960), (k_(90), 955), (k_(-260), 935), (k_(-820), 933)]).intersection(lin_.buffer(-14)); panel_(s, G2, ln, 'ambient', 3, off=8, cell=(20, 8), roll=1); put('Lining', 'Copper edge and ambient light', s, 'A warm line of light runs along the cabin at night.')
    s = Sheet(); panel_(s, W, pk.buffer(8), 'carpet', 6, off=-90, cell=(26, 22)); ar = T_([(k_(-640), 880), (k_(-140), 896), (k_(-150), 800), (k_(-600), 786)], 34); panel_(s, G2, ar, 'leather', 62, off=54, cell=(16, 12), roll=20); sw = T_([(k_(-600), 868), (k_(-420), 874), (k_(-420), 846), (k_(-600), 840)], 10); panel_(s, G2, sw, 'gloss', 6, off=58, cell=(20, 12), roll=2); [panel_(s, G2, T_([(k_(-592)+i*40, 864), (k_(-592)+i*40+28, 866), (k_(-592)+i*40+28, 850), (k_(-592)+i*40, 848)], 4), 'nickel', 5, off=61, cell=(20, 12), roll=1.5) for i in range(4)]; ins = T_([(k_(-560), 1004), (k_(-400), 1008), (k_(-400), 966), (k_(-560), 962)], 15); panel_(s, G2, ins, 'gloss', 4, off=12, cell=(18, 12), roll=1); panel_(s, G2, ins.buffer(-6).intersection(zone_([(k_(-560), 992), (k_(-390), 996), (k_(-390), 978), (k_(-560), 974)])), 'nickel', 10, off=20, cell=(18, 10), roll=3); put('Lining', 'Arm rest, handle and switches', s, 'Padded arm rest with window switches, and a metal door handle above.')
    b = B(); q = P(k_(-60), 640, 112); ringlathe(b, [(86, 0), (86, 7), (80, 10), (77, 5), (74, 5)], 'cuacc', q, -1, 56, 'x'); ringlathe(b, [(76, 5), (60, 8), (.01, 9.5)], 'spk', q, -1, 56, 'x'); pb('Lining', 'Speaker grille', b, 0, 'Perforated metal over the door speaker.', recalc=True, smooth=50)
def lux_steering(c, x, y, z, tilt=24, pedals=True, zf=520):
    """leather steering wheel with stitched grips, metal spokes, switches and paddles"""
    M_ = Matrix.Translation((x, y, z)) @ Matrix.Rotation(radians(tilt), 4, 'X') @ Matrix.Rotation(pi, 4, 'Z'); b, t, col_ = B(), B(), B(); R_ = 181; N = 96; P = [Vector((R_*cos(a), 0, max(R_*sin(a)*.97, -R_*.86))) for a in np.arange(N)*2*pi/N]
    V = []; k = 16
    for i, p in enumerate(P):
        d = (P[(i+1) % N]-P[i-1]).normalized(); u = p.normalized(); a = math.degrees(math.atan2(p.z, p.x)) % 180; g = 1+.13*math.exp(-((min(a, 180-a)-14)/15)**2); s_ = Vector((0, 1, 0)); V += [p+(u*13.5*cos(q)+s_*17*sin(q))*g for q in np.arange(k)*2*pi/k]
    b.add(V, [[i*k+j, i*k+(j+1) % k, ((i+1) % N)*k+(j+1) % k, ((i+1) % N)*k+j] for i in range(N) for j in range(k)], 'hideb'); seam(t, [tuple(p*(1-13.8/p.length)) for p in P], 'stitch', 7, 4.6, 1.3, (0, -1, .01)); hub = rnd(Polygon([(-84, 44), (84, 44), (92, 4), (58, -62), (-58, -62), (-92, 4)]), 26)
    b.prism(hub, -20, 30, 'dash2'); b.prism(hub.buffer(-7), -27, -20, 'hideb'); b.prism(outline(hub.buffer(-3), 2.4), -22, -19.4, 'cuacc'); pl, m_ = mi_(46); b.prism(pl, -29.5, -26.5, 'nickel'); b.prism(m_, -30, -29, 'letter')
    for s_ in (-1, 1):
        sp = rnd(Polygon([(s_*78, 34), (s_*176, 26), (s_*178, -10), (s_*78, -26)]), 8); b.prism(sp, -6, 10, 'satin'); q = affinity.translate(rrect(-28, -21, 28, 21, 9, 5), s_*122, 4); b.prism(q, -12, -5, 'gloss'); [b.prism(affinity.translate(rrect(-9, -5, 9, 5, 3, 4), s_*122+i*13, 4+j*9), -13.4, -11, 'satdk') for i in (-1, 1) for j in (-1, 1)]; ringlathe(b, [(7, 0), (7, 5), (5.4, 6.4), (.01, 6.4)], 'nickel', (s_*122, -12, 4), -1, 28)
        b.prism(rnd(Polygon([(s_*92, 74), (s_*150, 96), (s_*156, 30), (s_*96, 18)]), 10), 24, 29, 'satin')
        rod(col_, (s_*36, 60, 4), (s_*138, 48, 34), 6.5, 'trimdk', 14, 8.5); col_.cyl((s_*138-6, 48, 34), 9, 12, 'satin', 'x', 18)
    b.prism(rnd(Polygon([(-17, -56), (17, -56), (24, -158), (-24, -158)]), 6), -2, 10, 'satin'); rod(col_, (0, 34, 0), (0, 230, -30), 36, 'trimdk', 32); b.join(t); w_ = c.part('Steering wheel', 'Steering wheel', B().join(b, M_), .5, 'Stitched leather rim with metal spokes. Drawn on the left, as in the photos.', origin=(x, y, z), recalc=True, smooth=45); steered(w_, (0, cos(radians(tilt)), sin(radians(tilt))), 450, 450); c.part('Steering wheel', 'Steering column and stalks', B().join(col_, M_), .5, 'Holds the wheel. The stalks work the indicators and wipers.'+' Illustrative.', recalc=True)
def mi_(w):
    h = w*.62; pl = rrect(-w/2, -h/2, w/2, h/2, h*.46, 10); s = w/90.; bar = lambda x0, z0, x1, z1: rect(x0*s, z0*s, x1*s, z1*s); return pl, unary_union([rrect(-26*s, -13*s, 9*s, 13*s, 8*s, 5).difference(rrect(-20*s, -20*s, 3*s, 7*s, 4*s, 4)).difference(rect(-40*s, -30*s, 40*s, -12.9*s)), bar(-12, -13, -5, 2), bar(15, -13, 22, 13)])
def pedals(c, zf=520, x0=340):
    b = B(); [b.prism(rrect(x-w2, z0, x+w2, z1, 9, 5), -960, -950, 'nickel') or [b.box(x-w2+6, x+w2-6, -948, -945, z, z+5, 'rubber') for z in np.arange(z0+8, z1-8, 11)] or beam(b, (x, -956, z1-10), (x, -1040, z1+150), 16, 10, 'arm', 3) for x, w2, z0, z1 in ((x0, 46, 640, 710), (x0+100, 26, 590, 710))]; c.part('Steering wheel', 'Pedals', b, 1, 'Brake and accelerator in brushed metal. Illustrative.')
