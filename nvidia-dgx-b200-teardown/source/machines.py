"""The machines the DGX B200 is compared with: DGX H200 (8U), DGX B300 (10U) and one GB200 NVL72 rack. Outside only, except the GPU board and coolers of the H200.
Traced from the figures in NVIDIA's user guides for DGX H100/H200, DGX B300 and DGX GB200. Servers: middle of the box is z = 0, face of the ears y = -430. Rack: floor is z = 0."""
from common import *
import net as nt, rear as rr, fan as fm
BACK = (0, 0, pi); H8, H10 = 178., 221.
def noise(n, s, seed):
    f = np.fft.fftfreq(n)*n; g = np.exp(-(f[:, None]**2+f[None, :]**2)/(2*s*s)); a = np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).normal(size=(n, n)))*g).real; return a/np.abs(a).max()
def looks():
    mat('bronze', 'Champagne metal', (172, 158, 131), .9, .38)
    a = noise(768, 52, 4); w = np.clip(1.25-np.abs(a)*9, 0, 1); lo, hi = np.array((70, 52, 34)), np.array((222, 198, 158)); im = Image.fromarray((lo+(hi-lo)*w[..., None]).astype('uint8'))
    mat('foam', 'Champagne metal foam', (206, 180, 140), .85, .42, tex=img('foam', im), ntex=normal_img('foam_n', w, 3.), nstr=.8, uv=lambda p, n: (p[0]/88, p[2]/88))
    for k, nm, bg, hole, me in (('perfk', 'Black perforated steel', (40, 41, 44), (5, 5, 6), .2), ('perfg', 'Champagne perforated steel', (176, 156, 122), (22, 19, 15), .85)):
        im = Image.new('RGB', (256, 256), bg); d = ImageDraw.Draw(im); [d.rounded_rectangle((i*64+9, j*64+9, i*64+54, j*64+54), 8, fill=hole) for i in range(4) for j in range(4)]; mat(k, nm, bg, me, .45, tex=img(k, im), uv=lambda p, n: (p[0]/13.2, p[2]/13.2))
def port(b, x, z, w, h, y, m='nickel', t=1.):
    """framed opening: bright rim, black inside, a tongue in the middle"""
    o = rect(x-w/2, z-h/2, x+w/2, z+h/2); b.prism(o.difference(o.buffer(-t, join_style=2)), y-.9, y+2, m); b.prism(o.buffer(-t, join_style=2), y-.1, y, 'black'); b.box(x-w*.3, x+w*.3, y-.5, y-.1, z-.8, z+.8, 'cagef')
def rj(b, x, z, y): port(b, x, z, 15.6, 13, y, 'nickel', 1.6); b.box(x-3, x+3, y-.95, y-.1, z+3.6, z+5, 'black')
def body(c, G, ht, y0, y1, m, panels, bottom=True):
    """sheet steel box, open at the front and rear"""
    b = B(); [b.box(*sorted((s*215, s*213.4)), y0, y1, -ht, ht, m) for s in (-1, 1)]
    if bottom: b.box(-213.4, 213.4, y0, y1, -ht, -ht+1.4, m)
    r = B()
    for s in (-1, 1):
        for a, z0, e, z1 in panels: g = rrect(a, z0, e, z1, 6); r.prism(g, *sorted((s*215, s*215.9)), m, 'x'); r.prism(outline(g, 1), *sorted((s*215.9, s*216.3)), 'rim', 'x')
        [screw(r, s*215, y, z, 2.6, 'steel', 'x', s) for y in np.linspace(y0+30, y1-30, 7) for z in (-ht+12, ht-12)]
    c.part(G, 'Case', b, 0, 'Sheet steel, open at the front and rear for the air.'); c.part(G, 'Pressed panels and screws', r, 0, recalc=True)
    k = B()
    for s in (-1, 1): k.box(*sorted((s*216.4, s*222)), y0+20, y1-20, -22, 22, 'black_metal'); [k.box(*sorted((s*222, s*223)), y0+20, y1-20, *q, 'black_metal') for q in ((-22, -18), (18, 22))]
    c.part(G, 'Slide rails', k, .3, 'The server slides out of the rack on these.')
    t = B(); t.box(-213.4, 213.4, y0, y1, ht-1.4, ht, m); [t.box(-213, 213, q-.5, q+.5, ht-.05, ht+.15, 'rim') for q in (y0+(y1-y0)*.3, y0+(y1-y0)*.68)]; return t
