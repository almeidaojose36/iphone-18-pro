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

# ---------------------------------------------------------------- feature lines, read off the side, top and front photos
AXF, AXR = -1500., 1500.; RF = RR = 372.                        # axle positions (3000 mm wheelbase) and tyre radius
AY = np.arange(-2345., 2321., 5.)
E3 = [(0, -2292), (250, -2285), (420, -2262), (540, -2222), (650, -2150), (750, -2045), (830, -1920), (870, -1820), (900, -1700), (920, -1600), (930, -1500)]      # edge between hood and nose, seen from above
TAILP = [(0, 2310), (374, 2300), (496, 2282), (655, 2232), (748, 2170), (842, 2065), (892, 1960), (932, 1800), (945, 1650), (945, 1400)]
f_ = lambda T, s=40.: fair(T, AY, s)
w = f_([(-2345, 440), (-2290, 520), (-2245, 580), (-2190, 660), (-2110, 750), (-1990, 845), (-1880, 898), (-1790, 919), (-1600, 936), (-1400, 937), (-1150, 926), (-900, 916), (-500, 920), (0, 926), (1000, 929), (1250, 938), (1450, 945), (1650, 945), (1800, 932), (1960, 892), (2065, 842), (2170, 748), (2232, 655), (2282, 496), (2300, 374), (2312, 200)], 14.)
nx = 1/np.sqrt(1+np.gradient(w, AY)**2)
_D = [(200, 70), (240, 30), (300, 12), (420, 3), (560, 0), (720, 0), (900, 2), (970, 8), (1040, 28), (1130, 72), (1200, 100)]
_F = [(200, 80), (240, 40), (300, 14), (420, 3), (560, 0), (720, 2), (820, 10), (910, 28), (1005, 72), (1070, 130), (1130, 200)]
_R = [(200, 90), (240, 50), (300, 20), (420, 4), (560, 0), (720, 0), (850, 4), (950, 14), (1048, 36), (1150, 84), (1230, 125)]
_T = [(200, 110), (260, 60), (320, 28), (420, 8), (500, 0), (720, 2), (850, 8), (950, 20), (1048, 44), (1150, 92), (1230, 140)]
TUCK = [(-2360, _F), (-1300, _F), (-1000, _D), (0, _D), (1000, _D), (1500, _R), (1900, _T), (2330, _T)]
_TY = [q[0] for q in TUCK]; _TZ = np.arange(150., 1300., 10.); _TT = np.stack([pchip(*zip(*q[1]), _TZ) for q in TUCK])
def tuck(y, z):
    """how far the flank sits inside the plan outline at height z"""
    y, z = np.broadcast_arrays(np.asarray(y, float), np.asarray(z, float)); i = np.clip(np.searchsorted(_TY, y)-1, 0, len(_TY)-2); t = np.clip((y-np.take(_TY, i))/(np.take(_TY, i+1)-np.take(_TY, i)), 0, 1); t = t*t*(3-2*t); j = np.clip((z-_TZ[0])/10, 0, len(_TZ)-1.001); k = j.astype(int); f = j-k
    return (_TT[i, k]*(1-f)+_TT[i, k+1]*f)*(1-t)+(_TT[i+1, k]*(1-f)+_TT[i+1, k+1]*f)*t
def _loft(rows, n=760):
    """rows: [(x(y), z(y))...] from the centre line down to the sill"""
    C = np.stack([np.stack([np.broadcast_to(x, AY.shape), z], 1) for x, z in rows], 1); S = bspline_rows(C, n); d = np.linalg.norm(np.diff(S, axis=1), axis=2).mean(0); L = np.r_[0, np.cumsum(d)]; b = np.arange(0, L[-1], 5.)
    X = np.stack([np.interp(b, L, S[i, :, 0]) for i in range(len(AY))]); Z = np.stack([np.interp(b, L, S[i, :, 1]) for i in range(len(AY))])*ZS
    X = np.hstack([-X[:, :0:-1], X]); Z = np.hstack([Z[:, :0:-1], Z]); X[:, len(b)-1] = 0; P = np.stack([X, np.broadcast_to(AY[:, None], X.shape), Z], 2); return Grid(AY, np.r_[-b[:0:-1], b], P, (0, 0, 500))
