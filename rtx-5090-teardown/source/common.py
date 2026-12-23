"""Shared shapes for the ROG Astral RTX 5090 Dhahab: photo tracing, the ROG mark, lettering, gold and turquoise materials, the fan.
Millimetres. X right, -Y towards the viewer, Z up. Card body 357.6 long, 76 deep. Fan side at y -38, backplate at y +38."""
from lib import *
from detail import *
import detail, cv2
from PIL import ImageFont
S = .3973                                                  # mm per pixel in the straight-on photos (900 px = 357.6 mm)
FANS, FR = (-118., -1.2, 114.5), 53.                       # fan centres and opening radius
PCB0, PCB1 = 29.6, 31.2                                    # front and rear faces of the circuit board
GX, GZ = -66., -3.                                         # centre of the GPU
ILL = 'Illustrative.'
# ---- photo pixels -> millimetres, one mapping per view
def _map(f): return lambda g: shapely.transform(g if hasattr(g, 'geom_type') else Polygon(g), lambda a: np.column_stack(f(a[:, 0], a[:, 1]))).buffer(0)
Fg = _map(lambda x, y: ((x-528)*S, (509-y)*S))             # front  -> X, Z
Bg = _map(lambda x, y: ((499-x)*S, (510-y)*S))             # rear   -> X, Z
Tg = _map(lambda x, y: ((x-528)*S, 38-(y-432)*.404))       # top    -> X, Y
Lg = _map(lambda x, y: (38-(x-333)*.211, (435-y)*.1878))   # left   -> Y, Z
Rg = _map(lambda x, y: (-38+(x-322)*.1877, (506-y)*.1664)) # right  -> Y, Z
def crop(ox, oy, k, pts): return [(ox+x/k, oy+y/k) for x, y in pts]
def sector(cx, cz, r0, r1, a0, a1, n=72):
    A = [radians(a0+(a1-a0)*i/n) for i in range(n+1)]
    return Polygon([(cx+r1*cos(a), cz+r1*sin(a)) for a in A]+[(cx+r0*cos(a), cz+r0*sin(a)) for a in A[::-1]])
def hexes(g, p, r):
    """sheet with a honeycomb of real holes"""
    x0, z0, x1, z1 = g.bounds; H = []
    for j in range(int((z1-z0)/(p*.866))+2):
        for i in range(int((x1-x0)/p)+2): H.append(circ(x0+(i+.5*(j % 2))*p, z0+j*p*.866, r, 6))
    return g.difference(unary_union(H))
def smooth(P, k=4):
    """closed curve through traced points, keeping sharp corners sharp"""
    n = len(P); A = np.array(P, float); out = []
    def tan(i):
        a, b = A[i]-A[i-1], A[(i+1) % n]-A[i]; la, lb = np.linalg.norm(a), np.linalg.norm(b)
        return None if a@b/(la*lb) < .72 else (a/la+b/lb)/2
    for i in range(n):
        p, q = A[i], A[(i+1) % n]; L = np.linalg.norm(q-p); t0, t1 = tan(i), tan((i+1) % n); d = (q-p)/L; t0 = d if t0 is None else t0; t1 = d if t1 is None else t1
        for j in range(k): s = j/k; out.append(tuple((2*s**3-3*s*s+1)*p+(s**3-2*s*s+s)*L*t0+(3*s*s-2*s**3)*q+(s**3-s*s)*L*t1))
    return Polygon(out).buffer(0)