def bezel(c, G, xo, z0, z1, y, d, xi, band=None):
    b = B(); o, i = rrect(-xo, z0, xo, z1, 10), rrect(-xi, z0+(xo-xi), xi, z1-(xo-xi), 26 if not band else 8); b.prism(o.difference(i), y-d, y, 'bronze'); c.part(G, 'Bezel frame', b, .8, 'Champagne-coloured frame. The bezel comes off without tools.')
    b = B(); b.prism(i.difference(band.buffer(.05)) if band else i, y-d+1.5, y-d+9, 'foam'); c.part(G, 'Metal foam', b, 0, 'Open metal foam: it looks solid, but air flows through it.')
    if band: b = B(); b.prism(band, y-d-1, y-d+9, 'bronze'); c.part(G, 'Bezel band', b, 1., 'Plain band. The real one carries the maker\'s logo.')
def h2cooler(cool):
    """the B200 cooler of gpumod.py at two thirds of its height"""
    c = Comp('H2C', 'H200 GPU cooler'); c.group('Air cooler', (0, 0, 80), rot=FLAT); cool(c, 'Air cooler', 0, 150); o = next(o for o in c.objs if o['label'] == 'Copper base'); c.objs.remove(o); bpy.data.objects.remove(o)
    b = B(); b.prism(rrect(-31, -31, 31, 31, 3), 0, -5, 'cumill2'); b.prism(rrect(-49, -72, 49, 72, 2), -5, -11, 'cumill2'); c.part('Air cooler', 'Copper base', b, .5, 'A raised pad reaches down to the chip between the taller power parts.')
    for o in c.objs: o.scale.y = .66; o.location.y *= .66
    return c
