"""Materials, lettering and small helpers shared by every component."""
from surf import *
from detail import *
import detail
ILL = 'Illustrative.'
def _st(p, w=.2): return LineString(p).buffer(w/2, cap_style=2, join_style=2, mitre_limit=1.6)
def ringlathe(b, prof, m, c, d=1, n=40, axis='y'):
    """closed lathe profile [(r, h)], pushed out from c along d*axis"""
    e = B(); e.lathe(prof, m, n=n); R = {'y': Matrix.Identity(4) if d > 0 else Matrix.Rotation(pi, 4, 'X'), 'x': Matrix.Rotation(-d*pi/2, 4, 'Z'), 'z': Matrix.Rotation(d*pi/2, 4, 'X')}[axis]
    b.join(e, Matrix.Translation(c) @ R)
def bent(pts, r=12):
    """tube path with straight runs and round elbows"""
    P = [Vector(p) for p in pts]; out = []
    for i, p in enumerate(P):
        if i in (0, len(P)-1): q = P[1] if i == 0 else P[-2]; d = (q-p)*.2; out.append((p, p-d, p+d) if i == 0 else (p, p+d, p-d)); continue
        a, c = P[i-1]-p, P[i+1]-p; k = min(r, a.length*.48, c.length*.48); a.normalize(); c.normalize(); s, e = p+a*k, p+c*k; out += [(s, s+a*k*.3, p+a*k*.45), (e, p+c*k*.45, e+c*k*.3)]
    return [tuple(tuple(v) for v in q) for q in out]
def beam(b, p, q, w, h, m, r=6, up=(0, 0, 1), sh=None):
    """box-section beam from p to q (rounded rectangle w x h, or the given shape)"""
    p, q = Vector(p), Vector(q); d = q-p; L = d.length; d.normalize(); u = Vector(up); x = d.cross(u)
    if x.length < .01: u = Vector((0, 1, 0)); x = d.cross(u)
    x.normalize(); z = x.cross(d); e = B(); e.prism(sh or rrect(-w/2, -h/2, w/2, h/2, r, 3), 0, L, m); b.join(e, Matrix.Translation(p) @ Matrix((x, d, z)).transposed().to_4x4()); return b
def rod(b, p, q, r, m, n=16, r2=None):
    p, q = Vector(p), Vector(q); d = q-p; e = B(); e.cyl((0, 0, 0), r, d.length, m, 'y', n, r2); b.join(e, Matrix.Translation(p) @ Vector((0, 1, 0)).rotation_difference(d).to_matrix().to_4x4()); return b
def sweep(b, pts, sec, m, closed=False, up=(0, 0, 1)):
    """sweep a 2D section [(u, v)] along a 3D path; u = sideways, v = up"""
    P = [Vector(p) for p in pts]; n = len(P); k = len(sec); V = []
    for i, p in enumerate(P):
        t = (P[(i+1) % n]-P[i-1]) if closed else (P[min(n-1, i+1)]-P[max(0, i-1)]); t.normalize(); s = t.cross(Vector(up)); s.normalize(); z = s.cross(t); V += [p+s*u+z*v for u, v in sec]
    F = [[i*k+j, i*k+(j+1) % k, ((i+1) % n)*k+(j+1) % k, ((i+1) % n)*k+j] for i in range(n if closed else n-1) for j in range(k)]
    if not closed: F += [list(range(k))[::-1], [(n-1)*k+j for j in range(k)]]
    return b.add(V, F, m)
def mirrored(b):
    """right-hand part -> left-hand part"""
    e = type(b)(); e.v = [(-x, y, z) for x, y, z in b.v]; e.f = [tuple(q[::-1]) for q in b.f]; e.m, e.k = list(b.m), list(b.k)
    if hasattr(b, 'n'): e.n = [(-x, y, z) for x, y, z in b.n]; e.uv = list(b.uv)
    return e