ROG = unary_union([smooth(p) for p in (
    [(103,412),(135,445),(175,485),(225,528),(280,565),(310,592),(270,590),(215,572),(170,545),(140,500),(118,455)],
    [(248,447),(285,470),(330,493),(370,507),(402,510),(440,480),(490,430),(550,375),(620,318),(690,262),(740,225),(800,195),(870,176),(950,163),(1030,158),(1080,163),(1060,182),(1000,198),(930,222),(870,250),(800,290),(720,345),(640,398),(560,455),(490,507),(440,545),(410,575),(400,592),(402,612),(420,645),(455,685),(497,720),(470,715),(430,692),(385,655),(350,610),(325,560),(295,510)],
    [(440,600),(480,570),(540,535),(620,480),(700,430),(780,385),(860,342),(940,305),(1020,278),(1090,262),(1138,256),(1136,290),(1110,315),(1040,343),(960,375),(880,412),(800,450),(720,490),(640,535),(590,565),(545,600),(600,622),(680,642),(760,647),(810,640),(850,612),(890,565),(920,515),(935,483),(900,485),(840,500),(770,525),(720,542),(700,538),(740,512),(800,480),(870,448),(950,415),(1040,382),(1097,365),(1085,410),(1060,470),(1030,530),(990,590),(940,645),(890,690),(850,712),(800,718),(720,708),(640,690),(560,665),(490,635)])])
def logo(cx, cy, w):
    """the ROG mark, traced from the front photo, in image space (y down)"""
    k = w/1036; return affinity.scale(affinity.translate(ROG, cx-620, cy-438), k, k, origin=(cx, cy))
def text(t, x, y, h, font='Inter-Bold', w=None, anchor='l'):
    """lettering as real outlines, in image space (y down); y is the middle of the capitals, h their height"""
    f = ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{font}.otf', 260); l, tp, r, bt = f.getbbox(t); im = Image.new('L', (r+60, bt+60), 0); ImageDraw.Draw(im).text((20, 20), t, 255, f)
    C, Hh = cv2.findContours((np.asarray(im) > 127).astype('uint8'), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); g = []
    for i, c_ in enumerate(C):
        if Hh[0][i][3] >= 0: continue
        q = Polygon(c_[:, 0]).buffer(0) if len(c_) > 3 else None; j = Hh[0][i][2]
        while j >= 0: q = q.difference(Polygon(C[j][:, 0]).buffer(0)) if len(C[j]) > 3 else q; j = Hh[0][j][0]
        if q: g.append(q)
    g = unary_union(g).simplify(1.); _, c0, _, c1 = f.getbbox('H'); k = h/(c1-c0); x0, _, x1, _ = g.bounds; kx = k if w is None else w/(x1-x0); W = (x1-x0)*kx
    g = affinity.translate(g, -x0, -(20+(c0+c1)/2)); g = affinity.scale(g, kx, k, origin=(0, 0)); return affinity.translate(g, x-(W/2 if anchor == 'm' else 0), y)
_L = {'R': [[(0,1),(0,0),(.95,0),(1,.08),(1,.5),(.95,.58),(.2,.58)],[(.55,.58),(1,1)]], 'O': [[(.05,0),(.95,0),(1,.08),(1,.92),(.95,1),(.05,1),(0,.92),(0,.08),(.05,0)]], 'G': [[(1,.12),(.95,0),(.05,0),(0,.08),(0,.92),(.05,1),(1,1),(1,.52),(.5,.52)]],
      'A': [[(0,1),(0,.2),(.2,0),(.8,0),(1,.2),(1,1)],[(0,.62),(1,.62)]], 'S': [[(1,0),(.05,0),(0,.08),(0,.44),(.05,.52),(.95,.52),(1,.6),(1,.92),(.95,1),(0,1)]], 'T': [[(0,0),(1,0)],[(.5,0),(.5,1)]], 'L': [[(0,0),(0,1),(1,1)]], 'U': [[(0,0),(0,.92),(.05,1),(.95,1),(1,.92),(1,0)]]}
def wide(t, x, y, h, w, gap, lw=.2):
    """the wide technical lettering used for ROG ASTRAL, drawn as strokes"""
    o = []
    for ch in t:
        if ch != ' ': o += [LineString([(x+a*w, y-h/2+b_*h) for a, b_ in q]).buffer(h*lw/2, cap_style=2, join_style=2) for q in _L[ch]]
        x += w+gap if ch != ' ' else w*.5
    return unary_union(o)