def dgxh200(HOP, HC, PSU, IO, OSFP, NIC, M2):
    c = Comp('H200', 'DGX H200'); E, Z, F, S, L, X, T, P, Q, K = 'Front', 'Bezel', 'Fan modules', 'Case', 'Top cover', 'Exhaust grille', 'Motherboard tray', 'Power supplies', 'GPU board', 'GPU coolers'; y = YF
    for g, o in ((E, (0, -170, 0)), (Z, (0, -330, 0)), (F, (0, -250, 0)), (S, (0, 0, 0)), (L, (0, 0, 420)), (T, (0, 260, 0)), (P, (0, 330, 0)), (Q, (0, 0, 190)), (K, (0, 0, 290))): c.group(g, o, .05, .8)
    c.group(X, (0, -170, 0), .05, .8, rot=BACK)
    # ---- front: ears, fan openings, drives, console
    zf = (121, 17, -87); xf = (-160, -53.5, 53.5, 160); b = B()
    for s in (-1, 1): g = rect(*sorted((s*217, s*241))[:1], -H8, *sorted((s*217, s*241))[1:], H8).difference(unary_union([circ(s*231, z, 5, 20) for z in (-142, 0, 142)])); b.prism(g, y, y+3, 'bronze'); b.box(*sorted((s*217, s*219)), y+3, y+18, -H8, H8, 'bronze')
    b.prism(circ(231, 104, 3.6, 20), y-.5, y, 'black'); b.prism(circ(231, 84, 3.6, 20), y-.5, y, 'black'); b.prism(Polygon([(231+3.4*sin(k*2*pi/3), 62+3.4*cos(k*2*pi/3)) for k in range(3)]), y-.5, y, 'black'); c.part(E, 'Rack ears', b, .4, 'Power button, ID button and fault light sit on the right ear.')
    hol = [rect(x-47.5, z-49.5, x+47.5, z+49.5) for x in xf for z in zf]; dr = [(x, z) for x in (-168, -86, 90, 172) for z in (-143, -160.5)]; b = B(); b.prism(rect(-217, -H8, 217, H8).difference(unary_union(hol)), y+.5, y+3, 'shell')
    for x, z in dr: b.prism(rrect(x-38, z-7.6, x+38, z+7.6, 1), y-3, y+.5, 'shell2'); b.prism(rrect(x-33, z-5.6, x+33, z+5.6, .6), y-3.2, y-3, 'perfk')
    for x in (-34, -16): port(b, x, -153, 13, 6, y+.4)
    port(b, 26, -153, 19, 9, y+.4); c.part(E, 'Front panel', b, 0, 'Eight U.2 drives, two USB ports and a VGA port at the bottom, as on the B200.')
    b = B(); k = B()
    for x in xf:
        for z in zf:
            b.prism(rrect(x-47, z-49, x+47, z+49, 2), y-2, y+40, 'shell2'); [b.prism(rrect(x+s*25-19, z-46, x+s*25+19, z+46, 3), y-2.3, y-2, 'perfk') for s in (-1, 1)]; k.prism(rrect(x-5.6, z-39, x+5.6, z+39, 1), y-9, y-2, 'bronze'); [screw(b, x+a*43.6, y-2, z+e*45.6, 1.8, 'steel') for a in (-1, 1) for e in (-1, 1)]
    c.part(F, 'Fan modules', b, 0, 'Twelve modules in three rows. The B200 needs twenty.'); c.part(F, 'Fan handles', k, .4)
    bezel(c, Z, 222, -H8+2, H8-2, y-10, 24, 213.5, rrect(-206, -168, -133, 166, 12))
    c.part(L, 'Top cover', body(c, S, H8, y+3, YR-8, 'galv', [(-390, 40, 380, 60), (-390, -70, 380, -50), (-300, 90, 240, 150), (-300, -150, 240, -100)]), 0, 'Lifts off above the GPU board.')
    # ---- rear: same motherboard tray and supplies as the B200, a lower exhaust
    zt, zp = -87.7, -154.6; z0, z1 = zt+44.1, H8-4; LP = rect(-20, z0-1, 20, z0+28); b = B(); cov = rr.roundmesh(b, (-197.5, z0+5, 197.5, z1-5), LP, 5.1, 2.1, -YR, 'psuface'); c.part(X, 'Exhaust mesh', b, 0, 'The GPU part of the B200 is about 88 mm taller than this one.')
    b = B(); sheet_axis(b, rrect(-212.4, z0, 212.4, z1, 1).difference(cov), -YR, -YR+1.6, 'psuface'); [(b.prism(circ(s*12.1, z0+20, 5.3, 24), -YR-4.5, -YR, 'lime'), b.box(*sorted((s*2.2, s*4)), -YR-4.4, -YR, z0+1.4, z0+26, 'psuface'), b.box(*sorted((s*4, s*44)), -YR-4.4, -YR, z0+1.4, z0+3, 'psuface')) for s in (-1, 1)]; c.part(X, 'Exhaust panel and levers', b, 0)
    b = B(); op = [rect(-211.5, zt-41.8, 212.4, zt+41.8)]+[rect(FX(p)-33, zp-19.8, FX(p)+33, zp+19.8) for p in rr.PSUX]+[rect(-212.4, z0, 212.4, z1)]; sheet_axis(b, rect(-213.3, -H8+1.5, 213.3, H8-1.5).difference(unary_union(op)), -YR+2, -YR+4, 'galv'); c.part(X, 'Rear frame', b, 0)
    tr = lambda q: at_(-nt.org(q)[0], YR-.8, zt+nt.org(q)[1]); embed(c, T, IO, None, at_(0, YR-.8, zt), 'Tray panel'); embed(c, T, OSFP, None, tr(nt.OSF), 'OSFP module'); embed(c, T, M2, None, tr(nt.SLOT[4]), 'Boot carrier')
    for i in (1, 2, 3): embed(c, T, NIC, None, tr(nt.SLOT[i]), f'Card {i}', 'Dual-port network card.')
    for i, p in enumerate(rr.PSUX): embed(c, P, PSU, FACE, at_(-FX(p), YR-.4, zp), f'Supply {i+1}')
    zb = -8.; embed(c, Q, HOP, None, Matrix.Translation((0, 5, zb)), 'Board')
    from hopper import HPOS
    for i, (x, z) in enumerate(HPOS): embed(c, K, HC, None, Matrix.Translation((x, 5+z, zb+15.4)), f'Cooler {i+1}', 'Shorter than on the B200: the whole GPU part is lower. Height estimated from NVIDIA\'s rear figure.')
    return c