flank = lambda z: (w-tuck(AY, z)/nx, np.broadcast_to(np.asarray(z, float), AY.shape))
LOW = [flank(z) for z in (840., 720., 560., 420., 300., 200.)]
# hood: cross-sections from the centre line out, one per station. Fifth point = the long crease on each side
ST = {-2345: [(0, 805), (250, 798), (400, 785), (450, 768), (480, 750), (505, 732), (525, 715), (545, 695)], -2292: [(0, 852), (250, 846), (400, 828), (470, 802), (520, 775), (560, 750), (595, 722), (620, 695)], -2222: [(0, 910), (250, 905), (400, 893), (480, 875), (540, 850), (590, 812), (630, 775), (665, 730)],
    -2150: [(0, 956), (250, 952), (420, 938), (525, 917), (595, 890), (650, 852), (695, 800), (730, 748)], -2045: [(0, 1006), (270, 1002), (430, 992), (560, 973), (672, 938), (750, 856), (788, 805), (820, 752)], -1920: [(0, 1047), (290, 1044), (450, 1036), (590, 1020), (712, 990), (786, 915), (836, 850), (868, 775)],
    -1820: [(0, 1069), (300, 1066), (460, 1059), (600, 1045), (735, 1018), (812, 945), (870, 860), (900, 785)], -1650: [(0, 1096), (300, 1093), (460, 1087), (610, 1075), (766, 1050), (840, 985), (897, 895), (920, 810)], -1500: [(0, 1110), (300, 1107), (460, 1101), (620, 1090), (790, 1067), (858, 1005), (908, 910), (928, 820)],
    -1300: [(0, 1120), (300, 1117), (460, 1112), (640, 1102), (812, 1084), (864, 1030), (908, 930), (927, 820)], -1000: [(0, 1126), (300, 1122), (460, 1117), (650, 1110), (832, 1098), (882, 1050), (911, 965), (916, 850)], -600: [(0, 1128), (300, 1124), (460, 1119), (650, 1114), (842, 1106), (886, 1050), (914, 965), (918, 850)]}
_row = lambda i: (f_([(y, p[i][0]) for y, p in ST.items()], 30.), f_([(y, p[i][1]) for y, p in ST.items()], 30.))
HOOD = _loft([_row(i) for i in range(8)]+LOW[1:])

# ---------------------------------------------------------------- nose and tail walls: run round the car at every height
class Wall:
    """vertical band: a plan curve [(x, y)] from the centre round to the side, pushed out by off(s, z). Domain (s along the curve, z)"""
    def __init__(s, plan, off, z0, z1, ref, lat=None):
        h = spline(plan, 5.); s.L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(h, axis=0), axis=1))]; a = np.arange(0, s.L[-1], 5.); s.half = np.c_[np.interp(a, s.L, h[:, 0]), np.interp(a, s.L, h[:, 1])]; s.sa = a
        full = np.vstack([s.half[:0:-1]*[-1, 1], s.half]); A = np.r_[-a[:0:-1], a]; t = np.gradient(full, A, axis=0); n = np.c_[t[:, 1], -t[:, 0]]; n /= np.linalg.norm(n, axis=1, keepdims=True); k = np.exp(-.5*(np.arange(-8, 9)/3.)**2); k /= k.sum(); n = np.stack([np.convolve(np.pad(n[:, i], 8, 'edge'), k, 'valid') for i in (0, 1)], 1); n /= np.linalg.norm(n, axis=1, keepdims=True)
        if np.sum(n*(full-np.array(ref[:2]))) < 0: n = -n
        b = np.arange(z0, z1+.1, 5.); O = np.stack([off(np.abs(A), z) for z in b], 1); P = np.stack([full[:, 0:1]+n[:, 0:1]*O, full[:, 1:2]+n[:, 1:2]*O, np.broadcast_to(b*ZS, O.shape)], 2)
        if lat: P[:, :, 0] += np.sign(A)[:, None]*np.stack([lat(np.abs(A), z) for z in b], 1)
        s.G = Grid(A, b, P, ref)
    def s_of_x(s, x): return np.interp(np.abs(x), s.half[:, 0], s.sa)*np.sign(x)
    def s_of_y(s, y):
        o = np.argsort(s.half[:, 1]); return np.interp(y, s.half[o, 1], s.sa[o])
    def pts(s, p):
        """(x, z) seen from the front or back -> domain"""
        G = s.G; h = len(G.a)//2; out = []
        for x, z in p:
            j = min(max((z-G.b[0])/(G.b[1]-G.b[0]), 0), len(G.b)-1.001); k = int(j); r = np.maximum.accumulate(G.P[h:, k, 0]*(1-(j-k))+G.P[h:, k+1, 0]*(j-k)); out.append((float(np.interp(abs(x), r, G.a[h:]))*(1 if x >= 0 else -1), z))
        return out
    def ypts(s, p): return [(float(s.s_of_y(y)), z) for y, z in p]
