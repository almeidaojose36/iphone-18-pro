"""Car-body surfacing. A surface is a dense grid of points over a flat domain (a, b) in millimetres; panels are shapes cut out of that domain.
Car space: X right seen from the front, front of the car = -Y, Z up, ground = 0, Y = 0 halfway between the axles.
Outlines are typed in as read off the side photo ("photo z"); ZS turns them into true heights."""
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
ZS = .975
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
AXF, AXR = -1495., 1495.; RF = RR = 385.                        # axle positions (2990 mm wheelbase) and tyre radius
AY = np.arange(-2360., 2316., 5.)
E3 = [(0, -2318), (250, -2312), (420, -2296), (500, -2272), (620, -2212), (720, -2128), (800, -2020), (858, -1890), (889, -1800), (915, -1690), (930, -1600), (940, -1495)]      # edge between hood surface and nose wall
TAILP = [(0, 2318), (200, 2312), (450, 2288), (650, 2232), (780, 2140), (860, 2030), (905, 1900), (935, 1740), (947, 1560), (947, 1400)]
f_ = lambda T, s=40.: fair(T, AY, s)
w = f_([(-2360, 620), (-2300, 660), (-2250, 700), (-2200, 745), (-2128, 805), (-2020, 862), (-1890, 903), (-1800, 922), (-1650, 939), (-1495, 946), (-1000, 940), (0, 944), (1000, 947), (1560, 947), (1740, 935), (1900, 905), (2030, 860), (2140, 780), (2232, 650), (2288, 450), (2312, 200)], 14.)
nx = 1/np.sqrt(1+np.gradient(w, AY)**2)
TUCK = [(-2360, [(200, 90), (300, 50), (420, 20), (560, 4), (720, 0), (800, 1), (905, 14), (1000, 58), (1060, 110)]), (-1495, [(200, 90), (300, 50), (420, 20), (560, 4), (720, 0), (800, 1), (905, 14), (1000, 58), (1060, 110)]), (-1200, [(200, 70), (300, 38), (420, 16), (560, 5), (720, 0), (850, 2), (950, 16), (1050, 60), (1120, 125)]), (0, [(200, 70), (300, 38), (420, 16), (560, 5), (720, 0), (850, 3), (950, 14), (1060, 58), (1130, 106)]),
    (900, [(200, 75), (300, 42), (420, 18), (560, 6), (720, 0), (850, 1), (970, 12), (1100, 52), (1200, 128)]), (1500, [(200, 100), (300, 60), (420, 24), (560, 8), (720, 1), (850, 0), (950, 5), (1040, 20), (1150, 72), (1230, 160)]), (1800, [(200, 110), (300, 62), (420, 24), (560, 6), (720, 1), (850, 0), (950, 3), (1040, 11), (1130, 34), (1212, 92)]), (2060, [(200, 110), (300, 62), (420, 22), (560, 5), (720, 4), (850, 0), (950, 3), (1040, 7), (1130, 10), (1200, 14)]), (2320, [(200, 110), (300, 62), (420, 22), (560, 5), (720, 4), (850, 0), (950, 3), (1040, 7), (1130, 10), (1200, 14)])]
_TY = [q[0] for q in TUCK]; _TZ = np.arange(150., 1300., 10.); _TT = np.stack([pchip(*zip(*q[1]), _TZ) for q in TUCK])
def tuck(y, z):
    """how far the flank sits inside the plan outline at photo height z"""
    y, z = np.broadcast_arrays(np.asarray(y, float), np.asarray(z, float)); i = np.clip(np.searchsorted(_TY, y)-1, 0, len(_TY)-2); t = np.clip((y-np.take(_TY, i))/(np.take(_TY, i+1)-np.take(_TY, i)), 0, 1); t = t*t*(3-2*t); j = np.clip((z-_TZ[0])/10, 0, len(_TZ)-1.001); k = j.astype(int); f = j-k
    return (_TT[i, k]*(1-f)+_TT[i, k+1]*f)*(1-t)+(_TT[i+1, k]*(1-f)+_TT[i+1, k+1]*f)*t
