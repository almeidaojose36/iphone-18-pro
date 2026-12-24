"""Floor battery: case, cooling plate, cells, copper busbars, ribbed module covers, control box, and the wireless charging pad under the tail. Only the outside is seen in the photos."""
from common import *; pi_ = pi
def battery():
    c = Comp('BATTERY', 'Battery pack'); G = c.group; X, Y0, Y1, Z = 622, -800, 800, 172
    G('Skid plate', (0, 0, -330), 0, .7); G('Battery case'); G('Cooling plate', (0, 0, 190), .3, .9); G('Cells', (0, 0, 400), .2, .8); G('Busbars', (0, 0, 640), .15, .8); G('Module covers', (0, 0, 880), .1, .8); G('Cross members', (0, 0, 1080), .05, .75); G('Control box', (0, 380, 260), .1, .8); G('Wireless charging pad', (0, 420, -60), .1, .8); G('Charging coil', (0, 420, 180), .2, .9); G('Charging shield', (0, 420, 380), .1, .8)
    mx = [-X+22+8, 0]; mw = X-22-8-14; nm = 5; mh = (Y1-Y0-44-16)/nm; mods = [(sx, j) for j in range(nm) for sx in (-1, 1)]
    cell = lambda sx, j: (min(sx*14, sx*(X-30)), Y0+30+j*mh+5, max(sx*14, sx*(X-30)), Y0+30+(j+1)*mh-5)
    b, p = B(), B(); b.prism(rrect(-X+4, Y0+6, X-4, Y1-6, 40, 6), Z-12, Z-6, 'trimdk', 'z'); ph = (Y1-Y0-108-3*30)/4        # underside as photographed: eight ribbed plates in a bolted frame
    for sx in (-1, 1):
        for j in range(4):
            y0 = Y0+54+j*(ph+30); x0, x1 = sorted((sx*36, sx*(X-54))); p.prism(rrect(x0, y0, x1, y0+ph, 18, 5), Z-18, Z-12, 'plate', 'z'); [p.prism(rrect(x0+34, y, x1-34, y+20, 9, 5), Z-23, Z-18, 'plate', 'z') for y in np.linspace(y0+34, y0+ph-47, 7)]
    c.part('Skid plate', 'Ribbed plates', p, 1.2, 'Eight aluminium plates shield the cells from stones and road debris.')
    fr = outline(rrect(-X+4, Y0+6, X-4, Y1-6, 40, 6), 34); b.prism(fr, Z-20, Z-12, 'alu', 'z'); b.box(-13, 13, Y0+40, Y1-40, Z-20, Z-12, 'alu'); [b.box(-X+38, X-38, y-4, y+4, Z-17, Z-12, 'body2') for y in [Y0+54+j*(ph+30)-15 for j in (1, 2, 3)]]
    ln = rrect(-X+21, Y0+23, X-21, Y1-23, 30, 6).exterior; [b.cyl((*ln.interpolate(t, True).coords[0], Z-25), 6, 6, 'steel', 'z', 6) for t in np.arange(52)/52]; [b.cyl((sx*x, Y0+54+j*(ph+30)-15, Z-21), 5, 5, 'steel', 'z', 6) for sx in (-1, 1) for x in (90, 230, 370, 510) for j in (1, 2, 3)]
    c.part('Skid plate', 'Bolted frame', b, 1, 'Holds the plates and seals the pack.')
    b = B(); o = rrect(-X, Y0, X, Y1, 26, 5); b.prism(o, Z-6, Z, 'packalu', 'z')
    prof = [(0, -6), (0, 112), (22, 112), (22, 60), (22, -6)]; b.prism(outline(o, 22), Z, Z+112, 'packalu', 'z')
    for s_ in (-1, 1):                                       # hollow extruded side rails with bolt bosses
        rail = Polygon([(s_*X, Z), (s_*(X+56), Z+12), (s_*(X+56), Z+62), (s_*X, Z+84)]); inn = unary_union([rail.buffer(-5).intersection(rect(*sorted((s_*X, s_*(X+26))), 0, 999) if 0 else rect(min(s_*X, s_*(X+27)), 0, max(s_*X, s_*(X+27)), 999)), rail.buffer(-5).intersection(rect(min(s_*(X+32), s_*(X+60)), 0, max(s_*(X+32), s_*(X+60)), 999))]); b.prism(rail.difference(inn), Y0+30, Y1-30, 'packalu'); [b.cyl((s_*(X+30), y, Z+4), 13, 78, 'packalu', 'z', 28) or b.cyl((s_*(X+30), y, Z-6), 10, 12, 'steel', 'z', 6) for y in np.linspace(Y0+90, Y1-90, 8)]
    for y in (Y0, Y1): b.box(-300, 300, y-22 if y < 0 else y, y if y < 0 else y+22, Z+20, Z+70, 'packalu')
    c.part('Battery case', 'Battery case', b, 1.2, 'Welded aluminium box. It is also part of the car floor.')
    b = B(); b.box(-60, -30, Y0-46, Y0-20, Z+84, Z+112, 'hv') if 0 else None; b.prism(rrect(-130, Z+66, -20, Z+118, 8, 4), Y0+4, Y0-30, 'trimdk'); [rod(b, (x, Y0-30, Z+92), (x, Y0-52, Z+92), 15, 'hv', 28) for x in (-98, -52)]; b.prism(rrect(180, Z+30, 260, Z+66, 6, 4), Y0-20, Y0-44, 'trimdk'); [rod(b, (x, Y0-44, Z+48), (x, Y0-70, Z+48), 9, 'alu', 24) for x in (200, 240)]; c.part('Battery case', 'Front connectors', b, 1, 'High voltage in orange, coolant beside it.')
    b = B(); pl = rrect(-X+26, Y0+26, X-26, Y1-26, 20, 5); b.prism(pl, Z+1, Z+5, 'alum', 'z')
    for i, x in enumerate(np.arange(-564, 565, 48)): b.prism(rrect(x-15, Y0+60, x+15, Y1-60, 14, 6), Z+5, Z+8, 'alum', 'z')
    [b.box(-X+40, X-40, *sorted((s_*(Y1-62), s_*(Y1-34))), Z+4, Z+9, 'alum') for s_ in (-1, 1)]; c.part('Cooling plate', 'Cooling plate', b, .6, 'Coolant channels run under every row of cells. '+ILL)
    b, k, w = B(), B(), B(); r = 23; p = 48.5; n = 0; tops = {}
    for m in mods:
        x0, y0, x1, y1 = cell(*m); nx = int((x1-x0-6)/p); ny = int((y1-y0-6-p)/(p*.866))+1; ox = (x0+x1-(nx-.5)*p)/2+p/2-p*.25+p*.25; oy = (y0+y1-(ny-1)*p*.866)/2
        for j in range(ny):
            for i in range(nx-(j % 2)):
                x, y = ox+(i+.5*(j % 2))*p-p*.0, oy+j*p*.866; n += 1; tops.setdefault(m, {})[(i, j)] = (x, y); N = 12; A = [2*pi*q/N for q in range(N)]
                V = [(x+rr*cos(a), y+rr*sin(a), z) for rr, z in ((r, Z+10), (r, Z+86), (r-2.5, Z+88.5), (15, Z+88.5), (9.5, Z+88.6), (9, Z+90.5)) for a in A]; F = [(q*N+t, q*N+(t+1) % N, (q+1)*N+(t+1) % N, (q+1)*N+t) for q in range(5) for t in range(N)]
                b.add(V[:N*4], F[:N*3], 'cellwrap'); k.add(V[N*3:], [(q*N+t, q*N+(t+1) % N, (q+1)*N+(t+1) % N, (q+1)*N+t) for q in range(2) for t in range(N)]+[tuple(2*N+t for t in range(N))], 'cellblue')
    c.part('Cells', 'Battery cells', b, 0, f'{n} large round cells in ten groups. Count and layout are illustrative.', smooth=30); c.part('Cells', 'Cell terminals', k, 0, 'Plus pole in the middle, minus pole on the rim.')
    for m in mods:
        T = tops[m]; ys = sorted({q[1] for q in T}); x0, y0, x1, y1 = cell(*m)
        for j in ys: L = sorted(T[q] for q in T if q[1] == j); y = L[0][1]; w.prism(rect(L[0][0]-r+2, y+7, L[-1][0]+r-2, y+15), Z+91, Z+92.4, 'busbar', 'z'); [w.box(x-4, x+4, y-6, y+8, Z+90.6, Z+92, 'busbar') for x, _ in L]
        w.box(x0+6, x0+14, y0+14, y1-14, Z+91, Z+94, 'busbar'); w.box(x1-14, x1-6, y0+14, y1-14, Z+91, Z+94, 'busbar')
    c.part('Busbars', 'Copper busbars', w, 0, 'Copper strips join the cells into one high-voltage pack. '+ILL)
    b = B()
    for m in mods:
        x0, y0, x1, y1 = cell(*m); q = rrect(x0, y0, x1, y1, 14, 4); b.prism(q, Z+98, Z+103, 'packalu', 'z'); nr = 16
        for i in range(nr): y = y0+18+(y1-y0-36)*(i+.5)/nr; b.prism(rrect(x0+22, y-4.6, x1-22, y+4.6, 4.4, 3), Z+103, Z+106.5, 'packalu', 'z')
        [b.cyl((x, y, Z+103), 5, 4, 'steel', 'z', 6) for x in (x0+11, (x0+x1)/2, x1-11) for y in (y0+9, y1-9)]
    c.part('Module covers', 'Ten ribbed covers', b, .5, 'One ribbed aluminium cover per cell group, as in the exploded photo.')
    b = B(); b.prism(rrect(-13, Y0+24, 13, Y1-24, 3, 3), Z+96, Z+118, 'body', 'z'); [b.prism(rrect(-X+24, Y0+30+j*mh-5, X-24, Y0+30+j*mh+5, 3, 3), Z+96, Z+114, 'body', 'z') for j in range(1, nm)]; [b.cyl((x, Y0+30+j*mh, Z+114), 6, 5, 'steel', 'z', 6) for j in range(1, nm) for x in (-560, -300, -60, 60, 300, 560)]; c.part('Cross members', 'Cross members', b, .8, 'Stiffen the pack and spread seat loads.')
    # ---- control box behind the pack
    b = B(); bx = rrect(-330, 822, 330, 990, 24, 5); b.prism(bx, Z+30, Z+36, 'packalu', 'z'); b.prism(outline(bx, 7), Z+36, Z+104, 'packalu', 'z'); b.prism(bx, Z+104, Z+110, 'packalu', 'z'); [b.prism(rrect(-300, y, 300, y+7, 3, 3), Z+110, Z+115, 'packalu', 'z') for y in range(846, 970, 18)]; [b.cyl((*bx.buffer(-8).exterior.interpolate(t, True).coords[0], Z+110), 5, 4, 'steel', 'z', 6) for t in np.arange(14)/14]; [rod(b, (x, 990, Z+72), (x, 1016, Z+72), 14, 'hv', 28) for x in (120, 164)]; b.prism(rrect(-240, Z+50, -130, Z+92, 6, 4), 990, 1012, 'trimdk'); [rod(b, (x, 990, Z+70), (x, 1022, Z+70), 9, 'alu', 20) for x in (-60, -20)]; [b.prism(rrect(x, 836, x+9, 976, 3, 3), Z+24, Z+30, 'packalu', 'z') for x in range(-300, 300, 42)]; c.part('Control box', 'Battery control box', b, .8, 'Holds fuses, main switches and the battery computer. '+ILL)
    [c.tube('Control box', f'Link cable {i+1}', bent([(k*322, 912+d, 238), (k*(404+d), 912+d, 238), (k*(404+d), 790, 226)], 60), 11, 'hv', 'Joins the battery and its control box.') for i, (k, d) in enumerate(((-1, 0), (-1, 34), (1, 0), (1, 34)))]
    # ---- wireless charging receiver under the tail
    cy = 1325; b = B(); q = lambda R_: circ(0, cy, R_, 96); b.prism(q(236), 196, 202, 'trimdk', 'z'); b.prism(q(236).difference(q(228)), 202, 230, 'trimdk', 'z'); [b.prism(affinity.rotate(rect(-3, cy+60, 3, cy+226), a, origin=(0, cy)), 202, 206, 'trimdk', 'z') for a in range(0, 360, 30)]; [b.prism(circ(0, cy, r_, 80).difference(circ(0, cy, r_-5, 80)), 192.5, 196, 'trimdk', 'z') for r_ in (196, 122, 84)]; [b.prism(affinity.rotate(Polygon([((R_)*cos(t), cy+R_*sin(t)) for R_, T_ in ((226, np.linspace(-.075, .075, 5)), (212, np.linspace(.075, -.075, 5))) for t in T_]), a, origin=(0, cy)), 192, 196, 'hv', 'z') for a in np.arange(32)*11.25]; c.part('Wireless charging pad', 'Pad cover', b, 1.2, 'Plastic cover facing the ground. The car parks over a floor coil and charges with no plug.')
    P = []; turns = 11
    for i in range(int(turns*48)+1): a = 2*pi*i/48; rr = 212-i/48*13.2; e = 2.; cc, ss_ = cos(a), sin(a); k_ = rr/((abs(cc)**e+abs(ss_)**e)**(1/e)); P.append((k_*cc, cy+k_*ss_, 213))
    b = B(); sweep(b, P, [(5.2*cos(a), 4.4*sin(a)) for a in np.arange(6)*pi/3], 'litz'); c.part('Charging coil', 'Receiver coil', b, 0, 'Copper coil that catches the magnetic field from the floor pad.', recalc=True); b = B(); [b.prism(affinity.rotate(rrect(-24, cy+70, 24, cy+216, 5, 3), a, origin=(0, cy)), 220, 225, 'ferrite', 'z') for a in range(0, 360, 30)]; b.prism(circ(0, cy, 60, 48), 220, 225, 'ferrite', 'z'); c.part('Charging coil', 'Ferrite tiles', b, .8, 'Steer the field into the coil.')
    b = B(); b.prism(q(236), 230, 236, 'packalu', 'z'); [b.prism(circ(0, cy, R_, 72).difference(circ(0, cy, R_-9, 72)), 236, 241, 'packalu', 'z') for R_ in (206, 150, 96)]; b.prism(rrect(-80, cy-60, 80, cy+60, 12, 5), 236, 268, 'body2', 'z'); [b.box(x, x+4, cy-54, cy+54, 268, 278, 'body2') for x in range(-70, 71, 10)]; rod(b, (80, cy, 252), (158, cy, 262), 12, 'hv', 24); [beam(b, (s_*150, cy+t*150, 238), (s_*330, cy+t*200, 300), 40, 8, 'body2', 2) for s_ in (-1, 1) for t in (-1, 1)]; c.part('Charging shield', 'Shield and rectifier', b, .8, 'Aluminium shield, with the box that turns the picked-up power into battery current. '+ILL)
    return c
