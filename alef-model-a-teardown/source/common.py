"""Materials, lettering and small helpers shared by every component."""
from surf import *
from detail import *
import detail
ILL = 'Illustrative.'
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
    redo('paint', 'White paint', (222, 223, 225), 0, .3, coat=.45); redo('paintin', 'White paint, inside face', (188, 190, 193), 0, .5); redo('wgreen', 'Sign green', (38, 226, 164), 0, .35, emit=.55); redo('wblue', 'Sign blue', (34, 100, 236), 0, .35, emit=.55); redo('blue', 'Blue ring', (36, 116, 232), 0, .32, emit=.35); redo('grille', 'Gloss black grille', (14, 14, 15), .1, .26); redo('radome', 'Radar cover', (22, 23, 25), 0, .5, 'cast', 40, .08, nstr=.3); redo('irglass', 'Lidar window', (22, 52, 44), .2, .08, coat=1.); redo('wtext', 'Grey lettering', (112, 114, 118), .2, .42); redo('wheelb', 'Black wheel paint', (20, 20, 22), .35, .34)
    redo('braid', 'Braided steel hose', (176, 176, 178), .95, .34, 'brush', 9, .3, .12, 1.6); redo('casing', 'Milled aluminium case', (192, 194, 197), .95, .34, 'brush', 130, .14, .03, .6); redo('white2p', 'White cast tower', (206, 207, 208), .1, .42, 'cast', 40, .1, nstr=.6); redo('suede', 'Dark suede headlining', (40, 40, 42), 0, .92, 'cast', 18, .06, nstr=1.2); redo('piano', 'Piano black trim', (7, 7, 8), 0, .1, coat=.6); redo('mirror', 'Mirror glass', (170, 176, 182), 1, .05); redo('ledw', 'White daytime light', (236, 244, 255), 0, .3, emit=2.2); redo('ledred', 'Tail light strip', (255, 48, 20), 0, .3, emit=1.7); redo('tail', 'Red tail lamp', (112, 10, 14), .1, .14, coat=1.)
    redo('trim', 'Dark grey moulded trim', (33, 33, 35), .1, .5, 'cast', 60, .10, nstr=.5); redo('trimdk', 'Black moulded plastic', (26, 26, 28), 0, .5, 'cast', 50, .1, nstr=.4); redo('gloss', 'Gloss black panel', (6, 6, 7), 0, .14); redo('rubber', 'Rubber seal', (15, 15, 16), 0, .7)
    redo('tyre', 'Tyre rubber', (21, 21, 22), 0, .74, 'cast', 60, .08, nstr=.6); redo('letter', 'Dark graphite lettering', (30, 30, 32), .3, .42); redo('letterw', 'White lettering', (232, 234, 238), 0, .45)
    mat('glass', 'Clear glass', (92, 104, 104), 0, .02, alpha=.22); mat('glassdk', 'Privacy glass', (16, 18, 20), 0, .04, alpha=.66); mat('lens', 'Clear lamp lens', (215, 228, 236), 0, .03, alpha=.16)
    redo('drl', 'White light strip', (236, 244, 255), 0, .3, emit=2.6); redo('red', 'Red light strip', (255, 30, 14), 0, .3, emit=1.5); redo('reflector', 'Red reflector', (120, 10, 14), 0, .16, coat=1.); redo('amber', 'Amber marker light', (214, 92, 10), 0, .25, emit=.2); redo('reverse', 'Reversing lamp', (150, 154, 160), .2, .14, coat=1.); redo('proj', 'Projector glass', (120, 150, 190), .5, .05, coat=1.)
    for k, q in (('gloss', .3), ('trim', .5), ('glass', .6), ('glassdk', .6)):                 # keeps black trim black under the big softboxes
        next(n for n in M[k].node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Specular IOR Level'].default_value = q*.5
    redo('plate', 'Brushed battery plate', (172, 172, 170), .7, .42, 'brush', 90, .1, nstr=.5); redo('labelr', 'Red sticker', (196, 34, 34), 0, .5); redo('labelw', 'White sticker', (222, 220, 212), 0, .5); redo('labely', 'Yellow sticker', (232, 196, 40), 0, .5); redo('tankw', 'White tank plastic', (214, 210, 198), 0, .4); redo('coolant', 'Coolant in the tank', (186, 104, 92), 0, .35); redo('capblue', 'Blue cap', (30, 104, 200), 0, .38)
    # structure
    redo('body', 'Black e-coated steel', (47, 48, 51), .5, .4, 'powder', 80, .10, nstr=.4); redo('body2', 'Dark cast aluminium', (132, 133, 137), .85, .4, 'cast', 40, .12, .03, .8); redo('foam', 'Sound insulation', (34, 34, 35), 0, .9, 'cast', 30, .06, nstr=1.4)
    # cabin
    redo('leather', 'Dark grey upholstery', (37, 38, 40), 0, .46, 'cast', 34, .12, nstr=.7); redo('leather2', 'Upholstery side panels', (30, 31, 33), 0, .5, 'cast', 34, .12, nstr=.7); redo('seam', 'Stitching', (96, 97, 98), 0, .7); redo('dash', 'Soft dashboard skin', (44, 45, 47), 0, .55, 'cast', 30, .1, nstr=.7); redo('dash2', 'Dashboard lower', (33, 34, 36), 0, .52, 'cast', 40, .1, nstr=.5)
    redo('fabric', 'Light headlining fabric', (96, 97, 98), 0, .85, 'cast', 18, .06, nstr=1.2); redo('cuacc', 'Copper accent', (186, 112, 74), .9, .32, 'brush', 90, .14, .03, .5); redo('satin', 'Satin nickel trim', (196, 198, 201), .85, .36, 'brush', 70, .14, .03, .5); r = np.random.default_rng(4).normal(size=(256, 256)); redo('carpet', 'Carpet', (36, 36, 37), 0, .95); bpy.data.materials.remove(M['carpet'])
    g = np.clip(36+r*11, 10, 90); mat('carpet', 'Carpet', (36, 36, 37), 0, .95, tex=img('carpet_colour', np.dstack([g, g, g*.97])), ntex=normal_img('carpet_normal', (r-r.mean())/r.std(), .35), uv=boxuv(120)); redo('buckle', 'Red buckle button', (196, 26, 28), 0, .35)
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
def display(c, g, name, w, h, mx, m, note=''):
    """flat screen in the local XZ plane, seen from -Y"""
    b = B(); b.add([tuple(mx @ Vector(p)) for p in ((-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2))], [(0, 1, 2, 3)], m); ob = c.part(g, name, b, 0, note); uv = ob.data.uv_layers[0].data
    for l, q in zip(ob.data.polygons[0].loop_indices, [(0, 0), (1, 0), (1, 1), (0, 1)]): uv[l].uv = q
    return ob
def _font(px, bold=False):
    from PIL import ImageFont
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf", px)
def twill(n=256, k=16):
    """2x2 carbon twill: tone and normal map, tiling"""
    y, x = np.mgrid[0:n, 0:n]; c = n//k; i, j = x//c, y//c; warp = ((i+j) % 4) < 2; fx, fy = (x % c)/c-.5, (y % c)/c-.5
    h = np.where(warp, np.cos(fx*pi), np.cos(fy*pi)); fib = np.where(warp, np.sin(x*2.1), np.sin(y*2.1)); tone = np.where(warp, 1.16, .84)*(1+.05*fib)*(.75+.3*h); return tone, h
def logo(w):
    """the winged X on the nose, traced from the front and rear photos: two crossing curved blades"""
    k = w/46.; U_ = [(-23, 4), (-12, 3), (-3, .7), (4, -1.6), (12, -4), (19, -4.6), (9, -1.6), (4, .4), (-2, 2.6), (-10, 4.4)]; q = Polygon(U_).buffer(0); return affinity.scale(unary_union([q, affinity.scale(q, 1, -1, origin=(0, 0))]), k, k, origin=(0, 0))
_mat0 = materials
def materials():
    _mat0(); H = {k: grain(k, i+3) for i, k in enumerate(('brush', 'powder', 'cast', 'smudge'))}; N = {k: normal_img('grain2_'+k, H[k], s) for k, s in (('powder', .05), ('cast', .12), ('brush', .05))}
    def re_(k, name, col, metal, rough, kind=None, scale=60, amp=.1, nstr=1., **q):
        if k in M: bpy.data.materials.remove(M[k])
        if not kind: return mat(k, name, col, metal, rough, **q)
        return mat(k, name, col, metal, rough, ntex=N[kind], nstr=nstr, rtex=rough_img(k+'_surf2', rough, metal, H[kind]*.8+H['smudge']*.2, amp), uv=boxuv(scale), **q)
    re_('paint', 'Satin graphite paint', (74, 75, 78), .62, .4, coat=.12); re_('paintin', 'Carbon shell, inside', (28, 29, 32), .1, .5); re_('meshm', 'Mesh, satin slate', (62, 67, 78), .55, .42); re_('rim', 'Satin metal rim', (112, 118, 130), .9, .28); re_('canopy', 'Gloss canopy frame', (36, 41, 51), .5, .16, coat=1.)
    re_('chin', 'Black lower trim', (17, 17, 18), 0, .5, 'cast', 60, .1, .4); re_('gasket', 'Black gasket', (8, 8, 9), 0, .6); re_('lamphouse', 'Headlamp housing', (34, 38, 46), .3, .2, coat=1.); re_('emblem', 'Polished emblem', (226, 228, 232), .35, .25)
    t, h = twill(); g = np.clip(t[..., None]*np.array([31, 32, 35.]), 0, 255)
    for k, nm, r, ct, sz in (('carbon', 'Carbon fibre, satin', .42, .15, 44), ('carbong', 'Carbon fibre, gloss', .3, .7, 44)): mat(k, nm, (31, 32, 35), .25, r, coat=ct, tex=img(k+'_weave', g), ntex=normal_img(k+'_weave_n', h, .22), uv=boxuv(sz))
    mat('canglass', 'Dark canopy glass', (14, 17, 23), 0, .03, alpha=.42); mat('winglass', 'Dark side glass', (14, 16, 20), 0, .03, alpha=.36); re_('leatherb', 'Dark navy leather', (33, 36, 45), 0, .46, 'cast', 34, .12, .7); re_('leatherc', 'Navy leather centre', (43, 47, 58), 0, .5, 'cast', 34, .12, .7); re_('stitch', 'Blue stitching', (46, 84, 160), 0, .6); re_('alcan', 'Dark suede', (30, 31, 34), 0, .92, 'cast', 18, .06, 1.2)
    re_('nodea', 'Machined node aluminium', (196, 198, 202), 1, .27, 'brush', 60, .14, .5); re_('hvc', 'Copper-orange cable', (164, 80, 44), .35, .42); re_('ductc', 'Carbon duct', (30, 31, 34), .2, .4, 'powder', 60, .1, .5); re_('bladec', 'Propeller, satin grey', (88, 92, 100), .3, .36); re_('bellm', 'Motor bell, black anodised', (20, 20, 22), .85, .32, 'brush', 60, .1, .4); re_('rotorcu', 'Copper-coloured disc', (150, 82, 50), .85, .36); re_('warnred', 'Red switch', (190, 28, 28), 0, .35); re_('wheelg', 'Gunmetal rim', (64, 66, 71), .8, .32)
    screens()
def screens():
    """pictures for the flight display, the centre tablet and the flight computer label"""
    W, H = 1500, 500; im = Image.new('RGB', (W, H), (6, 9, 14)); d = ImageDraw.Draw(im); w = (226, 234, 242); g = (70, 220, 130)
    def dial(cx, cy, r, v, u, col):
        d.arc((cx-r, cy-r, cx+r, cy+r), 130, 410, fill=col, width=7)
        for a in np.linspace(130, 410, 15): d.line((cx+cos(radians(a))*(r-10), cy+sin(radians(a))*(r-10), cx+cos(radians(a))*(r-24), cy+sin(radians(a))*(r-24)), fill=w, width=3)
        a = radians(215); d.line((cx, cy, cx+cos(a)*(r-30), cy+sin(a)*(r-30)), fill=(240, 90, 70), width=5); d.text((cx, cy+8), v, font=_font(44, True), fill=w, anchor='mm'); d.text((cx, cy+48), u, font=_font(18), fill=(150, 164, 178), anchor='mm')
    dial(150, 230, 118, '000', 'KNOTS', g); x0, x1, y0, y1 = 300, 620, 70, 400; d.rectangle((x0, y0, x1, 236), fill=(36, 118, 214)); d.rectangle((x0, 236, x1, y1), fill=(150, 88, 40)); d.line((x0, 236, x1, 236), fill=w, width=4)
    for i in range(-3, 4):
        if i: d.line((460-26*(1+i % 2), 236+i*34, 460+26*(1+i % 2), 236+i*34), fill=w, width=3)
    d.line((390, 240, 436, 240, 460, 260, 484, 240, 530, 240), fill=(250, 210, 60), width=7); dial(740, 230, 98, '0', 'FEET', (200, 120, 90)); d.text((740, 380), 'ALTITUDE', font=_font(20), fill=(150, 164, 178), anchor='mm')
    for i, t in enumerate(('ROTORS 8/8', 'GIMBAL OK', 'BATTERY 84%', 'WHEELS OK')): d.text((880, 90+i*76), t, font=_font(21, True), fill=g if i != 2 else (240, 200, 80)); d.rectangle((880, 120+i*76, 880+int(150*(1, 1, .84, 1)[i]), 128+i*76), fill=(40, 110, 80))
    mx0, mx1, my0, my1 = 1060, 1330, 56, 420; d.rectangle((mx0, my0, mx1, my1), fill=(58, 104, 118)); R = random.Random(8); d.polygon([(mx0, my0), (1190, my0), (1150, 130), (1210, 200), (1170, 300), (1220, my1), (mx0, my1)], fill=(150, 140, 98))
    for _ in range(26): a, b = R.randint(mx0, 1150), R.randint(my0, my1); d.line((a, b, min(a+R.randint(10, 60), 1160), b+R.randint(-20, 20)), fill=(196, 188, 150), width=2)
    d.line((1100, 390, 1140, 280, 1230, 210, 1290, 90), fill=(250, 90, 220), width=6); d.polygon([(1100, 372), (1088, 402), (1112, 402)], fill=w)
    for i in range(9): d.text((1360, 66+i*39), ('NAV', 'COM', 'WX', 'TFC', 'HDG 048', 'ALT HOLD', 'VTOL', 'CRUISE', 'DRIVE')[i], font=_font(19), fill=w if i != 8 else g)
    a = img('pfd_art', im); mat('pfd', 'Flight display light', (225, 232, 240), 0, .1, coat=1., emit=1., tex=a, etex=a)
    W, H = 420, 760; im = Image.new('RGB', (W, H), (6, 9, 14)); d = ImageDraw.Draw(im); d.text((210, 46), '10:42', font=_font(26), fill=w, anchor='mm'); [d.arc((60+k, 130+k, 360-k, 430-k), a0, a1, fill=c, width=10) for k, a0, a1, c in ((0, 140, 400, (40, 150, 220)), (28, 150, 330, (70, 220, 200)), (56, 180, 380, (60, 90, 130)))]; d.text((210, 268), '84', font=_font(76, True), fill=w, anchor='mm'); d.text((210, 326), '% charge', font=_font(22), fill=(150, 164, 178), anchor='mm')
    for i in range(6): x, y = 52+i % 3*116, 480+i//3*106; d.rounded_rectangle((x, y, x+88, y+84), 12, fill=(22, 32, 44)); d.ellipse((x+30, y+22, x+58, y+50), outline=(90, 190, 230), width=4)
    d.line((60, 720, 360, 720), fill=(60, 80, 100), width=6); d.ellipse((220, 706, 248, 734), fill=(90, 190, 230)); a = img('tab_art', im); mat('tab', 'Centre tablet light', (225, 232, 240), 0, .1, coat=1., emit=.9, tex=a, etex=a)
