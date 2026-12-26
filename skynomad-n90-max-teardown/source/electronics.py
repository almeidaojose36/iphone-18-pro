"""Power electronics shared by battery, chargers and drive inverters: circuit boards, power modules, capacitors. All insides are illustrative."""
from skin import *
from mech import *
import detail
PCBG = dict(GREEN, base=(22, 100, 58), pour=(32, 126, 76), tr=(72, 164, 112))
def extra():
    """materials only these parts need"""
    mat('hoser', 'Red coolant hose', (186, 44, 34), 0, .38); mat('filmb', 'Heating film', (38, 34, 32), .1, .4); mat('heatl', 'Warm heating light', (255, 132, 30), 0, .4, emit=1.3); mat('film_', 'Insulating film', (214, 170, 60), 0, .35)
def pcb(c, g, nm, cx, cy, z, w, h, key, seed, title, note, chips=(), tall=(), conn=(), n=110, holes=True):
    """flat circuit board with its front facing up. chips (x, y, half size, marking), tall = capacitor cans (x, y, r, h), conn = edge plugs (x, y, half width, half depth), all from the board centre"""
    box = (-w/2, -h/2, w/2, h/2)
    if key not in M:
        k = 5; ar = [art(*box, PCBG, seed+i, k, [([(-w*.4, h*.3), (-w*.1, h*.3), (w*.1, 0), (w*.35, 0)], 10, 1.5), ([(-w*.35, -h*.2), (0, -h*.2), (w*.2, h*.2)], 8, 1.5)], [[(-w*.46, h*.45), (-w*.2, h*.45), (-w*.2, h*.25), (-w*.46, h*.25)]], [(-w*.44, -h*.4, 6, title)], int(w*h/420), int(w*h/900)) for i in (0, 1)]; board_mat(key, nm+' PCB', *box, *ar, PCBG['base']); n_ = next(q for q in M[key].node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); n_.inputs['Coat Weight'].default_value = 0; n_.inputs['Roughness'].default_value = .6; n_.inputs['Specular IOR Level'].default_value = .15
    e = empty(f'{c.key} | {nm} plane', c.col, .5); e.parent = c.groups[g]; e.matrix_local = Matrix.Translation(Vector((cx, cy, z))*U) @ Matrix.Rotation(-pi/2, 4, 'X'); e['mount'] = 1
    b = B(); q = rrect(*box, 5, 3); q = q.difference(unary_union([circ(s*(w/2-8), t*(h/2-8), 3.2, 16) for s in (-1, 1) for t in (-1, 1)])) if holes else q; b.prism(q, 0, 2, key); c.part(e, nm, b, 0, note+ILL_)
    b, k, Q = B(), B(), []
    for x, y, s, cell in chips: b.box(x-s, x+s, -2.6, 0, y-s, y+s, 'chip'); leads(k, x-s, x+s, y-s, y+s, 0, 1.6, 2.6); Q.append((x-s*.9, x+s*.9, y-s*.9, y+s*.9, -2.65, -1, cell))
    for x, y, r, h_ in tall: can(k, x, y, 0, r, h_)
    for x, y, hw, hd in conn: b.box(x-hw, x+hw, -9, 0, y-hd, y+hd, 'slot'); b.box(x-hw+1.5, x+hw-1.5, -9.2, -8.8, y-hd+1.5, y+hd-1.5, 'dark')
    R = random.Random(seed); busy = [(x, y, s+3) for x, y, s, _ in chips]+[(x, y, r+3) for x, y, r, _ in tall]+[(x, y, max(p, q)+3) for x, y, p, q in conn]
    for _ in range(n):
        x, y = R.uniform(-w/2+6, w/2-6), R.uniform(-h/2+6, h/2-6)
        if any(abs(x-a) < d and abs(y-f) < d for a, f, d in busy): continue
        smd(k, round(x/3)*3, round(y/3)*3, *R.choice([(1.7, .9), (.9, 1.7)]), -1.3, 0, R.choice(['ceramic', 'chip']))
    c.part(e, nm+' chips and plugs', b, .3, 'Chips that measure and control, with plugs for the cable harness.'+ILL_); c.part(e, nm+' small parts', k, 0, 'Resistors, capacitors and solder joints.'+ILL_)
    if Q: marks(c, e, nm+' markings', Q, 'Example markings.')
