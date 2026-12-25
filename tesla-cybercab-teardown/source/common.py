"""Materials, lettering and small helpers shared by every Cybercab component."""
from surf import *
from detail import *
import detail, json
HERE = os.path.dirname(os.path.abspath(__file__)); ILL = 'Illustrative.'
LOGO = [Polygon(p['o'], p['h']).buffer(0) for p in json.load(open(os.path.join(HERE, 'lettering.json')))] if os.path.exists(os.path.join(HERE, 'lettering.json')) else []
def logo(w, cx=0, cz=0, flip=False):
    """the traced CYBERCAB lettering, w mm wide, centred"""
    g = affinity.scale(unary_union(LOGO), 1, 2.75, origin=(0, 0)); # traced on the sloping hatch, so its height is restored
    return affinity.translate(affinity.scale(g, (-w if flip else w), w, origin=(0, 0)), cx, cz)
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
    c = ((x0+x1)/2, (y0+y1)/2, (z0+z1)/2); h = ((x1-x0)/2, (y1-y0)/2, (z1-z0)/2); N, K = 40, 20; e = 2/n; s = lambda v, p: math.copysign(abs(v)**p, v); V = []
    for i in range(K+1):
        t = -pi/2+pi*i/K
        for j in range(N): a = 2*pi*j/N; V.append((c[0]+h[0]*s(cos(t), e)*s(cos(a), e), c[1]+h[1]*s(cos(t), e)*s(sin(a), e), c[2]+h[2]*s(sin(t), e)))
    return b.add(V, [[i*N+j, i*N+(j+1) % N, (i+1)*N+(j+1) % N, (i+1)*N+j] for i in range(K) for j in range(N)], m)
def hinge(a, ctrl, axis, deg, prop, win, label):
    """swing group or placed component `a` about its own origin: driven by the control's `prop` slider, and by the explosion between win"""
    ax = Vector(axis).normalized(); a.rotation_mode = 'AXIS_ANGLE'; a.rotation_axis_angle = (0, *ax); d = a.driver_add('rotation_axis_angle', 0).driver; d.type = 'SCRIPTED'
    for n, p in (('e', 'explode'), ('o', prop)): v = d.variables.new(); v.name = n; v.targets[0].id = ctrl; v.targets[0].data_path = f'["{p}"]'
    d.expression = f'{radians(deg):.5f}*max(o,smoothstep({win[0]},{win[1]},e))'; a['hinge'] = [*ax, radians(deg)]; a['hwin'] = list(win); a['open'] = label