def at_(x, y, z): return Matrix.Translation((x, y, z)) @ TURN
FACE = ('Face plate', 'Power inlet', 'Pull handle', 'Green release latch', 'Status lights', 'Case', 'Top cover')
def dgxb300(FAN, PSU):
    c = Comp('B300', 'DGX B300'); E, Z, P, S, L, R, F = 'Front', 'Bezel', 'Power supplies', 'Case', 'Top cover', 'Rear', 'Fan modules'; y = YF; H = H10; YB = 431.
    for g, o in ((E, (0, -120, 0)), (Z, (0, -330, 0)), (P, (0, -240, 0)), (S, (0, 0, 0)), (L, (0, 0, 260))): c.group(g, o, .05, .8)
    c.group(R, (0, -120, 0), .05, .8, rot=BACK); c.group(F, (0, -260, 0), .05, .8, rot=BACK)
    b = B(); [b.prism(rect(*sorted((s*206, s*241.3))[:1], -H, *sorted((s*206, s*241.3))[1:], H).difference(unary_union([circ(s*222, z, 5.4, 22) for z in (183, 66, -68, -185)])), y, y+4, 'shell') for s in (-1, 1)]; [ringlathe(b, [(2.6, 0), (7.4, 0), (7.4, 1), (2.6, 1), (2.6, 0)], 'shell2', (s*222, y, z), -1, 26) for s in (-1, 1) for z in (183, 66, -68, -185)]; c.part(E, 'Rack ears', b, 0, 'Black front with a gold bezel, the look of this generation.', recalc=True)
    b = B(); b.prism(rect(-206, -122, 206, 128).difference(rect(-194, -116, 194, 123)), y, y+3, 'shell'); b.prism(rect(-194, -116, 194, 123), y+2, y+3, 'perfk'); c.part(E, 'Air inlet', b, 0, 'Cold air for the GPUs enters here; the fans pull from the rear.')
    b = B(); b.prism(rect(-212, -H, 212, -123.5), y-6, y+4, 'shell'); f = y-6
    b.prism(rect(-191, -142, 191, -125.5), f-.3, f, 'perfk'); [port(b, x, -133.6, 24, 12, f-.3) for x in (-169, -142, -114, -86, 88, 115, 144, 171)]
    [b.prism(rect(a, z0, e, z1), f-.3, f, 'perfk') for a, e in ((-191, -66), (-62, 62), (66, 191)) for z0, z1 in ((-190.5, -152), (-214, -193.5))]; [b.box(-206, 206, f-1.4, f, q-.7, q+.7, 'shell2') for q in (-145.5, -219)]
    for o in (-159, 96): rj(b, o, -161, f-.3); [port(b, o+q, -161, 20, 11, f-.3) for q in (35, 56)]; [b.prism(circ(o+q, -163, 1.6, 12), f-1, f-.3, 'gold') for q in (13, 19)]
    for i in range(8): x = -50+i*15.2; b.prism(rrect(x-6.6, -188.5, x+6.6, -154, .8), f-2.4, f-.3, 'shell2'); b.prism(rect(x-4.6, -170, x+1, -156), f-2.6, f-2.4, 'perfk'); b.box(x-4.4, x+4.4, f-2.7, f-2.4, -186, -184.6, 'galv')
    b.prism(circ(-85, -203.5, 5.4, 24), f-4, f-.3, 'shell2'); [b.prism(circ(x, -203.5, 2.3, 16), f-1, f-.3, m) for x, m in ((81, 'gled'), (89, 'sled'), (98, 'black'))]; rj(b, 120, -203.5, f-.3); port(b, 139, -204, 12, 6, f-.3); port(b, 152, -204, 8, 5.4, f-.3); rj(b, 168, -203.5, f-.3)
    c.part(E, 'Front ports and drives', b, 0, 'All network ports, drives and controls are at the front. On the B200 most of them are at the rear.')
    b, k = B(), B()
    for i in range(6):
        for z in (194, 152):
            x = -171.5+i*68.6; b.prism(rrect(x-33.4, z-20.4, x+33.4, z+20.4, 1), y, y+4, 'shell2'); b.prism(circ(x+4, z, 17.4, 36), y-.4, y, 'black'); [ringlathe(b, [(q, 0), (q+1.1, 0), (q+1.1, 1), (q, 1), (q, 0)], 'shell2', (x+4, y-.4, z), -1, 32) for q in (5, 8.4, 11.8, 15.4)]; [b.box(x+4-17, x+4+17, y-1.2, y-.5, z-.6, z+.6, 'shell2'), b.box(x+4-.6, x+4+.6, y-1.2, y-.5, z-17, z+17, 'shell2')]
            pipe(k, [(x-20, y, z-14), (x-20, y-18, z-14), (x-20, y-18, z+6), (x-20, y, z+6)], 2.6, 'shell2', 7, 12, 5); k.prism(rrect(x+25.4, z-7, x+29.4, z+7, 1), y-3.4, y, 'black')
    c.part(P, 'Power supplies', b, 0, 'Twelve supplies of 3.3 kW. Six are enough, so a whole power feed can fail.', recalc=True); c.part(P, 'Supply handles', k, 0, recalc=True)
    bezel(c, Z, 212, -123, H, y-4, 34, 204)
    c.part(L, 'Top cover', body(c, S, H, y+4, YB, 'galv', [(-380, -90, -190, 110), (-160, -90, 20, 110), (50, -90, 240, 110), (270, -90, 410, 110)]), 0, 'Plain steel lid.')
    # ---- rear: inlets on top, twenty fans
    xs, zs, fz = [-171.5+i*68.6 for i in range(6)], (196, 154), (84.5, -3.2, -90.9, -178.6); b = B(); b.prism(rect(-213, -H+1.5, 213, H-1.5).difference(unary_union([rect(x-40.2, z-40.4, x+40.2, z+40.4) for x in (-172, -86, 0, 86, 172) for z in fz]+[rect(x-15.6, z-11.6, x+15.6, z+11.6) for x in xs for z in zs])), -YB, -YB+3, 'shell'); c.part(R, 'Rear panel', b, 0, 'Power comes in at the top.')
    [embed(c, R, PSU, ('Power inlet',), at_(x, -YB+.2, z-4.6), f'Inlet {i+1}') for i, (x, z) in enumerate((x, z) for z in zs for x in xs)]
    [embed(c, F, FAN, [o['label'] for o in FAN.objs if o['label'] not in fm.INNER], at_(x, -YB+1.6, z), f'Fan {i+1}', 'One of twenty fan modules, here at the rear. Same module as in the B200 model.') for i, (x, z) in enumerate((x, z) for z in fz for x in (-172, -86, 0, 86, 172))]; return c