def stroke(p, w=.55): return LineString(p).buffer(w/2, cap_style=2, join_style=2)
# ---- outlines traced from the front photo
OUT = Fg([(95,338),(960,338),(978,357),(978,662),(963,680),(93,680),(78,662),(78,357)])
INN = Fg([(105,353),(941,353),(955,368),(955,646),(942,659),(105,662),(93,650),(93,366)])
TQ = Fg(crop(520, 325, 3, [(245,53),(1312,53),(1360,100),(1360,1005),(1318,1050),(1243,1050),(1145,945),(1175,925),(1265,1000),(1305,960),(1305,145),(1265,98),(400,98),(375,130),(510,265),(487,305)]))

def materials():
    detail.CELLS[:] = [('GDDR7', '16Gb', ''), ('GDDR7', '16Gb', ''), ('PWM', 'CTRL', ''), ('SPS', '80A', ''), ('MCU', '', ''), ('FAN', 'CTRL', ''), ('USB', '', ''), ('LVL', '', ''), ('PMIC', '', ''), ('GPU', '', ''), ('R15', '', ''), ('R22', '', ''), ('560', '2.5V', ''), ('BIOS', '', ''), ('CLK', '', ''), ('RGB', 'CTRL', '')]
    detail.CHOKE = ((186, 189, 194), (52, 54, 58)); palette()
    for k_, n_, c_, r_ in (('steel', 'Polished silver steel', 238, .09), ('nickel', 'Silver chrome', 240, .06), ('titan', 'Silver screws', 230, .14), ('solder', 'Bright solder', 228, .2), ('grey', 'Satin silver', 226, .18), ('choke', 'Silver inductor', 214, .26)): bpy.data.materials.remove(M[k_]); mat(k_, n_, (c_, c_, c_+2), 1, r_)
    R = np.random.default_rng(8); gn = np.asarray(Image.fromarray((R.random((512, 512))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)), float); gn = (gn-gn.mean())/gn.std()
    mat('au', 'Satin gold', (255, 208, 122), 1, .24, .3, tex=img('gold_grain', np.clip((1+gn*.022)[..., None]*np.array((255, 208, 122.)), 0, 255)), uv=boxuv(34))
    mat('aup', 'Polished gold', (255, 216, 134), 1, .06); mat('aub', 'Brushed gold', (255, 209, 124), 1, .2, tex=img('gold_brushed', brushed((250, 205, 121), .045, 9)), uv=boxuv(110))
    mat('aud', 'Shadow gold', (140, 104, 50), .9, .45); mat('etch', 'Engraved gold', (104, 64, 18), .25, .6); mat('bronze', 'Bronze coated fins', (190, 156, 100), 1, .3); mat('pipe', 'Heat pipe copper', (226, 164, 116), 1, .17)
    mat('frame', 'Silver frame', (232, 233, 236), 1, .14); mat('fanb', 'Fan plastic', (42, 43, 48), 0, .4, .12); mat('hub', 'Black hub cap', (28, 28, 31), .75, .3); mat('gun', 'Brushed silver bracket', (232, 233, 236), 1, .19, tex=img('steel_brushed', brushed((230, 231, 234), .04, 12)), uv=boxuv(60)); mat('xbr', 'Polished silver', (228, 230, 234), 1, .1)
    # turquoise stone: layered noise with dark veins, then gold inlay lines
    k = 9; W, H = 166*k, 140*k
    def noise(s, seed): q = np.asarray(Image.fromarray((np.random.default_rng(seed).random((int(140*s)+2, int(166*s)+2))*255).astype('uint8')).resize((W, H), 3), float)/255; return (q-.5)*2
    n1 = noise(.07, 1)*.5+noise(.2, 2)*.35+noise(.6, 3)*.25+noise(2, 4)*.1; vein = np.exp(-np.abs(noise(.12, 5)+noise(.4, 6)*.5+noise(1.2, 7)*.2)*13); t = np.clip(.52+n1*.55, 0, 1)[..., None]
    c = np.array((8, 112, 112.))*(1-t)+np.array((44, 208, 192.))*t; c *= (1-.55*vein)[..., None]; im = Image.fromarray(np.clip(c, 0, 255).astype('uint8')); d = ImageDraw.Draw(im); g = (222, 182, 96)
    for i, c0 in enumerate(range(-260, 300, 17)):
        for o in ((0, 1.6, 3.2) if i % 3 == 0 else (0,)):
            d.line([((c0+o)*k, 0), ((c0+o+140)*k, H)], fill=g, width=4)
            if i % 2: d.line([((c0+o+9)*k, 0), ((c0+o-131)*k, H)], fill=g, width=4)
    i = img('turquoise_inlay', im); mat('tq', 'Turquoise inlay', (24, 164, 156), 0, .24, .7, tex=i, uv=planar(18, 184, -70, 70)); mat('tqt', 'Turquoise inlay side', (24, 164, 156), 0, .24, .7, tex=i, uv=lambda p, n: ((p[0]-18)/166, .45+p[1]/140))
    plain = Image.fromarray(np.clip(c, 0, 255).astype('uint8')); mat('tqr', 'Turquoise ring', (24, 164, 156), 0, .24, .7, tex=img('turquoise', plain), uv=planar(18, 184, -70, 70))
    mat('bar', 'Light bar diffuser', (30, 150, 140), 0, .3, .3, emit=.22)

