"""Car-body surfacing. A surface is a dense grid of points over a flat domain (a, b) in millimetres; panels are shapes cut out of that domain.
Car space: X right seen from the front, front of the car = -Y, Z up, ground = 0, Y = 0 halfway between the axles.
Outlines are typed in as read off the photos."""
from lib import *

# ---------------------------------------------------------------- smooth curves
def pchip(xs, vs, q):
    xs, vs, q = np.asarray(xs, float), np.asarray(vs, float), np.asarray(q, float); h = np.diff(xs); d = np.diff(vs)/h; m = np.zeros_like(vs)
    if len(xs) > 2:
        w1, w2 = 2*h[1:]+h[:-1], h[1:]+2*h[:-1]; ok = d[:-1]*d[1:] > 0; m[1:-1][ok] = (w1+w2)[ok]/(w1[ok]/d[:-1][ok]+w2[ok]/d[1:][ok])
    m[0], m[-1] = d[0], d[-1]; i = np.clip(np.searchsorted(xs, q)-1, 0, len(h)-1); t = (q-xs[i])/h[i]; t = np.clip(t, -5, 6); o = (t < 0) | (t > 1)
    r = vs[i]*(1+2*t)*(1-t)**2+m[i]*h[i]*t*(1-t)**2+vs[i+1]*t*t*(3-2*t)+m[i+1]*h[i]*t*t*(t-1)
    return np.where(o, np.where(t < 0, vs[0]+m[0]*(q-xs[0]), vs[-1]+m[-1]*(q-xs[-1])), r)
