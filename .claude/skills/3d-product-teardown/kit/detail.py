"""Fine-detail toolkit: the parts that make a teardown look premium instead of toy-like.
Boards face -Y (towards the front view) unless noted. y is the board's front surface; parts grow towards -Y."""
from lib import *
from PIL import ImageFont
def get(c, name): return next(o for o in c.objs if o['label'] == name)
def drop(c, *names):
    for n in names: o = get(c, n); c.objs.remove(o); bpy.data.objects.remove(o)
def remat(ob, key):
    """give a finished part another material and lay out its UVs again"""
    me = ob.data; me.materials[0] = M[key]; o = ob.location/U; uv = me.uv_layers[0].data
    for p in me.polygons:
        if p.material_index == 0:
            for l in p.loop_indices: uv[l].uv = UVF[key](me.vertices[me.loops[l].vertex_index].co/U+o, p.normal)

# ---------------------------------------------------------------- printed boards
DARK = dict(base=(17, 20, 25), pour=(24, 28, 35), tr=(42, 50, 62), via=(158, 130, 76), silk=(214, 218, 222))
WHITE = dict(base=(229, 231, 234), pour=(219, 223, 227), tr=(196, 203, 211), via=(186, 178, 156), silk=(118, 124, 132))
GREEN = dict(base=(20, 62, 50), pour=(32, 88, 68), tr=(50, 120, 92), via=(150, 126, 74), silk=(232, 236, 230))
def art(x0, z0, x1, z1, th, seed, k=8, buses=(), pours=(), texts=(), n=160, refs=90, boxes=()):
    """draw a circuit board: copper pours, parallel buses, single tracks, vias and silkscreen"""
    W, H = int((x1-x0)*k), int((z1-z0)*k); im = Image.new('RGB', (W, H), th['base']); d = ImageDraw.Draw(im); R = random.Random(seed); q = lambda x, z: ((x-x0)*k, (z1-z)*k)
    def via(x, z, r=.42): u, v = q(x, z); r *= k; d.ellipse((u-r, v-r, u+r, v+r), fill=th['via']); r *= .45; d.ellipse((u-r, v-r, u+r, v+r), fill=tuple(int(c_*.45) for c_ in th['base']))
    for p in pours: d.polygon([q(*a) for a in p], fill=th['pour'], outline=th['tr'])
    for _ in range(n):
        x, z = R.uniform(x0, x1), R.uniform(z0, z1); g = R.randint(1, 6); D = [(1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)]; i = R.randrange(8); path = [(x, z)]
        for _ in range(R.randint(2, 4)): s_ = R.uniform(4, 22); x += D[i][0]*s_; z += D[i][1]*s_; path.append((x, z)); i = (i+R.choice((-1, 1))) % 8
        for j in range(g):
            o = [(a+j*.62*(D[i][1] or .5), b_-j*.62*(D[i][0] or .5)) for a, b_ in path]; d.line([q(*a) for a in o], fill=th['tr'], width=max(2, int(.2*k)), joint='curve'); via(*o[0]); via(*o[-1])
    for p, cnt, pitch in buses:                            # many tracks side by side, bending at 45 degrees like a real memory bus
        for j in range(cnt):
            o = (j-(cnt-1)/2)*pitch; L = []
            for i, (x, z) in enumerate(p):
                a, b_ = p[max(0, i-1)], p[min(len(p)-1, i+1)]; dx, dz = b_[0]-a[0], b_[1]-a[1]; l = math.hypot(dx, dz) or 1; L.append((x-dz/l*o, z+dx/l*o))
            d.line([q(*a) for a in L], fill=th['tr'], width=max(2, int(.24*k)), joint='curve'); via(*L[0], .3); via(*L[-1], .3)
    f = ImageFont.load_default(int(1.5*k)); 
    for x, z, w, h in boxes: d.rectangle((*q(x-w, z+h), *q(x+w, z-h)), outline=th['silk'], width=2)
    for _ in range(refs):
        x, z = R.uniform(x0+3, x1-6), R.uniform(z0+4, z1-3); u, v = q(x, z); a, b_ = R.choice(((1.8, 1), (1, 1.8))); d.rectangle((u, v, u+a*k, v+b_*k), outline=th['silk'], width=max(1, k//7)); d.text((u, v+b_*k+1), R.choice('RCDLQU')+str(R.randint(1, 499)), fill=th['silk'], font=f)
    for x, z, s_, t in texts: d.text(q(x, z), t, fill=th['silk'], font=ImageFont.load_default(int(s_*k)))
    return im
def board_mat(key, name, x0, z0, x1, z1, front, back, base):
    """one texture for both faces: left half is the front, right half the rear, so lettering never reads backwards"""
    w, h = front.size; im = Image.new('RGB', (w*2, h)); im.paste(front, (0, 0)); im.paste(back, (w, 0))
    mat(key, name, base, .05, .34, coat=.3, tex=img(key+'_art', im), uv=lambda p, n: ((p[0]-x0)/(x1-x0)*.5 if n[1] <= .5 else .5+(x1-p[0])/(x1-x0)*.5, (p[2]-z0)/(z1-z0)))

# ---------------------------------------------------------------- laser markings: one atlas, one quad per chip. Edit CELLS per product, max 16; labels starting with R are drawn as inductors
CELLS = [('8D16', 'GDDR6X', '16Gb'), ('5B32', 'DDR5', '32Gb'), ('PWM', '8+2', 'CTRL'), ('SPS', '90A', ''), ('AUDIO', 'CODEC', ''), ('LAN', '2.5G', ''), ('USB', 'HUB', ''), ('I/O', 'CTRL', ''), ('PMIC', '5V', ''), ('GPU', '', ''), ('R15', '', ''), ('R22', '', ''), ('560', '2.5V', ''), ('BIOS', '256Mb', ''), ('CLK', 'GEN', ''), ('MCU', 'RGB', '')]
CHOKE = ((124, 127, 133), (38, 40, 44))                    # inductor label: background and lettering
def atlas():
    im = Image.new('RGB', (1024, 1024), (31, 33, 37)); d = ImageDraw.Draw(im); R = random.Random(3); F = ImageFont.load_default
    for i, t in enumerate(CELLS):
        x, y = i % 4*256, i//4*256; ck = t[0][0] == 'R'; bg, fg = CHOKE if ck else ((31, 33, 37), (168, 172, 178)); d.rectangle((x, y, x+255, y+255), fill=bg)
        if ck: d.text((x+128, y+128), t[0], fill=fg, font=F(104), anchor='mm'); continue
        d.ellipse((x+20, y+206, x+44, y+230), outline=fg, width=4)
        for j, s_ in enumerate([a for a in t if a]): d.text((x+128, y+56+j*56), s_, fill=fg, font=F(58 if j == 0 else 48), anchor='mm')
        d.text((x+140, y+218), f'{R.randint(2400, 2552)}-{R.randint(10, 99)}', fill=tuple(int(c_*.75) for c_ in fg), font=F(32), anchor='mm')
    mat('marks', 'Laser markings', (31, 33, 37), 0, .46, tex=img('chip_markings', im))
def marks(c, g, name, Q, note=''):
    """Q: (x0, x1, z0, z1, y, side, cell). side -1 faces the front, +1 the rear"""
    b = B()
    for x0, x1, z0, z1, y, s_, _ in Q:
        P = [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)]; b.add(P if s_ < 0 else [P[1], P[0], P[3], P[2]], [(0, 1, 2, 3)], 'marks')
    ob = c.part(g, name, b, 0, note); uv = ob.data.uv_layers[0].data
    for p, q in zip(ob.data.polygons, Q):
        i = q[6]; u, v = i % 4/4, 1-(i//4+1)/4; e = .004; tall = (q[3]-q[2]) > (q[1]-q[0])*1.25; C_ = [(u+e, v+e), (u+.25-e, v+e), (u+.25-e, v+.25-e), (u+e, v+.25-e)]
        for l, a in zip(p.loop_indices, C_[1:]+C_[:1] if tall else C_): uv[l].uv = a
    return ob

# ---------------------------------------------------------------- wound and soldered parts
def toroid(b, mx, r0, r1, h, turns, w, core, gap=0.):
    """ring core wound with real loops of wire; gap (degrees) leaves two bare sections, as on a mains filter"""
    e = B(); c_ = 1.; e.lathe([(r0, c_), (r0+c_, 0), (r1-c_, 0), (r1, c_), (r1, h-c_), (r1-c_, h), (r0+c_, h), (r0, h-c_), (r0, c_)], core, n=48)
    loop = list(rrect(r0-w, -w, r1+w, h+w, 1.6, 2).exterior.coords)[:-1]; m = len(loop); K = 6; cen = ((r0+r1)/2, h/2)
    for i in range(turns):
        t = (i+.5)/turns*2*pi
        if gap: s_ = 0 if i < turns//2 else 1; n_ = turns//2; t = radians(gap/2+(i % n_+.5)/n_*(180-gap)+180*s_)
        V = []; T = (-sin(t), 0, cos(t))
        for j, (r, y) in enumerate(loop):
            a, z = loop[j-1], loop[(j+1) % m]; dx, dy = z[0]-a[0], z[1]-a[1]; l = math.hypot(dx, dy) or 1; nx, ny = dy/l, -dx/l
            for q in range(K): u = 2*pi*q/K; rr = r+w*cos(u)*nx; V.append((rr*cos(t)+w*sin(u)*T[0], y+w*cos(u)*ny, rr*sin(t)+w*sin(u)*T[2]))
        e.add(V, [[j*K+q, j*K+(q+1) % K, ((j+1) % m)*K+(q+1) % K, ((j+1) % m)*K+q] for j in range(m) for q in range(K)], 'enamel')
    b.join(e, mx)
def stator(b, y0, y1, r0, r1, poles, turns, w, c=(0, 0, 0)):
    """motor stator around the Y axis: steel core with a real coil on every pole"""
    e = B(); cy, h = (y0+y1)/2, (y1-y0)/2; hw = r1*sin(pi/poles)*.34; e.cyl((0, y0, 0), r0, y1-y0, 'can', n=32)
    for i in range(poles):
        p = B(); p.box(r0*.8, r1, y0+.4, y1-.4, -hw*.8, hw*.8, 'can'); a = min(.8, pi/poles*.82); p.prism(Polygon([(r1*cos(t), r1*sin(t)) for t in np.linspace(-a, a, 8)]+[((r1+1.1)*cos(t), (r1+1.1)*sin(t)) for t in np.linspace(a, -a, 8)]), y0, y1, 'can')
        lp = list(rrect(cy-h-w*.4, -hw-w, cy+h+w*.4, hw+w, hw*.7, 2).exterior.coords)[:-1]; m = len(lp); K = 5
        for t in range(turns):
            x = r0+w+(r1-r0-2*w)*t/max(1, turns-1); V = []
            for j, (y, z) in enumerate(lp):
                l = math.hypot(y-cy, z) or 1; ny, nz = (y-cy)/l, z/l
                for q in range(K): u = 2*pi*q/K; V.append((x+w*sin(u), y+w*cos(u)*ny, z+w*cos(u)*nz))
            p.add(V, [[j*K+q, j*K+(q+1) % K, ((j+1) % m)*K+(q+1) % K, ((j+1) % m)*K+q] for j in range(m) for q in range(K)], 'enamel')
        e.join(p, Matrix.Rotation(2*pi*i/poles, 4, 'Y'))
    b.join(e, Matrix.Translation(c))
def chokes(b, Q, x, z, w, y, h, cell=10):
    """moulded power inductor standing on the front face at y"""
    b.prism(rrect(x-w, z-w, x+w, z+w, .7, 2), y, y-h, 'choke')
    for s_ in (-1, 1): b.box(x-w*.55, x+w*.55, y-.5, y, *sorted((z+s_*w, z+s_*(w+.7))), 'solder')
    Q.append((x-w*.72, x+w*.72, z-w*.72, z+w*.72, y-h-.03, -1, cell))
def leads(b, x0, x1, z0, z1, y, pitch=.9, L=.8, sides='xz'):
    """rows of solder leads around a chip"""
    if 'x' in sides:
        n = max(2, int((z1-z0-1)/pitch)); [b.box(*sorted((x, x+s_*L)), y-.35, y, z0+.5+(z1-z0-1)*(i+.25)/n, z0+.5+(z1-z0-1)*(i+.75)/n, 'solder') for i in range(n) for x, s_ in ((x0, -1), (x1, 1))]
    if 'z' in sides:
        n = max(2, int((x1-x0-1)/pitch)); [b.box(x0+.5+(x1-x0-1)*(i+.25)/n, x0+.5+(x1-x0-1)*(i+.75)/n, y-.35, y, *sorted((z, z+s_*L)), 'solder') for i in range(n) for z, s_ in ((z0, -1), (z1, 1))]
def can(b, x, z, y, r, h, body='can', band='chip'):
    """solid capacitor standing on the front face"""
    e = B(); e.lathe([(.01, h), (r*.86, h), (r*.97, h-.25), (r, h-.8), (r, h*.22), (r*.92, h*.17), (r*.92, h*.12), (r, h*.08), (r, .5)][::-1], body, n=28)
    if band: e.prism(Polygon([(r*.86*cos(a), r*.86*sin(a)) for a in np.linspace(.4, pi-.4, 12)]), h+.02, h+.08, band)
    e.prism(rrect(-r*1.06, -r*1.06, r*1.06, r*1.06, r*.3, 2), 0, .6, 'chip'); b.join(e, Matrix.Translation((x, y, z)) @ Matrix.Rotation(pi, 4, 'X'))
def to220(b, y, z, side, P=0., x=9.):
    """power transistor clamped to a heatsink that runs along Y on a board facing +X at x=P; side +1/-1 is the face it sits on"""
    s_ = side; Z = lambda a, c_: (min(z+s_*a, z+s_*c_), max(z+s_*a, z+s_*c_)); b.box(P+x, P+x+15.4, y-5, y+5, *Z(0, 1.2), 'can'); b.box(P+x, P+x+9.2, y-5, y+5, *Z(1.2, 4.4), 'chip'); b.cyl((P+x+12.4, y, z+s_*1.2), 2.7, s_*1.8, 'steel', 'z', 20)
    for i in (-1, 0, 1): b.box(P+.8, P+x, y+i*2.54-.4, y+i*2.54+.4, *Z(2.2, 2.7), 'solder')
def finned(g, y0, y1, n, m, inset):
    """heatsink with the outline g, cut into n fins around its sides; m is the material of the outer plates"""
    b = B(); t = (y1-y0)/(2*n+1)
    for i in range(2*n+1): b.prism(g if i % 2 == 0 else g.buffer(-inset, join_style=2), y0+i*t, y0+(i+1)*t, m if i in (0, 2*n) else 'fin')
    return b

# ---------------------------------------------------------------- materials
def palette():
    """call once, before any part is built. Add product colours with mat(key, name, rgb, metal, rough, coat=, emit=, tex=)"""
    bw = img('brushed_white', brushed((232, 233, 236), .03)); bs = img('brushed_silver', brushed((212, 213, 216), .045, 5)); bd = img('brushed_dark', brushed((58, 60, 66), .06, 7))
    for a in (
        ('white', 'White powder coat', (226, 228, 231), 0, .36, .25),
        ('white2', 'White moulded plastic', (224, 225, 229), 0, .3, .3),
        ('pad', 'White pad', (222, 224, 228), 0, .55),
        ('ridge', 'Silver edge line', (216, 218, 222), 1, .2),
        ('cav', 'Connector cavity', (92, 95, 102), 0, .55),
        ('steel', 'Polished steel', (222, 222, 221), 1, .16),
        ('nickel', 'Chrome plate', (216, 216, 217), 1, .09),
        ('fin', 'Aluminium fins', (214, 216, 221), 1, .22),
        ('copper', 'Copper', (226, 146, 108), 1, .17),
        ('gold', 'Gold contacts', (236, 188, 92), 1, .2),
        ('black', 'Black plastic', (16, 16, 18), 0, .5),
        ('dark', 'Dark recess', (34, 35, 39), 0, .7),
        ('chip', 'IC package', (30, 31, 34), 0, .42),
        ('pcbk', 'Black PCB', (20, 21, 24), .05, .4),
        ('ceramic', 'Ceramic capacitor', (168, 140, 108), 0, .5),
        ('grey', 'Satin silver', (186, 188, 192), 1, .26),
        ('slot', 'White connector plastic', (228, 229, 231), 0, .5),
        ('usb', 'USB blue', (30, 92, 206), 0, .4),
        ('silk', 'Silkscreen grey', (150, 153, 158), 0, .6),
        ('gloss', 'Black glass', (8, 8, 10), 0, .05, 1.),
        ('glassedge', 'Glass edge', (186, 203, 203), 0, .08),
        ('tape', 'Transformer tape', (196, 146, 44), 0, .3, .5), ('ferrite', 'Ferrite core', (46, 46, 50), 0, .72), ('enamel', 'Enamelled copper wire', (190, 96, 42), .85, .28), ('coregreen', 'Coated toroid core', (30, 74, 62), 0, .4), ('rocker', 'Rocker switch', (24, 24, 27), 0, .28), ('film', 'Film capacitor', (200, 158, 48), 0, .42, .2), ('ydisc', 'Ceramic disc', (38, 92, 170), 0, .35, .4), ('solder', 'Solder', (200, 203, 208), 1, .3), ('can', 'Capacitor can', (206, 208, 214), 1, .26), ('bandv', 'Capacitor marking', (92, 60, 160), 0, .4), ('glue', 'Silicone glue', (232, 230, 222), 0, .5), ('wbrown', 'Brown wire', (112, 62, 34), 0, .4), ('wblue', 'Blue wire', (34, 84, 176), 0, .4), ('wgreen', 'Green wire', (52, 146, 62), 0, .4), ('wyellow', 'Yellow wire', (226, 184, 38), 0, .4), ('wred', 'Red wire', (188, 34, 38), 0, .4), ('anod', 'Anodised heatsink', (58, 60, 66), .9, .38), ('fr4', 'Board edge', (88, 84, 52), 0, .6),
        ('choke', 'Moulded inductor', (124, 127, 133), .35, .42), ('tpad', 'Thermal pad', (150, 172, 196), 0, .7), ('phos', 'LED phosphor', (250, 214, 96), 0, .3), ('paste', 'Thermal paste', (168, 170, 172), .2, .5), ('brass', 'Brass bearing', (206, 160, 82), 1, .24), ('impel', 'Pump impeller', (66, 118, 186), 0, .3), ('die', 'Silicon die', (62, 66, 82), .75, .08), ('subst', 'Chip substrate', (22, 74, 58), 0, .4), ('seal', 'Rubber seal', (30, 31, 34), 0, .6),
        ('black_metal', 'Black anodised metal', (24, 25, 28), .85, .34), ('titan', 'Titanium', (176, 170, 162), 1, .3), ('rubber', 'Rubber', (22, 22, 24), 0, .75), ('cell', 'Battery wrap', (36, 38, 44), 0, .42)):
        mat(*a[:5], **({'coat': a[5]} if len(a) > 5 else {}))
    mat('brush', 'Brushed white aluminium', (232, 233, 236), .88, .27, tex=bw, uv=boxuv(90)); mat('silver', 'Brushed silver', (212, 213, 216), 1, .2, tex=bs, uv=boxuv(60)); mat('brush_dark', 'Brushed dark aluminium', (58, 60, 66), .95, .3, tex=bd, uv=boxuv(70))
    mat('glass', 'Tempered glass', (150, 165, 175), 0, .02, alpha=.07)      # the page looks for names starting with "Tempered glass"
    g = img('rgb_gradient', grad(np.linspace(0, 1, 256)[None].repeat(8, 0))); mat('rgb', 'RGB light', (150, 140, 255), 0, .25, coat=.4, emit=1., tex=g, etex=g, uv=planar(-60, 60, -60, 60)); mat('led', 'White light', (255, 250, 240), 0, .3, emit=1.6)     # names containing "light" glow and follow the RGB switch
    n = 512; y, x = np.mgrid[0:n, 0:n]-n/2; r = np.hypot(x, y); w = 1+.07*np.sin(r*1.7)+.05*np.sin(np.arctan2(y, x)*2+.6); mat('cumill', 'Machined copper', (222, 142, 104), 1, .2, tex=img('copper_machined', np.clip(w[..., None]*np.array((222, 142, 104.)), 0, 255)), uv=planar(-31, 31, -31, 31))
    n = 256; y, x = np.mgrid[0:n, 0:n]/n*16*pi; w = 204+34*np.sin(x+y)*np.sin(x-y)+6*np.sin(2*x); mat('sleeve', 'Braided sleeve', (226, 227, 230), 0, .62, tex=img('braid', np.dstack([w, w, w+3]))); atlas()
