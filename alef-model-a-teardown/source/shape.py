"""Every outside surface of the car, from lines read off the side, front, rear and top photos.
Car space: X right seen from the front (the car's left), front = -Y, Z up, ground = 0. Side photo: Y = (px-511.5)*5.54, Z = (719-py)*5.54."""
from common import *
L_ = 5090.; AY = np.arange(-2600., 2601., 10.); YR = 1648.; WR = 380.                              # axles at Y = +-1648, tyre radius
CY, RA, RB, RN = 80., 862., 950., 2.6                               # cabin opening: centre, half width, half length, squareness
f_ = lambda T, s=40.: fair(T, AY, s)
def loft(ay, rows, n=600, step=8.):
    C = np.stack([np.stack([np.broadcast_to(x, ay.shape), np.broadcast_to(z, ay.shape)], 1) for x, z in rows], 1); S = bspline_rows(C.astype(float), n); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S, axis=1), axis=2).mean(0))]; b = np.arange(0, L[-1], step)
    X, Z = [np.stack([np.interp(b, L, S[i, :, k]) for i in range(len(ay))]) for k in (0, 1)]; X = np.hstack([-X[:, :0:-1], X]); Z = np.hstack([Z[:, :0:-1], Z]); X[:, len(b)-1] = 0
    return Grid(ay, np.r_[-b[:0:-1], b], np.stack([X, np.broadcast_to(ay[:, None], X.shape), Z], 2), (0, 0, 300))
# ---- the lid: centre height, groove, fender crest, crease and mesh edge
#      y      centre groove crest  crease x, z   edge x, z
LT = [(-2600, 672, 0, 640, 730, 620, 1000, 560), (-2455, 800, 2, 768, 730, 728, 1000, 655), (-2391, 852, 5, 822, 730, 780, 1000, 700), (-2305, 922, 10, 896, 737, 832, 1000, 742), (-2237, 982, 14, 954, 748, 888, 1002, 778), (-2169, 1025, 20, 1002, 762, 942, 1006, 816), (-2058, 1082, 26, 1070, 790, 1012, 1016, 868), (-1947, 1128, 30, 1118, 822, 1068, 1026, 902),
      (-1780, 1188, 30, 1175, 863, 1122, 1036, 912), (-1551, 1248, 26, 1238, 910, 1160, 1046, 928), (-1393, 1274, 20, 1268, 921, 1170, 1046, 933), (-1172, 1284, 12, 1268, 921, 1168, 1040, 938), (-950, 1278, 5, 1250, 918, 1150, 1030, 942), (-645, 1262, 0, 1205, 911, 1142, 1020, 946), (0, 1240, 0, 1180, 908, 1140, 1012, 948), (645, 1262, 0, 1210, 911, 1144, 1020, 950),
      (950, 1286, 5, 1258, 918, 1155, 1030, 948), (1172, 1298, 12, 1280, 921, 1172, 1040, 945), (1400, 1302, 20, 1290, 921, 1184, 1046, 940), (1600, 1286, 26, 1277, 910, 1180, 1046, 937), (1820, 1243, 30, 1232, 866, 1152, 1034, 933), (2041, 1183, 26, 1168, 800, 1108, 1024, 932), (2152, 1132, 20, 1116, 765, 1058, 1012, 930), (2263, 1086, 14, 1064, 748, 1004, 1004, 922), (2374, 1046, 8, 1012, 735, 956, 1000, 902), (2457, 1008, 4, 966, 730, 918, 1000, 876), (2520, 965, 2, 918, 730, 874, 1000, 845), (2600, 885, 0, 840, 730, 805, 1000, 790)]