def _plan(P): c = spline(P, 5.); return c, np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]
_o = lambda T: (lambda z: float(np.interp(z, *zip(*T))))
def _soft(T, k=9.):
    """polyline profile with lightly rounded corners: the car is all creases"""
    z = np.arange(120., 1300., 2.); v = np.interp(z, *zip(*T)); g = np.arange(-int(3*k/2), int(3*k/2)+1)*2; e = np.exp(-.5*(g/k)**2); e /= e.sum(); v = np.convolve(np.pad(v, len(g)//2, 'edge'), e, 'valid'); return lambda q: float(np.interp(q, z, v))
_bl = lambda s, a, b: (lambda t: t*t*(3-2*t))(np.clip((s-a)/(b-a), 0, 1))
_c = _soft([(180, -190), (212, -110), (245, -48), (292, 14), (330, 34), (440, 44), (470, 40), (492, 14), (508, 34), (610, 44), (698, 44), (730, 8), (748, 0), (860, 0), (960, 0)])
_fp, _fs = _plan(E3); _wy = lambda y: np.interp(y, AY, w); _ny = lambda y: np.interp(y, AY, nx)
_kf = lambda s, z: ((_wy(np.interp(s, _fs, _fp[:, 1]))-np.interp(s, _fs, _fp[:, 0]))*_ny(np.interp(s, _fs, _fp[:, 1]))-tuck(np.interp(s, _fs, _fp[:, 1]), z))*np.interp(z, [700, 850], [1, 0])
FRONT = Wall(E3, lambda s, z: _c(z)*(1-_bl(s, 480, 860))+_kf(s, z)*_bl(s, 480, 860), 180, 960, (0, 0, 500))
_t = _soft([(200, -330), (262, -190), (312, -95), (370, -38), (468, 0), (515, 0), (560, -14), (690, -66), (702, -36), (735, -28), (912, -32), (948, -70), (1064, -74), (1100, -80)])
_tp, _ts = _plan(TAILP); _k = lambda s, z: -tuck(np.interp(s, _ts, _tp[:, 1]), z)
TAIL = Wall(TAILP, lambda s, z: _t(z)*(1-_bl(s, 640, 930))+_k(s, z)*_bl(s, 640, 930), 200, 1100, (0, 0, 700))
def rz(z): return np.interp(z, [200, 255, 420, 500, 690, 950, 1062, 1210], [215, 265, 425, 510, 700, 950, 1060, 1190])                       # heights in the rear photo -> true heights
def fz(z): return np.interp(z, [200, 255, 365, 405, 467, 555, 640, 705, 775, 815, 912, 950, 1000], [180, 222, 308, 352, 435, 512, 605, 692, 732, 752, 848, 862, 900])          # the same for the front photo
# plan of the tail's upper edge: the hatch and quarter panel must end exactly there
_h = len(TAIL.G.a)//2; _j = int(np.argmin(abs(TAIL.G.b-1062))); _e = TAIL.G.P[_h:, _j, :2]; ZTOP = 1062.
LAM = np.interp(AY, np.minimum.accumulate(_e[:, 1])[::-1], _e[:, 0][::-1]); YTOP = float(_e[0, 1])

# cabin, roof and tail
SIL = [(-1400, 1096), (-1290, 1112), (-1160, 1150), (-1000, 1232), (-800, 1338), (-600, 1434), (-435, 1508), (-300, 1555), (-150, 1585), (0, 1597), (200, 1604), (400, 1605), (800, 1602), (1000, 1596), (1200, 1580), (1330, 1550), (1450, 1505), (1550, 1455), (1640, 1408), (1800, 1318), (1950, 1232), (2050, 1176), (2180, 1100), (2236, 1066), (2321, 1015)]
sil = f_(SIL, 20.)
REx = f_([(-1400, 830), (-1290, 812), (-1130, 776), (-1000, 742), (-850, 711), (-500, 664), (-300, 648), (0, 636), (800, 613), (1180, 604), (1400, 628), (1600, 660), (1800, 688), (2000, 702), (2130, 640), (2321, 300)]); REd = f_([(-1400, 6), (-1290, 14), (-1130, 48), (-1000, 86), (-900, 76), (-600, 45), (-430, 24), (0, 18), (1180, 20), (1350, 34), (1500, 50), (1650, 58), (1800, 62), (1950, 58), (2100, 40), (2236, 4), (2321, 2)])
P4x = f_([(-1400, 845), (-1085, 812), (-930, 824), (-800, 811), (-650, 776), (-500, 742), (-400, 725), (-300, 711), (-200, 703), (0, 697), (900, 695), (1000, 695), (1250, 692), (1420, 714), (1650, 745), (1880, 767), (2050, 765), (2321, 700)], 24.); P4z = f_([(-1400, 1086), (-1085, 1104), (-930, 1118), (-800, 1194), (-650, 1303), (-500, 1402), (-400, 1454), (-300, 1496), (-200, 1523), (0, 1546), (300, 1552), (600, 1550), (900, 1540), (1000, 1534), (1130, 1522), (1250, 1500), (1420, 1437), (1650, 1315), (1880, 1192), (2050, 1106), (2236, 1062), (2321, 1010)], 24.)
P3x = f_([(-1400, 860), (-1085, 826), (-930, 838), (-500, 848), (0, 853), (500, 854), (1000, 850), (1370, 854), (1600, 862), (1800, 858), (1950, 838), (2050, 810), (2321, 760)]); P3z = f_([(-1400, 1070), (-1085, 1096), (-930, 1099), (-500, 1109), (0, 1122), (500, 1150), (1000, 1168), (1370, 1172), (1600, 1140), (1800, 1104), (1950, 1078), (2050, 1062), (2236, 1056), (2321, 1005)])
sm = lambda a, b, k=24.: .5*(a+b-np.sqrt((a-b)**2+k*k)); far = AY > 1900
P3x = np.where(far, sm(P3x, LAM-1, 6.), P3x); P4x = np.where(far, sm(P4x, LAM-22, 12.), P4x); REx = np.where(far, sm(REx, LAM-80, 20.), REx); REx = np.maximum(REx, 60); P4x = np.maximum(P4x, REx+12); P3x = np.maximum(P3x, P4x+8)
s1 = np.minimum(P3z-60, 1048); s2 = np.minimum(P3z*.45+440, 940); fl = lambda z: (np.where(far, np.maximum(flank(z)[0], P3x+1), flank(z)[0]), flank(z)[1])
CABIN = _loft([(0*w, sil), (REx*.3, sil-REd*.05), (REx*.55, sil-REd*.2), (REx*.82, sil-REd*.58), (REx, sil-REd), (REx*.5+P4x*.5+4, (sil-REd)*.5+P4z*.5+6), (P4x, P4z), (P4x*.66+P3x*.34+5, P4z*.66+P3z*.34), (P4x*.3+P3x*.7+5, P4z*.3+P3z*.7), (P3x, P3z), fl(s1), fl(s2)]+[fl(z) for z in (840., 720., 560., 420., 300., 200.)])
# the Z-shaped crease on the doors: the upper face turns down and inwards from the shoulder line, the lower face turns up. Depths estimated from the shading
CRZ = lambda y: np.interp(y, [-1000, -900, 0, 500, 1000, 1500, 2130], [900, 906, 968, 1000, 1030, 1048, 1055])                  # shoulder line, side view
DGZ = lambda y: np.interp(y, [-900, 500, 900], [902, 552, 470])                                                                 # diagonal line, side view
def _z_crease(G):
    y = G.P[..., 1]; z = G.P[..., 2]; top, dg = CRZ(y), DGZ(y); low = np.interp(y, [-965, -700, 180, 500, 960], [365, 480, 520, 548, 445]); d = np.clip(top-z, 0, None); D = np.clip(top-dg, 0, None); kd = np.interp(y, [-900, -250, 380], [.105, .1, .012]); ins = np.where(z > dg, d*kd, D*kd*np.clip((z-low)/np.maximum(dg-low, 90), 0, 1)); ins = np.where(z > dg, ins, np.maximum(ins, D*kd*_bl(y, 380, 560)*np.interp(z, [250, 420], [0, 1])))
    f = _bl(y, -960, -860)*(1-_bl(y, 760, 1010)); ins = ins*f; k = np.array([1, 3, 4, 3, 1.])/12
    for ax in (0, 1): ins = np.apply_along_axis(lambda v: np.convolve(np.pad(v, 2, 'edge'), k, 'valid'), ax, ins)
    P = G.P.copy(); P[..., 0] -= np.sign(G.b)[None]*ins; return Grid(G.a, G.b, P, (0, 0, 500))
CABIN = _z_crease(CABIN)