# ================= GB200 NVL72
W_, TH = 230., 43.6
def handle(b, W): [b.prism(poly([(s*(W-24), 0), (s*(W-20), -3), (s*(W-6), -22), (s*W, -22), (s*W, -19), (s*(W-4), -19), (s*(W-17), 0)]), -20, 20, 'bronze', 'z') for s in (-1, 1)]
def tray(c, G, depth, m='bronze'): b = B(); b.prism(rect(-W_+22, -TH/2, W_-22, TH/2), 0, 2, m); k = B(); k.box(-W_+22, W_-22, 2, depth, -TH/2, TH/2, 'galv'); c.group('Tray case'); c.part('Tray case', 'Tray case', k, 0, 'Outside only.'); return b
def compute():
    c = Comp('NVC', 'GB200 compute tray'); G = 'Compute tray'; c.group(G, (0, -120, 0)); b = tray(c, G, 760); y = -.3
    [b.prism(rect(a, -18.6, e, 19.6), y, 0, 'perfg') for a, e in ((-205, -83), (98, 205))]; [b.box(a, e, -1, 0, .2, 1.8, 'bronze') for a, e in ((-205, -83), (98, 205))]
    for o in (-179, 116): rj(b, o, 11, y); [port(b, o+q, 10.4, 20, 9.4, y) for q in (36, 57)]
    [port(b, x, -10.6, 24, 11, y) for x in (-187, -142, 119, 165)]; rj(b, -106, -11, y)
    for i in range(8): x = -72+i*15.4; b.prism(rrect(x-7, -17.6, x+7, 17.6, .8), -2.4, 0, 'bronze'); b.prism(rect(x+2.6, -14, x+5.6, 16), -2.6, -2.4, 'black'); b.box(x-5, x+1, -2.7, -2.4, -16, -14.8, 'galv')
    rj(b, 61, 2, y); port(b, 61, -11, 13, 7, y); [b.prism(circ(x, 15.4, 2, 14), -.8, 0, 'galv') for x in (56, 66, 76)]; port(b, 76, 2, 8, 5, y); b.box(84.6, 87, -8, 0, -16, 6, 'black'); handle(b, W_)
    c.part(G, 'Compute tray', b, 0, 'Two Grace processors and four Blackwell GPUs, cooled by liquid. Eighteen of these make 72 GPUs.'); return c
def switch():
    c = Comp('NVS', 'NVLink switch tray'); G = 'NVLink switch tray'; c.group(G, (0, -120, 0)); b = tray(c, G, 760); b.prism(rect(-200, 1, 200, 18), -.3, 0, 'perfg'); [b.box(x-.8, x+.8, -.8, 0, 1, 18, 'bronze') for x in (-67, 67)]; port(b, -180, -9, 13, 6, -.1); [port(b, -157+i*17, -9.6, 14.6, 11, -.1, 'black') for i in range(5)]; [b.prism(circ(x, -8, 1.2, 10), -.5, 0, 'gled' if i == 2 else 'black') for i, x in enumerate((96, 106, 128))]; handle(b, W_)
    c.part(G, 'Switch tray', b, 0, 'Two NVLink switch chips. Nine trays let all 72 GPUs work as one.'); return c
