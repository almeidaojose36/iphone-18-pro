"""Car-body surfacing. A surface is a dense grid of points over a flat domain (a, b) in millimetres; panels are shapes cut out of that domain.
Car space: X right seen from the front, front of the car = -Y, Z up, ground = 0, Y = 0 halfway between the axles."""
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
    def side(s, pts): p = np.asarray(pts, float); return np.c_[p[:, 0], s.b_of(p[:, 0], p[:, 1], 2)]          # (y, z) outline seen from the side -> domain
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
def panel(sh, G, poly, m, depth=14., inner=None, off=0., cell=(24, 24), gap=0., roll=1.4, back=True, uv=None):
    """trimmed panel with a rolled edge, a return flange of `depth` and an inner skin"""
    for g in polys(poly.buffer(-gap, join_style=1) if gap else poly):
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

# ---------------------------------------------------------------- feature lines, read off the side, top and front photos and the blueprint
AXF, AXR = -1325., 1325.; RF, RR = 350., 383.                    # axle positions and tyre radii
AY = np.arange(-2060., 2181., 5.)
_z = lambda *p: p
W = [(-2060, 735), (-1945, 760), (-1800, 790), (-1700, 811), (-1600, 840), (-1500, 857), (-1325, 867), (-865, 866), (0, 872), (500, 876), (1000, 877), (1350, 872), (1700, 843), (1900, 805), (2065, 757), (2180, 715)]
CREASE = dict(x=[(-2060, 725), (-1945, 750), (-1800, 780), (-1700, 804), (-1600, 832), (-1500, 847), (-1325, 852), (-1000, 848), (-865, 845), (0, 850), (500, 850), (1000, 843), (1350, 829), (1700, 806), (1900, 782), (2065, 751), (2180, 712)],
              z=[(-2060, 360), (-1945, 430), (-1800, 545), (-1700, 622), (-1600, 690), (-1500, 745), (-1325, 798), (-1000, 800), (-865, 792), (0, 868), (500, 903), (900, 935), (1350, 953), (1700, 943), (1900, 929), (2065, 913), (2180, 895)])
SIL = [(-1200, 822), (-1050, 914), (-1000, 943), (-900, 1001), (-800, 1060), (-700, 1118), (-600, 1175), (-500, 1232), (-400, 1288), (-300, 1335), (-200, 1369), (-100, 1391), (0, 1402), (120, 1407), (240, 1407), (400, 1398), (600, 1371), (800, 1331), (1000, 1279), (1200, 1222), (1400, 1163), (1600, 1101), (1800, 1036), (2000, 971), (2130, 929), (2180, 913)]
f_ = lambda T, s=45.: fair(T, AY, s)
def _loft(rows, n=720):
    """rows: [(x(y), z(y))...] from the centre line down to the sill"""
    C = np.stack([np.stack([np.broadcast_to(x, AY.shape), z], 1) for x, z in rows], 1); S = bspline_rows(C, n); d = np.linalg.norm(np.diff(S, axis=1), axis=2).mean(0); L = np.r_[0, np.cumsum(d)]; b = np.arange(0, L[-1], 5.)
    X = np.stack([np.interp(b, L, S[i, :, 0]) for i in range(len(AY))]); Z = np.stack([np.interp(b, L, S[i, :, 1]) for i in range(len(AY))])
    X = np.hstack([-X[:, :0:-1], X]); Z = np.hstack([Z[:, :0:-1], Z]); X[:, len(b)-1] = 0; P = np.stack([X, np.broadcast_to(AY[:, None], X.shape), Z], 2); return Grid(AY, np.r_[-b[:0:-1], b], P, (0, 0, 500))
