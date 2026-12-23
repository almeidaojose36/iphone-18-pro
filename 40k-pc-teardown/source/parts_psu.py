"""ATX power supply, 86 x 140 x 150 mm, standing upright as it sits in the case. +Y is the rear of the PC, +X the fan side.
The reference pack shows only the empty bay, so this is a standard ATX unit sized to fit it, not a specific product."""
from lib import *
from PIL import ImageFont

def hexgrid(area, r, wall):
    """hexagon openings that fit fully inside an area"""
    x0, z0, x1, z1 = area.bounds; px = r*3**.5+wall; pz = px*3**.5/2; H = []; j = 0; z = z0+r
    while z < z1:
        x = x0+r+(px/2 if j % 2 else 0)
        while x < x1:
            h = Polygon([(x+r*cos(pi/6+k*pi/3), z+r*sin(pi/6+k*pi/3)) for k in range(6)])
            if area.contains(h): H.append(h)
            x += px
        z += pz; j += 1
    return unary_union(H)

P = -36.                                              # main board plane: components stand up towards +X
BY0, BY1, BZ = -62., 60., 70.
def up(y, z, turn=0): return Matrix(((0, 1, 0, P+.8), (-1, 0, 0, y), (0, 0, 1, z), (0, 0, 0, 1))) @ Matrix.Rotation(radians(turn), 4, 'Y')

# name, y, z, half sizes or radius: drives both the parts and the printed board
LAY = {'L1': (28, -55, 12.5), 'L2': (27, -27, 12.5), 'CX1': (52, -63, (7, 5)), 'CX2': (47, -20, (5, 8)), 'L3': (39, 19, 18), 'C1': (42, 53, 15.5), 'T1': (0, 22, (17, 18)), 'T2': (0, -54, (9, 9)), 'L4': (-30, 19, 9.5), 'L5': (-50, 19, 9.5), 'HS1': (27, -5, (31, 3)), 'HS2': (-20, 46, (38, 3)), 'BR1': (30, -11, (11, 3)), 'U1': (-8, -20, (12, 2)), 'U2': (-42, -8, (16, 2)), 'U3': (-42, -30, (16, 2))}

def board_art():
    k = 12; W, H = int((BY1-BY0)*k), int(2*BZ*k); im = Image.new('RGB', (W, H), (20, 62, 50)); d = ImageDraw.Draw(im); R = random.Random(5); q = lambda y, z: ((y-BY0)*k, (BZ-z)*k)
    pour, tr, tin, silk = (32, 88, 68), (50, 120, 92), (176, 180, 184), (232, 236, 230)
    for p in ([(10, 68), (58, 68), (58, 2), (22, 2), (22, 30), (10, 30)], [(-60, 68), (-8, 68), (-8, 44), (-60, 44)], [(-60, 6), (-22, 6), (-22, 34), (-60, 34)], [(14, -14), (58, -14), (58, -40), (14, -40)], [(-60, -46), (-14, -46), (-14, -68), (-60, -68)]): d.polygon([q(*a) for a in p], fill=pour, outline=tr)
    for _ in range(150):                               # signal tracks: straight runs with 45 degree bends
        y, z = R.uniform(-58, 16), R.uniform(-66, 40); a = [(y, z)]
        for _ in range(R.randint(2, 4)): s_ = R.uniform(3, 11); h = R.choice([(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)]); y, z = max(-60, min(58, y+h[0]*s_)), max(-68, min(68, z+h[1]*s_)); a.append((y, z))
        d.line([q(*b) for b in a], fill=tr, width=R.choice([3, 4, 5, 8]), joint='curve')
        for b in (a[0], a[-1]): u, v = q(*b); d.ellipse((u-7, v-7, u+7, v+7), fill=(150, 126, 74)); d.ellipse((u-3, v-3, u+3, v+3), fill=(8, 9, 10))
    for y0, z0, y1, z1, w in ((-58, 60, -14, 60, 34), (-58, 38, -58, 8, 34), (-14, 60, -14, 40, 26), (24, 62, 24, 36, 24), (56, -4, 56, 30, 24), (-58, -52, -20, -52, 22)):   # tinned high-current bars
        d.line([q(y0, z0), q(y1, z1)], fill=tin, width=w)
        for t in range(0, 22): u, v = q(y0+(y1-y0)*t/21, z0+(z1-z0)*t/21); r_ = w*.36+R.random()*4; d.ellipse((u-r_, v-r_, u+r_, v+r_), fill=tuple(int(c_+R.uniform(4, 34)) for c_ in tin))
    f, fs = ImageFont.load_default(26), ImageFont.load_default(19)
    for n, (y, z, s_) in LAY.items():
        u, v = q(y, z)
        if isinstance(s_, tuple): b = (u-(s_[0]+1)*k, v-(s_[1]+1)*k, u+(s_[0]+1)*k, v+(s_[1]+1)*k); d.rectangle(b, outline=silk, width=3)
        else: b = [u-(s_+1)*k, v-(s_+1)*k, u+(s_+1)*k, v+(s_+1)*k]; d.ellipse(b, outline=silk, width=3)
        d.text((b[0]+4, b[3]+4), n, fill=silk, font=f)
    for i in range(90):
        u, v = R.uniform(20, W-60), R.uniform(20, H-40); d.rectangle((u, v, u+R.choice([16, 24]), v+12), outline=silk); 
        if i % 2: d.text((u, v+13), R.choice('RCDQ')+str(R.randint(10, 99)), fill=(170, 175, 172), font=fs)
    for t in range(0, 140, 4): d.line([q(-24+0*t, -70+t), q(-24, -68+t)], fill=silk, width=4)
    d.text(q(16, 69), 'HIGH VOLTAGE', fill=silk, font=f); d.text(q(-58, -64), 'ATX MAIN  REV 1.0', fill=silk, font=f)
    for y, z in ((-57, 65), (55, 65), (-57, -65), (55, -50)): u, v = q(y, z); d.ellipse((u-36, v-36, u+36, v+36), fill=tin); d.ellipse((u-20, v-20, u+20, v+20), fill=(20, 20, 22))
    return im