def shelf():
    c = Comp('NVP', 'Power shelf'); G = 'Power shelf'; c.group(G, (0, -120, 0)); c.group('Tray case'); k = B(); b = B(); b.prism(rect(-W_+4, -TH/2, W_-4, TH/2), 0, 2, 'shell'); k.box(-W_+4, W_-4, 2, 700, -TH/2, TH/2, 'shell'); c.part('Tray case', 'Shelf case', k, 0, 'Outside only.'); rj(b, -214, 3, 0); b.prism(circ(-214, -12, 1.6, 12), -.6, 0, 'redb')
    for i in range(6):
        x = -167+i*72; b.prism(rrect(x-33, -20, x+33, 20, 1), -1.5, 0, 'shell2'); b.prism(circ(x-2, 0, 17.6, 36), -1.9, -1.5, 'black'); [ringlathe(b, [(q, 0), (q+1.2, 0), (q+1.2, 1), (q, 1), (q, 0)], 'galv', (x-2, -1.9, 0), -1, 30) for q in (5, 9, 13, 16.4)]; b.box(x-19, x+15, -2.8, -2, -.5, .5, 'galv'); b.box(x-2.5, x-1.5, -2.8, -2, -17, 17, 'galv'); b.prism(rrect(x+20, -18, x+29, 18, 1), -20, -1.5, 'black'); b.box(x-30, x-27.6, -1.8, -1.5, 14, 16, 'gled')
    c.part(G, 'Power shelf', b, 0, 'Six supplies of 5.5 kW turn mains power into about 50 volts for the bus bar.', recalc=True); return c
def tor():
    c = Comp('NVT', 'Management switch'); G = 'Management switch'; c.group(G, (0, -120, 0)); c.group('Tray case'); k = B(); b = B(); b.prism(rect(-W_+4, -TH/2+1, W_-4, TH/2-1), 0, 2, 'bronze'); k.box(-W_+4, W_-4, 2, 420, -TH/2+1, TH/2-1, 'galv'); c.part('Tray case', 'Switch case', k, 0, 'Outside only.'); b.prism(rect(-216, 15.6, 134, 19.6), -.3, 0, 'perfg')
    for k in range(3):
        for i in range(8):
            x = -207+k*118+i*14.4
            for z in (6.4, -8): b.prism(rect(x-6.8, z-6.4, x+6.8, z+6.4).difference(rect(x-5, z-4.4, x+5, z+3.6)), -.9, 0, 'white3'); b.prism(rect(x-5, z-4.4, x+5, z+3.6), -.1, 0, 'black')
    [port(b, 152+i*20, z, 18, 9, 0) for i in range(2) for z in (5, -8)]; rj(b, 204, 5, 0); port(b, 204, -9, 13, 7, 0); c.part(G, 'Management switch', b, 0, 'Ordinary Ethernet for monitoring and control.'); return c
