"""Gaming-desk room, laid out from the lifestyle photo. Units here are centimetres (= Blender units).
The PC stands at the origin on the plinth (Z = 0). The camera looks along +Y from 234 cm away; positions were solved from the photo."""
from lib import *

CAM_D, CAM_Z = 234.0, 55.0
def px(x, y, d):
    """photo pixel (1600 px square) at depth d behind the PC -> X, Z in centimetres"""
    k = (CAM_D+d)/3206; return (x-617)*k, CAM_Z-(y-730)*k

def wallpaper(W=1600, H=920):
    """abstract folded ribbons, drawn from scratch in the spirit of the photo"""
    S = 2; im = Image.new('RGB', (W*S, H*S), (10, 14, 44))
    def G(cols, vert=True):
        t = np.linspace(0, 1, 256); xs = np.linspace(0, 1, len(cols)); a = np.dstack([np.interp(t, xs, [c[k] for c in cols]) for k in range(3)]).astype('uint8')
        g = Image.fromarray(a); return g.rotate(90, expand=True).transpose(Image.FLIP_TOP_BOTTOM) if vert else g
    CY = [(20, 60, 235), (40, 190, 250), (120, 235, 235), (255, 170, 190)]; OR = [(255, 130, 10), (255, 60, 20), (240, 20, 50)]; PK = [(250, 130, 255), (220, 60, 220), (120, 20, 140)]; BL = [(20, 50, 160), (10, 10, 240), (30, 60, 255)]; PU = [(240, 110, 255), (150, 70, 255), (40, 20, 210)]; TE = [(20, 60, 120), (30, 140, 190), (140, 180, 200), (120, 40, 90)]
    def put(fn, cols, bb, vert=True):
        m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m); fn(d); x0, y0, x1, y1 = [int(v*S) for v in bb]; g = Image.new('RGB', im.size); g.paste(G(cols, vert).resize((x1-x0, y1-y0)), (x0, y0)); im.paste(g, (0, 0), m)
    sc = lambda p: [(a*S, b*S) for a, b in p]
    ell = lambda b: lambda d: d.ellipse([v*S for v in b], fill=255)
    def ribbon(x, y, w, h, bend, cols, flip=1):
        n = 30; L = [(x+bend*sin(t/n*pi/2)*flip, y+h*t/n) for t in range(n+1)]; R = [(a+w, b) for a, b in L][::-1]; put(lambda d: d.polygon(sc(L+R), fill=255), cols, (min(p[0] for p in L+R), y, max(p[0] for p in L+R)+1, y+h))
    ribbon(-60, 0, 330, 150, 80, CY); ribbon(300, 0, 210, 150, 110, OR); ribbon(500, 0, 150, 150, 90, PK); ribbon(640, 0, 210, 150, 110, OR); ribbon(840, 0, 150, 150, 100, PK); ribbon(1000, 0, 330, 150, 90, CY[1:]); put(ell((1240, 60, 1460, 220)), PK[::-1], (1240, 60, 1460, 220)); ribbon(1400, 0, 200, 150, 60, TE)
    put(ell((-90, 150, 190, 420)), OR[::-1], (-90, 150, 190, 420)); put(ell((0, 280, 330, 640)), PK, (0, 280, 330, 640)); put(ell((40, 480, 200, 640)), OR, (40, 480, 200, 640))
    put(lambda d: d.pieslice([v*S for v in (330, 150, 640, 460)], 180, 360, fill=255), BL, (330, 150, 640, 310)); put(lambda d: d.polygon(sc([(330, 300), (640, 300), (700, 420), (820, 430), (820, 610), (290, 610), (310, 480)]), fill=255), BL, (290, 300, 820, 610)); ribbon(180, 150, 190, 160, -40, CY[:3], -1)
    put(ell((960, 160, 1260, 530)), PK[1:], (960, 160, 1260, 530)); ribbon(1190, 150, 210, 260, 60, [(20, 60, 200), (40, 170, 240)]); put(lambda d: d.polygon(sc([(610, 420)]+[(610+90*sin(t/20*pi/2)+t*2, 420-270*t/20) for t in range(21)]+[(1190, 150)]+[(1190-300*sin(t/20*pi/2), 150+270*t/20) for t in range(21)]), fill=255), OR, (610, 150, 1190, 420), False)
    put(ell((840, 420, 1170, 830)), TE, (840, 420, 1170, 830)); put(ell((1210, 350, 1660, 830)), PU, (1210, 350, 1660, 830)); put(ell((1370, 600, 1500, 800)), [(40, 210, 235), (10, 14, 44), (10, 14, 44)], (1370, 600, 1500, 800)); put(ell((1450, 170, 1700, 390)), [(255, 170, 190), (140, 235, 235), (40, 170, 240)], (1450, 170, 1700, 390))
    ribbon(400, 530, 160, 290, 120, CY); ribbon(730, 530, 160, 290, 120, CY); put(lambda d: d.polygon(sc([(0, 640), (120, 650), (460, 820), (0, 820)]), fill=255), PK, (0, 640, 460, 820)); ribbon(960, 780, 260, 40, 60, CY[:3])
    ribbon(-40, 820, 220, 110, 60, CY[::-1]); ribbon(240, 820, 190, 110, 30, OR[::-1]); ribbon(430, 820, 170, 110, -40, PK[::-1]); ribbon(560, 820, 210, 110, 80, OR); ribbon(760, 820, 170, 110, 60, PK); ribbon(930, 820, 220, 110, 60, PU[::-1]); ribbon(1130, 820, 200, 110, -50, TE); ribbon(1300, 820, 320, 110, 40, OR)
    return im.resize((W, H), Image.LANCZOS)