def label_art():
    W, H = 1560, 1020; im = Image.new('RGB', (W, H), (243, 244, 246)); d = ImageDraw.Draw(im); F = ImageFont.load_default; ink = (28, 30, 36)
    d.rectangle((0, 0, W, 170), fill=(26, 28, 34))
    for x in range(W): t = x/W; d.line((x, 170, x, 184), fill=tuple(int(v) for v in grad(np.array([[t]]))[0, 0]))
    d.text((60, 42), 'ATX POWER SUPPLY', fill=(250, 250, 252), font=F(88)); d.text((60, 220), 'AC INPUT   100-240 V~   50-60 Hz', fill=ink, font=F(56))
    cols = [('+3.3V', (236, 132, 40)), ('+5V', (208, 42, 46)), ('+12V', (228, 186, 30)), ('-12V', (48, 92, 196)), ('+5VSB', (126, 62, 168))]; x0, y0, cw = 330, 330, 232
    for i, (n, c_) in enumerate(cols): d.rectangle((x0+i*cw, y0, x0+(i+1)*cw-6, y0+100), fill=c_); d.text((x0+i*cw+cw/2-3, y0+50), n, fill=(255, 255, 255), font=F(56), anchor='mm')
    for r_, t in enumerate(('DC OUTPUT', 'MAX CURRENT', 'MAX POWER')): d.text((60, y0+28+r_*108), t, fill=ink, font=F(38)); d.line((60, y0+104+r_*108, W-60, y0+104+r_*108), fill=(150, 153, 160), width=3)
    for i in range(5):
        for r_ in (1, 2): d.text((x0+i*cw+cw/2-3, y0+50+r_*108), '-', fill=ink, font=F(56), anchor='mm')
    d.polygon([(110, 720), (190, 860), (30, 860)], fill=(244, 190, 30), outline=ink); d.text((110, 815), '!', fill=ink, font=F(92), anchor='mm')
    d.text((230, 722), 'DANGER: HAZARDOUS VOLTAGE INSIDE', fill=(190, 24, 30), font=F(54)); d.text((230, 796), 'Do not open. No user-serviceable parts.', fill=ink, font=F(46)); d.text((60, 925), 'Example label. See the maker\'s label for ratings.', fill=(110, 113, 120), font=F(38)); return im