def rack(NC, NS, NP, NT_):
    c = Comp('NVL', 'GB200 NVL72'); A, SL_, SR_, G1, G2, C_, N_, P_, T_, R_, M_ = 'Rack frame', 'Left side panel', 'Right side panel', 'Upper bezel', 'Main bezel', 'Compute trays', 'NVLink switch trays', 'Power shelves', 'Management switches', 'Rear bezel', 'Liquid cooling and bus bar'
    for g, o in ((A, (0, 0, 0)), (SL_, (-520, 0, 0)), (SR_, (520, 0, 0)), (G1, (0, -420, 0)), (G2, (0, -420, 0)), (C_, (0, -260, 0)), (N_, (0, -330, 0)), (P_, (0, -200, 0)), (T_, (0, -260, 0)), (R_, (0, 420, 0)), (M_, (0, 220, 0))): c.group(g, o, .05, .8)
    z = 50.; Y0, Y1 = -534., 534.; TP = 2286.; b = B()
    for s in (-1, 1):
        for a, e in ((Y0, Y0+60), (Y1-60, Y1)): b.box(*sorted((s*300, s*254)), a, e, z+60, TP-50, 'shell')
        b.box(*sorted((s*300, s*254)), Y0, Y1, z, z+60, 'shell'); b.box(*sorted((s*300, s*254)), Y0, Y1, TP-50, TP, 'shell')
    b.box(-254, 254, Y0, Y0+40, z, z+98, 'shell'); b.box(-254, 254, Y1-40, Y1, z, z+60, 'shell'); b.box(-254, 254, Y0, Y0+40, TP-46, TP, 'shell'); b.box(-254, 254, Y1-40, Y1, TP-46, TP, 'shell'); b.box(-299, 299, Y0+1, Y1-1, TP-3, TP-.5, 'shell'); b.box(-254, 254, Y0+40, Y1-40, z+40, z+44, 'shell')
    [b.box(-250, 250, Y0+34, Y0+36, z+100+i*43.4, z+142+i*43.4, 'shell2') for i in range(5)]; [b.box(-250, 250, Y0+34, Y0+36, 2150+i*44, 2192+i*44, 'shell2') for i in range(2)]; c.part(A, 'Rack frame', b, 0, '600 mm wide, 1,068 mm deep and 2,236 mm tall, plus the wheels.')
    b = B(); [(b.cyl((x-14, y, 25), 25, 28, 'black', 'x', 28), b.box(x-17, x+17, y-14, y+14, 40, 50, 'steel')) for x in (-262, 262) for y in (Y0+80, Y1-80)]; c.part(A, 'Wheels', b, 0, recalc=True)
    for s, g in ((-1, SL_), (1, SR_)): b = B(); b.box(*sorted((s*300, s*298.4)), Y0+60, Y1-60, z+60, TP-50, 'shell'); [b.box(*sorted((s*300, s*300.4)), y-.6, y+.6, z+60, TP-50, 'rim') for y in (-160, 160)]; c.part(g, g, b, 0)
    f = Y0+30                                               # face of the trays
    def gold(g, z0, z1, i0, i1):
        b = B(); q = [(0, rrect(-253, z0, 253, z1, 44), ), (1, rrect(-W_-1, i0, W_+1, i1, 2))]; n = 8
        for k in range(n): t0, t1 = k/n, (k+1)/n; w = lambda t: rrect(-253+22*sin(t*pi/2), z0+(i0-z0)*sin(t*pi/2), 253-22*sin(t*pi/2), z1-(z1-i1)*sin(t*pi/2), 44-42*min(1, t*1.4)); b.prism(rrect(-253, z0, 253, z1, 44).difference(w(t1)), Y0-24+t0*48, Y0-24+t1*48+.01, 'bronze')
        c.part(g, g, b, 0, 'Champagne frame that funnels air into the trays.')
    U_ = 44.45; zc = z+522+27*U_                              # top of the 27 trays
    gold(G1, z+1926, z+2097, z+1963, z+2058); gold(G2, z+499, z+1750, z+521, zc+1)
    for i in range(27):
        zz = zc-(i+.5)*U_; m = Matrix.Translation((0, f, zz)); sw = 10 <= i < 19; embed(c, N_ if sw else C_, NS if sw else NC, None, m, f'Switch {i-9}' if sw else f'Compute {i+1 if i < 10 else i-8}')
    for i in range(8): embed(c, P_, NP, None, Matrix.Translation((0, f, z+(1925-21.8-i*43.6 if i < 4 else 498-21.8-(i-4)*43.6))), f'Shelf {i+1}')
    for i in range(2): embed(c, T_, NT_, None, Matrix.Translation((0, f, z+2032-i*43.6)), f'Switch {i+1}')
    b = B(); [b.box(-250, 250, Y1-16, Y1-2, z+70+i*50.5, z+70+i*50.5+26, 'shell2') for i in range(1, 42)]; [b.box(x-6, x+6, Y1-22, Y1-16, z+119, TP-50, 'shell') for x in (-240, -80, 80, 240)]; c.part(R_, 'Rear bezel', b, .5, 'Slats let the warm air of the smaller parts out.')
    b, k, u = B(), B(), B()
    for s in (-1, 1): b.box(*sorted((s*236, s*196)), 330, 372, z+140, zc+20, 'nickel'); [b.cyl((s*216, 330, zc-(i+.5)*U_), 7, -26, 'steel', 'y', 14) for i in range(27)]; pipe(k, [(s*216, 351, z+145), (s*216, 351, z+91), (s*216, 520, z+91)], 24, 'black', 40, 20, 8); k.cyl((s*216, 520, z+91), 27, 14, 'nickel', 'y', 24)
    for x in (-130, -60, 60, 130): u.box(x-26, x+26, 330, 420, z+530, zc-6, 'shell2'); [u.box(x-20, x+20, 322, 330, zc-(i+.5)*U_-13, zc-(i+.5)*U_+13, 'white3') for i in range(27)]
    c.part(M_, 'Cooling manifolds', b, .4, 'Cold liquid flows in on one side, hot liquid out on the other. The DGX B200 needs none of this.'); c.part(M_, 'Cooling hoses', k, 0, 'Connect the rack to the cooling water of the building.', recalc=True); c.part(M_, 'NVLink cable cartridges', u, .3, 'Thousands of copper cables join the 72 GPUs. Shape is illustrative.'); b = B(); b.box(-12, 12, 330, 372, z+300, z+1930, 'cu'); c.part(M_, 'Power bus bar', b, .4, 'One copper bar feeds the whole rack.'); return c