def circuit(seed, W=700, H=760):
    """neon hardware drawing for the pegboard modules, emission only"""
    r = random.Random(seed); im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im); PK, CY, BL = (255, 70, 210), (60, 225, 255), (90, 120, 255)
    cx, cy = W*.42, H*.56
    for rad, c, w in ((150, CY, 9), (128, (20, 80, 120), 4), (92, CY, 6), (60, PK, 4), (30, BL, 5)): d.ellipse([cx-rad, cy-rad, cx+rad, cy+rad], outline=c, width=w)
    o = [(cx-215, cy-110), (cx-130, cy-205), (cx+130, cy-205), (cx+215, cy-110), (cx+215, cy+110), (cx+130, cy+205), (cx-130, cy+205), (cx-215, cy+110)]
    for a, b, c in ((0, 1, PK), (1, 2, PK), (3, 4, CY), (4, 5, CY), (5, 6, CY), (7, 0, BL)): d.line([o[a], o[b]], fill=c, width=10)
    d.line([(20, 60), (W*.6, 60), (W*.72, 130), (W*.45, 250)], fill=PK, width=10); d.line([(20, 84), (W*.4, 84)], fill=(255, 190, 240), width=5)
    for i in range(6): y = cy-120+i*46; d.line([(W-90, y), (W-90, y+30)], fill=CY if i % 2 else (40, 120, 200), width=8)
    for i in range(18): x, y = r.randint(10, W-60), r.randint(10, H-10); d.line([(x, y), (x+r.randint(12, 50), y)], fill=r.choice([PK, CY, BL, (40, 60, 110)]), width=r.choice([2, 3, 4]))
    d.line([(60, H-40), (W-80, H-40)], fill=PK, width=8); return Image.blend(im, im.filter(ImageFilter.GaussianBlur(14)), .35)