def materials():
    for a in (('tape', 'Transformer tape', (196, 146, 44), 0, .3, .5), ('ferrite', 'Ferrite core', (46, 46, 50), 0, .72), ('enamel', 'Enamelled copper wire', (190, 96, 42), .85, .28), ('coregreen', 'Coated toroid core', (30, 74, 62), 0, .4), ('rocker', 'Rocker switch', (24, 24, 27), 0, .28), ('film', 'Film capacitor', (200, 158, 48), 0, .42, .2), ('ydisc', 'Ceramic disc', (38, 92, 170), 0, .35, .4), ('solder', 'Solder', (200, 203, 208), 1, .3), ('can', 'Capacitor can', (206, 208, 214), 1, .26), ('bandv', 'Capacitor marking', (92, 60, 160), 0, .4), ('glue', 'Silicone glue', (232, 230, 222), 0, .5), ('wbrown', 'Brown wire', (112, 62, 34), 0, .4), ('wblue', 'Blue wire', (34, 84, 176), 0, .4), ('wgreen', 'Green wire', (52, 146, 62), 0, .4), ('wyellow', 'Yellow wire', (226, 184, 38), 0, .4), ('wred', 'Red wire', (188, 34, 38), 0, .4), ('anod', 'Anodised heatsink', (58, 60, 66), .9, .38), ('fr4', 'Board edge', (88, 84, 52), 0, .6)): mat(a[0], a[1], a[2], a[3], a[4], **({'coat': a[5]} if len(a) > 5 else {}))
    mat('psupcb', 'Printed board', (20, 62, 50), .05, .36, coat=.25, tex=img('psu_board', board_art()), uv=lambda p, n: ((p[1]-BY0)/(BY1-BY0), (p[2]+BZ)/(2*BZ)))
    mat('psulabel', 'Rating label', (243, 244, 246), 0, .45, tex=img('psu_label', label_art()), uv=lambda p, n: ((52-p[1])/104, (p[2]+34)/68))
    H, W = 256, 1024; cap = Image.new('RGB', (W, H), (22, 26, 46)); d = ImageDraw.Draw(cap); d.rectangle((700, 0, 840, H), fill=(196, 200, 210))
    for t in range(4): d.rectangle((745, 24+t*60, 795, 40+t*60), fill=(22, 26, 46))
    for x in (60, 380): d.text((x, 60), '400V', fill=(226, 228, 236), font=ImageFont.load_default(72)); d.text((x, 146), '105\u00b0C', fill=(226, 228, 236), font=ImageFont.load_default(46))
    def cuv(p, n):
        a = math.atan2(p[2]-LAY['C1'][1], p[1]-LAY['C1'][0])/(2*pi) % 1; b = math.atan2(n[2], n[1])/(2*pi) % 1; a += 1 if a-b < -.5 else -1 if a-b > .5 else 0; return a, (p[0]-P)/42
    mat('bulk', 'Main capacitor sleeve', (22, 26, 46), 0, .28, coat=.5, tex=img('psu_cap', cap), uv=cuv)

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
def ecap(b, y, z, r, h, body, band=None, n=32):
    """aluminium can with a crimped groove, rounded shoulders and a scored vent"""
    e = B(); e.lathe([(.01, .4), (r*.9, .4), (r, 1.2), (r, h*.1), (r*.93, h*.14), (r*.93, h*.17), (r, h*.21), (r, h-r*.12), (r*.96, h-.03*r), (r*.88, h)], body, n=n); e.lathe([(r*.88, h), (r*.84, h-.35), (.01, h-.35)], 'can', n=n)
    for a in (0, 60, 120): e.join((lambda q: (q.box(-r*.6, r*.6, h-.36, h-.28, -.12, .12, 'dark'), q)[1])(B()), Matrix.Rotation(radians(a), 4, 'Y'))
    if band: e.prism(Polygon([(r*.88*cos(a), r*.88*sin(a)) for a in np.linspace(-.9, .9, 12)]), h-.34, h-.24, band)
    b.join(e, up(y, z))
def to220(b, y, z, side, x=9.):
    """power transistor clamped to a heatsink that runs along Y; side +1/-1 is the face it sits on"""
    s_ = side; Z = lambda a, c_: (min(z+s_*a, z+s_*c_), max(z+s_*a, z+s_*c_)); b.box(P+x, P+x+15.4, y-5, y+5, *Z(0, 1.2), 'can'); b.box(P+x, P+x+9.2, y-5, y+5, *Z(1.2, 4.4), 'chip'); b.cyl((P+x+12.4, y, z+s_*1.2), 2.7, s_*1.8, 'steel', 'z', 20)
    for i in (-1, 0, 1): b.box(P+.8, P+x, y+i*2.54-.4, y+i*2.54+.4, *Z(2.2, 2.7), 'solder')