def powerbox(c, g, nm, x0, x1, y0, y1, z0, z1, what, key, seed, title, ribs='y'):
    """drive inverter: tray, cooled power modules, capacitors with busbars, board, ribbed lid. g = its five groups in that order"""
    r = rrect(x0, y0, x1, y1, 14, 5); L, W = x1-x0, y1-y0; zl = z1-10; xm, ym = (x0+x1)/2, (y0+y1)/2
    b = B(); b.prism(r, z0, z0+6, 'alu', 'z'); b.prism(outline(r, 7), z0+6, zl, 'alu', 'z'); [b.cyl((*r.buffer(-4).exterior.interpolate(t, True).coords[0], z0+6), 6, zl-z0-6.2, 'alu', 'z', 16) for t in np.arange(12)/12]; c.part(g[0], nm+' case', b, 1.2, what)
    b, k = B(), B(); p0, p1 = y0+12, y0+W*.5; b.prism(rrect(x0+12, p0, x1-12, p1, 5, 3), z0+6.2, z0+10, 'mach', 'z'); mw = (L-40)/3
    for q in range(3):
        a = x0+20+q*mw; b.prism(rrect(a+3, p0+8, a+mw-3, p1-8, 4, 3), z0+10, z0+22, 'sic', 'z'); b.prism(rrect(a+9, p0+16, a+mw-9, p1-16, 3, 3), z0+22, z0+24, 'sic', 'z'); m_ = a+mw/2
        k.prism(rrect(m_-10, p0+2, m_+10, p0+14, 2, 3), z0+22, z0+24, 'copper', 'z'); [k.prism(rrect(m_+s*mw*.2-7, p1-16, m_+s*mw*.2+7, p1-4, 2, 3), z0+22, z0+24.4, 'copper', 'z') for s in (-1, 1)]; [k.cyl((a+12+i*(mw-24)/5, y, z0+24), .9, 12, 'gold', 'z', 8) for i in range(6) for y in (ym-W*.3, ym-W*.12)]
        [hexb(k, (a+u, v, z0+10), 'z', 1, 3) for u in (6, mw-6) for v in (p0+4, p1-4)]
    c.part(g[1], nm+' power modules', b, .5, 'One switch module per motor phase. They chop direct current into three-phase current.'+ILL_); c.part(g[1], nm+' module terminals', k, .2, 'Copper tabs for the power, gold pins for the control signals.'+ILL_)
    b, k = B(), B(); q0 = y0+W*.5+20; n = max(4, int((L-30)/34))
    for i in range(n):
        for y in np.arange(q0, y1-22, 34): b.join(_tin(15, 32), Matrix.Translation((x0+30+i*(L-60)/(n-1), y, z0+6.5)))
    for s, zz in ((0, z0+40), (1, z0+44)): k.prism(rrect(x0+16, p1-12+s*4, x1-16, y1-16, 5, 3), zz, zz+1.6, 'copper', 'z'); [k.prism(rrect(x0+20+(q+.5)*mw+(s*2-1)*mw*.2-6, p1-14, x0+20+(q+.5)*mw+(s*2-1)*mw*.2+6, p1-8, 1.5, 3), z0+24, zz+1.6, 'copper', 'z') for q in range(3)]
    k.prism(rrect(x0+14, p1-6, x1-14, y1-14, 5, 3), z0+42, z0+43.6, 'film_', 'z'); c.part(g[2], nm+' capacitors', b, .3, 'Black cans that store a little charge and smooth the battery current.'+ILL_); c.part(g[2], nm+' copper busbars', k, .3, 'Wide copper plates, plus above minus, with a thin insulating film between them.'+ILL_)
    w, h = L-34, W-34; pcb(c, g[3], nm+' board', xm, ym, zl-14, w, h, key, seed, title, 'Tells the power modules when to switch, thousands of times a second.', [(-w*.3, h*.2, 9, 1), (0, h*.24, 12, 2), (w*.3, h*.2, 9, 6), (-w*.2, -h*.2, 7, 7), (w*.12, -h*.16, 7, 3)]+[(-w*.36+i*w*.144, -h*.38, 5, 1) for i in range(6)], (), [(w*.38, -h*.1, 7, 18)], 120)
    b = B(); b.prism(r, zl, z1, 'alu', 'z')
    if ribs == 'x': [b.prism(rrect(x0+20, y, x1-20, y+6, 2, 2), z1, z1+7, 'alu', 'z') for y in np.arange(y0+16, y1-20, 17)]
    else: [b.prism(rrect(x, y0+16, x+6, y1-16, 2, 2), z1, z1+7, 'alu', 'z') for x in np.arange(x0+20, x1-24, 20)]
    [b.cyl((*r.buffer(-7).exterior.interpolate(t, True).coords[0], z1), 5, 4, 'steel', 'z', 6) for t in np.arange(14)/14]; c.part(g[4], nm+' lid', b, 1.2, 'Ribs shed heat. A rubber seal keeps water out.')
def _tin(r, h):
    e = B(); e.lathe([(.01, 0), (r, 0), (r, h-5), (r*.95, h-3), (r, h-1.5), (r*.9, h), (.01, h)], 'capb', n=24); return B().join(e, Matrix.Rotation(pi/2, 4, 'X'))
def wound(b, x, y, z, w, d, h, core='ferrite', wire='litz'):
    """transformer or choke block: ferrite E-core with a wound middle"""
    b.box(x-w/2, x+w/2, y-d/2, y+d/2, z, z+h*.2, core); b.box(x-w/2, x+w/2, y-d/2, y+d/2, z+h*.8, z+h, core); [b.box(*sorted((x+s*w*.5, x+s*w*.36)), y-d/2, y+d/2, z+h*.2, z+h*.8, core) for s in (-1, 1)]; [b.prism(rrect(x-w*.32, y-d*.62, x+w*.32, y+d*.62, d*.2, 5), z+h*(.22+i*.095), z+h*(.22+i*.095)+h*.08, wire, 'z') for i in range(6)]