def tidy(g):
    """triangulated faces, for flat plates with many openings"""
    return [list(shapely.geometry.polygon.orient(t).exterior.coords)[:-1] for t in shapely.constrained_delaunay_triangles(g).geoms]

def ring(b, cx, y, s=-1, inlay=True):
    """fan surround standing on y and facing s: polished bevel, turquoise sector with ticks, gold for the rest"""
    L = lambda P, m: b.lathe([(r, y+s*h) for r, h in P], m, (cx, 0, 0), 120)
    L([(FR, -14), (FR, 3.), (FR+.8, 4.), (55.5, 4.), (55.5, 1.8), (59.3, 1.8), (59.3, 3.1), (60.6, 3.1), (61., 2.6), (61., -5), (59, -5), (59, 0), (55, 0), (55, -14), (FR, -14)], 'aup')
    p = lambda g, h0, h1, m: b.prism(g, y+s*h0, y+s*h1, m); a0, a1 = -53, 142
    p(sector(cx, 0, 55.6, 59.2, a0, a1), 1.7, 2.9, 'tqr'); p(sector(cx, 0, 55.6, 59.2, a1+.6, 360+a0-.6), 1.7, 3.1, 'au')
    p(unary_union([sector(cx, 0, 56.5, 58.4 if i % 4 else 58.9, a-.35, a+.35, 1) for i, a in enumerate(np.arange(a0+4, a1-2, 6.5))]), 2.9, 3.02, 'aup'); p(unary_union([sector(cx, 0, 56.6, 58.3, a-.4, a+.4, 1) for a in np.arange(a1+8, 360+a0-5, 8)]), 3.1, 3.2, 'etch')