def electronics(c):
    G = 'Electronics'; ill = 'Illustrative: based on how a typical supply is laid out.'; X0 = P+.8; R = random.Random(11); L = LAY; pt = lambda n, b, bev=0, note='', **k: c.part(G, n, b, bev, (note+' '+ill).strip(), recalc=True, **k)
    bd = rrect(BY0, -BZ, BY1, BZ, 1.5).difference(unary_union([circ(y, z, 1.7, 16) for y, z in ((-57, 65), (55, 65), (-57, -65), (55, -50))])); b = B(); b.prism(bd, P-.8, P+.8, 'psupcb', 'x'); ob = pt('Main board', b, 0, 'Carries every stage of the conversion from mains to 12 volts.'); me = ob.data; me.materials.append(M['fr4'])
    for p in me.polygons:
        if abs(p.normal.x) < .5: p.material_index = 1
    b = B()
    for _ in range(230): y, z = R.uniform(BY0+4, BY1-4), R.uniform(-BZ+4, BZ-4); b.cyl((P-.8, y, z), 1.25, -1.1, 'solder', 'x', 8, .4)
    pt('Solder joints', b, 0, 'Every leg is soldered on the back of the board.')
    # bulk capacitor with a printed sleeve
    y, z, r = L['C1']; b = B(); e = B(); e.lathe([(r*.86, 40.4), (r*.95, 40.2), (r, 39), (r, 6.6), (r*.95, 5.6), (r*.95, 4.8), (r, 3.8), (r, .8), (r*.9, .3)][::-1], 'bulk', n=64); e.lathe([(r*.86, 40.4), (r*.83, 39.6), (.01, 39.6)], 'can', n=64)
    for a in (0, 60, 120): q = B(); q.box(-r*.55, r*.55, 39.5, 39.75, -.2, .2, 'dark'); e.join(q, Matrix.Rotation(radians(a), 4, 'Y'))
    b.join(e, up(y, z)); pt('Main capacitor', b, 0, 'Stores energy so the supply rides through short dips. It can hold a dangerous charge long after the plug is pulled.')
    # coils
    b = B(); toroid(b, up(*L['L3'][:2]) @ Matrix.Translation((0, 1.6, 0)), 8.5, 16, 12, 30, .8, 'coregreen'); pt('Power factor coil', b, 0, 'Shapes the current drawn from the wall so it follows the mains smoothly.')
    b = B()
    for n in ('L1', 'L2'): toroid(b, up(*L[n][:2], 90) @ Matrix.Translation((0, 1.4, 0)), 6, 11, 9, 24, .62, 'coregreen', 50); y, z, _ = L[n]; b.box(X0, X0+12.5, y-.6, y+.6, z-10.4, z+10.4, 'pad')
    pt('Mains filter coils', b, 0, 'Two windings on one ring stop electrical noise from leaking back into the wall.')
    b = B()
    for n in ('L4', 'L5'): toroid(b, up(*L[n][:2]) @ Matrix.Translation((0, 1.6, 0)), 4.2, 8.4, 9, 13, .92, 'ferrite')
    pt('Output coils', b, 0, 'Smooth the 12 volt output.')
    # transformers: ferrite E cores around a taped winding
    b = B()
    def tx(y, z, hy, hz, h, t):
        b.box(X0+2, X0+5, y-hy*.8, y+hy*.8, z-hz, z+hz, 'black'); b.box(X0+h-5, X0+h-2.4, y-hy*.8, y+hy*.8, z-hz*.94, z+hz*.94, 'black')
        for s_ in (-1, 1): b.box(X0+4, X0+h, *sorted((y+s_*hy, y+s_*hy*.66)), z-hz*.62, z+hz*.62, 'ferrite')
        b.box(X0+h-3.4, X0+h, y-hy, y+hy, z-hz*.62, z+hz*.62, 'ferrite'); b.prism(rrect(y-hy*.63, z-hz*.9, y+hy*.63, z+hz*.9, hz*.24), X0+5, X0+h-5, 'tape', 'x')
        for q in range(3): v = X0+8+q*(h-16)/2; b.prism(rrect(y-hy*.635, z-hz*.906, y+hy*.635, z+hz*.906, hz*.24), v, v+.35, 'enamel', 'x')
        for i in range(6):
            for s_ in (-1, 1): b.cyl((X0, y-hy*.7+i*hy*.28, z+s_*hz*.86), .5, 3, 'solder', 'x', 8)
        b.box(X0+h, X0+h+.12, y-hy*.7, y+hy*.7, z-hz*.42, z+hz*.42, 'slot')
        for i in range(3): b.box(X0+h+.12, X0+h+.2, y-hy*.55, y+hy*(.5-.3*i), z+hz*(.2-.2*i), z+hz*(.27-.2*i), 'dark')
    tx(*L['T1'][:2], 17, 17, 33, 1); tx(*L['T2'][:2], 9, 9, 19, 1); pt('Transformers', b, .35, 'The large one steps the voltage down and keeps the mains side separated from the PC side. The small one runs standby power.')
    # heatsinks run along the airflow, with real extruded fins and clamped transistors
    b = B()
    for n, h, s_ in (('HS1', 37, 1), ('HS2', 37, 1)):
        y, z, (hy, _) = L[n]; b.box(X0+1.5, X0+h, y-hy, y+hy, z-1.1, z+1.1, 'fin')
        for i in range(8): x = X0+17+i*2.6; b.box(x, x+.8, y-hy, y+hy, z+1.1, z+(5.6 if i % 2 else 7.4), 'fin')
        b.box(X0+h, X0+h+1.2, y-hy, y+hy, z-4, z+8, 'fin')
    pt('Heatsinks', b, .15, 'Extruded aluminium that runs along the airflow and cools the transistors clamped to it.'); b = B()
    for y in (6, 20, 48): to220(b, y, L['HS1'][1]-1.1, -1)
    for y in (-50, -37, -24, -11, 4): to220(b, y, L['HS2'][1]-1.1, -1)
    y, z, _ = L['BR1']; b.box(X0+8, X0+25, y+2, y+13, z+.6, z+4.6, 'chip')
    pt('Power transistors', b, .2, 'Switch on and off tens of thousands of times a second.')
    # capacitors
    b = B()
    for y, z in ((-56, 58), (-46, 58), (-36, 58), (-26, 58), (-16, 58), (-57, 34), (-47, 34), (-37, 34), (-27, 34)): ecap(b, y, z, 4, 12, 'can', 'bandv', 28)
    pt('Solid output capacitors', b, 0, 'Polymer capacitors that keep the outputs steady.'); b = B()
    for y, z, r, h in ((-56, -56, 5, 20), (-44, -58, 5, 20), (-32, -57, 5, 20), (-20, -62, 4, 14), (-22, -47, 4, 14), (15, -62, 3.2, 11), (14, -40, 3.2, 11), (10, 62, 4, 14)): ecap(b, y, z, r, h, 'chip', None, 32); e = B(); e.prism(Polygon([(r*1.01*cos(a), r*1.01*sin(a)) for a in np.linspace(-.45, .45, 6)]+[(r*.9*cos(a), r*.9*sin(a)) for a in np.linspace(.45, -.45, 6)]), h*.23, h-r*.14, 'silk'); b.join(e, up(y, z))
    pt('Small capacitors', b, 0); b = B()
    for n in ('CX1', 'CX2'): y, z, (hy, hz) = L[n]; b.box(X0+.6, X0+15, y-hy, y+hy, z-hz, z+hz, 'film'); b.box(X0+15, X0+15.12, y-hy*.7, y+hy*.7, z+hz*.35, z+hz*.6, 'chip'); b.box(X0+15, X0+15.12, y-hy*.7, y+hy*.2, z-hz*.05, z+hz*.12, 'chip'); b.box(X0+15, X0+15.12, y-hy*.7, y+hy*.45, z-hz*.5, z-hz*.33, 'chip'); b.box(X0+3, X0+13, y+hy, y+hy+.12, z-hz*.6, z-hz*.4, 'chip'); b.box(X0+3, X0+10, y+hy, y+hy+.12, z+hz*.1, z+hz*.35, 'chip')
    pt('Film capacitors', b, .4, 'Filter noise right at the mains input.'); b = B()
    for y, z in ((44, -34), (51, -30), (16, -42)): b.cyl((X0+7, y, z-1.4), 4.2, 2.8, 'ydisc', 'z', 28); [b.cyl((X0, y+s_*2.4, z), .35, 5, 'solder', 'x', 8) for s_ in (-1, 1)]
    pt('Safety capacitors', b, .8); b = B(); b.box(X0, X0+9.5, 42, 48, -45, -31, 'slot'); b.cyl((X0+4, 14, -68), 2.6, 11, 'glue', 'y', 20); b.box(X0, X0+15, 8, 16, -24, -12, 'black'); pt('Fuse, relay and input socket', b, .4, 'The fuse melts if something fails. The relay clicks when you switch on.')
    # daughter boards standing on edge, with chips, pins and small parts
    b = B()
    for n, h in (('U1', 26), ('U2', 24), ('U3', 24)):
        y, z, (hy, _) = L[n]; b.box(X0, X0+h, y-hy, y+hy, z-.8, z+.8, 'pcbk')
        for i in range(int(hy*2/2.6)): b.box(X0-.5, X0+3, y-hy+1+i*2.6, y-hy+1.7+i*2.6, z-1.4, z-.8, 'solder')
        big = n != 'U1'; cw = 6 if big else 4
        for i in range(2): yc = y-hy*.45+i*hy*.95; b.box(X0+8, X0+8+cw*1.6, yc-cw/2, yc+cw/2, z+.8, z+2.4, 'chip'); [b.box(X0+8.6+q*1.27, X0+9.+q*1.27, yc-cw/2-1, yc+cw/2+1, z+.8, z+1.2, 'solder') for q in range(int(cw*1.6/1.27)-0)]
        if big: b.box(X0+7, X0+19, y-hy+2, y+hy-20, z-6, z-.8, 'ferrite')
        for _ in range(26): yy, xx = R.uniform(y-hy+1, y+hy-2), X0+R.uniform(4, h-2); b.box(xx, xx+.8, yy, yy+1.6, z+.8, z+1.35, R.choice(['ceramic', 'chip', 'ceramic', 'slot']))
    pt('Control and converter boards', b, 0, 'One watches every output and shuts down if anything goes wrong. The others make 5 and 3.3 volts.'); b = B()
    for _ in range(260):
        y, z = R.uniform(BY0+3, 20), R.uniform(-66, 40); w, h = R.choice([(1, .5), (.5, 1), (1.6, .8), (.8, 1.6)]); b.box(X0, X0+.6, y-w, y+w, z-h, z+h, R.choice(['ceramic', 'chip', 'chip', 'slot', 'ceramic']))
    pt('Surface-mount parts', b, 0); b = B()
    for y, z, s_ in ((36, 38, 3.2), (55, 40, 2.6), (15, -53, 2.4), (-40, 21, 2.6), (50, 5, 2.4)): e = B(); e.lathe([(s_*cos(a), s_*.7*sin(a)) for a in np.linspace(0, pi/2, 6)], 'glue', n=16); b.join(e, up(y, z))
    pt('Silicone glue', b, 0, 'Dabs of silicone stop heavy parts from shaking loose.')
    for i, m in enumerate(('wyellow', 'wyellow', 'wyellow', 'wred', 'black', 'black', 'black')):
        z = 4+i*4.; c.tube(G, f'Output wire {i+1}', [((X0, -44, z), (X0-1, -44, z), (X0+8, -44, z)), ((X0+13+i % 2, -61.5, z+.6), (X0+13+i % 2, -51, z+.6), (X0+13, -63, z))], 1.3, m, 'Yellow is 12 volts, red is 5 volts and black is ground. '+ill)