w = f_(W); cx, cz = f_(CREASE['x']), f_(CREASE['z'])
# side of the car below the crease, shared by both lofts so doors, wings and quarters line up
_l = lambda z, d: np.minimum(z, cz-d)
LOW = [(cx+(w-cx)*.03, cz+9), (cx+(w-cx)*.22, cz-12), (w-3, cz*.55+_l(640, 70)*.45), (w, _l(640, 70)), (w-2, _l(520, 150)), (w-9, _l(410, 230)), (w-20, np.full_like(w, 310)), (w-40, np.full_like(w, 210)), (w-60, np.full_like(w, 150))]
# hood and front wings
hood = lambda vals: fair(list(zip((-2060, -1945, -1880, -1800, -1700, -1600, -1500, -1325, -1180, -1000, -865, -600), vals)), AY, 40.)
_hx = lambda a, b: fair([(-1960, a), (-1100, b)], AY, 60.)
HOOD = _loft([(0*w, hood((566, 643, 683, 729, 777, 819, 853, 893, 906, 908, 909, 910))), (np.full_like(w, 230), hood((560, 640, 681, 728, 777, 819, 853, 893, 906, 908, 909, 910))),
    (_hx(395, 520), hood((531, 620, 663, 714, 767, 811, 848, 889, 905, 908, 908, 908))), (_hx(455, 585), hood((520, 610, 658, 716, 775, 823, 861, 902, 913, 909, 908, 907))), (_hx(520, 640), hood((494, 584, 633, 692, 752, 801, 841, 886, 903, 906, 906, 905))),
    (_hx(640, 722), hood((452, 535, 592, 659, 727, 783, 829, 881, 899, 902, 903, 903))), (fair([(-1960, 700), (-1700, 760), (-1500, 785), (-1325, 795), (-1000, 793), (-865, 784), (-600, 784)], AY, 45), hood((410, 487, 542, 612, 688, 751, 802, 860, 882, 890, 897, 925))),
    (cx-14, cz+38)]+LOW)
# cabin, roof and tail
sil = f_(SIL, 30.); chan = fair([(-1100, 0), (-260, 0), (-60, 7), (700, 7), (1250, 0), (2180, 0)], AY, 60.)
t_ = lambda *p: fair(p, AY, 40.)
REx = t_((-1200, 775), (-1060, 748), (-800, 692), (-600, 642), (-400, 594), (-180, 548), (0, 530), (500, 508), (885, 500), (1400, 503), (1800, 525), (2000, 552), (2130, 575), (2180, 580)); REd = t_((-1200, 34), (-1000, 36), (-800, 34), (-600, 29), (-400, 26), (-180, 22), (0, 22), (500, 24), (885, 26), (1400, 26), (1800, 22), (2000, 16), (2180, 10))
P4x = t_((-1200, 812), (-1000, 800), (-865, 779), (-700, 729), (-500, 682), (-300, 641), (0, 607), (300, 596), (885, 590), (1140, 589), (1400, 585), (1600, 594), (1800, 632), (1950, 688), (2065, 738), (2180, 700)); P4z = t_((-1200, 800), (-1000, 860), (-865, 908), (-700, 1018), (-500, 1155), (-300, 1262), (-100, 1322), (100, 1343), (300, 1342), (600, 1309), (885, 1261), (1140, 1200), (1500, 1106), (1800, 1013), (2000, 948), (2085, 919), (2180, 900))
P3x = t_((-1200, 805), (-865, 787), (-400, 792), (0, 786), (400, 772), (700, 754), (1000, 731), (1200, 713), (1400, 700), (1700, 700), (1900, 716), (2065, 745), (2180, 706)); P3z = t_((-1200, 800), (-865, 893), (-400, 950), (0, 984), (400, 1010), (700, 1026), (1000, 1036), (1200, 1031), (1400, 1012), (1700, 978), (1900, 950), (2065, 917), (2180, 898))
mid = lambda k: (REx*(1-k)+P4x*k, None)
CABIN = _loft([(0*w, sil-chan), (np.full_like(w, 95), sil-chan), (t_((-1100, 165), (885, 158), (2180, 150)), sil-chan*.96-.4), (t_((-1100, 205), (885, 190), (2180, 200)), sil-1), (REx*.62, sil-REd*.33), (REx*.86, sil-REd*.66), (REx, sil-REd), (REx*.55+P4x*.45, (sil-REd)*.42+P4z*.58+7), (P4x, P4z),
    (P4x*.62+P3x*.38+8, P4z*.62+P3z*.38), (P4x*.28+P3x*.72+6, P4z*.28+P3z*.72), (P3x, P3z), (P3x*.45+cx*.55, P3z*.45+(cz+9)*.55)]+LOW)