# ================= the DGX B200 from outside, from the teardown's own parts
def outside(FT, SR, SL, LD, RR, PSU, IO, OSFP, NET, NIC, M2, DK):
    c = Comp('B200', 'DGX B200'); F, S, R, K = 'Front', 'Case', 'Rear', 'GPU coolers'; c.group(F, (0, -200, 0), .05, .8); c.group(S); c.group(R, (0, 200, 0), .05, .8); c.group(K); I = Matrix.Identity(4)
    no = fm.INNER+('Drive circuit board', 'Flash memory and controller', 'Chip markings', 'Drive label', 'Fault light, lit', 'Drive backplane', 'Backplane connectors'); embed(c, F, FT, [o['label'] for o in FT.objs if o['label'].split(': ')[-1] not in no and 'coils' not in o['label'] and 'motor' not in o['label']], I, 'Front')
    for q, n in ((SR, 'Right'), (SL, 'Left'), (LD, 'Cover')): embed(c, S, q, None, I, n)
    embed(c, R, RR, None, at_(0, -4, 0), 'Rear'); tr = lambda q: at_(-nt.org(q)[0], YR-.8, rr.TRAYZ+nt.org(q)[1]); embed(c, R, IO, None, at_(0, YR-.8, rr.TRAYZ), 'Tray panel'); embed(c, R, OSFP, None, tr(nt.OSF), 'OSFP module'); embed(c, R, NIC, None, tr(nt.SLOT[3]), 'Card 3'); embed(c, R, M2, None, tr(nt.SLOT[4]), 'Boot carrier')
    for i in (1, 2): embed(c, R, NET, None, tr(nt.SLOT[i]), f'Card {i}')
    for i, p in enumerate(rr.PSUX): embed(c, R, PSU, FACE, at_(-FX(p), YR-.4, rr.PSUZ), f'Supply {i+1}')
    import shell as sh; embed(c, K, DK, [o['label'] for o in DK.objs if o['label'].startswith('Cooler')], Matrix.Translation((0, sh.DECKY, sh.DECKZ)), 'Deck'); return c
def scale(H2, B2):
    """Scenario 2: both servers on one floor with height rails, 356 mm against 444 mm"""
    c = Comp('GEN', 'DGX H200 beside DGX B200'); A, D, R = 'DGX H200', 'DGX B200', 'Height rails'; c.group(A); c.group(D); c.group(R, (0, -90, 0)); x = 310.
    embed(c, A, H2, None, Matrix.Translation((-x, 0, H8)), 'H200'); embed(c, D, B2, None, Matrix.Translation((x, 0, 222)), 'B200'); b = B(); y = YF-20; t = lambda s, u, v, h: nt.text(b, s, u, v, h, y-1, 'cyan')
    def rail(u, z0, z1, s, d): b.box(u-1.2, u+1.2, y, y+2.4, z0, z1, 'cyan'); [b.box(u-14, u+14, y, y+2.4, q-1.2 if q else 0, q+1.2, 'cyan') for q in (z0, z1)]; t(s, u+d*62, (z0+z1)/2, 22)
    rail(-x-275, 0, 356, '356 mm', -1); rail(x+275, 0, 444, '444 mm', 1); [b.box(-x+245+i*16, -x+253+i*16, y, y+2, 355, 357, 'cyan') for i in range(5)]; rail(0, 356, 444, '+88 mm', 0) if 0 else None
    b.box(-1.2, 1.2, y, y+2.4, 356, 444, 'cyan'); [b.box(-14, 14, y, y+2.4, q-1.2, q+1.2, 'cyan') for q in (356, 444)]; t('+88 mm', 0, 470, 20); c.part(R, 'Height rails', b, 0, 'The B200 is 88 mm taller: two rack units.'); return c