def _loft(rows, n=760):
    """rows: [(x(y), z(y))...] from the centre line down to the sill, photo heights"""
    C = np.stack([np.stack([np.broadcast_to(x, AY.shape), z], 1) for x, z in rows], 1); S = bspline_rows(C, n); d = np.linalg.norm(np.diff(S, axis=1), axis=2).mean(0); L = np.r_[0, np.cumsum(d)]; b = np.arange(0, L[-1], 5.)
    X = np.stack([np.interp(b, L, S[i, :, 0]) for i in range(len(AY))]); Z = np.stack([np.interp(b, L, S[i, :, 1]) for i in range(len(AY))])*ZS
    X = np.hstack([-X[:, :0:-1], X]); Z = np.hstack([Z[:, :0:-1], Z]); X[:, len(b)-1] = 0; P = np.stack([X, np.broadcast_to(AY[:, None], X.shape), Z], 2); return Grid(AY, np.r_[-b[:0:-1], b], P, (0, 0, 500))
flank = lambda z: (w-tuck(AY, z)/nx, np.broadcast_to(np.asarray(z, float), AY.shape))
LOW = [flank(z) for z in (840., 720., 560., 420., 300., 200.)]
# hood and front wings: cross-sections from the centre line out, one per station
ST = {-2360: [(0, 838), (250, 832), (400, 815), (470, 792), (520, 768), (560, 738), (600, 702), (630, 662)], -2318: [(0, 872), (250, 870), (400, 860), (490, 828), (540, 797), (590, 760), (630, 720), (660, 680)], -2215: [(0, 946), (250, 943), (420, 930), (520, 895), (570, 868), (620, 833), (670, 790), (712, 735)],
    -2128: [(0, 990), (270, 987), (430, 977), (550, 946), (640, 902), (720, 848), (765, 800), (790, 745)], -2020: [(0, 1026), (280, 1024), (430, 1016), (560, 995), (680, 952), (800, 880), (838, 830), (856, 775)], -1890: [(0, 1064), (290, 1062), (430, 1058), (560, 1045), (700, 1010), (800, 960), (858, 900), (892, 830)],
    -1800: [(0, 1084), (300, 1083), (430, 1080), (560, 1070), (700, 1044), (800, 1003), (872, 928), (908, 850)], -1650: [(0, 1110), (300, 1109), (430, 1107), (560, 1100), (700, 1080), (800, 1045), (882, 965), (926, 880)], -1495: [(0, 1131), (300, 1130), (430, 1129), (560, 1124), (700, 1110), (800, 1080), (886, 1002), (933, 903)],
    -1300: [(0, 1150), (300, 1149), (430, 1148), (560, 1143), (700, 1131), (800, 1108), (884, 1038), (928, 937)], -1000: [(0, 1160), (300, 1158), (430, 1155), (560, 1150), (700, 1138), (815, 1118), (882, 1052), (926, 948)], -600: [(0, 1165), (300, 1163), (430, 1160), (560, 1154), (700, 1142), (822, 1120), (884, 1060), (929, 950)]}
