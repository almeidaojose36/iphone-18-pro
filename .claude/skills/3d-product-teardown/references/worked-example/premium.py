"""Fine detail for every component: printed boards, marked chips, wound motors and coils, finned heatsinks.
Runs after the parts are built and swaps the plain versions for detailed ones. Outside shapes stay as in the references."""
from lib import *
from PIL import ImageFont
from parts_psu import toroid
ILL = 'Illustrative: the references do not show this layer.'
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

# ---------------------------------------------------------------- laser markings: one atlas, one quad per chip
CELLS = [('8D16', 'GDDR6X', '16Gb'), ('5B32', 'DDR5', '32Gb'), ('PWM', '8+2', 'CTRL'), ('SPS', '90A', ''), ('AUDIO', 'CODEC', ''), ('LAN', '2.5G', ''), ('USB', 'HUB', ''), ('I/O', 'CTRL', ''), ('PMIC', '5V', ''), ('GPU', '', ''), ('R15', '', ''), ('R22', '', ''), ('560', '2.5V', ''), ('BIOS', '256Mb', ''), ('CLK', 'GEN', ''), ('MCU', 'RGB', '')]
def atlas():
    im = Image.new('RGB', (1024, 1024), (31, 33, 37)); d = ImageDraw.Draw(im); R = random.Random(3); F = ImageFont.load_default
    for i, t in enumerate(CELLS):
        x, y = i % 4*256, i//4*256; ck = t[0][0] == 'R'; bg, fg = ((124, 127, 133), (38, 40, 44)) if ck else ((31, 33, 37), (168, 172, 178)); d.rectangle((x, y, x+255, y+255), fill=bg)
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

# ---------------------------------------------------------------- wound parts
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

def materials():
    for a in (('choke', 'Moulded inductor', (124, 127, 133), .35, .42), ('tpad', 'Thermal pad', (150, 172, 196), 0, .7), ('phos', 'LED phosphor', (250, 214, 96), 0, .3), ('paste', 'Thermal paste', (168, 170, 172), .2, .5), ('brass', 'Brass bearing', (206, 160, 82), 1, .24), ('impel', 'Pump impeller', (66, 118, 186), 0, .3), ('die', 'Silicon die', (62, 66, 82), .75, .08), ('subst', 'Chip substrate', (22, 74, 58), 0, .4), ('seal', 'Rubber seal', (30, 31, 34), 0, .6)): mat(*a)
    n = 512; y, x = np.mgrid[0:n, 0:n]-n/2; r = np.hypot(x, y); w = 1+.07*np.sin(r*1.7)+.05*np.sin(np.arctan2(y, x)*2+.6); mat('cumill', 'Machined copper', (222, 142, 104), 1, .2, tex=img('copper_machined', np.clip(w[..., None]*np.array((222, 142, 104.)), 0, 255)), uv=planar(-31, 31, -31, 31)); atlas()