# ---------------------------------------------------------------- nose and tail walls: run round the car at every height
class Wall:
    """vertical band: a plan curve [(x, y)] from the centre round to the side, pushed out by off(s, z). Domain (s along the curve, z)"""
    def __init__(s, plan, off, z0, z1, ref, lat=None):
        h = spline(plan, 5.); s.L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(h, axis=0), axis=1))]; a = np.arange(0, s.L[-1], 5.); s.half = np.c_[np.interp(a, s.L, h[:, 0]), np.interp(a, s.L, h[:, 1])]; s.sa = a
        full = np.vstack([s.half[:0:-1]*[-1, 1], s.half]); A = np.r_[-a[:0:-1], a]; t = np.gradient(full, A, axis=0); n = np.c_[t[:, 1], -t[:, 0]]; n /= np.linalg.norm(n, axis=1, keepdims=True); k = np.exp(-.5*(np.arange(-8, 9)/3.)**2); k /= k.sum(); n = np.stack([np.convolve(np.pad(n[:, i], 8, 'edge'), k, 'valid') for i in (0, 1)], 1); n /= np.linalg.norm(n, axis=1, keepdims=True)
        if np.sum(n*(full-np.array(ref[:2]))) < 0: n = -n
        b = np.arange(z0, z1+.1, 5.); O = np.stack([off(np.abs(A), z) for z in b], 1); P = np.stack([full[:, 0:1]+n[:, 0:1]*O, full[:, 1:2]+n[:, 1:2]*O, np.broadcast_to(b, O.shape)], 2)
        if lat: P[:, :, 0] += np.sign(A)[:, None]*np.stack([lat(np.abs(A), z) for z in b], 1)          # sideways only: squarer corners low down
        s.G = Grid(A, b, P, ref)
    def s_of_x(s, x): return np.interp(np.abs(x), s.half[:, 0], s.sa)*np.sign(x)
    def s_of_y(s, y):
        o = np.argsort(s.half[:, 1]); return np.interp(y, s.half[o, 1], s.sa[o])
BAR = [(0, -2012), (200, -2007), (360, -1987), (480, -1950), (590, -1888), (695, -1802), (775, -1712)]        # plan of the light bar = front edge of the hood
NOSE = BAR+[(818, -1640), (840, -1575), (853, -1500), (860, -1430)]
_o = lambda T: (lambda z: float(pchip(*zip(*T), z)))
_bl = lambda s, a, b: (lambda t: t*t*(3-2*t))(np.clip((s-a)/(b-a), 0, 1))
_sq = lambda s, z: np.interp(s, [0, 480, 640, 740, 830, 910, 980, 1060], [0, 0, 7, 26, 50, 30, 12, 0])*(1-.75*_bl(z, 500, 640))      # corner width at bumper height, front photo
_c = _o([(140, -150), (200, -92), (300, -50), (330, -42), (400, -25), (500, -7), (575, 4), (600, 3), (700, -10)]); _s = _o([(140, -48), (200, -32), (300, -14), (410, -3), (520, 5), (640, 9), (700, 4)])
FRONT = Wall(NOSE, lambda s, z: _c(z)*(1-_bl(s, 520, 980))+_s(z)*_bl(s, 520, 980), 140, 720, (0, 0, 400), _sq)
_lc = _o([(140, -230), (165, -150), (190, -92), (225, -42), (255, -20), (280, -12), (300, -20), (330, -44)]); _ls = _o([(140, -95), (165, -56), (190, -30), (225, -17), (255, -10), (280, -8), (300, -13), (330, -14)])
LIP = Wall(NOSE, lambda s, z: _lc(z)*(1-_bl(s, 560, 1020))+_ls(z)*_bl(s, 560, 1020), 140, 340, (0, 0, 250), _sq)
TAILP = [(0, 2137), (200, 2133), (400, 2121), (580, 2099), (700, 2075), (756, 2060)]
_t = _o([(480, -12), (540, -6), (640, 0), (780, 2), (815, 0), (830, -10), (900, -6), (940, -4)])
TAIL = Wall(TAILP, lambda s, z: np.full_like(s, _t(z)), 480, 960, (0, 0, 700))
BUMP = [(0, 2176), (250, 2170), (450, 2153), (620, 2122), (722, 2090), (770, 2045), (795, 1960), (818, 1850), (845, 1700)]
_b = _o([(180, -190), (215, -120), (250, -70), (285, -42), (300, -34), (330, -30), (400, -20), (470, -8), (492, -2), (505, -4), (515, -16), (522, -40)])
_bs = _o([(180, -60), (215, -34), (250, -24), (285, -18), (300, -16), (330, -15), (400, -10), (470, -5), (492, -1), (505, -3), (515, -10), (522, -24)])
REAR = Wall(BUMP, lambda s, z: _b(z)*(1-_bl(s, 640, 860))+_bs(z)*_bl(s, 640, 860), 180, 522, (0, 0, 400))