_row = lambda i: (f_([(y, p[i][0]) for y, p in ST.items()], 30.), f_([(y, p[i][1]) for y, p in ST.items()], 30.))
HOOD = _loft([_row(i) for i in range(8)]+LOW[1:])
_hx = np.interp(AY, [-1890, -1800, -1500, -1250], [325, 420, 505, 548])[:, None]; _d = np.minimum(_hx-np.abs(HOOD.P[..., 0]), (AY+1885)[:, None]); _q = np.clip(_d/55, 0, 1); HOOD.P[..., 2] -= 9*_q*_q*(3-2*_q); HOOD = Grid(HOOD.a, HOOD.b, HOOD.P, (0, 0, 500))      # sunken centre
# cabin, roof and tail
SIL = [(-1330, 1108), (-1230, 1165), (-1100, 1228), (-900, 1326), (-700, 1418), (-500, 1497), (-350, 1547), (-200, 1580), (0, 1603), (200, 1611), (400, 1611), (600, 1604), (800, 1591), (1000, 1573), (1200, 1552), (1400, 1524), (1600, 1468), (1800, 1396), (2000, 1318), (2150, 1255), (2230, 1224), (2316, 1202)]
sil = f_(SIL, 24.)
REx = f_([(-1330, 800), (-1110, 765), (-900, 715), (-700, 660), (-500, 622), (-300, 604), (0, 600), (500, 590), (1000, 566), (1200, 558), (1400, 590), (1550, 630), (1800, 650), (2050, 640), (2316, 560)]); REd = f_([(-1330, 100), (-1110, 102), (-900, 81), (-700, 53), (-500, 37), (-300, 28), (0, 20), (500, 22), (1000, 34), (1200, 44), (1400, 74), (1570, 102), (1700, 126), (1850, 122), (1950, 97), (2100, 52), (2230, 20), (2316, 2)])
P4x = f_([(-1330, 815), (-1030, 798), (-900, 768), (-700, 723), (-500, 690), (-300, 671), (0, 658), (500, 650), (900, 657), (1100, 684), (1300, 716), (1500, 730), (1800, 755), (2050, 775), (2316, 700)]); P4z = f_([(-1330, 1060), (-1030, 1125), (-900, 1205), (-700, 1328), (-600, 1383), (-500, 1427), (-400, 1463), (-300, 1491), (-200, 1513), (0, 1538), (200, 1549), (400, 1547), (600, 1535), (800, 1512), (1000, 1478), (1200, 1432), (1350, 1385), (1500, 1335), (1700, 1282), (1850, 1250), (2000, 1222), (2150, 1206), (2316, 1200)])
P3x = f_([(-1330, 800), (-1030, 813), (-700, 833), (0, 838), (500, 832), (900, 814), (1100, 798), (1340, 784), (1600, 792), (1800, 812), (2050, 836), (2316, 760)]); P3z = f_([(-1330, 1100), (-1030, 1117), (-900, 1112), (-500, 1105), (0, 1130), (250, 1155), (500, 1178), (800, 1200), (1000, 1215), (1340, 1236), (1600, 1232), (1800, 1216), (2050, 1202), (2316, 1196)])
lim = w-14/nx; sm = lambda a, b, k=24.: .5*(a+b-np.sqrt((a-b)**2+k*k))
P3x = np.where(AY > 1950, sm(P3x, lim, 8.), P3x); P4x = np.where(AY > 1950, sm(P4x, lim-34, 14.), P4x); REx = np.where(AY > 1950, sm(REx, lim-90, 20.), REx); REx = np.maximum(REx, 60); P4x = np.maximum(P4x, REx+12); P3x = np.maximum(P3x, P4x+10)
s1 = np.minimum(P3z-62, 1155); s2 = np.minimum(P3z*.45+430, 965)
CABIN = _loft([(0*w, sil), (REx*.3, sil-REd*.05), (REx*.55, sil-REd*.2), (REx*.82, sil-REd*.58), (REx, sil-REd), (REx*.5+P4x*.5+3, (sil-REd)*.5+P4z*.5+5), (P4x, P4z), (P4x*.66+P3x*.34+7, P4z*.66+P3z*.34), (P4x*.3+P3x*.7+6, P4z*.3+P3z*.7), (P3x, P3z), (w-tuck(AY, s1)/nx, s1), (w-tuck(AY, s2)/nx, s2)]+LOW)