def materials():
    detail.CELLS[:] = [('SiC', '1200V', ''), ('GATE', 'DRV', ''), ('MCU', '', ''), ('CAN', '', ''), ('BMS', '', ''), ('PMIC', '', ''), ('ISO', '', ''), ('SENSE', '', ''), ('FLASH', '', ''), ('CPU', '', ''), ('R15', '', ''), ('R22', '', ''), ('HUB', '', ''), ('RES', 'OLVER', ''), ('I/O', '', ''), ('CLK', '', '')]
    palette(); H = {k: grain(k, i+3) for i, k in enumerate(('brush', 'powder', 'cast', 'smudge'))}; N = {k: normal_img('grain_'+k, H[k], s) for k, s in (('brush', .05), ('powder', .16), ('cast', .14))}
    def redo(k, name, col, metal, rough, kind=None, scale=60, amp=.12, tint=0., nstr=1., **q):
        if k in M: bpy.data.materials.remove(M[k])
        if not kind: return mat(k, name, col, metal, rough, **q)
        r = rough_img(k+'_surface', rough, metal, H[kind]*.8+H['smudge']*.22, amp); t = img(k+'_colour', np.clip((1+H[kind]*tint)[..., None]*np.array(col, float), 0, 255)) if tint else None
        return mat(k, name, col, metal, rough, tex=t, ntex=N[kind], nstr=nstr, rtex=r, uv=boxuv(scale), **q)
    # outside
    redo('gold', 'Champagne gold paint', (196, 162, 113), .62, .38, coat=.2); redo('goldin', 'Gold paint, inside face', (150, 122, 84), .4, .55); redo('goldsatin', 'Gold wheel cover', (194, 160, 112), .62, .35, 'cast', 90, .10, nstr=.12)
    redo('gold2', 'Gold wheel cover, inner disc', (176, 142, 97), .64, .4, 'cast', 90, .10, nstr=.12)
    redo('mould', 'Satin grey moulding', (74, 76, 82), .3, .34, 'cast', 60, .08, nstr=.35); redo('tub', 'Black cargo plastic', (44, 46, 49), 0, .42, 'cast', 50, .1, nstr=.4); redo('tubcar', 'Black cargo carpet', (34, 34, 37), 0, .95, 'cast', 24, .06, nstr=1.6); redo('trim', 'Dark grey moulded trim', (33, 33, 35), .1, .5, 'cast', 60, .10, nstr=.5); redo('trimdk', 'Black moulded plastic', (26, 26, 28), 0, .5, 'cast', 50, .1, nstr=.4); redo('gloss', 'Gloss black panel', (6, 6, 7), 0, .14); redo('rubber', 'Rubber seal', (15, 15, 16), 0, .7)
    redo('tyre', 'Tyre rubber', (21, 21, 22), 0, .74, 'cast', 60, .08, nstr=.6); redo('letter', 'Dark graphite lettering', (30, 30, 32), .3, .42); redo('letterw', 'White lettering', (232, 234, 238), 0, .45)
    mat('glass', 'Tempered glass', (120, 140, 140), 0, .02, alpha=.16); mat('glassdk', 'Privacy glass', (12, 14, 16), 0, .04, alpha=.82); mat('lens', 'Clear lamp lens', (215, 228, 236), 0, .03, alpha=.16)
    redo('drl', 'White light strip', (236, 244, 255), 0, .3, emit=2.6); redo('red', 'Red light strip', (255, 30, 14), 0, .3, emit=1.5); redo('reflector', 'Red reflector', (120, 10, 14), 0, .16, coat=1.); redo('amber', 'Amber marker light', (214, 92, 10), 0, .25, emit=.2); redo('reverse', 'Reversing lamp', (92, 95, 100), .2, .14, coat=1.); redo('proj', 'Projector glass', (120, 150, 190), .5, .05, coat=1.)
    for k, q in (('gloss', .3), ('trim', .5), ('glass', .6), ('glassdk', .6)):                 # keeps black trim black under the big softboxes
        next(n for n in M[k].node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Specular IOR Level'].default_value = q*.5
    redo('plate', 'Brushed battery plate', (172, 172, 170), .7, .42, 'brush', 90, .1, nstr=.5); redo('labelr', 'Red sticker', (196, 34, 34), 0, .5); redo('labelw', 'White sticker', (222, 220, 212), 0, .5); redo('labely', 'Yellow sticker', (232, 196, 40), 0, .5); redo('tankw', 'White tank plastic', (214, 210, 198), 0, .4); redo('coolant', 'Coolant in the tank', (186, 104, 92), 0, .35); redo('capblue', 'Blue cap', (30, 104, 200), 0, .38)
    # structure
    redo('body', 'Black e-coated steel', (47, 48, 51), .5, .4, 'powder', 80, .10, nstr=.4); redo('body2', 'Dark cast aluminium', (132, 133, 137), .85, .4, 'cast', 40, .12, .03, .8); redo('foam', 'Sound insulation', (34, 34, 35), 0, .9, 'cast', 30, .06, nstr=1.4)
    # cabin
    redo('leather', 'Dark grey upholstery', (58, 59, 59), 0, .43, 'cast', 34, .12, nstr=.7); redo('leather2', 'Upholstery side panels', (47, 48, 48), 0, .47, 'cast', 34, .12, nstr=.7); redo('seam', 'Stitching', (70, 70, 70), 0, .7); redo('dash', 'Soft dashboard skin', (74, 76, 77), 0, .5, 'cast', 30, .1, nstr=.7); redo('dash2', 'Dashboard lower', (54, 55, 57), 0, .5, 'cast', 40, .1, nstr=.5)
    redo('fabric', 'Grey headlining fabric', (108, 109, 109), 0, .85, 'cast', 18, .06, nstr=1.2); redo('cuacc', 'Copper accent', (186, 112, 74), .9, .32, 'brush', 90, .14, .03, .5); redo('satin', 'Satin nickel trim', (128, 124, 118), .85, .36, 'brush', 70, .14, .03, .5); r = np.random.default_rng(4).normal(size=(256, 256)); redo('carpet', 'Carpet', (62, 62, 60), 0, .95); bpy.data.materials.remove(M['carpet'])
    g = np.clip(62+r*17, 18, 130); mat('carpet', 'Carpet', (62, 62, 60), 0, .95, tex=img('carpet_colour', np.dstack([g, g, g*.97])), ntex=normal_img('carpet_normal', (r-r.mean())/r.std(), .35), uv=boxuv(120)); redo('buckle', 'Red buckle button', (196, 26, 28), 0, .35)
    # drivetrain and battery
    redo('steel', 'Stainless steel', (196, 193, 188), 1, .23, 'brush', 46, .16, nstr=.5); redo('disc', 'Brake disc steel', (178, 178, 180), 1, .28, 'brush', 60, .16, .02, .6); redo('alu', 'Cast aluminium', (188, 189, 192), .95, .38, 'cast', 40, .14, .03, .8); redo('alum', 'Machined aluminium', (206, 207, 210), 1, .26, 'brush', 60, .14, .02, .5); redo('grey', 'Zinc-plated steel', (172, 173, 175), 1, .34, 'brush', 90, .16, nstr=.6)
    redo('arm', 'Black suspension steel', (26, 26, 28), .5, .4, 'powder', 60, .1, nstr=.5); redo('spring', 'Spring steel, coated', (38, 38, 41), .6, .34); redo('hv', 'High-voltage orange', (238, 98, 20), 0, .42); redo('hose', 'Coolant hose', (22, 22, 24), 0, .5, 'cast', 30, .1, nstr=.5); redo('magnet', 'Rotor magnets', (96, 98, 104), .8, .3)
    redo('packalu', 'Battery case aluminium', (170, 172, 176), .95, .36, 'brush', 120, .14, .03, .6); redo('cellwrap', 'Battery cell can', (186, 188, 192), .95, .3, 'brush', 40, .12, nstr=.4); redo('cellblue', 'Cell side ribbon', (40, 84, 140), .1, .4); redo('busbar', 'Copper busbar', (206, 132, 96), 1, .3, 'brush', 60, .14, .03, .6); redo('potting', 'Cell potting foam', (206, 160, 170), 0, .8); redo('litz', 'Litz wire coil', (196, 112, 66), .85, .34); redo('mica', 'Mica sheet', (150, 146, 134), .1, .6)
    def screen(name, w, h, dark=(6, 6, 9)):
        im = Image.new('RGB', (w, h), dark); d = ImageDraw.Draw(im)
        for q in LOGO: d.polygon([((.5+x*.72)*w, h*.5-y*2.75*.72*w) for x, y in q.exterior.coords], fill=(240, 243, 248)); [d.polygon([((.5+x*.72)*w, h*.5-y*2.75*.72*w) for x, y in i.coords], fill=dark) for i in q.interiors]
        return img(name, im)
    mat('screen', 'Screen light', (240, 243, 248), 0, .12, coat=1., emit=.9, tex=screen('screen_art', 920, 600), etex=screen('screen_art', 920, 600))