def fan(c, G, cx, y, s=-1, frame='fanb'):
    """seven-blade fan with an outer ring; y is its front edge, s the side its logo faces. G = names of the rotor, motor and frame groups"""
    O = (cx, y, 0); Y = lambda h: y-s*h; sp = lambda ob: ob.__setitem__('spin', 1); sh = lambda g: affinity.translate(g if s < 0 else affinity.scale(g, -1, 1, origin=(0, 0)), cx, 0)
    lo, hi = sorted((Y(1.), Y(13.5))); b = blades(7, 16.5, 51.2, 50, 50, 41, lo, hi, 1.5, 'fanb', 12, 9); b.xform(Matrix.Translation((cx, 0, 0))); sp(c.part(G[0], 'Fan blades', b, 0, 'Seven swept blades joined at their tips by a ring, which stops air slipping round the ends.', origin=O, recalc=True, smooth=60))
    b = B(); b.lathe([(50.4, Y(0)), (52.3, Y(0)), (52.3, Y(14.5)), (50.9, Y(14.5)), (50.4, Y(0))], 'fanb', (cx, 0, 0), 120); b.lathe([(.01, Y(-1)), (16.8, Y(-1)), (18.4, Y(.2)), (18.4, Y(13)), (16.6, Y(13)), (16.6, Y(1.4)), (.01, Y(1.4))], 'fanb', (cx, 0, 0), 72); sp(c.part(G[0], 'Hub and outer ring', b, 0, 'Turns as one piece with the blades.', origin=O, recalc=True))
    b = B(); b.lathe([(14.9, Y(-1)), (14.9, Y(-1.7)), (15.3, Y(-1.9)), (16.6, Y(-1.9)), (17., Y(-1.4)), (17., Y(-1)), (14.9, Y(-1))], 'aup', (cx, 0, 0), 96); b.prism(circ(cx, 0, 14.9, 72), Y(-1), Y(-1.35), 'hub'); b.lathe([(13.9, Y(-1.3)), (13.9, Y(-1.5)), (14.2, Y(-1.5)), (14.2, Y(-1.3))], 'aup', (cx, 0, 0), 96)
    b.prism(sh(affinity.scale(logo(0, 0, 24.4), 1, -1, origin=(0, 0))), Y(-1.3), Y(-1.65), 'aup'); sp(c.part(G[0], 'ROG hub cap', b, 0, 'Metal cap with the ROG mark and a polished gold rim.', origin=O))
    b = B(); l, h = sorted((Y(3.4), Y(11))); stator(b, l, h, 4.2, 14., 6, 7, .52, (cx, 0, 0)); b.cyl((cx, min(Y(1.6), Y(15)), 0), 1.5, 13.4, 'steel', n=20); b.cyl((cx, min(Y(3), Y(14)), 0), 3.2, 11, 'brass', n=28); b.cyl((cx, min(Y(12.2), Y(13)), 0), 14.6, .8, 'pcbk', n=48); c.part(G[1], 'Motor coils and bearing', b, 0, 'Copper coils on a steel core pull magnets inside the hub round. '+ILL, origin=O)
    b, k = B(), B(); A = [radians(a) for a in (66, 180, 294)]; o = 60 if s > 0 else 56.5
    g = unary_union([circ(cx, 0, 16.6, 64)]+[line([(cx+14*cos(a), 14*sin(a)), (cx+34*cos(a+.06), 34*sin(a+.06)), (cx+(o-3)*cos(a+.16), (o-3)*sin(a+.16))], 6.4, 1) for a in A]+[circ(cx+(o-3)*cos(a+.16), (o-3)*sin(a+.16), 4.4, 28) for a in A]).difference(unary_union([circ(cx+(o-3)*cos(a+.16), (o-3)*sin(a+.16), 1.9, 20) for a in A])); b.prism(g, Y(14.8), Y(17.4), frame)
    for a in A: screw(k, cx+26*cos(a+.04), Y(14.8), 26*sin(a+.04), 2.2, 'aup', 'y', s)
    if s > 0:                                              # the rear fan shows its frame, and a second logo, from inside the card
        k.prism(circ(cx, 0, 13.6, 64), Y(17.4), Y(17.8), 'hub'); k.prism(affinity.translate(affinity.scale(logo(0, 0, 21), 1, -1, origin=(0, 0)), cx, 0), Y(17.8), Y(18.1), 'aup')
    c.part(G[2], 'Fan frame', b, .5, 'Three arms carry the motor in the middle of the airflow.'); c.part(G[2], 'Frame screws', k, 0)
    b = B(); a = A[2]+.16; e = B(); e.box(-4, 4, Y(17.3) if s > 0 else Y(17.3), Y(13.4), 20, 26, 'black'); [e.box(x-.4, x+.4, *sorted((Y(13.4), Y(13.2))), 21, 25, 'gold') for x in (-2.4, -.8, .8, 2.4)]; b.join(e, Matrix.Translation((cx, 0, 0)) @ Matrix.Rotation(-(a-pi/2), 4, 'Y')); c.part(G[2], 'Fan plug', b, 0, 'Four contacts: power, ground, speed signal and speed control.')
