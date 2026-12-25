"""Materials, lettering and small helpers shared by every component."""
from surf import *
from detail import *
import detail
ILL = 'Illustrative.'
def _st(p, w=.2): return LineString(p).buffer(w/2, cap_style=2, join_style=2, mitre_limit=1.6)
def wordmark(w):
    """WAYMO in plain wide capitals, as on the rear doors: w mm wide, centred"""
    B1 = rect(-9, 0, 9, 1); L = [(_st([(.08, 1.1), (.36, .02), (.63, .92), (.9, .02), (1.18, 1.1)], .19).intersection(B1), 1.26), (unary_union([_st([(.05, -.1), (.5, 1.0), (.95, -.1)], .2), rect(.25, .2, .75, .37)]).intersection(B1), 1.0), (unary_union([_st([(.04, 1.08), (.48, .42), (.92, 1.08)], .2), rect(.38, 0, .58, .5)]).intersection(B1), .96), (unary_union([rect(0, 0, .19, 1), rect(.91, 0, 1.1, 1), _st([(.06, 1.06), (.55, .3), (1.04, 1.06)], .19)]).intersection(B1), 1.1), (Point(.52, .5).buffer(.52, 32).difference(Point(.52, .5).buffer(.33, 32)), 1.04)]
    x, G = 0, []
    for g, a in L: G.append(affinity.translate(g, x, 0)); x += a+.4
    k = w/(x-.4); return affinity.scale(affinity.translate(unary_union(G), -(x-.4)/2, -.5), k, k, origin=(0, 0))