# ================================================================= components
def gpu(c):
    G = 'Circuit board'; DX, DZ = 55.5, 0.; Y = 21.8; box = (-165, -80, 165, 65)
    bs = [([(DX+sx*17, -26+i*17), (DX+sx*24, -26+i*17), (DX+sx*32, -26+i*17)], 14, .8) for i in range(4) for sx in (-1, 1)]+[([(DX-16+i*15, 17), (DX-16+i*15, 30)], 14, .8) for i in range(3)]+[([(DX-20+i*4, -18), (DX-34-i*5, -38), (-20-i*9, -62)], 8, .7) for i in range(6)]
    po = [[(-52, 60), (30, 60), (30, 30), (-26, 30), (-26, -44), (-52, -44)], [(-150, 50), (-70, 50), (-70, 0), (-100, -30), (-150, -30)], [(110, 40), (150, 40), (150, -40), (110, -40)]]
    f = art(*box, DARK, 11, 7, bs, po, [(-148, 44, 5, 'RGB 3-FAN'), (-148, 37, 2.6, 'REV 1.0')], 170, 110); m = art(*box, DARK, 12, 7, [([(-DX+90-i*20, 20), (-DX+90-i*20, -10), (-DX+70-i*20, -40)], 10, .9) for i in range(4)], [[(-90, 50), (-20, 50), (-20, -20), (-90, -20)]], [(60, 40, 4, 'GRAPHICS CARD PCB')], 200, 160)
    board_mat('pcbgpu', 'Graphics card PCB', *box, f, m, DARK['base']); remat(get(c, 'Board'), 'pcbgpu')
    drop(c, 'GPU package', 'Graphics memory', 'Power stages'); Q = []
    b = B(); b.prism(rrect(DX-24, DZ-24, DX+24, DZ+24, 1), Y, Y-1., 'subst'); b.prism(outline(rrect(DX-24, DZ-24, DX+24, DZ+24, 1), 2.4), Y-1, Y-1.5, 'nickel'); b.prism(rect(DX-13.5, DZ-11.5, DX+13.5, DZ+11.5), Y-1, Y-1.75, 'die')
    R = random.Random(2)
    for i in range(11):
        for s_ in (-1, 1): smd(b, DX-15+i*3, DZ+s_*15.5, .9, .5, Y-1.5, Y-1, 'ceramic'); smd(b, DX+s_*17.6, DZ-12.5+i*2.5, .5, .85, Y-1.5, Y-1, 'ceramic')
    c.part(G, 'GPU package', b, 0, 'The graphics processor. The bare mirror-like die sits face down on the vapour chamber, and tiny capacitors around it steady its power.')
    b = B(); mem = [(DX+sx*37-6, DX+sx*37+6, -33+i*17, -20+i*17) for i in range(4) for sx in (-1, 1)]+[(DX-22+i*15.5, DX-9+i*15.5, 28.5, 40) for i in range(3)]
    for x0, x1, z0, z1 in mem: b.box(x0, x1, Y-1.2, Y, z0, z1, 'chip'); Q.append((x0+.4, x1-.4, z0+.4, z1-.4, Y-1.23, -1, 0))
    c.part(G, 'Graphics memory', b, .15, 'Memory chips crowd around the GPU to keep the wires short.')
    b = B(); s = B()
    for i in range(9):
        x = -36+i*10.2; chokes(b, Q, x, 48, 3.9, Y, 5.4)
        if x+4 < DX-24: s.box(x-3, x+3, Y-1.1, Y, 35.5, 41.5, 'chip'); leads(s, x-3, x+3, 35.5, 41.5, Y, 1.1, .7, 'z'); Q.append((x-2.7, x+2.7, 35.8, 41.2, Y-1.13, -1, 3))
    for i in range(6): z = -36+i*11; chokes(b, Q, -32, z, 3.9, Y, 5.4); s.box(-45.5, -39.5, Y-1.1, Y, z-3, z+3, 'chip'); leads(s, -45.5, -39.5, z-3, z+3, Y, 1.1, .7, 'x'); Q.append((-45.2, -39.8, z-2.7, z+2.7, Y-1.13, -1, 3)); can(s, -53, z, Y, 3, 6)
    for i in range(6): can(s, -52+i*2-20-i*9, 48, Y, 3, 6)
    s.box(-72, -64, Y-1, Y, 14, 22, 'chip'); leads(s, -72, -64, 14, 22, Y); Q.append((-71.6, -64.4, 14.4, 21.6, Y-1.03, -1, 2)); s.box(-90, -84, Y-1, Y, 14, 20, 'chip'); leads(s, -90, -84, 14, 20, Y, 1.2, .8, 'x'); Q.append((-89.6, -84.4, 14.4, 19.6, Y-1.03, -1, 13))
    c.part(G, 'Power inductors', b, .15, 'Coils in a moulded iron block. They smooth the switched 12 volts into the roughly 1 volt the GPU needs.'); c.part(G, 'Power stages and capacitors', s, 0, 'Each power chip feeds one inductor, sharing the load.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    for o in c.objs:
        if o['label'] == 'Thermal pads': o.data.materials[0] = M['tpad']
    # fan motors sit on struts behind each hub
    b = B(); s = B()
    for x in ((238-529)*320/902, (528-529)*320/902, (820-529)*320/902):
        for k in range(3): a = pi/2+k*2*pi/3; b.prism(line([(x+13*cos(a), 13*sin(a)-.5), (x+30*cos(a+.16), 30*sin(a+.16)-.5), (x+49.6*cos(a+.24), 49.6*sin(a+.24)-.5)], 3.6, 1), -10.6, -8.5, 'white2')
        b.cyl((x, -10.6, -.5), 14.2, 2.1, 'white2', n=48); s.cyl((x, -11.4, -.5), 13, .8, 'pcbk', n=48); stator(s, -19.5, -12.4, 4.2, 11, 6, 5, .5, (x, 0, -.5)); s.cyl((x, -21.5, -.5), 1.5, 9, 'steel', n=20); s.cyl((x, -20.2, -.5), 3, 8, 'brass', n=28)
    c.part('Shroud', 'Fan motor mounts', b, .3, 'Three struts hold each motor in the airflow. '+ILL); c.part('Shroud', 'Fan motors', s, 0, 'Copper coils on a steel core turn the hub around them. '+ILL)

def ram(c):
    G = 'Circuit board'; box = (-67, -21, 67, 13); f = [art(*box, DARK, 20+i, 14, [([(-50.5+j*12.6, 4), (-50.5+j*12.6, -12), (-47+j*12.4, -17)], 12, .7) for j in range(9)], [[(-62, 11), (62, 11), (62, 7), (-62, 7)]], [(-24, 11.6, 1.7, 'DDR5 UDIMM  32GB')], 60, 50) for i in range(2)]
    board_mat('pcbram', 'Memory PCB', *box, *f, DARK['base']); remat(get(c, 'Board'), 'pcbram'); drop(c, 'DRAM chips', 'Power chip and capacitors', 'RGB LEDs'); b, k, l, Q = B(), B(), B(), []
    for sg in (-1, 1):
        for x in (-50.5, -38, -25.5, -13, 13, 25.5, 38, 50.5):
            b.box(x-5, x+5, *sorted((sg*.9, sg*1.7)), -7.5, 5, 'chip'); b.box(x-4.8, x+4.8, *sorted((sg*.6, sg*.9)), -7.3, 4.8, 'subst'); Q.append((x-4.6, x+4.6, -7.1, 4.6, sg*1.72, sg, 1))
            for j in range(5): smd(k, x-4+j*2, -10.2, .4, .75, *sorted((sg*.6, sg*1.05)), 'ceramic')
            for j in range(4): smd(k, x-3.6+j*2.4, 6.3, .7, .4, *sorted((sg*.6, sg*1.)), 'chip')
    k.box(-3.5, 3.5, -1.5, -.6, -6, 1, 'chip'); leads(k, -3.5, 3.5, -6, 1, -.6, .9, .6); Q.append((-3.3, 3.3, -5.8, .8, -1.52, -1, 8))
    for x in (-4.4, 0, 4.4): k.box(x-1.7, x+1.7, -1.7, -.6, 2.4, 5.6, 'choke')
    c.part(G, 'DRAM chips', b, .08, 'The memory itself. Each package holds stacked DDR5 dies. The layout under the heat spreader is illustrative.'); c.part(G, 'Power chip and capacitors', k, 0, 'DDR5 moved voltage regulation onto the module itself, so each stick has its own power chip.'); marks(c, G, 'Chip markings', Q, 'Example markings.')
    for i in range(10): x = -56+i*12.4; l.box(x-1.5, x+1.5, -1.3, -.6, 8, 10, 'white2'); l.box(x-1.9, x+1.9, -.85, -.6, 8.3, 9.7, 'solder'); l.cyl((x, -1.3, 9), .72, -.08, 'phos', n=20)
    c.part(G, 'RGB LEDs', l, 0, 'Individually addressable LEDs that light the diffuser.')
    for s_ in ('Front', 'Rear'): get(c, s_+' thermal pad').data.materials[0] = M['tpad']

def mobo(c):
    G = 'Printed circuit board'; S = 244/668; F = -.8; P = lambda x, y: ((x-524)*S, (528-y)*S); Q = []
    drop(c, 'Power stages and chokes', 'Solid capacitors', 'Audio capacitors', 'Top VRM heatsink', 'Left VRM heatsink'); b, s = B(), B()
    def stage(x, z, dx, dz):                                # one phase: power chip, then its inductor
        s.box(x-2.7, x+2.7, F-1.2, F, z-2.7, z+2.7, 'chip'); leads(s, x-2.7, x+2.7, z-2.7, z+2.7, F, 1.1, .6, 'x' if dz else 'z'); Q.append((x-2.5, x+2.5, z-2.5, z+2.5, F-1.22, -1, 3)); chokes(b, Q, x+dx, z+dz, 3.5, F, 5.8, 11)
    for i in range(10): x, z = P(414+i*25.4, 168); stage(x, z, 0, -9.4)
    for i in range(12): x, z = P(346, 236+i*25.2); stage(x, z, 9.6, 0)
    c.part(G, 'Power inductors', b, .15, 'One inductor per phase. They smooth the pulses from the power chips. '+ILL); c.part(G, 'Power stages', s, 0, 'Twenty-two power chips share the load of the CPU, so none gets too hot. '+ILL)
    b = B()
    for x, y in [(410, 248+i*24.4) for i in range(10)]+[(791, 160), (791, 207), (791, 229), (791, 290), (791, 309), (816, 496), (621, 932)]: can(b, *P(x, y), F, 3.4, 8.5)
    c.part(G, 'Solid capacitors', b, 0, 'Ten of them stand beside the CPU to steady its supply.'); b = B()
    for x, y in [(243, 872), (263, 872), (243, 891), (263, 891), (243, 910), (263, 910)]: can(b, *P(x, y), F, 3.3, 9.2, 'gold')
    c.part(G, 'Audio capacitors', b, 0, 'Gold capacitors that smooth power for the audio circuit.'); b = B()
    for i, (p, q, h) in enumerate(c.ctl):
        leads(b, p[0], q[0], p[1], q[1], F, .8, .65); w, t = (q[0]-p[0])*.06, (q[1]-p[1])*.06; Q.append((p[0]+w, q[0]-w, p[1]+t, q[1]-t, F-h-.03, -1, (7, 4, 2, 14, 15, 14, 13, 6, 5, 6, 7, 6, 14, 13)[i % 14]))
    c.part(G, 'Chip leads', b, 0); marks(c, G, 'Chip markings', Q, 'Example markings.')
    # heatsinks: same outline as before, now cut into cooling fins around the sides and raised over the power stages
    T = lambda p: poly([P(*a) for a in p]); V = 'VRM heatsinks'
    def finned(g, y0, y1, n, m, inset):
        b = B(); t = (y1-y0)/(2*n+1)
        for i in range(2*n+1): b.prism(g if i % 2 == 0 else g.buffer(-inset, join_style=2), y0+i*t, y0+(i+1)*t, m if i in (0, 2*n) else 'fin')
        return b
    top = T([(338, 143), (668, 143), (668, 186), (650, 198), (404, 212), (390, 200)]); cap = T([(400, 100), (596, 100), (640, 142), (400, 142)])
    b = finned(top, F-7.6, F-27, 5, 'brush', 2.4); b.join(finned(cap, F-12, F-33, 5, 'white', 2.)); c.part(V, 'Top VRM heatsink', b, .2, 'Cools the power stages along the top edge. The stacked fins give the heat more surface to leave from.')
    lg = T([(300, 160), (326, 148), (393, 213), (393, 530), (300, 530)]); b = finned(lg, F-7.6, F-31, 6, 'brush', 2.4)
    for k in range(3): b.prism(T([(376+k*7, 200+k*7), (380+k*7, 204+k*7), (380+k*7, 528), (376+k*7, 528)]).intersection(lg), F-31, F-31.3, 'ridge')
    c.part(V, 'Left VRM heatsink', b, .2, 'Cools the power stages between the ports and the CPU.')
    b = B(); x0, z0 = P(402, 181); x1, z1 = P(652, 155); b.box(x0, x1, F-7.5, F-6.9, z0-7, z1, 'tpad'); x0, z0 = P(334, 524); x1, z1 = P(388, 226); b.box(x0, x1, F-7.5, F-6.9, z0, z1, 'tpad'); c.part(V, 'Thermal pads', b, 0, 'Carry heat from the power stages into the metal.')
    # M.2 posts
    b = B()
    for y in (566, 700, 838): x, z = P(560, y); b.cyl((x, F, z), 2.6, -2.6, 'gold', n=6); b.cyl((x, F-2.6, z), 1.3, -.05, 'dark', n=16)
    c.part('Memory and PCIe slots', 'M.2 drive posts', b, 0, 'Brass posts that hold the far end of each SSD. '+ILL)

def fan(c):
    drop(c, 'Motor coils and shaft'); b = B(); stator(b, -3, 5.6, 4.4, 12.2, 9, 6, .42); c.part('Rear frame', 'Motor coils', b, 0, 'Nine copper coils on a steel core. Switched in turn, they pull the ring magnet around. Illustrative, because the references do not show the motor.')
    b = B(); b.cyl((0, -5, 0), 1.6, 14, 'steel', n=24); b.cyl((0, -3.6, 0), 3.4, 11, 'brass', n=32); c.part('Rear frame', 'Shaft and bearing', b, .15, 'A steel shaft in a brass bearing. '+ILL)
    b = B(); b.prism(circ(0, 0, 13.4, 48).difference(circ(0, 0, 3.6, 24)), 7.2, 8.2, 'pcbk')
    for i in range(12): a = i*pi/6+.2; smd(b, 9.5*cos(a), 9.5*sin(a), .8, .45, 6.6, 7.2, 'ceramic' if i % 3 else 'chip')
    b.box(-2.4, 2.4, 6.1, 7.2, 5, 8, 'chip'); c.part('Rear frame', 'Motor driver board', b, 0, 'Senses where the magnet is and switches the coils at the right moment. '+ILL)
    for g, y0, y1 in (('Front frame', -12.72, -11.6), ('Rear frame', 11.6, 12.72)):
        b = B()
        for sx, sz in ((-1, -1), (-1, 1), (1, -1), (1, 1)): b.prism(circ(sx*52.5, sz*52.5, 3.3, 28).difference(circ(sx*52.5, sz*52.5, 2.2, 28)), y0, y1, 'nickel')
        c.part(g, g+' screw bushings', b, 0, 'Metal sleeves that take the mounting screws.')

def aio(c):
    O = (0, 0, 0); drop(c, 'Pump motor and LED ring', 'Copper cold plate', 'Gasket')
    b = B(); b.cyl((0, -36, 0), 31, -3, 'chip', n=64); stator(b, -47.5, -39.5, 7, 22, 9, 8, .75); b.cyl((0, -48.6, 0), 3.4, 9, 'brass', n=32); b.cyl((0, -50, 0), 1.4, 3, 'steel', n=20); c.part('Pump motor', 'Motor coils', b, 0, 'Nine copper coils spin the impeller through a sealed wall, so no shaft can leak. '+ILL, origin=O)
    b = B(); b.prism(circ(0, 0, 30.5, 72).difference(circ(0, 0, 17, 48)), -51.2, -50, 'pcbk')
    for i in range(18):
        a = i*pi/9; x, z = 26.5*cos(a), 26.5*sin(a); b.box(x-1.5, x+1.5, -52.2, -51.2, z-1.5, z+1.5, 'white2'); b.cyl((x, -52.2, z), .9, -.08, 'phos', n=16); smd(b, 20.5*cos(a+.1), 20.5*sin(a+.1), .8, .45, -51.7, -51.2, 'ceramic' if i % 3 else 'chip')
    b.box(-3, 3, -52.3, -51.2, 18, 23, 'chip'); c.part('Pump motor', 'LED ring board', b, 0, 'Lights the mirror face. '+ILL, origin=O)
    b = B(); b.cyl((0, -8.2, 0), 24, -1.4, 'impel', n=64); b.cyl((0, -9.6, 0), 5, -7, 'impel', n=32)
    for i in range(7):
        a = 2*pi*i/7; b.prism(line([((5+18*t)*cos(a+t*.9), (5+18*t)*sin(a+t*.9)) for t in np.linspace(0, 1, 8)], 1.5, 1), -15, -9.6, 'impel')
    ob = c.part('Impeller', 'Pump impeller', b, .15, 'Curved vanes throw the coolant outwards and push it around the loop. '+ILL, origin=O)
    b = B(); b.prism(circ(0, 0, 32.4, 72).difference(circ(0, 0, 28.8, 72)), -4, -2, 'seal'); c.part('Cold plate', 'Gasket', b, .3, 'Seals the coolant in.', origin=O)
    b = B(); b.cyl((0, -2, 0), 30.6, 2, 'cumill', n=96)
    for i in range(34): x = -16.5+i; b.box(x-.22, x+.22, -5.4, -2, -15, 15, 'copper')
    for i in range(8): a = pi/8+i*pi/4; b.cyl((26.6*cos(a), 0, 26.6*sin(a)), 1.8, .5, 'steel', n=20); b.cyl((26.6*cos(a), .5, 26.6*sin(a)), .9, .04, 'dark', n=6)
    c.part('Cold plate', 'Copper cold plate', b, 0, 'Touches the CPU. Coolant runs between the fine copper fins on its other side and carries the heat away. '+ILL, origin=O)
    b = B(); [b.prism(rrect(-13+i*7, -13+j*7, -8+i*7, -8+j*7, 1, 2), 0, .22, 'paste') for i in range(4) for j in range(4)]; c.part('Cold plate', 'Thermal paste', b, 0, 'Fills the tiny gaps between the copper and the CPU lid. '+ILL, origin=O)

def run(C): gpu(C['GPU']); ram(C['RAM']); mobo(C['MOBO']); fan(C['FAN']); aio(C['AIO'])