# ---------------------------------------------------------------- nose and tail walls: run round the car at every height
class Wall:
    """vertical band: a plan curve [(x, y)] from the centre round to the side, pushed out by off(s, z). Domain (s along the curve, z)"""
    def __init__(s, plan, off, z0, z1, ref, lat=None):
        h = spline(plan, 5.); s.L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(h, axis=0), axis=1))]; a = np.arange(0, s.L[-1], 5.); s.half = np.c_[np.interp(a, s.L, h[:, 0]), np.interp(a, s.L, h[:, 1])]; s.sa = a
        full = np.vstack([s.half[:0:-1]*[-1, 1], s.half]); A = np.r_[-a[:0:-1], a]; t = np.gradient(full, A, axis=0); n = np.c_[t[:, 1], -t[:, 0]]; n /= np.linalg.norm(n, axis=1, keepdims=True); k = np.exp(-.5*(np.arange(-8, 9)/3.)**2); k /= k.sum(); n = np.stack([np.convolve(np.pad(n[:, i], 8, 'edge'), k, 'valid') for i in (0, 1)], 1); n /= np.linalg.norm(n, axis=1, keepdims=True)
        if np.sum(n*(full-np.array(ref[:2]))) < 0: n = -n
        b = np.arange(z0, z1+.1, 5.); O = np.stack([off(np.abs(A), z) for z in b], 1); P = np.stack([full[:, 0:1]+n[:, 0:1]*O, full[:, 1:2]+n[:, 1:2]*O, np.broadcast_to(b*ZS, O.shape)], 2)
        if lat: P[:, :, 0] += np.sign(A)[:, None]*np.stack([lat(np.abs(A), z) for z in b], 1)          # sideways only: squarer corners low down
        s.G = Grid(A, b, P, ref)
    def s_of_x(s, x): return np.interp(np.abs(x), s.half[:, 0], s.sa)*np.sign(x)
    def s_of_y(s, y):
        o = np.argsort(s.half[:, 1]); return np.interp(y, s.half[o, 1], s.sa[o])
    def pts(s, p):
        """(x, photo z) seen from the front or back -> domain"""
        G = s.G; h = len(G.a)//2; out = []
        for x, z in p:
            j = min(max((z-G.b[0])/(G.b[1]-G.b[0]), 0), len(G.b)-1.001); k = int(j); r = np.maximum.accumulate(G.P[h:, k, 0]*(1-(j-k))+G.P[h:, k+1, 0]*(j-k)); out.append((float(np.interp(abs(x), r, G.a[h:]))*(1 if x >= 0 else -1), z))
        return out
    def ypts(s, p): return [(float(s.s_of_y(y)), z) for y, z in p]

_o = lambda T: (lambda z: float(pchip(*zip(*T), z)))
_bl = lambda s, a, b: (lambda t: t*t*(3-2*t))(np.clip((s-a)/(b-a), 0, 1))
_c = _o([(180, -140), (230, -70), (285, -8), (330, 14), (380, 16), (430, 14), (500, 20), (620, 24), (740, 22), (820, 10), (880, 0), (950, -30)]); _m = _o([(180, -70), (230, -25), (285, 14), (330, 34), (380, 42), (430, 48), (560, 58), (700, 58), (760, 48), (820, 24), (880, 2), (950, -20)]); _s = _o([(180, -70), (285, -30), (380, -4), (480, 8), (620, 14), (760, 14), (840, 8), (900, 0), (950, -16)])
FRONT = Wall(E3, lambda s, z: _c(z)*(1-_bl(s, 330, 760))+(_m(z)*(1-_bl(s, 900, 1240))+_s(z)*_bl(s, 900, 1240))*_bl(s, 330, 760), 180, 950, (0, 0, 500))
_t = _o([(200, -260), (285, -120), (330, -50), (400, -6), (470, 14), (530, 22), (558, 22), (575, 6), (640, -12), (700, -10), (760, 0), (820, -8), (920, -22), (1040, -28), (1130, -24), (1170, -14), (1200, -9)]); _tp = spline(TAILP, 5.); _ts = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_tp, axis=0), axis=1))]
_k = lambda s, z: -tuck(np.interp(s, _ts, _tp[:, 1]), z)+(16 if 470 < z < 560 else 16*max(0, 1-abs(z-515)/90))
TAIL = Wall(TAILP, lambda s, z: _t(z)*(1-_bl(s, 520, 860))+_k(s, z)*_bl(s, 520, 860), 200, 1200, (0, 0, 700))
def rz(z): return np.interp(z, [200, 333, 480, 675, 955, 1073, 1210], [285, 400, 535, 722, 1000, 1122, 1200])                       # heights in the rear photo -> side-photo heights
