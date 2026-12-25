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
        if P[:, 0].min() < G.a[0]-30 or P[:, 0].max() > G.a[-1]+30: raise ValueError(f'panel runs off its surface: {P[:, 0].min():.0f}..{P[:, 0].max():.0f} outside {G.a[0]:.0f}..{G.a[-1]:.0f}')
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