def build(PC, pc_root):
    S = bpy.data.scenes.new('07 Gaming desk setup'); setup_scene(S); col = bpy.data.collections.new('Gaming room'); S.collection.children.link(col)
    m = lambda k, n, c, me=0., r=.5, **q: mat('rm_'+k, 'Room '+n, c, me, r, **q)
    m('wall', 'wall paint', (150, 152, 172), 0, .62); m('desk', 'desk top', (70, 70, 80), .35, .26); m('black', 'black plastic', (17, 17, 21), 0, .42); m('floor', 'dark floor', (24, 25, 36), 0, .35); m('plinth', 'plinth', (138, 139, 150), .15, .3)
    m('white', 'white shell', (236, 237, 241), 0, .32, coat=.2); m('alu', 'aluminium', (222, 223, 227), 1, .24); m('leather', 'chair leather', (24, 24, 29), 0, .34); m('seam', 'panel seam', (30, 30, 44), 0, .7); m('smoke', 'smoked glass', (9, 10, 15), 0, .06, coat=1.)
    for k, c, e in (('pink', (255, 60, 190), 9.), ('blue', (50, 150, 255), 9.), ('cyan', (70, 215, 255), 6.), ('pipeb', (40, 150, 255), .5), ('pipep', (255, 60, 150), .5), ('red', (255, 60, 70), 4.)): m(k, k+' light', c, 0, .4, emit=e)
    t = np.linspace(-1, 1, 512)[None].repeat(8, 0); a = np.exp(-(t/.36)**2)[..., None]; m('line', 'LED line', (200, 200, 255), 0, .4, emit=11., tex=img('rm_led_line', np.array([255, 88, 205.])*(1-a)+np.array([70, 150, 255.])*a), etex=IMG['rm_led_line'], uv=planar(-2300, 2700, 0, 1))
    wp = img('rm_wallpaper', wallpaper()); m('screen', 'monitor picture', (10, 10, 12), 0, .25, emit=1.25, tex=wp, etex=wp)
    n1, n2 = img('rm_neon_a', circuit(3)), img('rm_neon_b', circuit(8)); m('neona', 'neon module A', (10, 10, 12), 0, .3, emit=5., tex=n1, etex=n1); m('neonb', 'neon module B', (10, 10, 12), 0, .3, emit=5., tex=n2, etex=n2)
    def ob(name, b, bevel=0., seg=3, loc=(0, 0, 0), rot=(0, 0, 0), smooth=38, uvs=None):
        me = bpy.data.meshes.new('ROOM '+name); v = np.array(b.v, float); me.from_pydata([tuple(p) for p in v], [], b.f)
        for k in b.k: me.materials.append(M[k])
        me.polygons.foreach_set('material_index', b.m); me.update(); uv = me.uv_layers.new(name='UV').data
        for p in me.polygons:
            f = (uvs or {}).get(b.k[p.material_index]) or UVF.get(b.k[p.material_index])
            if f:
                for l in p.loop_indices: q = v[me.loops[l].vertex_index]; uv[l].uv = f(q*10 if f is UVF['rm_line'] else q, p.normal)
        me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.set_sharp_from_angle(angle=radians(smooth)); o = bpy.data.objects.new('ROOM '+name, me); col.objects.link(o); o.location = loc; o.rotation_euler = [radians(a) for a in rot]; o['room'] = 1
        if bevel: q = o.modifiers.new('Bevel', 'BEVEL'); q.width = bevel; q.segments = seg; q.limit_method = 'ANGLE'; q.angle_limit = radians(30); q.harden_normals = True
        return o
    def tube(name, pts, r, k, loc=(0, 0, 0), rot=(0, 0, 0)):
        cu = tube_data('ROOM '+name, [tuple(c*10 for c in p) for p in pts], r*10, 'rm_'+k, 10); o = bpy.data.objects.new('ROOM '+name, cu); col.objects.link(o); o.location = loc; o.rotation_euler = [radians(a) for a in rot]; o['room'] = 1; return o
    WY, FZ, DZ, DF = 150., -38., 36., 27.
    # shell
    b = B(); b.box(-420, 460, WY, WY+4, FZ, 230, 'rm_wall')
    for x in (-305, -175, px(238, 0, WY)[0], px(1340, 0, WY)[0], 217, 347): b.box(x-.35, x+.35, WY-.15, WY+.1, FZ, 230, 'rm_seam')
    b.box(-420, 460, WY-1.2, WY, FZ, FZ+7, 'rm_black'); ob('Wall', b); b = B(); b.box(-420, 460, -120, WY+4, FZ-2, FZ, 'rm_floor'); ob('Floor', b)
    zl = px(0, 62, WY)[1]; b = B(); b.box(-420, 460, WY-2.4, WY-1, zl-.65, zl+.65, 'rm_line'); b.box(-420, 460, WY-1, WY, zl-1, zl+1, 'rm_alu'); ob('LED line', b)
    # plinth
    b = B(); b.box(-34, 37, -31, 27-1.5, -4.2, 0, 'rm_plinth'); ob('Plinth top', b, .35); b = B(); b.box(-29, 32, -26, 21, FZ, -4.2, 'rm_plinth'); ob('Plinth body', b, .3)
    # desk
    b = B(); b.box(-190, 230, DF, WY-6, DZ-2.6, DZ, 'rm_desk'); ob('Desk top', b, .25); b = B(); b.box(-188, 228, DF+2, DF+6, DZ-7.4, DZ-2.6, 'rm_black')
    for x in (-52, 118): b.box(x-4, x+4, DF+8, DF+16, FZ, DZ-2.6, 'rm_black'); b.box(x-4, x+4, WY-34, WY-26, FZ, DZ-2.6, 'rm_black'); b.box(x-4.5, x+4.5, DF+2, WY-12, FZ, FZ+4, 'rm_black')
    b.prism(poly([(62, DZ-2.6), (92, DZ-2.6), (92, DZ-9), (66, DZ-9)]), DF+1.5, DF+7, 'rm_black'); ob('Desk frame', b, .3)
    x0, z0 = px(52, 1034, DF); b = B(); b.box(x0, x0+10.5, DF-1.2, DF+5, z0, z0+3, 'rm_black'); ob('Height controller', b, .5); b = B(); b.box(x0+5.6, x0+6.3, DF-1.32, DF-1.1, z0+1.3, z0+1.6, 'rm_red'); b.box(x0+7.3, x0+8, DF-1.32, DF-1.1, z0+1.3, z0+1.6, 'rm_blue'); ob('Controller lights', b)
    # monitor
    d = 95.; (mx0, mz1), (mx1, mz0) = px(383, 296, d), px(1219, 798, d); fx = lambda q, n: ((q[0]-mx0-.7)/(mx1-mx0-1.4), (q[2]-mz0-1.6)/(mz1-mz0-2.1))
    b = B(); b.box(mx0, mx1, d, d+2.2, mz0, mz1, 'rm_white'); ob('Monitor shell', b, .35); b = B(); b.box(mx0+.45, mx1-.45, d-.12, d+.1, mz0+1.5, mz1-.4, 'rm_smoke'); ob('Monitor glass', b); b = B(); b.box(mx0+.75, mx1-.75, d-.2, d-.1, mz0+1.75, mz1-.75, 'rm_screen'); ob('Monitor picture', b, uvs={'rm_screen': fx})
    sx0, sx1 = px(727, 0, d)[0], px(893, 0, d)[0]; b = B(); b.box(sx0, sx1, d+3, d+4.4, DZ, mz0+12, 'rm_alu'); b.box(sx0, sx1, d-6, d+16, DZ, DZ+.7, 'rm_alu'); b.box((sx0+sx1)/2-6, (sx0+sx1)/2+6, d+2, d+5, mz0+6, mz0+18, 'rm_alu'); ob('Monitor stand', b, .3)
    # tablet on a folding keyboard case
    w, h = 27.5, 18.5; b = B(); b.box(0, w, 0, .7, 0, h, 'rm_alu'); tl = (px(98, 0, 52)[0]-.5, 50, DZ+1.1); ob('Tablet body', b, .3, loc=tl, rot=(-21, 0, 7)); b = B(); b.box(.25, w-.25, -.08, 0, .25, h-.25, 'rm_smoke'); ob('Tablet glass', b, loc=tl, rot=(-21, 0, 7)); b = B(); b.box(.9, w-.9, -.14, -.08, .9, h-.9, 'rm_screen'); ob('Tablet picture', b, loc=tl, rot=(-21, 0, 7), uvs={'rm_screen': lambda q, n: ((q[0]-.9)/(w-1.8), (q[2]-.9)/(h-1.8))})
    b = B(); b.box(0, w, -8, 0, 0, .8, 'rm_alu'); ob('Tablet keyboard', b, .2, loc=(tl[0], tl[1], DZ), rot=(0, 0, 7)); b = B(); b.box(.5, w-.5, 0, .5, 0, 13, 'rm_black'); ob('Tablet kickstand', b, .1, loc=(tl[0]-1, tl[1]+13.5, DZ), rot=(32, 0, 7))
    b = B(); [b.box(1+i*1.9, 2.6+i*1.9, -7.4+j*1.8, -5.9+j*1.8, .8, 1.0, 'rm_black') for i in range(14) for j in range(4)]; ob('Tablet keys', b, loc=(tl[0], tl[1], DZ), rot=(0, 0, 7))
    # mini PC
    x0, x1 = px(1087, 0, 48)[0], px(1268, 0, 48)[0]; b = B(); b.prism(rrect(x0, 46, x1, 46+(x1-x0), 2.6, 10), DZ+.5, DZ+5, 'rm_white', 'z'); ob('Mini PC', b, .5); b = B(); b.prism(rrect(x0+1.5, 47.5, x1-1.5, 44.5+(x1-x0), 2.4, 10), DZ, DZ+.5, 'rm_black', 'z')
    for u in (.13, .23): b.prism(rrect(x0+u*(x1-x0)-.17, DZ+1.7, x0+u*(x1-x0)+.17, DZ+3.1, .15), 45.96, 46.1, 'rm_black')
    b.cyl((x0+.6*(x1-x0), 45.97, DZ+1.9), .15, .2, 'rm_black', n=12); ob('Mini PC ports', b)
    # headphones
    hx, hz = px(82, 720, 92); hx -= 2; tube('Headphone band', [(hx-8.4, 92, hz), (hx-7, 92, hz+7.4), (hx, 92, hz+11), (hx+7, 92, hz+7.4), (hx+8.4, 92, hz)], .95, 'black'); b = B()
    for s in (-1, 1): b.cyl((hx+s*7, 92, hz-3), 5.2, s*3.6, 'rm_black', 'x', 40, 4.4)
    ob('Headphone cups', b, .5); b = B(); b.lathe([(3.4, 0), (3.9, 0), (3.9, .4), (3.4, .4)], 'rm_pink', (hx+4, 87, hz-3), 40); ob('Headphone ring', b, loc=(0, 0, 0)); b = B(); b.box(hx-1.4, hx+1.4, 91, 94, DZ, hz+10, 'rm_black'); b.cyl((hx, 92.5, DZ), 7, 1, 'rm_black', 'z', 40); ob('Headphone stand', b, .2)
    # second PCs either side
    def tower(name, x0, x1, ring, edge):
        z1 = px(0, 636, 110)[1]; b = B(); b.box(x0, x1, 108, 144, DZ+1, z1, 'rm_black'); ob(name+' case', b, .4); b = B(); b.box(x0+2.5, x1-2.5, 107.7, 108.1, DZ+3.5, z1-3, 'rm_smoke'); ob(name+' window', b); b = B()
        cx, cz = (x0+x1)/2+(-1 if ring == 'rm_cyan' else 3), (DZ+z1)/2-.5
        for r in (6.4, 4.0): b.lathe([(r-.32, 0), (r+.32, 0), (r+.32, .3), (r-.32, .3)], ring, (cx, 107.3, cz), 56)
        for i in range(9): a = i*2*pi/9; b.prism(line([(cx+1.4*cos(a), cz+1.4*sin(a)), (cx+3.6*cos(a+.7), cz+3.6*sin(a+.7))], .8), 107.4, 107.6, 'rm_leather')
        b.box(edge-.2, edge+.2, 107.3, 107.6, DZ+5, z1-5, 'rm_pink'); b.box(x0+4, x0+13, 107.4, 107.6, z1-6, z1-5.7, ring); b.box(x1-14, x1-5, 107.4, 107.6, DZ+7, DZ+7.3, ring); ob(name+' lights', b)
    e = px(234, 0, 110)[0]; tower('Left tower', e-42, e, 'rm_pink', e-1.2); e = px(1333, 0, 110)[0]; tower('Right tower', e, e+44, 'rm_cyan', e+1.5); b = B(); b.box(e+15, e+36, 116, 119, px(0, 636, 110)[1], px(0, 636, 110)[1]+1.6, 'rm_black'); ob('Controller on tower', b, .5)
    # pegboards
    (_, zt), (_, zb) = px(0, 141, 146), px(0, 549, 146)
    def board(name, x0, x1, mir, neon):
        b = B(); b.prism(rrect(x0, zb, x1, zt, 1.6), 145, 147.5, 'rm_black'); ob(name, b, .3); b = B(); st = 3.4
        for i in range(int((x1-x0-4)/st)):
            for j in range(int((zt-zb-4)/st)): b.cyl((x0+3+i*st, 145.02, zb+3+j*st), .42, -.06, 'rm_seam', n=8)
        ob(name+' holes', b); w = 32.; c = x1-16-w if mir else x0+16; b = B(); b.prism(cham(c, zb+4, c+w, zt-5, 4), 140.5, 145, 'rm_black'); b.prism(cham(c+4, zb+9, c+w-6, zt-14, 5), 139, 140.5, 'rm_leather'); ob(name+' module', b, .5)
        b = B(); b.box(c+.6, c+w-.6, 138.8, 138.95, zb+4.6, zt-5.6, neon); b.v = [(p[0], p[1]+(1.2 if False else 0), p[2]) for p in b.v]; ob(name+' neon', b, uvs={neon: lambda q, n: ((q[0]-c-.6)/(w-1.2) if mir else 1-(q[0]-c-.6)/(w-1.2), (q[2]-zb-4.6)/(zt-zb-10.2))})
        b = B(); g = B(); s = 1 if mir else -1; e = x1 if mir else x0
        for u, z, hh, k in ((5, zt-22, 13, 'rm_cyan'), (11, zt-22, 13, 'rm_pink'), (10, zb+7, 10, 'rm_pink'), (13.5, zb+7, 10, 'rm_pink')): x = e-s*u; b.box(x-1.1, x+1.1, 142.5, 145, z, z+hh, 'rm_leather'); g.box(x-.18, x+.18, 142.3, 142.5, z+2, z+hh-2, k)
        x = e-s*9; b.box(x-4.5, x+4.5, 142.5, 145, zb+23, zb+30, 'rm_leather'); g.prism(outline(cham(x-4.1, zb+23.4, x+4.1, zb+29.6, 1), .3), 142.3, 142.5, 'rm_cyan'); ob(name+' tools', b, .3); ob(name+' tool lights', g); b = B(); b.box(x0+1, x1-1, 145.4, 147, zb-1.2, zb-.5, 'rm_pink'); ob(name+' LED strip', b)
    x = px(243, 0, 146)[0]; board('Left pegboard', x-86, x, True, 'rm_neona'); x = px(1338, 0, 146)[0]; board('Right pegboard', x, x+86, False, 'rm_neonb')
    # hidden light strips
    b = B(); b.box(-150, 190, WY-7.5, WY-6.3, DZ-.4, DZ+.3, 'rm_blue'); ob('Desk back strip', b); b = B(); b.box(-150, 190, WY-9, WY-8, DZ-4, DZ-3, 'rm_blue'); ob('Under desk strip', b)
    # racing chair, facing the desk at an angle.  Local: seat centre at 0, +Y is forward
    CH = bpy.data.objects.new('ROOM Chair', None); col.objects.link(CH); k0 = [o for o in col.objects]
    def shell(name, rows, k, ny=28):
        """rows: (z, half width, y centre, thickness, side wing). Superellipse sections give a padded shape"""
        V, F = [], []
        for z, hw, y, th, wing in rows:
            for i in range(ny): a = 2*pi*i/ny; ca, sa = cos(a), sin(a); x = hw*abs(ca)**.55*(1 if ca > 0 else -1); V.append((x, y+th*abs(sa)**.7*(1 if sa > 0 else -1)+wing*(abs(x)/hw)**3, z))
        for j in range(len(rows)-1): F += [[j*ny+i, j*ny+(i+1) % ny, (j+1)*ny+(i+1) % ny, (j+1)*ny+i] for i in range(ny)]
        F += [list(range(ny))[::-1], [(len(rows)-1)*ny+i for i in range(ny)]]; b = B(); b.add(V, F, k); o = ob(name, b, smooth=80); s = o.modifiers.new('Subdivision', 'SUBSURF'); s.levels = s.render_levels = 1; return o
    R = [(6, 19, -22, 4, 4), (12, 22, -23, 5, 6), (24, 24, -25, 5.5, 8), (36, 26, -27, 5.5, 8), (48, 28, -29, 5.5, 7), (58, 26, -31, 5, 5), (66, 18, -32.5, 4.6, 3), (74, 15.5, -34, 4.4, 2), (84, 15.5, -36, 4.2, 2), (88, 12, -36.6, 3.4, 1)]; shell('Chair back', R, 'rm_leather')
    o = shell('Chair seat', [(z, hw, 0, th, 0) for z, hw, th in ((-5, 22, 21), (-3, 25, 24.5), (0, 26.5, 26), (3.4, 26, 25), (5.4, 22, 21))], 'rm_leather')
    for s, k in ((-1, 'pipeb'), (1, 'pipep')):
        tube('Chair piping '+k, [(s*hw*1.0, y+wing+.3, z) for z, hw, y, th, wing in R[1:-1]], .42, k); tube('Chair inner piping '+k, [(s*hw*.62, y+th+1.2, z) for z, hw, y, th, wing in R[1:-2]], .3, k)
    tube('Chair seat piping pink', [(-24.6, -18, 2.6), (-24.2, 11, 3), (-17, 21.6, 3), (0, 24.4, 3), (17, 21.6, 3), (24.2, 11, 3), (24.6, -18, 2.6)], .42, 'pipep'); tube('Chair seat piping blue', [(-19.5, -16, 5), (-19, 9, 5), (-12, 16.5, 5), (12, 16.5, 5), (19, 9, 5), (19.5, -16, 5)], .32, 'pipeb')
    b = B()
    for s in (-1, 1): b.prism(rrect(s*30.5-4.4, -14, s*30.5+4.4, 13, 3), 14.5, 17.5, 'rm_black', 'z'); b.box(s*30.5-1.9, s*30.5+1.9, -4, 3, -6, 14.5, 'rm_black'); b.box(min(s*30.5-2, s*12), max(s*30.5+2, s*12), -4, 3, -8, -5, 'rm_black')
    ob('Chair arms', b, .9); b = B(); b.cyl((0, 0, FZ+31), 3, -26, 'rm_black', 'z', 24)
    for i in range(5): a = i*2*pi/5; e = B(); e.box(0, 31, -2.2, 2.2, -42, -38.5, 'rm_black'); e.cyl((30, -2.4, -44), 3, 4.8, 'rm_black', 'y', 20); b.join(e, Matrix.Rotation(a, 4, 'Z'))
    b.v = [(p[0], p[1], p[2]) for p in b.v]; ob('Chair base', b, .4)
    for o in col.objects:
        if o not in k0 and o is not CH: o.parent = CH
    CH.location = (60, 7, 9); CH.rotation_euler = (0, 0, radians(48))
    # lights
    def area(n, loc, tgt, sz, e, c, sy=None):
        l = bpy.data.lights.new('ROOM '+n, 'AREA'); l.energy = e; l.color = lin(c); l.size = sz; o = bpy.data.objects.new('ROOM '+n, l); col.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_glossy = n != 'Key'
        if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    area('Key', (-70, -190, 170), (0, 0, 15), 110, 560000, (255, 246, 250)); area('Pink fill', (-210, 20, 120), (-20, 110, 60), 70, 300000, (255, 90, 225)); area('Blue fill', (230, 40, 130), (60, 110, 60), 70, 290000, (70, 130, 255)); area('Wall wash', (20, 60, 215), (20, 150, 90), 190, 330000, (165, 150, 255), 30); area('Under desk glow', (20, 70, 30), (20, 150, -10), 200, 90000, (30, 80, 255), 20); area('Chair rim', (150, 60, 90), (75, 5, 20), 40, 90000, (255, 80, 200))
    w = bpy.data.worlds.new('Gaming room'); 
    if w.node_tree is None: w.use_nodes = True
    bg = next((n for n in w.node_tree.nodes if n.type == 'BACKGROUND'), None)
    if bg is None: bg = w.node_tree.nodes.new('ShaderNodeBackground'); q = w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0], q.inputs[0])
    bg.inputs[0].default_value = (.09, .085, .14, 1); bg.inputs[1].default_value = .8; S.world = w
    # the PC itself, as a linked instance turned to the angle in the photo (hidden while the web backdrop is rendered)
    i = bpy.data.objects.new('PC (instance of 00 Assembled PC)', None); i.instance_type = 'COLLECTION'; i.instance_collection = pc_root; col.objects.link(i); i.rotation_euler = (0, 0, radians(55)); i['pc'] = 1
    # photo camera plus the wide backdrop cameras used by the preview
    def cam(n, elev, lens, shift=(0, 0), D=None):
        c = bpy.data.cameras.new(n); o = bpy.data.objects.new(n, c); col.objects.link(o); D = D or (CAM_D**2+35**2)**.5; a = radians(elev); o.location = (0, -D*cos(a), 20+D*sin(a)); o.rotation_euler = (radians(90-elev), 0, 0); c.lens = lens; c.clip_end = 2000; c.shift_x, c.shift_y = shift; return o
    P = cam('CAM Photo match', 8.5, 36*3206/1600, (.114, .252)); 
    for e in (1, 9, 32, 86): q = cam(f'BACKDROP {e}', e, 24); q['elev'] = e
    S.camera = P; S.render.engine = 'CYCLES'; S.cycles.samples = 96; S.cycles.use_denoising = True; S.view_settings.view_transform = 'Khronos PBR Neutral'; S.render.resolution_x = S.render.resolution_y = 1600; S.render.fps = 30; S.frame_end = 240