def build_psu():
    materials()
    c = Comp('PSU', 'ATX power supply'); X, Y, Z = 43., 70., 75.
    c.group('Fan side', (120, 0, 0), .0, .5); f = c.groups['Fan side']; c.group('Fan', (72, 0, 0), .1, .6); c.groups['Fan'].rotation_euler = (0, 0, radians(90)); c.group('Housing', (-110, 0, 0), .2, .8); c.group('Rear face', (0, 80, 0), .15, .75); c.group('Mains inlet', (-34, 150, 0), .0, .6); c.group('Power switch', (52, 150, 0), .0, .6); c.group('Modular sockets', (0, -90, 0), .1, .7); c.group('Electronics', (0, 0, 0))
    # housing: a folded steel tray, open on the fan side
    b = B(); b.prism(outline(rrect(-X, -Z, X+20, Z, 1.6), 1.2).intersection(rect(-X-1, -Z-1, X-1.4, Z+1)), -Y, Y-1.2, 'white'); c.part('Housing', 'Steel housing', b, 0, 'Folded steel shell. It also shields the rest of the PC from electrical noise.')
    b = B(); b.prism(rrect(-52, -34, 52, 34, 2), -X, -X-.2, 'psulabel', 'x'); c.part('Housing', 'Rating label', b, 0, 'Example label with the standard ATX voltages. The maximum currents are left open, because the exact model is not known.')
    # fan side
    sq = rect(-Y, -Z, Y-1.2, Z); hole = circ(0, 0, 62, 96); cs = [(s*52.5, t*52.5) for s in (-1, 1) for t in (-1, 1)]
    b = B(); b.prism(sq.difference(hole).difference(unary_union([circ(y, z, 2, 16) for y, z in cs])), X-1.2, X, 'white', 'x'); c.part('Fan side', 'Fan side panel', b, 0, 'Faces the mesh panel of the case, so the supply breathes cool outside air.')
    b = B(); g = B()                                  # round wire rings, open in the middle so the infinity mirror stays visible
    for r in (24, 33, 42, 51, 60): g.lathe([(r+.8*cos(a*pi/4), .8*sin(a*pi/4)) for a in range(9)], 'nickel', n=96)
    b.join(g, Matrix(((0, 1, 0, X+2.1), (-1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))))
    for k in range(4): e = B(); e.cyl((0, 24, 0), .8, 47, 'nickel', 'y', 12); b.join(e, Matrix.Translation((X+.8, 0, 0)) @ Matrix.Rotation(pi/4+k*pi/2, 4, 'X'))
    for y, z in cs: b.prism(circ(y, z, 3.6, 24), X, X+1, 'nickel', 'x')
    c.part('Fan side', 'Chrome fan guard', b, 0, 'Keeps cables and fingers out of the blades.'); b = B()
    for y, z in cs: screw(b, X+1, y, z, 3, 'steel', 'x', 1)
    c.part('Fan side', 'Fan screws', b, 0)
    # the fan itself is a linked copy of the infinity fan and is added in build.py
    # rear face: mains inlet and switch at the bottom, honeycomb above
    face = rrect(-X, -Z, X, Z, 1.6); IN = (-10, -44); SW = (21, -44); inl = cham(IN[0]-14, IN[1]-11, IN[0]+14, IN[1]+11, 3.5); swh = rect(SW[0]-7, SW[1]-11, SW[0]+7, SW[1]+11); hx = hexgrid(rect(-33, -27, 33, 62), 2.9, 1.1); sc = [(-30.2, 69), (30.2, 69), (-30.2, -69), (30.2, -69)]
    b = B(); b.prism(face.difference(unary_union([hx, inl, swh])), Y-1.2, Y, 'white'); c.part('Rear face', 'Rear face', b, 0, 'The honeycomb lets the warm air out. Every opening is real geometry.')
    b = B(); ear = unary_union([inl.buffer(2.2, join_style=2), poly([(IN[0]-24, IN[1]-4), (IN[0]-24, IN[1]+4), (IN[0]-14, IN[1]+12), (IN[0]+14, IN[1]+12), (IN[0]+14, IN[1]-12), (IN[0]-14, IN[1]-12)])]).intersection(rect(-34, -70, SW[0]-9.6, 0)); cav = cham(IN[0]-12, IN[1]-8.5, IN[0]+12, IN[1]+8.5, 3.5)
    b.prism(ear.difference(cav), Y, Y+2.2, 'black'); b.prism(outline(inl, 1.4), Y-20, Y, 'black'); b.prism(inl, Y-21, Y-19, 'black'); c.part('Mains inlet', 'Inlet socket', b, .4, 'Standard IEC C14 socket for the wall cable.')
    b = B()
    for x, z in ((-7, -1.5), (0, 3), (7, -1.5)): b.box(IN[0]+x-1, IN[0]+x+1, Y-19, Y-3, IN[1]+z-2.4, IN[1]+z+2.4, 'nickel')
    c.part('Mains inlet', 'Inlet pins', b, .2, 'Live, neutral and earth.')
    for i, (x, m) in enumerate(((-7, 'wbrown'), (0, 'wgreen'), (7, 'wblue'))):
        z = IN[1]+(3 if i == 1 else -1.5); c.tube('Mains inlet', ('Live wire', 'Earth wire', 'Neutral wire')[i], [((IN[0]+x, Y-20, z), (IN[0]+x, Y-14, z), (IN[0]+x, Y-29, z)), ((-20, 45, -42+i*4), (-8, 45, -42+i*4), (-24, 45, -42+i*4))], 1.35, m, ('Brown carries the live side.', 'Green carries earth, for safety.', 'Blue is neutral.')[i])
    b = B(); b.box(-26, -18, 42, 48, -45, -31, 'slot'); c.part('Mains inlet', 'Inlet plug', b, .5, 'Clips onto the board.')
    b = B(); b.prism(outline(swh.buffer(1.8, join_style=2), 2.6), Y, Y+1.8, 'black'); b.prism(swh, Y-14, Y-1.2, 'black'); c.part('Power switch', 'Switch frame', b, .3); b = B(); k = B()
    k.prism(poly([(Y-1, -10), (Y+1.2, -10), (Y+1.6, 0), (Y+4.4, 10), (Y-1, 10)]), SW[0]-6, SW[0]+6, 'rocker', 'x'); b.join(k, Matrix.Translation((0, 0, SW[1]))); c.part('Power switch', 'Rocker', b, .3, 'Cuts the mains completely. Turn it off before opening a PC.')
    b = B(); b.prism(line([(SW[0], SW[1]+3.2), (SW[0], SW[1]+7.6)], 1.1), Y+2.2, Y+4.2, 'silk'); b.prism(circ(SW[0], SW[1]-5, 2.5, 28).difference(circ(SW[0], SW[1]-5, 1.6, 28)), Y+1, Y+1.75, 'silk'); c.part('Power switch', 'Switch marks', b, 0)
    # modular panel on the inside end
    sock = [(-16, 52, 13, 5), (14, 52, 6, 4), (-18, 27, 4, 4), (8, 27, 4, 4), (-18, 4, 4, 4), (8, 4, 4, 4), (-18, -19, 6, 3), (10, -19, 6, 3), (-18, -42, 6, 3), (10, -42, 6, 3)]
    sock = [(-14, 56, 12, 2), (-22, 38, 4, 2), (4, 38, 4, 2), (-22, 20, 4, 2), (4, 20, 4, 2), (-9, 2, 8, 2), (-22, -16, 6, 1), (8, -16, 6, 1), (-22, -34, 6, 1), (8, -34, 6, 1)]; R_ = []
    for x, z, nx, nz in sock: w = nx*4.2+2.4; R_.append((max(-37, min(x-6, 37-w)), z-5.5, w, 11, nx, nz))
    b = B(); b.prism(face.difference(unary_union([rect(x, z, x+w, z+h) for x, z, w, h, _, _ in R_])), -Y, -Y+1.2, 'white'); c.part('Modular sockets', 'Socket panel', b, 0, 'Detachable cables plug in here, so only the ones you need go in the case.')
    b = B(); g = B()
    for x, z, w, h, nx, nz in R_:
        r = rect(x, z, x+w, z+h); b.prism(outline(r, 1), -Y-3, -Y+12, 'black'); b.prism(r, -Y+9, -Y+12, 'black')
        for i in range(nx):
            for j in range(2): cx, cz = x+2.4+i*4.2+1, z+3+j*5; b.prism(outline(rrect(cx-1.9, cz-1.9, cx+1.9, cz+1.9, .5), .55), -Y-2, -Y+9, 'black'); g.box(cx-.5, cx+.5, -Y+1, -Y+9, cz-.5, cz+.5, 'gold')
    e = B(); e.prism(rrect(-39, -42, 39, 66, 1), -Y+12, -Y+13.6, 'pcbk')
    for x, z, w, h, nx, nz in R_:
        for i in range(nx):
            for j in range(2): e.cyl((x+3.4+i*4.2, -Y+13.6, z+3+j*5), 1.1, 1, 'solder', 'y', 8, .45)
    c.part('Modular sockets', 'Socket board', e, 0, 'A small board that joins every socket to the main outputs.')
    c.part('Modular sockets', 'Sockets', b, 0, 'Wide ones feed the motherboard, processor and graphics card. Slim ones feed drives.'); c.part('Modular sockets', 'Socket pins', g, 0)
    electronics(c)
    return c