_c = [f_([(q[0], q[i]) for q in LT], 45.) for i in range(1, 8)]; ZC, GR, ZH, XR, ZR, XQ, ZQ = _c
LID = loft(AY, [(0, ZC), (330, ZC-1), (np.minimum(600, XR-265), ZC-GR), (XR-125, ZH), (XR, ZR), ((XR+XQ)/2+20, (ZR+ZQ)/2+14), (XQ, ZQ), (XQ+8, ZQ-110), (XQ+8, ZQ-260)])
xr = lambda y: np.interp(y, AY, XR)
# ---- plan outline, front centre round to rear centre
_f = [(0, -2545), (150, -2543), (344, -2526), (440, -2507), (536, -2478), (640, -2428), (729, -2370), (825, -2300), (905, -2235), (969, -2150), (1010, -2050), (1037, -1940), (1051, -1820), (1058, -1680), (1058, -1450), (1050, -1200), (1036, -900), (1026, -500)]
_h = spline([(-150, -2543)]+_f+[(1023, 0)]+[(x, -y) for x, y in _f[::-1]]+[(-150, 2543)], 10.); _h = _h[_h[:, 0] >= 0]; _h[0, 0] = _h[-1, 0] = 0; OUT = _h
class Loop(Grid):
    """closed band round the car. a: distance along the plan curve from the front centre (+ = the car's left), running past the rear centre; b: distance down the section"""
    def __init__(s, half, rows, ref, step=10., ext=1300., n=300, bstep=8.):
        l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(half, axis=0), axis=1))]; s.half = l[-1]; a = np.linspace(0, l[-1], int(l[-1]/step)+1); H = np.c_[np.interp(a, l, half[:, 0]), np.interp(a, l, half[:, 1])]; full = np.vstack([H[:0:-1]*[-1, 1], H]); A = np.r_[-a[:0:-1], a]
        k = int(ext/(a[1]-a[0])); full = np.vstack([full[-k-1:-1], full, full[1:k+1]]); A = np.r_[A[-k-1:-1]-2*s.half, A, A[1:k+1]+2*s.half]
        t = np.gradient(full, A, axis=0); w = np.exp(-.5*(np.arange(-8, 9)/3.5)**2); w /= w.sum(); t = np.stack([np.convolve(np.pad(t[:, i], 8, 'edge'), w, 'valid') for i in (0, 1)], 1); N = np.c_[t[:, 1], -t[:, 0]]; N /= np.linalg.norm(N, axis=1, keepdims=True); s.plan, s.nrm = full, N
        C = np.stack(rows(full, N), 1); S = bspline_rows(C, n, False); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S, axis=1), axis=2).mean(0))]; b = np.arange(0, L[-1], bstep); P = np.stack([np.stack([np.interp(b, L, S[i, :, k]) for i in range(len(A))]) for k in range(3)], 2); super().__init__(A, b, P, ref)
        if s.sg < 0 or True: s.sg = 1 if np.sum(s.N[:, :, :2]*N[:, None]) > 0 else -1; s.N = s.N if s.sg > 0 else -s.N
        _g = np.cross(np.gradient(P, A, axis=0), np.gradient(P, b, axis=1)); s.sg = 1 if np.sum(_g*s.N) > 0 else -1
def inv(G, pts, ax=(1, 2), mask=None, off=0):
    """points seen in a photo (two of x, y, z) -> surface domain: nearest grid point, then two Newton steps"""
    F = G.P[..., list(ax)]; m = np.ones(F.shape[:2], bool) if mask is None else mask(G.P[..., 0], G.P[..., 1], G.P[..., 2], G.a[:, None]); I, J = np.nonzero(m); V = F[I, J]; out = []
    for p in np.atleast_2d(np.asarray(pts, float)):
        k = np.argmin(((V-p)**2).sum(1)); a, b = G.a[I[k]], G.b[J[k]]
        for _ in range(2):
            e = 2.; q = lambda a, b: G._at(G.P, np.array([a]), np.array([b]))[0][list(ax)]; f = q(a, b); D = np.array([(q(a+e, b)-f)/e, (q(a, b+e)-f)/e]).T
            if abs(np.linalg.det(D)) < .05: break
            d = np.linalg.solve(D, p-f); d = np.clip(d, -40, 40); a, b = a+d[0], b+d[1]
        out.append((a, b))
    return np.array(out)
