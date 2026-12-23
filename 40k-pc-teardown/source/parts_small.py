"""Materials, plus RAM, infinity fan and AIO cooler."""
from lib import *

def materials(ref):
    mat('white', 'White powder coat', (226, 228, 231), 0, .36, coat=.25)
    mat('white2', 'White moulded plastic', (224, 225, 229), 0, .3, coat=.3)
    mat('pad', 'White pad', (222, 224, 228), 0, .55)
    mat('ridge', 'Silver edge line', (216, 218, 222), 1, .2); mat('cav', 'Connector cavity', (92, 95, 102), 0, .55)
    bw = img('brushed_white', brushed((232, 233, 236), .03)); bs = img('brushed_silver', brushed((212, 213, 216), .045, 5))
    mat('brush', 'Brushed white aluminium', (232, 233, 236), .88, .27, tex=bw, uv=boxuv(90))
    mat('silver', 'Brushed silver inlay', (212, 213, 216), 1, .2, tex=bs, uv=boxuv(60))
    mat('steel', 'Polished steel', (222, 222, 221), 1, .16); mat('nickel', 'Chrome plate', (216, 216, 217), 1, .09)
    mat('fin', 'Aluminium fins', (214, 216, 221), 1, .22); mat('radfin', 'Radiator fins', (208, 211, 217), 1, .28)
    mat('copper', 'Copper', (226, 146, 108), 1, .17); mat('gold', 'Gold contacts', (236, 188, 92), 1, .2)
    mat('black', 'Black plastic', (16, 16, 18), 0, .5); mat('dark', 'Dark recess', (34, 35, 39), 0, .7)
    mat('chip', 'IC package', (30, 31, 34), 0, .42); mat('pcbk', 'Black PCB', (20, 21, 24), .05, .4)
    mat('ceramic', 'Ceramic capacitor', (168, 140, 108), 0, .5); mat('grey', 'Satin silver', (186, 188, 192), 1, .26)
    mat('slot', 'White connector plastic', (228, 229, 231), 0, .5); mat('usb', 'USB blue', (30, 92, 206), 0, .4)
    mat('silk', 'Silkscreen grey', (150, 153, 158), 0, .6); mat('gloss', 'Black glass', (8, 8, 10), 0, .05, coat=1.)
    mat('glass', 'Tempered glass', (150, 165, 175), 0, .02, alpha=.07); mat('glassedge', 'Glass edge', (186, 203, 203), 0, .08)
    # RGB gradient, left cyan to right magenta, as in the reference shots
    g = img('rgb_gradient', grad(np.linspace(0, 1, 256)[None].repeat(8, 0)))
    pale = img('rgb_gradient_pale', grad(np.linspace(0, 1, 256)[None].repeat(8, 0))*.42+255*.58*np.array([.93, .95, 1.]))
    # blades glow white-hot at the hub and fall off to cyan (left) and pink (right), as in the assembled photos
    n = 512; y, x = np.mgrid[0:n, 0:n]/(n-1)*104-52; rr = np.hypot(x, y); w = np.exp(-((rr-17)/15.)**2)[..., None]*.95; q = np.clip((x+34)/68, 0, 1)[..., None]; q = q*q*(3-2*q); fg = np.array([86, 170, 255.])*(1-q)+np.array([255, 92, 208.])*q
    fan = img('fan_glow', fg*(1-w)*.92+255*w+(1-w)*18)
    mat('rgbram', 'RAM light bar', (150, 140, 255), 0, .25, coat=.4, emit=.9, tex=g, etex=g, uv=planar(-68, 68, -5, 60))
    mat('rgbfan', 'Fan light track', (150, 140, 255), 0, .3, emit=1.0, tex=g, etex=g, uv=planar(-61, 61, -61, 61))
    mat('blade', 'Frosted fan blade', (200, 200, 240), 0, .35, emit=.6, tex=fan, etex=fan, alpha=.9, uv=planar(-52, 52, -52, 52))
    # infinity-mirror graphics
    N = 40
    cshape = lambda k: [(.5+(.43-k)*cos(2*pi*i/N), .5+(.43-k)*sin(2*pi*i/N)) for i in range(N)]
    mat('infhub', 'Infinity mirror hub', (20, 20, 24), 0, .08, coat=1, emit=1.0, tex=infinity('infinity_hub', cshape, 512, 512, shrink=.022, lw=14), etex=IMG['infinity_hub'], uv=planar(-17, 17, -17, 17))
    mat('infpump', 'Infinity mirror pump', (20, 20, 24), 0, .05, coat=1, emit=1.1, tex=infinity('infinity_pump', lambda k: [(.5+(.42-k)*cos(2*pi*i/N), .5+(.42-k)*sin(2*pi*i/N)) for i in range(N)], 512, 512, layers=5, shrink=.018, lw=20), etex=IMG['infinity_pump'], uv=planar(-34, 34, -34, 34))
    # side windows of the fan: long axis 88 mm, stepped outline on three sides and a plain rectangle on the right
    def step(k):
        a, b, c, e = .02+k*.42, .06+k*1.5, .1, .24+k*1.1
        return [(a, e), (.10+k*.3, e), (.14+k*.3, b), (.86-k*.3, b), (.90-k*.3, e), (1-a, e), (1-a, 1-e), (.90-k*.3, 1-e), (.86-k*.3, 1-b), (.14+k*.3, 1-b), (.10+k*.3, 1-e), (a, 1-e)]
    box4 = lambda k: [(.02+k*.42, .08+k*1.4), (.98-k*.42, .08+k*1.4), (.98-k*.42, .92-k*1.4), (.02+k*.42, .92-k*1.4)]
    mat('infstep', 'Infinity mirror side, stepped', (20, 20, 24), 0, .08, coat=1, emit=1.0, tex=infinity('infinity_side_stepped', step, 1024, 176, layers=7, lw=11), etex=IMG['infinity_side_stepped'])
    mat('infrect', 'Infinity mirror side, plain', (20, 20, 24), 0, .08, coat=1, emit=1.0, tex=infinity('infinity_side_plain', box4, 1024, 176, layers=7, lw=11), etex=IMG['infinity_side_plain'])
    # braided sleeve
    n = 256; y, x = np.mgrid[0:n, 0:n]/n*8*2*pi; w = 204+34*np.sin(x+y)*np.sin(x-y)+6*np.sin(2*x)
    mat('lettering', 'Pump lettering', (250, 235, 250), 0, .4, emit=.9)
    mat('sleeve', 'Braided sleeve', (226, 227, 230), 0, .62, tex=img('braid', np.dstack([w, w, w+3])))
    # filter mesh with alpha holes (4.2 mm pitch hex pattern)
    q = 512; im = Image.new('L', (q*2, int(q*2)), 255); d = ImageDraw.Draw(im); p = q*2/8; h = q*2/9.2376
    for j in range(-1, 12):
        for i in range(-1, 10):
            cx, cy = (i+(j % 2)*.5)*p, j*q*2/10; r = p*.36; d.ellipse([cx-r, cy-r*.93, cx+r, cy+r*.93], fill=0)
    a = im.resize((q, q), Image.LANCZOS)
    mat('mesh', 'Filter mesh', (236, 237, 240), 0, .5, tex=img('filter_mesh', Image.merge('RGBA', [Image.new('L', (q, q), v) for v in (236, 237, 240)]+[a])), cut=True, uv=boxuv(8*3.3))
    # motherboard textures
    from premium import art, WHITE
    m = lambda x, y: ((x-524)*244/668, (528-y)*244/668); L = lambda *p: [m(*a) for a in p]
    bus = [(L((612, 300+i*44), (650, 300+i*44), (676, 290+i*52)), 16, .75) for i in range(5)]+[(L((480+i*34, 470), (480+i*34, 520), (420+i*40, 560), (400+i*46, 604)), 14, .8) for i in range(4)]+[(L((640, 560), (610, 640), (600, 780), (560, 880)), 18, .8), (L((780, 380), (806, 420), (806, 560), (770, 640)), 12, .8), (L((840, 660), (800, 700), (760, 700)), 12, .8), (L((210, 640), (250, 690), (250, 780)), 8, .9)]
    im = art(-122, -152.5, 122, 152.5, WHITE, 4, 8, bus, [L((330, 215), (440, 215), (440, 530), (330, 530)), L((196, 780), (290, 780), (290, 942), (196, 942)), L((660, 120), (852, 120), (852, 150), (660, 150)), L((620, 610), (820, 610), (820, 810), (620, 810))], [(*m(566, 480), 2.4, 'CPU SOCKET'), (*m(690, 576), 1.7, 'DDR5'), (*m(300, 640), 1.8, 'PCIE x16'), (*m(206, 944), 1.7, 'AUDIO')], 200, 170)
    mat('pcbw', 'White motherboard PCB', (226, 229, 232), 0, .38, tex=img('pcb_white', im), uv=planar(-122, 122, -152.5, 152.5)); mat('pcbedge', 'PCB edge', (196, 196, 172), 0, .5)
    back = Image.open(os.path.join(ref, '04_white_atx_motherboard', '03_back.png')).convert('RGBA'); bb = back.getchannel('A').point(lambda v: 255*(v > 128))
    back = back.crop((221, 109, 889, 948)).convert('RGB').resize((1024, 1280), Image.LANCZOS)
    mat('pcbback', 'Motherboard rear (from reference photo)', (226, 229, 232), 0, .42, tex=img('mobo_back_photo', back), uv=lambda p, n: ((122-p[0])/244, (p[2]+152.5)/305))
    # LGA contact field, GPU die decoupling field
    n = 256; y, x = np.mgrid[0:n, 0:n]; g2 = 70+150*(((x+(y//4 % 2)*3) % 6 < 3)*(y % 4 < 3)); g2 = np.where(abs(y-128) < 3, 60, g2)
    mat('lga', 'Socket contacts', (110, 106, 100), .6, .4, tex=img('lga_contacts', np.dstack([g2, g2*.84, g2*.56])), uv=planar(-15+4, 26, 20, 70))
    im = Image.new('RGB', (512, 512), (26, 24, 24)); d = ImageDraw.Draw(im)
    for j in range(40):
        for i in range(40):
            c = random.choice([(150, 112, 74), (124, 96, 70), (60, 56, 54), (176, 140, 96)]); d.rectangle([i*12.8+2, j*12.8+2, i*12.8+9, j*12.8+7], fill=c)
    for cx, cy in ((150, 160), (340, 160), (150, 340), (340, 340)): d.rectangle([cx-52, cy-62, cx+52, cy+62], fill=(30, 34, 42), outline=(120, 100, 74), width=3)
    mat('caps', 'GPU rear capacitor field', (120, 96, 70), .2, .5, tex=img('gpu_cap_field', im), uv=lambda p, n: (p[0]/30+.5, p[2]/30+.5))
    gg = img('rgb_strip', grad(np.linspace(0, 1, 256)[:, None].repeat(8, 1)))
    mat('rgbstrip', 'IO cover light strip', (150, 140, 255), 0, .3, emit=1.1, tex=gg, etex=gg, uv=planar(-130, -80, 10, 145))

# ================================================================= RAM
def build_ram():
    c = Comp('RAM', 'DDR5 RGB memory'); T = lambda p, f=1: tr(p, 511.5, 511, 133/923, f)
    c.group('RGB diffuser', (0, 0, 34), .0, .45); c.group('Front heat spreader', (0, -46, 0), .25, .8); c.group('Rear heat spreader', (0, 46, 0), .25, .8); c.group('Circuit board', (0, 0, 0))
    bar = poly(T([(50, 434), (52, 389), (210, 373), (515, 385), (808, 373), (973, 391), (973, 434), (964, 434), (964, 401), (805, 401), (770, 422), (258, 422), (225, 401), (62, 401), (62, 434)]))
    b = B(); b.prism(bar, -3.6, 3.6, 'rgbram'); 
    inner = poly(T([(75, 401), (225, 401), (258, 422), (770, 422), (805, 401), (950, 401), (950, 440), (75, 440)])); b.prism(inner, -1.1, 1.1, 'rgbram')
    c.part('RGB diffuser', 'Light bar', b, 1.5, 'Frosted light pipe. It clips over the top of the board and spreads the RGB LEDs along the edge.', seg=2)
    sil = [(62, 403), (225, 403), (258, 424), (770, 424), (805, 403), (964, 403), (964, 435), (972, 435), (970, 466), (940, 490), (938, 617), (88, 617), (86, 490), (54, 466), (50, 435), (62, 435)]
    silver = [[(188, 406), (222, 406), (312, 468), (290, 470)], [(86, 490), (246, 490), (326, 541), (342, 542), (318, 542), (240, 495), (86, 495)], [(350, 487), (552, 487), (600, 437), (868, 437), (888, 420), (905, 418), (935, 404), (903, 431), (876, 442), (608, 450), (556, 493), (362, 493)],
              [(417, 538), (446, 538), (520, 589), (775, 589), (775, 594), (508, 595)], [(770, 588), (872, 583), (936, 508), (936, 517), (882, 592), (770, 594)], [(100, 575), (138, 604), (128, 604), (100, 584)], [(246, 494), (290, 494), (342, 541), (320, 542)]]
    ridge = [[(92, 414), (128, 414), (160, 444), (204, 444)], [(262, 416), (330, 470), (548, 470), (596, 426)], [(56, 478), (300, 478), (490, 616)], [(330, 487), (512, 600), (850, 600), (936, 530)], [(100, 508), (100, 575)], [(138, 604), (270, 604), (294, 617)], [(888, 604), (920, 566), (922, 606), (888, 604)], [(250, 424), (470, 580)]]
    for side, sg in (('Front', -1), ('Rear', 1)):
        f = 1 if sg < 0 else -1; b = B(); b.prism(poly(T(sil, f)), sg*2.3, sg*3.8, 'white')
        lip = poly(T([(50, 436), (973, 436), (970, 466), (54, 466)], f)); 
        for u in ((50, 64), (958, 973)): b.prism(poly(T([(u[0], 436), (u[1], 436), (u[1], 468), (u[0], 468)], f)), sg*.25, sg*3.5, 'white')
        c.part(side+' heat spreader', side+' plate', b, .35, 'Pressed aluminium. It draws heat out of the memory chips through a thermal pad.')
        d = B()
        d.prism(unary_union([poly(T(s, f)).buffer(.01) for s in silver]), sg*3.78, sg*3.95, 'silver')
        c.part(side+' heat spreader', side+' silver inlays', d, 0, 'Machined accent lines.')
        d = B()
        for s in ridge: d.prism(line(T(s, f), .55), sg*3.8, sg*4.0, 'ridge')
        c.part(side+' heat spreader', side+' ridge lines', d, 0)
        p = B(); p.box(-58, 58, *sorted((sg*1.75, sg*2.3)), -8, 6, 'pad'); c.part(side+' heat spreader', side+' thermal pad', p, 0, 'Soft pad that fills the gap between chips and metal.')
    pcb = poly(T([(64, 428), (960, 428), (960, 533), (948, 533), (948, 550), (960, 550), (960, 578), (948, 578), (948, 594), (960, 594), (960, 650), (510, 650), (510, 632), (505, 626), (500, 632), (500, 650), (64, 650), (64, 594), (77, 594), (77, 578), (64, 578), (64, 550), (77, 550), (77, 533), (64, 533)]))
    pcb = pcb.difference(unary_union([circ(*T([(76, 632)])[0], .9, 16), circ(*T([(947, 632)])[0], .9, 16)]))
    b = B(); b.prism(pcb, -.6, .6, 'pcbk'); c.part('Circuit board', 'Board', b, 0, 'Eight-layer board that carries the memory chips.')
    g = B()
    for y0, y1 in ((-.66, -.6), (.6, .66)):
        for a, z, n in ((85, 481, 72), (515, 938, 76)):
            for i in range(n):
                x = a+(z-a)*(i+.5)/n; x0, x1 = T([(x-1.9, 0), (x+1.9, 0)]); z0, z1 = T([(0, 648), (0, 634)]); g.box(x0[0], x1[0], y0, y1, z0[1], z1[1], 'gold')
    c.part('Circuit board', 'Gold contacts', g, 0, 'The edge contacts that plug into the DIMM slot. DDR5 uses 288.')
    d, k = B(), B()
    for sg in (-1, 1):
        for i in range(8):
            x = (-50.5, -38, -25.5, -13, 13, 25.5, 38, 50.5)[i]; d.box(x-5, x+5, *sorted((sg*.6, sg*1.7)), -7.5, 5, 'chip')
            for j in range(5): k.box(x-4.5+j*2, x-3.6+j*2, *sorted((sg*.6, sg*1.05)), -10.6, -9.9, 'ceramic')
    c.part('Circuit board', 'DRAM chips', d, .15, 'The memory itself. Each package holds stacked DDR5 dies. The layout under the heat spreader is illustrative.')
    k.box(-4, 4, -1.5, -.6, -6, 2, 'chip'); k.box(-3, -1, -1.2, -.6, 4, 6, 'grey'); k.box(1, 3, -1.2, -.6, 4, 6, 'grey')
    c.part('Circuit board', 'Power chip and capacitors', k, 0, 'DDR5 moved voltage regulation onto the module itself, so each stick has its own power chip.')
    l = B()
    for i in range(10): x = -56+i*12.4; l.box(x-1.4, x+1.4, -1.3, -.6, 8.2, 9.8, 'white2')
    c.part('Circuit board', 'RGB LEDs', l, .2, 'Individually addressable LEDs that light the diffuser.')
    return c

# ================================================================= 120 mm infinity fan
def sidewin(stepped):
    if stepped: return poly([(-44, -4.2), (-35, -4.2), (-32, -7.2), (32, -7.2), (35, -4.2), (44, -4.2), (44, 4.2), (35, 4.2), (32, 7.2), (-32, 7.2), (-35, 4.2), (-44, 4.2)])
    return rect(-46, -7.4, 46, 7.4)
def build_fan():
    c = Comp('FAN', '120 mm infinity fan')
    c.group('Front frame', (0, -78, 0), .2, .7); c.group('Impeller', (0, -30, 0), .45, .95); c.group('Hub mirror', (0, -128, 0), .0, .5); c.group('Rear frame', (0, 48, 0), .3, .8); c.group('Side mirrors', (0, 0, 0))
    bore = circ(0, 0, 51.4, 96); body = squircle(60).difference(bore); padc = poly([(36, 60), (55, 60), (60, 55), (60, 36), (46, 30), (30, 46)])
    pads = [affinity.scale(padc, sx, sz, origin=(0, 0)) for sx in (1, -1) for sz in (1, -1)]; holes = unary_union([circ(sx*52.5, sz*52.5, 2.3, 20) for sx in (1, -1) for sz in (1, -1)])
    for g, y0, y1, sg in (('Front frame', -12.5, -.05, -1), ('Rear frame', .05, 12.5, 1)):
        b = B(); b.prism(body.difference(holes), y0+(.7 if sg < 0 else 0), y1-(.7 if sg > 0 else 0), 'white2')
        for p in pads: b.prism(p.difference(holes).difference(bore), y0 if sg < 0 else y0+.2, y1 if sg > 0 else y1-.2, 'white2')
        ch = unary_union([rect(-47, -59.3, 47, 59.3), rect(-59.3, -47, 59.3, 47)]).difference(body.buffer(.2)).difference(bore).difference(unary_union(pads))
        b.prism(ch, *((-9.2, -.1) if sg < 0 else (.1, 9.2)), 'white2')
        c.part(g, g+' shell', b, .7, 'Half of the moulded frame. The two halves meet at the seam you can see on the side.')
        b = B(); y = y0 if sg < 0 else y1
        for p in pads: b.prism(p.buffer(-1.8, join_style=2).difference(squircle(61.5)).difference(holes.buffer(1)), y, y+sg*.5, 'pad')
        c.part(g, g+' corner pads', b, .25, 'Soft corners that keep fan vibration out of the case.')
        fy = y0+.7 if sg < 0 else y1-.7; b = B(); gaps = unary_union([line([(70*cos(radians(a)), 70*sin(radians(a))), (-70*cos(radians(a)), -70*sin(radians(a)))], 2) for a in (0, 45, 90, 135)])
        for a in (58.3, 55.8): b.prism(outline(squircle(a), 1.5).difference(gaps), fy+sg*-.3, fy+sg*.18, 'rgbfan')
        c.part(g, g+' light tracks', b, 0, 'Two light pipes run around the rim, split into eight segments.')
    b = blades(9, 17, 49.3, 26, 34, 33, -8.5, 7.5, 1.5, 'blade'); c.part('Impeller', 'Blades', b, 0, 'Nine swept, frosted blades. Hub LEDs light them from the root.', origin=(0, 0, 0), recalc=True, smooth=60)
    b = B(); b.lathe([(15, 8), (18.6, 8), (19.2, 7), (19.2, -9), (18.4, -10.2), (17.2, -10.4), (17.2, -8)][::-1], 'white2', n=64); c.part('Impeller', 'Hub', b, 0, 'Carries the blades and the ring magnet. It turns on the bearing post in the rear frame.', origin=(0, 0, 0), recalc=False)
    b = B(); b.lathe([(16.4, 7.4), (16.4, -4)][::-1], 'grey', n=48); b.lathe([(14.6, -4), (14.6, 7.4)][::-1], 'grey', n=48); c.part('Impeller', 'Ring magnet', b, 0, 'The motor coils push against this magnet to spin the impeller. Illustrative.', origin=(0, 0, 0))
    for o in c.objs[-3:]: o['spin'] = 1
    b = B(); b.cyl((0, -9.4, 0), 17.1, -1.2, 'infhub', n=64); c.part('Hub mirror', 'Infinity mirror cap', b, .2, 'A one-way mirror facing a normal mirror. LEDs between them reflect back and forth, which reads as a tunnel of light.', origin=(0, 0, 0))
    b = B(); struts = []
    for q in range(4):
        a0 = radians(90*q+62); pts = []
        for i in range(13):
            s = i/12; r = 15+(53-15)*s; a = a0-radians(62)*s**1.1; pts.append((r*cos(a), r*sin(a)))
        struts.append(line(pts, 3.4, 1, 1))
    b.prism(unary_union(struts), 8.9, 11.8, 'white2'); b.cyl((0, 8.6, 0), 18.6, 3.5, 'white2', n=64); c.part('Rear frame', 'Motor mount and struts', b, .5, 'Four curved struts hold the motor. The curve keeps blades from passing a strut all at once, which cuts noise.')
    b = B(); b.cyl((0, 12.1, 0), 17.2, .35, 'white', n=64); b.cyl((0, 12.4, 0), 3.4, .3, 'ridge', n=32); c.part('Rear frame', 'Motor label cap', b, .1)
    b = B(); b.cyl((0, -5, 0), 2.2, 14, 'steel', n=24); b.cyl((0, -1, 0), 5, 10, 'copper', n=32)
    for q in range(4):
        a = pi/2*q; e = B(); e.box(4, 13, -2, 6, -3.4, 3.4, 'copper'); e.box(12.2, 13.6, -2.4, 6.4, -6, 6, 'dark'); b.join(e, Matrix.Rotation(a, 4, 'Y'))
    c.part('Rear frame', 'Motor coils and shaft', b, .3, 'Four copper coils around the bearing. Illustrative, because the references do not show the motor.')
    b, w = B(), B()
    for nm, rot, st in (('top', 0, 1), ('left', 90, 1), ('bottom', 180, 1), ('right', -90, 0)):
        mx = Matrix.Rotation(radians(-rot), 4, 'Y') if rot else Matrix.Identity(4); e = B(); e.prism(sidewin(st), 59.2, 60.12, 'gloss', 'z'); b.join(e, mx)
        q = sidewin(st); u = B(); p = list(q.exterior.coords)[:-1]; u.add([(x, y, 60.16) for x, y in p], [range(len(p))], 'infstep' if st else 'infrect'); w.join(u, mx)
    c.part('Side mirrors', 'Side mirror glass', b, 0, 'Mirror windows on all four edges. The right edge is a plain rectangle, the others are stepped, as in the references.')
    # window UVs run along the long side of each window; left end cyan on top, magenta at the bottom for the vertical ones
    H = 7.4
    def uvs(p, n):
        h = 7.2 if n[0] < .9 else 7.4; L = 44 if n[0] < .9 else 46
        if abs(n[2]) > .9: return (p[0]+L)/(2*L), (p[1]+h)/(2*h)
        return (L-p[2])/(2*L), (p[1]+h)/(2*h)
    UVF['infstep'] = UVF['infrect'] = uvs
    c.part('Side mirrors', 'Side infinity graphic', w, 0, 'The mirrored light tunnel, drawn as a texture.', smooth=5)
    return c

# ================================================================= 360 mm AIO cooler
PUMP_REF = Vector((-7, -28, -165))
def barb(b, p):
    x, y, z = p; b.cyl((x, y, z), 6.6, -4, 'white2', n=6); b.cyl((x, y-4, z), 7.2, -12, 'nickel', n=32)
def build_aio():
    c = Comp('AIO', '360 mm AIO cooler')
    c.group('Radiator', (0, 40, 0), .3, .9); c.group('Radiator fans', (0, -64, 0), .1, .7); c.group('Hoses', (0, 0, 0))
    mount = empty('AIO | PUMP_MOUNT', c.col); mount.parent = c.root; mount.location = PUMP_REF*U; mount['mount'] = 1; mount['label'] = 'Pump'
    c.group('Pump glass', (0, -150, 0), .0, .5, mount); c.group('Pump shell', (0, -105, 0), .1, .6, mount); c.group('Pump motor', (0, -52, 0), .2, .7, mount); c.group('Pump base', (0, 0, 0), 0, 1, mount); c.group('Impeller', (0, 46, 0), .25, .8, mount); c.group('Cold plate', (0, 82, 0), .3, .85, mount)
    X0, X1 = -183.5, 173.5; b = B()
    b.box(-198.5, X0, -13.5, 13.5, -60, 60, 'white'); b.box(X1, 198.5, -13.5, 13.5, -60, 60, 'white'); c.part('Radiator', 'End tanks', b, 1.2, 'Coolant enters one tank, crosses the flat tubes, turns around in the far tank and comes back.')
    side = rect(X0, 54.6, X1, 60); tabs = []
    for i in range(3):
        cx = -180-5+60+120*i
        for s in (-1, 1): tabs.append(poly([(cx+s*52.5-7, 60), (cx+s*52.5-7, 48.8), (cx+s*52.5-5, 47.4), (cx+s*52.5+5, 47.4), (cx+s*52.5+7, 48.8), (cx+s*52.5+7, 60)]))
    hol = unary_union([circ(-125+120*i+s*52.5, 52.5, 1.9, 16) for i in range(3) for s in (-1, 1)]); top = unary_union([rect(X0, 57.6, X1, 60)]+tabs).difference(hol).intersection(rect(X0, 40, X1, 60)); b = B()
    for f in (1, -1):
        g = affinity.scale(top, 1, f, origin=(0, 0)); b.prism(g, -13.4, -12.2, 'white'); b.prism(g, 12.2, 13.4, 'white'); b.box(X0, X1, -13, 13, *sorted((f*58.6, f*59.8)), 'white')
    c.part('Radiator', 'Side rails and fan tabs', b, .25, 'Steel rails with the threaded tabs that the fans and the case screw into.')
    b = B(); b.box(X0-.5, X1+.5, -10, 10, -53.6, -51.8, 'fin'); ob = c.part('Radiator', 'Coolant tubes', b, .5, 'Flat tubes carry the coolant. Array modifier.', arr=(12, (0, 0, 9.58))); ob.data.materials[0] = M['white']
    n = 168; V, F = [], []; p = (X1-X0)/n
    for i in range(n+1):
        z = 3.75 if i % 2 else -3.75; V += [(X0+i*p, -9.4, z), (X0+i*p, 9.4, z)]
        if i: F.append([2*i-2, 2*i, 2*i+1, 2*i-1])
    b = B(); b.add([(x, y, z-47.9) for x, y, z in V], F, 'radfin'); c.part('Radiator', 'Folded fins', b, 0, 'Folded aluminium between the tubes gives the air something to pull heat from. Array modifier.', smooth=5, arr=(11, (0, 0, 9.58)))
    b = B(); barb(b, (186, -13.5, 28)); barb(b, (186, -13.5, -27)); b.cyl((186, -13.5, -46), 5, -3.2, 'white2', n=6); c.part('Radiator', 'Hose barbs and fill port', b, .3, 'Hot coolant in, cooled coolant out.')
    # fans
    bore = circ(0, 0, 56.6, 96); fr = cham(-60, -60, 60, 60, 5).difference(bore); corner = unary_union([cham(sx*52-8, sz*52-8, sx*52+8, sz*52+8, 3) for sx in (-1, 1) for sz in (-1, 1)]).intersection(cham(-60, -60, 60, 60, 5)).difference(bore)
    holes = unary_union([circ(sx*52.5, sz*52.5, 2.2, 16) for sx in (1, -1) for sz in (1, -1)])
    f, h, bl, st, sc, hub = B(), B(), blades(9, 19, 55, 30, 36, 36, -9, 8, 1.4, 'blade'), B(), B(), B()
    f.prism(fr.difference(holes), -12.5, -8.5, 'white2'); f.prism(fr.difference(holes), 8.5, 12.5, 'white2'); f.prism(corner.difference(holes), -8.5, 8.5, 'white2'); f.lathe([(56.6, -8.6), (56.6, 8.6), (58.4, 8.6), (58.4, -8.6)], 'white2', n=96); f.f[-96*3:] = [q[::-1] for q in f.f[-96*3:]]
    f.prism(outline(cham(-59, -59, 59, 59, 5), 1).difference(unary_union([circ(0, 0, 58.6, 64)])), -12.75, -12.5, 'ridge')
    for q in range(4):
        a0 = radians(90*q+45); st.prism(line([((16+42*i/10)*cos(a0-radians(38)*i/10), (16+42*i/10)*sin(a0-radians(38)*i/10)) for i in range(11)], 3.2, 1), 9.2, 12, 'white2')
    st.cyl((0, 8.8, 0), 19.6, 3.4, 'white2', n=48); f.join(st)
    for sx in (-1, 1):
        for sz in (-1, 1): screw(sc, sx*52.5, -12.5, sz*52.5, 3)
    hub.lathe([(0.01, -11.2), (17.6, -11.2), (19.4, -10), (19.6, 8)][::-1], 'white2', n=64); hub.f = [q[::-1] for q in hub.f]
    hub.prism(outline(circ(0, 0, 9, 40), .8).union(outline(circ(0, 0, 6, 40), .7)).union(line([(-4, 1), (0, -2), (4, 2)], 1.2)), -11.4, -11.15, 'ridge')
    first = None
    for i, nm in enumerate(('A', 'B', 'C')):
        o = Vector((-125+120*i, -26.2, 0)); grp = c.groups['Radiator fans']
        if first is None:
            first = [c.part('Radiator fans', f'Fan {nm} frame', f, .5, 'Each fan pushes air through the radiator fins.', origin=(0, 0, 0)), c.part('Radiator fans', f'Fan {nm} blades', bl, 0, 'Frosted blades lit from the hub.', origin=(0, 0, 0), recalc=True, smooth=60),
                     c.part('Radiator fans', f'Fan {nm} hub', hub, 0, 'Motor hub.', origin=(0, 0, 0)), c.part('Radiator fans', f'Fan {nm} screws', sc, 0, 'Long screws go through the fan into the radiator tabs.', origin=(0, 0, 0))]
            for ob in first: ob.location = o*U; ob['spin'] = 1 if ('blades' in ob.name or 'hub' in ob.name) else 0
        else:
            for ob in first:
                n2 = ob.copy(); nn = ob['label'].replace('Fan A', 'Fan '+nm); n2.name = 'AIO '+nn; n2['label'] = nn; n2.location = o*U; c.col.objects.link(n2); c.objs.append(n2)
    # pump: y=0 is the CPU contact face, -y is up and away from the board
    b = B(); b.cyl((0, -56.5, 0), 33, -1.6, 'infpump', n=96); c.part('Pump glass', 'Infinity mirror face', b, .4, 'The lit ring on top of the pump.', origin=(0, 0, 0))
    b = B(); b.lathe([(33.2, -58.5), (35.6, -58.5), (36, -57.5), (36, -34.2), (33.2, -34.2)], 'white2', n=96); c.part('Pump shell', 'Upper shell', b, 0, 'Covers the pump motor and lights.', origin=(0, 0, 0))
    b = B(); b.cyl((0, -36, 0), 30, -14, 'dark', n=64); b.cyl((0, -50, 0), 12, -4, 'copper', n=32); b.cyl((0, -50, 0), 27, -1.2, 'pcbk', n=48)
    for i in range(14): b.box(24*cos(i*pi/7)-1.2, 24*cos(i*pi/7)+1.2, -52, -51.2, 24*sin(i*pi/7)-1.2, 24*sin(i*pi/7)+1.2, 'white2')
    c.part('Pump base', 'Pump motor and LED ring', b, .4, 'A small motor spins the impeller that moves the coolant. Illustrative inside.', origin=(0, 0, 0))
    b = B(); b.lathe([(20, -34), (36, -34), (36, -6), (33, -4), (20, -4)][::-1], 'white2', n=96); b.f = [q[::-1] for q in b.f]
    for z in (17, -17):
        b.cyl((30, -17, z), 6.8, 9, 'white2', 'x', 24); b.cyl((41, -8.5, z), 8, -13, 'white2', n=32); b.cyl((41, -21.5, z), 6.9, -3, 'white2', n=32); b.cyl((41, -24.5, z), 7.3, -11, 'nickel', n=32)
    c.part('Pump base', 'Lower shell and swivel elbows', b, .3, 'The elbows turn so the hoses can leave at any angle.')
    ear = unary_union([circ(0, 0, 35, 64)]+[line([(0, 0), (sx*24, sz*41)], 14, 1) for sx in (-1, 1) for sz in (-1, 1)]+[rect(-24, -38, 24, 38)]).difference(unary_union([circ(sx*24, sz*41, 2.4, 20) for sx in (-1, 1) for sz in (-1, 1)]+[circ(0, 0, 30, 64)]))
    b = B(); b.prism(ear, -6, -3, 'white'); c.part('Pump base', 'Mounting bracket', b, .5, 'Four ears take the spring screws that clamp the pump to the CPU.')
    b = B(); b.cyl((0, -4, 0), 32.4, 2, 'black', n=64); c.part('Cold plate', 'Gasket', b, .2, 'Seals the coolant in.', origin=(0, 0, 0))
    b = B(); b.cyl((0, -2, 0), 30.6, 2, 'copper', n=96)
    for i in range(8): a = pi/8+i*pi/4; b.cyl((26.6*cos(a), 0, 26.6*sin(a)), 1.8, .5, 'steel', n=16)
    c.part('Cold plate', 'Copper cold plate', b, .2, 'Touches the CPU. Coolant flows through fine channels on its other side.', origin=(0, 0, 0))
    # hoses, reference pose
    P = PUMP_REF; H = [([(186, -29, 28), None], [(41+P.x, P.y-35, P.z+17), None]), ([(186, -29, -27), None], [(41+P.x, P.y-35, P.z-17), None])]
    for i, ((r, _), (p, _)) in enumerate(H):
        k = i*8; pts = [(r, (r[0], r[1]+20, r[2]), (r[0], r[1]-62, r[2])), ((170-i*14, -112+k, -92-i*26), (190-i*8, -118+k, -52-i*20), (142-i*18, -104+k, -148-i*20)), (p, (p[0]+2, p[1]-46, p[2]), (p[0], p[1]+10, p[2]))]
        c.tube('Hoses', f'Hose {i+1}', pts, 6.1, 'sleeve', 'Braided rubber hose.')
    b = B(); q = unary_union([circ(0, 9, 7.6, 32), circ(0, -9, 7.6, 32)]).convex_hull; b.prism(q.difference(circ(0, 9, 6.2, 32)).difference(circ(0, -9, 6.2, 32)), -4, 4, 'white2'); ob = c.part('Hoses', 'Hose clip', b, .4, 'Keeps the two hoses together.', origin=(0, 0, 0)); ob['clip'] = 1
    return c