def fair(pts, q, sigma=45., step=5.):
    """value table [(y, v)...] -> smooth function sampled at q: shape-preserving spline, then a light blur so highlights run cleanly"""
    xs, vs = zip(*pts); g = np.arange(min(q[0], xs[0])-4*sigma, max(q[-1], xs[-1])+4*sigma, step); v = pchip(xs, vs, g); k = np.arange(-int(3*sigma/step), int(3*sigma/step)+1); w = np.exp(-.5*(k*step/sigma)**2); w /= w.sum()
    return np.interp(q, g, np.convolve(np.pad(v, len(k)//2, 'reflect', reflect_type='odd'), w, 'valid'))
def spline(pts, step=8., tight=2):
    """smooth curve through points (any dimension), resampled at an even step"""
    P = np.asarray(pts, float); n = len(P); c = P.copy()
    for _ in range(tight*4):
        e = np.vstack([2*c[0]-c[1], c, 2*c[-1]-c[-2]]); c = c+(P-(e[:-2]+4*e[1:-1]+e[2:])/6)
    e = np.vstack([2*c[0]-c[1], c, 2*c[-1]-c[-2]]); q = np.linspace(0, n-1, n*40); i = np.minimum(q.astype(int), n-2); t = (q-i)[:, None]
    C = ((1-t)**3*e[i]+(3*t**3-6*t**2+4)*e[i+1]+(-3*t**3+3*t**2+3*t+1)*e[i+2]+t**3*e[i+3])/6; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; s = np.linspace(0, L[-1], max(2, int(L[-1]/step)+1))
    return np.stack([np.interp(s, L, C[:, k]) for k in range(P.shape[1])], 1)
def dense(pts, step=8.):
    """straight-sided path, resampled"""
    P = np.asarray(pts, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s = np.unique(np.r_[np.arange(0, L[-1], step), L]); return np.stack([np.interp(s, L, P[:, k]) for k in range(P.shape[1])], 1)
def bspline_rows(C, n, sym=True):
    """C[ny, m, 2] control rows, first row = car centre line. Cubic curve across every section, sampled n times, nearly passing through the points"""
    P = C; c = C.copy(); mir = np.array([-1., 1.])
    ext = lambda c: np.concatenate([(c[:, 1:2]*mir) if sym else 2*c[:, :1]-c[:, 1:2], c, 2*c[:, -1:]-c[:, -2:-1]], 1)
    for _ in range(3): e = ext(c); c = c+(P-(e[:, :-2]+4*e[:, 1:-1]+e[:, 2:])/6)
    e = ext(c); m = C.shape[1]; q = np.linspace(0, m-1, n); i = np.minimum(q.astype(int), m-2); t = (q-i)[None, :, None]
    return ((1-t)**3*e[:, i]+(3*t**3-6*t**2+4)*e[:, i+1]+(-3*t**3+3*t**2+3*t+1)*e[:, i+2]+t**3*e[:, i+3])/6

# ---------------------------------------------------------------- surfaces
ZS = 1.
class Grid:
    """P[na, nb, 3] over evenly spaced axes a and b (mm). flip: turn the normals round"""
    def __init__(s, a, b, P, ref=None):
        s.a, s.b, s.P = a, b, P; du = np.gradient(P, a, axis=0); dv = np.gradient(P, b, axis=1); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=2, keepdims=True)+1e-9
        s.sg = 1 if ref is None or np.sum(N*(P-np.asarray(ref, float))) > 0 else -1; s.N = N*s.sg
    def _at(s, F, a, b):
        i = np.clip((a-s.a[0])/(s.a[1]-s.a[0]), 0, len(s.a)-1.001); j = np.clip((b-s.b[0])/(s.b[1]-s.b[0]), 0, len(s.b)-1.001); i0, j0 = i.astype(int), j.astype(int); u, v = (i-i0)[:, None], (j-j0)[:, None]
        return F[i0, j0]*(1-u)*(1-v)+F[i0+1, j0]*u*(1-v)+F[i0, j0+1]*(1-u)*v+F[i0+1, j0+1]*u*v
    def at(s, a, b, off=0.):
        a, b = np.atleast_1d(np.asarray(a, float)), np.atleast_1d(np.asarray(b, float)); n = s._at(s.N, a, b); n /= np.linalg.norm(n, axis=1, keepdims=True); return s._at(s.P, a, b)+n*off, n
    def b_of(s, a, val, axis):
        """b where coordinate `axis` reaches val at station a. Heights are searched from the sill up, widths from the centre line out (right-hand side)"""
        out = []; h = len(s.b)//2
        for a_, v in zip(np.atleast_1d(a), np.atleast_1d(val)):
            i = np.clip((a_-s.a[0])/(s.a[1]-s.a[0]), 0, len(s.a)-1.001); k = int(i); f = i-k; row = (s.P[k, h:, axis]*(1-f)+s.P[k+1, h:, axis]*f); bb = s.b[h:]
            if axis == 2: r, q = row[::-1], bb[::-1]
            else: r, q = row, bb
            j = np.argmax(r >= v) if (r >= v).any() else int(np.argmax(r)); j = max(j, 1); t = (v-r[j-1])/(r[j]-r[j-1]+1e-9); out.append(q[j-1]+(q[j]-q[j-1])*min(1, max(0, t)))
        return np.array(out)
    def side(s, pts): p = np.asarray(pts, float); return np.c_[p[:, 0], s.b_of(p[:, 0], p[:, 1]*ZS, 2)]          # (y, z) outline seen from the side -> domain
    def top(s, pts): p = np.asarray(pts, float); return np.c_[p[:, 1], s.b_of(p[:, 1], p[:, 0], 0)]           # (x, y) outline seen from above -> domain

class Sheet:
    """panel builder: like B, but every point carries the exact surface normal, so reflections stay smooth across trimmed edges"""
    def __init__(s): s.v, s.n, s.f, s.m, s.k, s.uv = [], [], [], [], [], []
    def _mat(s, k):
        if k not in s.k: s.k.append(k)
        return s.k.index(k)
    def add(s, v, n, f, m, uv=None):
        o = len(s.v); s.v += [tuple(p) for p in v]; s.n += [tuple(p) for p in n]; s.uv += [tuple(p) for p in (uv if uv is not None else np.zeros((len(v), 2)))]; i = s._mat(m)
        for q in f: s.f.append(tuple(o+int(j) for j in q)); s.m.append(i)
        return s
    def shift(s, d): s.v = [(p[0]+d[0], p[1]+d[1], p[2]+d[2]) for p in s.v]; return s
def cells(poly, da, db):
    """cut a domain polygon into grid cells: clean quads inside, trimmed faces along the edge"""
    a0, b0, a1, b1 = poly.bounds; idx, pts, F = {}, [], []; pr = shapely.prepared.prep(poly)
    def key(x, y):
        k = (round(x, 3), round(y, 3))
        if k not in idx: idx[k] = len(pts); pts.append(k)
        return idx[k]
    for i in range(int(math.floor(a0/da)), int(math.ceil(a1/da))):
        col = rect(i*da, b0-1, (i+1)*da, b1+1)
        if not pr.intersects(col): continue
        for j in range(int(math.floor(b0/db)), int(math.ceil(b1/db))):
            q = rect(i*da, j*db, (i+1)*da, (j+1)*db)
            if pr.contains(q): F.append([key(i*da, j*db), key((i+1)*da, j*db), key((i+1)*da, (j+1)*db), key(i*da, (j+1)*db)]); continue
            if not pr.intersects(q): continue
            for g in polys(poly.intersection(q)):
                if g.area < .05: continue
                for ring in split_holes(g):
                    r = []
                    for p in ring:
                        k = key(*p)
                        if not r or r[-1] != k: r.append(k)
                    if r[0] == r[-1]: r.pop()
                    if len(r) > 2: F.append(r)
    return np.array(pts), F
COARSE = {'body', 'body2', 'suede', 'dash2', 'foam', 'trimdk', 'white2p', 'dark'}                       # inner structure needs fewer faces than paint
def panel(sh, G, poly, m, depth=14., inner=None, off=0., cell=(24, 24), gap=0., roll=1.4, back=True, uv=None):
    """trimmed panel with a rolled edge, a return flange of `depth` and an inner skin"""
    if m in COARSE: cell = tuple(q*2 for q in cell)
    for g in polys((poly.buffer(-gap, join_style=1) if gap else poly).simplify(.22)):          # the grid lines still cut the edge, so it follows the surface
        P, F = cells(g, *cell)
        if not len(F): continue
        V, N = G.at(P[:, 0], P[:, 1], off); T = P if uv is None else np.array([uv(*p) for p in P])
        if G.sg < 0: F = [f[::-1] for f in F]
        sh.add(V, N, F, m, T)
        if depth <= 0: continue
        cnt = {}
        for f in F:
            for i in range(len(f)): cnt[(f[i-1], f[i])] = 1
        E = [e for e in cnt if (e[1], e[0]) not in cnt]; nx = {a: b for a, b in E}; out = np.zeros_like(V)
        for a, b in E: t = V[b]-V[a]; o = np.cross(t, N[a]); l = np.linalg.norm(o); out[a] += o/(l+1e-9); out[b] += o/(l+1e-9)
        ids = sorted({i for e in E for i in e}); ix = {k: i for i, k in enumerate(ids)}; o = out[ids]; o /= np.linalg.norm(o, axis=1, keepdims=True)+1e-9; v, n = V[ids], N[ids]; r = roll
        rings = [(v, n), (v+o*r*.7-n*r*.3, n*.7+o*.7), (v+o*r-n*r, o), (v+o*r-n*depth, o)]; k = len(ids); VV = np.vstack([q[0] for q in rings]); NN = np.vstack([q[1] for q in rings])
        sh.add(VV, NN, [(ix[b]+j*k, ix[a]+j*k, ix[a]+(j+1)*k, ix[b]+(j+1)*k) for a, b in E for j in range(3)], m)
        if back:
            q = inner or m; sh.add(V-N*(depth-.5), -N, [f[::-1] for f in F], q, T)
    return sh
def place_sheet(c, g, name, sh, note='', origin=None, smooth=40):
    """turn a Sheet into a finished part of component c"""
    uvf = {k: UVF.get(k) for k in sh.k}; ob = c.part(g, name, sh, 0, note, origin=origin, smooth=180); me = ob.data
    uv = me.uv_layers[0].data
    for p in me.polygons:
        if uvf[sh.k[p.material_index]] is None:
            for l in p.loop_indices: uv[l].uv = sh.uv[me.loops[l].vertex_index]
    n = np.array(sh.n); n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-9; me.normals_split_custom_set_from_vertices([tuple(q) for q in n]); return ob
def flipb(poly): return affinity.scale(poly, 1, -1, origin=(0, 0))
def ring(*parts): return Polygon(np.vstack(parts)).buffer(0)

# ================================================================ SkyNomad N90 Max: read off the photos, scaled to 5285 x 1998 mm, wheelbase 3080 mm
AXF, AXR, RF = -1540., 1540., 380.; ARC = 458.
def sy(px): return np.interp(px, [33, 35, 60, 120, 160, 246, 826, 905, 940, 965, 988], [2780, 2765, 2560, 2215, 2000, 1540, -1540, -1965, -2165, -2330, -2505])
def sp_(pts):
    """pixels in the right-hand side photo -> (y, z) in mm"""
    return [(float(sy(x)), float((785-(x-246)*5/580-y)*5.31)) for x, y in pts]
sm_ = lambda t: (lambda t: t*t*(3-2*t))(np.clip(t, 0, 1)); tab = lambda T, q: np.interp(q, *zip(*T))
def smooth_tab(T, k=12.):
    z = np.arange(100., 1990., 2.); v = tab(T, z); g = np.arange(-int(3*k/2), int(3*k/2)+1)*2; e = np.exp(-.5*(g/k)**2); e /= e.sum(); v = np.convolve(np.pad(v, len(g)//2, 'edge'), e, 'valid'); return lambda q: np.interp(q, z, v)
PLAN = [(0, -2505), (300, -2494), (602, -2439), (763, -2337), (870, -2217), (928, -2080), (960, -1900), (980, -1700), (987, -1540), (985, -1300), (980, -950), (981, -400), (983, 200), (985, 900), (988, 1300), (990, 1540), (988, 1800), (978, 2100), (961, 2350), (924, 2498), (868, 2588), (785, 2652), (602, 2712), (333, 2758), (0, 2780)]
_h = spline(PLAN, 5.); _L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_h, axis=0), axis=1))]; LT = math.floor(_L[-1]/5)*5.
S_ = np.arange(0, LT+.1, 5.); X0 = np.interp(S_, _L, _h[:, 0]); X0[0] = X0[-1] = 0; Y0 = np.interp(S_, _L, _h[:, 1]); ZG = np.arange(180., 1880., 5.)
I_MID = smooth_tab([(180, 78), (200, 70), (265, 48), (330, 32), (420, 18), (560, 7), (720, 0), (900, 2), (1000, 8), (1075, 18), (1115, 34), (1160, 62), (1257, 92), (1400, 148), (1550, 208), (1650, 252), (1720, 286), (1760, 318), (1800, 365), (1880, 480)])
I_FR = smooth_tab([(180, 78), (200, 70), (265, 48), (330, 32), (420, 18), (560, 6), (720, 0), (860, 2), (960, 10), (1040, 30), (1100, 58), (1160, 96), (1240, 150), (1400, 230), (1880, 600)])
F_FR = smooth_tab([(180, 130), (235, 78), (300, 26), (345, 4), (430, 0), (690, 0), (800, 5), (850, 14), (922, 62), (1060, 190), (1150, 285), (1880, 900)], 9)
F_RR = smooth_tab([(180, -470), (290, -390), (330, -190), (400, -70), (458, -10), (590, -22), (625, -52), (660, -40), (776, -22), (870, -10), (900, -6), (1185, -20), (1215, -40), (1270, -96), (1400, -166), (1605, -292), (1706, -350), (1880, -450)], 9)
_bf = sm_((-1850-Y0)/600)[:, None]; _br = sm_((Y0-1960)/600)[:, None]; _k = sm_((Y0+1150)/300)[:, None]
_I = I_FR(ZG)[None]*(1-_k)+I_MID(ZG)[None]*_k; _WW = np.interp(Y0, [-2505, -2100, 2300, 2780], [900, 975, 975, 940])[:, None]
YY = Y0[:, None]+F_FR(ZG)[None]*_bf+F_RR(ZG)[None]*_br; XX = X0[:, None]*(1-_I/_WW)
for _yc in (AXF, AXR): _r = np.hypot(YY-_yc, ZG[None]-RF); XX += np.where((ZG[None] > 300), 13*np.exp(-((_r-ARC-14)/44)**2), 0)*sm_((ZG[None]-300)/80)          # rolled lip round the wheel openings
_e = 640                                                         # samples carried past both centre lines
_P = np.stack([XX, YY, np.broadcast_to(ZG[None], XX.shape)], 2); _m = np.array([-1., 1., 1.]); _full = np.concatenate([_P[_e:0:-1]*_m, _P, _P[-2:-_e-2:-1]*_m]); WRAP = Grid(np.arange(-_e, len(S_)+_e)*5., ZG, _full, None)
if np.sum(WRAP.N[_e+400]*[1, 0, 0]) < 0: WRAP.N = -WRAP.N; WRAP.sg = -WRAP.sg
WG = WRAP
def _rowx(F, z): j = min(max((z-ZG[0])/5., 0), len(ZG)-1.001); k = int(j); return F[:, k]*(1-j+k)+F[:, k+1]*(j-k)
def sd(pts):
    """(y, z) seen from the side -> skin domain (s, z), car's left"""
    return [(float(np.interp(y, np.maximum.accumulate(_rowx(YY, z)), S_)), float(z)) for y, z in pts]
_hf = len(S_)//4
def fr(pts):
    """(x, z) seen from the front -> skin domain"""
    return [(math.copysign(float(np.interp(abs(x), np.maximum.accumulate(_rowx(XX, z)[:_hf]), S_[:_hf])), x), float(z)) for x, z in pts]
def re_(pts):
    """(x, z) seen from the back -> skin domain, centred on LT"""
    return [(LT-math.copysign(float(np.interp(abs(x), np.maximum.accumulate(_rowx(XX, z)[::-1][:_hf]), S_[:_hf])), x), float(z)) for x, z in pts]
fpx = lambda pts: [((x-512)*2.92, float(np.interp(y, [560, 598, 660, 706, 803, 840, 860, 878, 900], [1200, 1058, 850, 728, 430, 345, 285, 235, 185]))) for x, y in pts]
rpx = lambda pts: [((x-513)*2.95, (965-y)*2.91) for x, y in pts]
zone = lambda f, pts, step=12.: Polygon(f(dense(list(pts)+[pts[0]], step))).buffer(0)
# ---------------------------------------------------------------- hood and roof: heights over the plan
GY = np.arange(-2560., 2601., 5.); GX = np.arange(-1000., 1001., 5.); _yy, _xx = np.meshgrid(GY, GX, indexing='ij'); _ax = np.abs(_xx); f1 = lambda T, s=30.: fair(T, GY, s)[:, None]
_HZ = f1([(-2560, 985), (-2440, 1028), (-2315, 1072), (-2220, 1104), (-2105, 1131), (-1935, 1153), (-1720, 1176), (-1402, 1195), (-1190, 1208), (-935, 1222), (-600, 1236), (2600, 1300)]); _HC = f1([(-2560, 100), (-2200, 84), (-1900, 66), (-1500, 34), (-1100, 6), (-600, 0), (2600, 0)])
HZ_ = _HZ-_HC*(_ax/930)**3+10*(1-sm_((_ax-f1([(-2560, 380), (-1200, 520), (2600, 520)]))/120))*sm_((_yy+2350)/200)*sm_((-1150-_yy)/200)
_SZ = f1([(-2560, 160), (-1400, 1002), (-1083, 1236), (-871, 1392), (-658, 1548), (-430, 1703), (-300, 1754), (-130, 1790), (150, 1811), (500, 1819), (1200, 1812), (1800, 1790), (2200, 1750), (2475, 1706), (2600, 1682)], 26.); _SC = f1([(-2560, 130), (-1100, 130), (-935, 124), (-658, 64), (-340, 44), (0, 44), (1500, 48), (2475, 60), (2600, 60)])
SZ_ = _SZ-_SC*(_ax/850)**2.2-16*(_ax/690)**10*sm_((_yy+700)/500)
mkg = lambda Z: Grid(GY, GX, np.stack([_xx, _yy, Z], 2), None)
HOODG, ROOFG = mkg(HZ_), mkg(SZ_)
for _g in (HOODG, ROOFG):
    if _g.N[200, 200, 2] < 0: _g.N = -_g.N; _g.sg = -_g.sg
def hz(G, x, y): return G._at(G.P, np.atleast_1d(np.asarray(y, float)), np.atleast_1d(np.asarray(x, float)))[:, 2]
def _cross():
    """where the skin meets the hood and roof: height for every s"""
    A, B_ = XX.ravel(), YY.ravel(); T = np.maximum(hz(HOODG, A, B_), hz(ROOFG, A, B_)).reshape(XX.shape); f = ZG[None]-T; k = np.argmax((f >= 0) & (ZG[None] > 900), axis=1); r = np.arange(len(S_)); a, b = f[r, k-1], f[r, k]; t = -a/(b-a); return ZG[k-1]+5*t, XX[r, k-1]*(1-t)+XX[r, k]*t, YY[r, k-1]*(1-t)+YY[r, k]*t
EZ, EX_, EY = _cross(); _kk = np.exp(-.5*(np.arange(-6, 7)/2.5)**2); _kk /= _kk.sum(); EZ = np.convolve(np.pad(EZ, 6, 'edge'), _kk, 'valid')
def edge_x(y): """half width of the hood or roof edge at y"""; i = slice(np.argmax(S_ > 900), len(S_)-150); return np.interp(y, EY[i], EX_[i])
_cx = np.arange(0, 900., 10.); COWL_Y = np.array([GY[np.argmax((SZ_-HZ_)[:, int((x+1000)/5)] > 0)] for x in _cx]); COWL_Y = np.convolve(np.pad(COWL_Y, 6, 'reflect', reflect_type='odd'), _kk, 'valid'); cowl = lambda x: np.interp(np.abs(x), _cx, COWL_Y)
BIG = Polygon([(s, z) for s, z in zip(S_, EZ)]+[(LT, 185), (0, 185)]).buffer(0)