def both(b): b.join(mirrored(b)); return b
def cushion(b, x0, x1, y0, y1, z0, z1, m, r=40, puff=10, n=5.):
    """soft rounded block: superellipsoid, for upholstery"""
    c = ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2); h = ((x1-x0)/2, (y1-y0)/2, (z1-z0)/2); N, K = 32, 16; e = 2/n; s = lambda v, p: math.copysign(abs(v)**p, v); V = []
    for i in range(K+1):
        t = -pi/2+pi*i/K
        for j in range(N): a = 2*pi*j/N; V.append((c[0]+h[0]*s(cos(t), e)*s(cos(a), e), c[1]+h[1]*s(cos(t), e)*s(sin(a), e), c[2]+h[2]*s(sin(t), e)))
    return b.add(V, [[i*N+j, i*N+(j+1) % N, (i+1)*N+(j+1) % N, (i+1)*N+j] for i in range(K) for j in range(N)], m)
def materials():
    detail.CELLS[:] = [('SiC', '1200V', ''), ('GATE', 'DRV', ''), ('MCU', '', ''), ('CAN', '', ''), ('BMS', '', ''), ('PMIC', '', ''), ('ISO', '', ''), ('SENSE', '', ''), ('FLASH', '', ''), ('CPU', '', ''), ('R15', '', ''), ('R22', '', ''), ('HUB', '', ''), ('RES', 'OLVER', ''), ('I/O', '', ''), ('CLK', '', '')]
    palette(); H = {k: grain(k, i+3) for i, k in enumerate(('brush', 'powder', 'cast', 'smudge'))}; N = {k: normal_img('grain_'+k, H[k], s) for k, s in (('brush', .05), ('powder', .16), ('cast', .14))}
    def redo(k, name, col, metal, rough, kind=None, scale=60, amp=.12, tint=0., nstr=1., **q):
        if k in M: bpy.data.materials.remove(M[k])
        if not kind: return mat(k, name, col, metal, rough, **q)
        r = rough_img(k+'_surface', rough, metal, H[kind]*.8+H['smudge']*.22, amp); t = img(k+'_colour', np.clip((1+H[kind]*tint)[..., None]*np.array(col, float), 0, 255)) if tint else None
        return mat(k, name, col, metal, rough, tex=t, ntex=N[kind], nstr=nstr, rtex=r, uv=boxuv(scale), **q)
    # outside
    redo('paint', 'Deep teal metallic paint', (39, 73, 85), .6, .38, coat=1.); redo('paintin', 'Paint, inside face', (24, 56, 68), .2, .55); redo('silver', 'Silver painted plastic', (138, 141, 147), .7, .36); redo('platew', 'Number plate', (232, 232, 230), 0, .4); redo('pixel', 'Unlit pixels', (52, 52, 55), 0, .4); redo('lidarb', 'Blue lidar window', (3, 46, 112), .3, .1, coat=1.); redo('poddk', 'Dark grey pod panel', (56, 58, 62), .4, .46, 'cast', 60, .08, nstr=.4); redo('poddark', 'Dark sensor bar', (30, 31, 33), .1, .36); redo('hoseb', 'Blue coolant hose', (24, 84, 196), 0, .35); redo('wgreen', 'Sign green', (38, 226, 164), 0, .35, emit=.55); redo('wblue', 'Sign blue', (34, 100, 236), 0, .35, emit=.55); redo('blue', 'Blue ring', (36, 116, 232), 0, .32, emit=.35); redo('grille', 'Gloss black grille', (14, 14, 15), .1, .26); redo('radome', 'Radar cover', (22, 23, 25), 0, .5, 'cast', 40, .08, nstr=.3); redo('irglass', 'Lidar window', (12, 15, 22), .2, .08, coat=1.); redo('wtext', 'Grey lettering', (112, 114, 118), .2, .42); redo('wheelb', 'Black wheel paint', (20, 20, 22), .35, .34)
    redo('braid', 'Braided steel hose', (176, 176, 178), .95, .34, 'brush', 9, .3, .12, 1.6); redo('casing', 'Milled aluminium case', (192, 194, 197), .95, .34, 'brush', 130, .14, .03, .6); redo('white2p', 'Grey cast tower', (96, 97, 100), .3, .42, 'cast', 40, .1, nstr=.6); redo('suede', 'Dark suede headlining', (40, 40, 42), 0, .92, 'cast', 18, .06, nstr=1.2); redo('piano', 'Piano black trim', (7, 7, 8), 0, .1, coat=.6); redo('mirror', 'Mirror glass', (170, 176, 182), 1, .05); redo('ledw', 'White daytime light', (236, 244, 255), 0, .3, emit=2.2); redo('ledred', 'Tail light strip', (222, 16, 10), 0, .3, emit=1.); redo('tail', 'Red tail lamp', (112, 10, 14), .1, .14, coat=1.)
    redo('trim', 'Dark grey moulded trim', (32, 33, 35), .1, .5, 'cast', 60, .10, nstr=.5); redo('trimdk', 'Black moulded plastic', (26, 26, 28), 0, .5, 'cast', 50, .1, nstr=.4); redo('gloss', 'Gloss black panel', (6, 6, 7), 0, .14); redo('rubber', 'Rubber seal', (15, 15, 16), 0, .7)
    redo('tyre', 'Tyre rubber', (21, 21, 22), 0, .74, 'cast', 60, .08, nstr=.6); redo('letter', 'Dark graphite lettering', (30, 30, 32), .3, .42); redo('letterw', 'White lettering', (232, 234, 238), 0, .45)
    mat('glass', 'Clear glass', (92, 104, 104), 0, .02, alpha=.22); mat('glassdk', 'Privacy glass', (16, 18, 20), 0, .04, alpha=.66); mat('lens', 'Clear lamp lens', (150, 160, 168), 0, .03, alpha=.16)
    redo('drl', 'White light strip', (236, 244, 255), 0, .3, emit=2.6); redo('red', 'Red light strip', (255, 30, 14), 0, .3, emit=1.5); redo('reflector', 'Red reflector', (120, 10, 14), 0, .16, coat=1.); redo('amber', 'Amber marker light', (214, 92, 10), 0, .25, emit=.2); redo('reverse', 'Reversing lamp', (150, 154, 160), .2, .14, coat=1.); redo('proj', 'Projector glass', (58, 70, 86), .5, .05, coat=1.)
    for k, q in (('gloss', .3), ('trim', .5), ('glass', .6), ('glassdk', .6)):                 # keeps black trim black under the big softboxes
        next(n for n in M[k].node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Specular IOR Level'].default_value = q*.5
    redo('plate', 'Brushed battery plate', (172, 172, 170), .7, .42, 'brush', 90, .1, nstr=.5); redo('labelr', 'Red sticker', (196, 34, 34), 0, .5); redo('labelw', 'White sticker', (222, 220, 212), 0, .5); redo('labely', 'Yellow sticker', (232, 196, 40), 0, .5); redo('tankw', 'White tank plastic', (214, 210, 198), 0, .4); redo('coolant', 'Coolant in the tank', (186, 104, 92), 0, .35); redo('capblue', 'Blue cap', (30, 104, 200), 0, .38)
    # structure
    redo('body', 'Black e-coated steel', (47, 48, 51), .5, .4, 'powder', 80, .10, nstr=.4); redo('body2', 'Dark cast aluminium', (132, 133, 137), .85, .4, 'cast', 40, .12, .03, .8); redo('foam', 'Sound insulation', (34, 34, 35), 0, .9, 'cast', 30, .06, nstr=1.4)
    # cabin
    redo('leather', 'Beige upholstery', (206, 192, 172), 0, .46, 'cast', 34, .12, nstr=.7); redo('leather2', 'Beige upholstery, side panels', (192, 177, 157), 0, .5, 'cast', 34, .12, nstr=.7); redo('seam', 'Stitching', (150, 134, 112), 0, .7); redo('dash', 'Beige soft lining', (201, 187, 167), 0, .55, 'cast', 30, .1, nstr=.7); redo('dash2', 'Dashboard lower', (33, 34, 36), 0, .52, 'cast', 40, .1, nstr=.5)
    redo('fabric', 'Beige headlining fabric', (208, 197, 180), 0, .85, 'cast', 18, .06, nstr=1.2); redo('cuacc', 'Copper accent', (186, 112, 74), .9, .32, 'brush', 90, .14, .03, .5); redo('satin', 'Satin nickel trim', (196, 198, 201), .85, .36, 'brush', 70, .14, .03, .5); r = np.random.default_rng(4).normal(size=(256, 256)); redo('carpet', 'Carpet', (36, 36, 37), 0, .95); bpy.data.materials.remove(M['carpet'])
    g = np.clip(36+r*11, 10, 90); mat('carpet', 'Carpet', (36, 36, 37), 0, .95, tex=img('carpet_colour', np.dstack([g, g, g*.97])), ntex=normal_img('carpet_normal', (r-r.mean())/r.std(), .35), uv=boxuv(120)); redo('buckle', 'Red buckle button', (196, 26, 28), 0, .35)
    redo('tankb', 'Black fuel-tank plastic', (26, 27, 29), 0, .42, 'cast', 60, .1, nstr=.6); redo('garnish', 'Champagne front panel', (186, 170, 164), .8, .34, 'brush', 160, .1, .012, .3); redo('satdk', 'Dark satin metal', (92, 94, 98), .8, .36); redo('letterr', 'Red lettering', (212, 40, 34), 0, .4); redo('chrome', 'Bright trim', (232, 233, 235), .85, .2)
    redo('canvas', 'Beige tent canvas', (204, 184, 166), 0, .86, 'cast', 24, .05, .015, 1.1); redo('mesh', 'Tent window panel', (172, 145, 128), 0, .82, 'powder', 26, .05, .02, 1.); redo('piping', 'Brown tent piping', (112, 72, 52), 0, .7); redo('strut', 'Grey tent arm', (150, 152, 156), .85, .36, 'brush', 60, .1, .02, .4); redo('letterg', 'Printed tent lettering', (140, 112, 96), 0, .8)
    n = 512; y, x = np.mgrid[0:n, 0:n]; pl = (y//64); rs = np.random.default_rng(3); off = rs.integers(0, n, 8); tone = rs.uniform(-.1, .1, 8); w = grain('brush', 31); g = 1+tone[pl]+w*.05; g[(y % 64) < 2] *= .35; g[((x+off[pl]) % n) < 2] *= .5; redo('wood', 'Wood-look floor', (150, 92, 60), 0, .42); bpy.data.materials.remove(M['wood']); mat('wood', 'Wood-look floor', (128, 88, 62), 0, .36, coat=.25, tex=img('wood_colour', np.clip(g[..., None]*np.array([128, 88, 62.]), 0, 255)), uv=boxuv(620))
    # drivetrain and battery
    redo('steel', 'Stainless steel', (196, 193, 188), 1, .23, 'brush', 46, .16, nstr=.5); redo('disc', 'Brake disc steel', (178, 178, 180), 1, .28, 'brush', 60, .16, .02, .6); redo('alu', 'Cast aluminium', (188, 189, 192), .95, .38, 'cast', 40, .14, .03, .8); redo('alum', 'Machined aluminium', (206, 207, 210), 1, .26, 'brush', 60, .14, .02, .5); redo('grey', 'Zinc-plated steel', (172, 173, 175), 1, .34, 'brush', 90, .16, nstr=.6)
    redo('arm', 'Black suspension steel', (26, 26, 28), .5, .4, 'powder', 60, .1, nstr=.5); redo('spring', 'Spring steel, coated', (38, 38, 41), .6, .34); redo('hv', 'High-voltage orange', (238, 98, 20), 0, .42); redo('hose', 'Coolant hose', (22, 22, 24), 0, .5, 'cast', 30, .1, nstr=.5); redo('magnet', 'Rotor magnets', (96, 98, 104), .8, .3)
    redo('packalu', 'Battery case aluminium', (170, 172, 176), .95, .36, 'brush', 120, .14, .03, .6); redo('cellwrap', 'Battery cell can', (186, 188, 192), .95, .3, 'brush', 40, .12, nstr=.4); redo('cellblue', 'Cell side ribbon', (40, 84, 140), .1, .4); redo('busbar', 'Copper busbar', (206, 132, 96), 1, .3, 'brush', 60, .14, .03, .6); redo('potting', 'Cell potting foam', (206, 160, 170), 0, .8); redo('litz', 'Litz wire coil', (196, 112, 66), .85, .34); redo('mica', 'Mica sheet', (150, 146, 134), .1, .6)
arc = lambda yc, zc, r, a0, a1, n=60: [(yc+r*cos(radians(a)), zc+r*sin(radians(a))) for a in np.linspace(a0, a1, n)]
sym = lambda p: unary_union([p.buffer(.01), flipb(p).buffer(.01)])
mirs = lambda p: affinity.scale(p, -1, 1, origin=(0, 0))
bothx = lambda p: unary_union([p.buffer(.01), mirs(p).buffer(.01)])
rnd = lambda p, r: p.buffer(-r).buffer(2*r).buffer(-r)
def two(f):
    """build the +X side (the car's left) with f(sheet), then mirror it"""
    a = Sheet(); f(a); return a, mirrored(a)
def pair(c, g, name, f, note='', o=None):
    a, b = two(f)
    for q, n in ((a, ', left'), (b, ', right')): place_sheet(c, g, name+n, q if o is None else q.shift(o), note)
def pairb(c, g, name, b, bev=0, note='', **k):
    e = mirrored(b); c.part(g, name+', left', b, bev, note, **k); c.part(g, name+', right', e, bev, note, **k)
def onto(p, n, up=(0, 0, 1)):
    """placement whose local -Y points along the outward normal n, Z up: draw things as if seen from the front"""
    n = Vector(n).normalized(); u = Vector(up); u = (u-n*u.dot(n)).normalized(); return Matrix.Translation(p) @ Matrix(((-n).cross(u), -n, u)).transposed().to_4x4()
def lens(b, x, y, z, r, m=None, ring='gloss'):
    """camera eye facing -Y: bezel, stepped barrel, glass"""
    e = B(); e.lathe([(r*1.25, 0), (r*1.25, -r*.35), (r*1.1, -r*.45), (r*.95, -r*.4), (r*.8, -r*.1), (r*.62, 0)], ring, n=28); e.lathe([(r*.64, -r*.02), (r*.5, -r*.16), (r*.25, -r*.24), (.01, -r*.26)], 'proj', n=24); b.join(e, (m or Matrix.Identity(4)) @ Matrix.Translation((x, y, z)))
def _font(px, bold=False):
    from PIL import ImageFont
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf", px)
def display(c, g, name, w, h, mx, m, note=''):
    """flat screen in the local XZ plane, seen from -Y"""
    b = B(); b.add([tuple(mx @ Vector(p)) for p in ((-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2))], [(0, 1, 2, 3)], m); ob = c.part(g, name, b, 0, note); uv = ob.data.uv_layers[0].data
    for l, q in zip(ob.data.polygons[0].loop_indices, [(0, 0), (1, 0), (1, 1), (0, 1)]): uv[l].uv = q
    return ob
# ---------------------------------------------------------------- engine helpers
def roundpath(pts, R=30, step=5.):
    """polyline with rounded corners, evenly resampled"""
    P = [np.array(p, float) for p in pts]; out = [P[0]]
    for i in range(1, len(P)-1):
        a, c = P[i-1]-P[i], P[i+1]-P[i]; la, lc = np.linalg.norm(a), np.linalg.norm(c); k = min(R, la*.49, lc*.49); s, e = P[i]+a/la*k, P[i]+c/lc*k
        out += [s*(1-t)**2+P[i]*2*t*(1-t)+e*t*t for t in np.linspace(0, 1, 12)]
    out.append(P[-1]); C = np.array(out); d = np.linalg.norm(np.diff(C, axis=0), axis=1); C = C[np.r_[True, d > 1e-6]]; L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    s = np.linspace(0, L[-1], max(2, int(L[-1]/step)+1)); return np.stack([np.interp(s, L, C[:, k]) for k in range(3)], 1), s
def pipe(b, pts, r, m, R=30, n=16, step=6., rib=0., pitch=5., rf=None, caps=True, hollow=0.):
    """round pipe along a path with a frame that never twists. rib: depth of corrugation; rf(t): radius factor along the length; hollow: wall thickness, open ends"""
    if rib: step = pitch/2
    P, s = roundpath(pts, R, step); N = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); u = np.cross(T[0], (0, 0, 1.) if abs(T[0][2]) < .9 else (1., 0, 0)); u /= np.linalg.norm(u); V = []; prof = []
    for i in range(N):
        u = u-T[i]*np.dot(u, T[i]); u /= np.linalg.norm(u); v = np.cross(T[i], u); q = r*(rf(s[i]/s[-1]) if rf else 1)-(rib if rib and i % 2 else 0); prof.append((P[i], u, v, q))
    def tube(d, order): return [tuple(p+(a*cos(2*pi*j/n)+c*sin(2*pi*j/n))*(q-d)) for p, a, c, q in order for j in range(n)]
    V = tube(0, prof); k = N
    if hollow: V += tube(hollow, prof[::-1]); k = 2*N
    F = [[i*n+j, i*n+(j+1) % n, ((i+1) % k)*n+(j+1) % n, ((i+1) % k)*n+j] for i in range(k if hollow else k-1) for j in range(n)]
    if not hollow and caps: F += [list(range(n))[::-1], [(N-1)*n+j for j in range(n)]]
    return b.add(V, F, m)
AXM = {'x': Matrix.Rotation(-pi/2, 4, 'Z'), 'y': Matrix.Identity(4), 'z': Matrix.Rotation(pi/2, 4, 'X')}
def turn(b, prof, m, c, ax='x', d=1, n=56):
    """closed or open lathe profile [(radius, height)] along +/- axis from c"""
    e = B(); e.lathe(prof, m, n=n); b.join(e, Matrix.Translation(c) @ (AXM[ax] if d > 0 else AXM[ax] @ Matrix.Rotation(pi, 4, 'X'))); return b
def solid(r0, h, ch=2.): return [(.01, 0), (r0, 0), (r0, h-ch), (r0-ch, h), (.01, h)]
def ring_(r0, r1, h, ch=1.5): return [(r0, 0), (r1, 0), (r1, h-ch), (r1-ch, h), (r0+ch, h), (r0, h-ch), (r0, 0)]
def hexb(b, p, ax='z', d=1, r=6., m='steel', boss=None, bh=10., bm='alu'):
    """flanged hex bolt with a socket mark; boss = radius of the cast pad under it (bh deep, below p)"""
    p = Vector(p); v = {'x': Vector((1, 0, 0)), 'y': Vector((0, 1, 0)), 'z': Vector((0, 0, 1))}[ax] if isinstance(ax, str) else Vector(ax).normalized(); v = v*d
    if boss: rod(b, p-v*bh, p, boss, bm, 18, boss*.92)
    rod(b, p, p+v*r*.3, r*1.35, m, 18); rod(b, p+v*r*.3, p+v*r*1.05, r, m, 6); return b
def bolts(b, line, n, ax, d, at_, r=6., boss=None, bh=10., t0=0., bm='alu'):
    """n bolts spread along a closed shapely outline, placed by at_(u, v)"""
    for t in (np.arange(n)+t0)/n: hexb(b, at_(*line.interpolate(t % 1, True).coords[0]), ax, d, r, boss=boss, bh=bh, bm=bm)
    return b
def clamp(b, p, d, r, m='steel', w=9):
    """hose clamp with its screw"""
    p, d = Vector(p), Vector(d).normalized(); e = B(); e.lathe(ring_(r, r+1.6, w, .4), m, n=36); q = Matrix.Translation(p-d*w/2) @ Vector((0, 1, 0)).rotation_difference(d).to_matrix().to_4x4(); b.join(e, q); e = B(); e.box(r+.5, r+7, 0, w, -7, 7, m); b.join(e, q); return b