def _raw(x, y): b = LID.top(np.c_[np.abs(x), y])[:, 1]; return LID._at(LID.P, np.asarray(y, float), b)[:, 2]
def _level():
    """bring the lid to the seam height seen in the photos: level across the nose and tail, blending out towards the middle"""
    global LID
    H = spline(OUT, 12.); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(H, axis=0), axis=1))]; t = np.gradient(H, axis=0); n = np.c_[-t[:, 1], t[:, 0]]; n = -n/np.linalg.norm(n, axis=1, keepdims=True); n[:, 1] = np.convolve(np.pad(n[:, 1], 4, 'edge'), np.ones(9)/9, 'valid'); q = H-n*(10+80*np.maximum(0, -n[:, 1])**1.5+30*np.maximum(0, n[:, 1])**1.5)[:, None]; q[:, 0] = np.abs(q[:, 0]); z = _raw(q[:, 0], q[:, 1]); L_ = l[-1]
    tf = np.interp(l, [0, 560, 780, 960, 1080, 1200, 1320, 1500, 1750], [800, 803, 814, 834, 852, 872, 890, 910, 924]); tr = np.interp(L_-l, [0, 700, 900, 1200, 1500, 1750], [958, 956, 950, 940, 935, 934]); k = np.ones(21)/21; sm = lambda a: np.convolve(np.pad(a, 10, 'edge'), k, 'valid')
    w1 = np.clip((2300-l)/550, 0, 1); w2 = np.clip((2300-(L_-l))/550, 0, 1); d = (sm(tf)-z)*w1+(sm(tr)-z)*w2
    P = LID.P.copy(); X = np.abs(P[..., 0]).ravel(); Y = P[..., 1].ravel(); D = np.zeros(len(X)); out = Polygon(np.vstack([q, q[::-1]*[-1, 1]])).buffer(0); ins = shapely.contains_xy(out, X, Y)
    for i in range(0, len(X), 4000):
        e = (X[i:i+4000, None]-q[None, :, 0])**2+(Y[i:i+4000, None]-q[None, :, 1])**2; w = np.exp(-e/3200.)+1e-300*0; j = e.argmin(1); m = e[np.arange(len(j)), j]; ww = np.exp(-(e-m[:, None])/900.); dd = (ww*d).sum(1)/ww.sum(1); D[i:i+4000] = dd*np.where(ins[i:i+4000], np.exp(-m/190.**2), 1)
    P[..., 2] += D.reshape(P.shape[:2]); LID = Grid(LID.a, LID.b, P, (0, 0, 300))
_level()
def lidz(x, y): b = LID.top(np.c_[np.abs(x), y])[:, 1]; return LID._at(LID.P, np.asarray(y, float), b)[:, 2]
def _rows(p, n):
    f, r = np.maximum(0, -n[:, 1])**1.5, np.maximum(0, n[:, 1])**1.5; ins = 10+80*f+30*r; q = p-n*ins[:, None]; zq = lidz(q[:, 0], q[:, 1]); zb = 194+95*f+110*r; o = lambda k: p-n*np.broadcast_to(k, zq.shape)[:, None]; v = lambda xy, z: np.c_[xy, np.broadcast_to(z, zq.shape)]
    return [v(q, zq), v(o(ins*.42), zq-34-20*(1-f)), v(o(6*f+8*r+2), zq-110), v(o(0), zq*.55+580*.45-49.5), v(o(0), 580), v(o(6+3*f+18*r), 470), v(o(16+6*f+64*r), 380+20*r), v(o(34+8*f+110*r), 300+40*f+40*r), v(o(66+10*f+140*r), zb)]
WALL = Loop(_h, _rows, (0, 0, 500), ext=3400.); WALL_H = WALL.half          # far enough round for the one-piece tail panel
_i = lambda y: np.array([10+80*max(0, -n)**1.5+30*max(0, n)**1.5 for n in y])
SEAM = WALL.P[:, 0, :]; _k = (WALL.a >= -.1) & (WALL.a <= WALL.half+.1); SEAMH = SEAM[_k]
side = lambda x, y, z, a: (x > 300) & (a > 0) & (a < WALL.half); front = lambda x, y, z, a: (np.abs(a) < 2300) & (y < -1500); rear = lambda x, y, z, a: (a > WALL.half-1290) & (a < WALL.half+1290) & (y > 1500)
wside = lambda p, st=20: Polygon(inv(WALL, dense(p, st), (1, 2), side)).buffer(0)          # (y, z) outline -> wall
wx = lambda p, m: Polygon(inv(WALL, p, (0, 2), m)).buffer(0)
s_y = lambda y: float(np.interp(y, WALL.P[_k][:, 30, 1], WALL.a[_k])); s_x = lambda x, rr=False: float(np.interp(x, WALL.P[_k][:, 30, 0][:180], WALL.a[_k][:180])) if not rr else WALL.half-float(np.interp(x, WALL.P[_k][:, 30, 0][:180], WALL.a[_k][:180]))
# ---- lid outlines in its own domain (y, b)
def egg(k=0., n=160, a0=0, a1=2*pi):
    """cabin opening in plan, k mm inside its edge -> [(x, y)]"""
    A = np.linspace(a0, a1, n); e = 2/RN; s = lambda v: np.sign(v)*np.abs(v)**e; return np.c_[(RA-k)*s(np.sin(A)), CY-(RB-k)*s(np.cos(A))]