def glyph(w, flip=False):
    """the W sign traced from the front photo: {colour: shape}, w mm wide, centred. Rounded strokes, green over blue"""
    k = w/105.; P = [(-43, 22), (-21.5, -21), (0, 22), (22.5, -21), (43, 22)]; S = [LineString(P[i:i+2]).buffer(9.4, 12) for i in range(4)]; top = S[3].intersection(Point(43, 22).buffer(17)); g = unary_union([S[0], S[2]]); g2 = unary_union([g, top.difference(S[2])])
    sc = lambda q: affinity.scale(q, -k if flip else k, k, origin=(0, 0)); return {'wgreen': sc(g2.buffer(0)), 'wblue': sc(unary_union([S[1], S[3]]).difference(g2.buffer(.05)))}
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
def _font(px, bold=False):
    from PIL import ImageFont
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf", px)
def screens():
    """pictures for the three screens: passenger tablet, dash display, driver display"""
    W, H_ = 760, 700; im = Image.new('RGB', (W, H_), (15, 20, 28)); d = ImageDraw.Draw(im); R = random.Random(4); d.text((W/2, 52), 'Heading to Market St  ·  arriving in 11 min', font=_font(23, True), fill=(232, 238, 244), anchor='mm')
    q = lambda u, v: (380+(u-.5)*(560+520*v), 108+380*v**1.25)
    for i in range(13):
        for j in range(9):
            u, v = i/13, j/9; h = R.uniform(.55, 1.); col = tuple(int(c*h) for c in (52, 66, 86)); d.polygon([q(u+.008, v+.012), q(u+.066, v+.012), q(u+.066, v+.095), q(u+.008, v+.095)], fill=col)
    rt = [q(.5, .98), q(.5, .52), q(.63, .4), q(.78, .12)]; d.line(rt, fill=(20, 90, 150), width=22, joint='curve'); d.line(rt, fill=(64, 205, 255), width=11, joint='curve'); x, y = q(.5, .9); d.rounded_rectangle((x-17, y-26, x+17, y+26), 11, fill=(238, 242, 246)); d.rounded_rectangle((x-12, y-12, x+12, y+2), 4, fill=(40, 52, 66)); d.rectangle((0, 492, W, H_), fill=(15, 20, 28)); d.rectangle((0, 84, 30, 492), fill=(15, 20, 28)); d.rectangle((W-30, 84, W, 492), fill=(15, 20, 28))
    d.rounded_rectangle((36, 512, 368, 590), 36, fill=(30, 226, 150)); d.polygon([(100, 533), (100, 569), (130, 551)], fill=(6, 30, 24)); d.text((230, 551), 'Start Ride', font=_font(30, True), fill=(6, 30, 24), anchor='mm'); d.rounded_rectangle((392, 512, 724, 590), 36, fill=(214, 220, 230)); d.text((565, 551), 'Pull Over', font=_font(30, True), fill=(20, 26, 34), anchor='mm'); d.ellipse((44, 632, 70, 658), outline=(190, 200, 210), width=3); d.text((82, 645), 'Support', font=_font(23), fill=(190, 200, 210), anchor='lm'); d.polygon([(674, 638), (682, 638), (694, 628), (694, 662), (682, 652), (674, 652)], fill=(190, 200, 210)); d.arc((690, 632, 712, 658), -60, 60, fill=(190, 200, 210), width=3)
    a = img('tablet_art', im); mat('tablet', 'Passenger screen light', (240, 243, 248), 0, .12, coat=1., emit=1., tex=a, etex=a)
    im = Image.new('RGB', (900, 380), (5, 7, 10)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 900, 380), fill=(6, 9, 13)); d.text((450, 190), '10:42', font=_font(64), fill=(120, 134, 148), anchor='mm'); a = img('centre_art', im); mat('centre', 'Centre screen light', (200, 210, 220), 0, .1, coat=1., emit=.7, tex=a, etex=a)
    im = Image.new('RGB', (900, 360), (6, 9, 13)); d = ImageDraw.Draw(im)
    for cx in (180, 720): d.arc((cx-130, 50, cx+130, 310), 130, 410, fill=(40, 120, 190), width=9); d.arc((cx-104, 76, cx+104, 284), 130, 410, fill=(36, 48, 60), width=4)
    d.text((180, 180), '0', font=_font(84), fill=(236, 242, 248), anchor='mm'); d.text((180, 242), 'mph', font=_font(24), fill=(150, 162, 174), anchor='mm'); d.text((720, 180), '80%', font=_font(56), fill=(236, 242, 248), anchor='mm'); d.rounded_rectangle((372, 168, 528, 214), 18, fill=(196, 206, 216)); d.rounded_rectangle((402, 142, 494, 184), 18, fill=(196, 206, 216)); [d.ellipse((x-14, 200, x+14, 228), fill=(20, 26, 32)) for x in (400, 500)]; a = img('cluster_art', im); mat('cluster', 'Driver display light', (200, 210, 220), 0, .1, coat=1., emit=.9, tex=a, etex=a)
    im = Image.new('RGB', (900, 300), (5, 7, 10)); d = ImageDraw.Draw(im); [d.text((x, 70), t, font=_font(40), fill=(170, 190, 206), anchor='mm') for x, t in ((330, 'AUTO'), (450, 'A/C'), (570, 'SYNC'))]
    for k in range(4): d.line((370+k*46, 220, 390+k*46, 160), fill=(48, 150, 200), width=8)
    a = img('climate_art', im); mat('climate', 'Climate panel light', (200, 210, 220), 0, .1, coat=1., emit=.8, tex=a, etex=a)
def display(c, g, name, w, h, mx, m, note=''):
    """flat screen in the local XZ plane, seen from -Y"""
    b = B(); b.add([tuple(mx @ Vector(p)) for p in ((-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2))], [(0, 1, 2, 3)], m); ob = c.part(g, name, b, 0, note); uv = ob.data.uv_layers[0].data
    for l, q in zip(ob.data.polygons[0].loop_indices, [(0, 0), (1, 0), (1, 1), (0, 1)]): uv[l].uv = q
    return ob
_mat0 = materials
def materials(): _mat0(); screens()