def eggd(k): p = egg(k, 160, 0, pi); q = LID.top(np.c_[np.maximum(p[:, 0], .01), p[:, 1]]); return Polygon(np.vstack([q, (q*[1, -1])[::-1]])).buffer(0)
_s = LID.top(SEAMH[:, :2]); EDGE = Polygon(np.vstack([_s, (_s*[1, -1])[::-1]])).buffer(0)
OPEN_ = eggd(0)
CRY = np.arange(-2330., 2330., 14.); CREASE = LID.top(np.c_[xr(CRY), CRY])
DFZ = [(-562, 1169), (-590, 1090), (-607, 1040), (-628, 985), (-640, 936), (-651, 659), (-648, 500), (-634, 372)]; DRZ = [(590, 1175), (606, 1100), (623, 1045), (634, 975), (640, 936), (642, 825), (640, 600), (618, 399)]          # door edges, side photo
# ---- canopy: roof line and cross-section
AC = np.arange(-900., 1061., 10.); _y = lambda Y: 80+(Y-185)*.9
ROOF = fair([(-990, 1130), (_y(-812), 1262), (_y(-729), 1335), (_y(-618), 1413), (_y(-507), 1479), (_y(-396), 1546), (_y(-285), 1595), (_y(-175), 1634), (_y(-64), 1667), (_y(130), 1684), (_y(269), 1680), (_y(490), 1651), (_y(712), 1570), (_y(823), 1507), (_y(933), 1440), (_y(1044), 1368), (_y(1155), 1302), (1070, 1225)], AC, 30.)
CAN = loft(AC, [(0, ROOF), (200, ROOF-6), (360, ROOF-24), (470, ROOF-62), (545, ROOF-130), (588, ROOF-225), (610, ROOF-340), (622, ROOF-470), (624, ROOF-600)])
def _canedge():
    k = 1-np.abs((AC-CY)/893.)**3; ok = k > .004; y = AC[ok]; x = 640*k[ok]**(1/3.); zb = np.interp(np.abs(y-CY), [0, 520, 800, 895], [1140, 1140, 1215, 1246]); b1 = CAN.top(np.c_[x, y])[:, 1]; b2 = CAN.side(np.c_[y, zb])[:, 1]; return np.c_[y, np.minimum(np.where(x < 619, b1, 1e9), b2)]
CEDGE = _canedge(); CANP = Polygon(np.vstack([CEDGE, (CEDGE*[1, -1])[::-1]])).buffer(0)
cw = lambda px, py: (_y((px-511.5)*5.54), (719-py)*5.54)                 # side photo pixels -> canopy
WINP = [cw(*p) for p in ((419, 512), (421, 499), (440, 480), (460, 464), (480, 451), (500, 443), (540, 440), (575, 442.5), (603, 451))]; WINR = [cw(*p) for p in ((608, 453), (625, 462), (642, 474), (656, 490), (664, 503), (668, 512))]; PILL = [cw(*p) for p in ((603, 451), (611, 474), (617, 495), (619, 512))]
# ---- cabin tub below the glass
def segg(A, B_, n=2.7, k=161): t = np.linspace(0, pi, k); e = 2/n; return np.c_[A*np.sin(t)**e, CY-B_*np.sign(np.cos(t))*np.abs(np.cos(t))**e]
TZ = [(1236, 632, 890), (1120, 630, 868), (960, 616, 812), (800, 588, 738), (640, 545, 655), (520, 492, 580), (440, 440, 515)]
class Tub(Loop):
    def __init__(s): 
        base = segg(632, 890); super().__init__(base, lambda p, n: [np.c_[p[:, 0]*a/632, CY+(p[:, 1]-CY)*b/890, np.full(len(p), float(z))] for z, a, b in TZ], (0, 0, 800), 10., 600.)
TUB = Tub(); tside = lambda x, y, z, a: (x > 100) & (a > 0) & (a < TUB.half)
